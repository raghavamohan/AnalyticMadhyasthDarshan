import RELEASE from './release.js';
import WITHDRAWALS from './withdrawals.js';
import { servePdf } from './pdf.js';
import { REFERENCE_PDF_KEYS } from './generated-pdf-keys.js';

const references = new Set(REFERENCE_PDF_KEYS);
const fail = (status, text) => new Response(text, {status, headers:{'Cache-Control':'no-store','Content-Type':'text/plain; charset=utf-8'}});

function canonicalPath(pathname, files) {
  let key;
  try { key = decodeURIComponent(pathname); } catch (_) { return null; }
  if (key.includes('\\') || key.split('/').some(p => p === '.' || p === '..')) return null;
  if (files[key]) return key;
  if (files[key.replace(/\/$/,'') + '/index.html']) return key.replace(/\/$/,'') + '/index.html';
  if (files[key + '.html']) return key + '.html';
  return key;
}

function headersFor(record, revision, immutable) {
  return new Headers({'Content-Type':record.type,'Content-Length':String(record.bytes),
    'ETag':`"${record.sha256}"`,'X-AMD-Release':revision,'X-AMD-SHA256':record.sha256,
    'Cache-Control':immutable ? 'public, max-age=31536000, immutable, no-transform' : 'public, max-age=0, must-revalidate',
    'X-Content-Type-Options':'nosniff','Accept-Ranges':'bytes'});
}

function rangeFor(header, size) {
  if (!header) return [0,size-1];
  const match = /^bytes=(\d*)-(\d*)$/.exec(header);
  if (!match || (!match[1] && !match[2])) throw new Error('Invalid range');
  const start = match[1] ? Number(match[1]) : Math.max(0,size-Number(match[2]));
  const end = match[1] && match[2] ? Math.min(size-1,Number(match[2])) : size-1;
  if (start > end || start >= size || !Number.isSafeInteger(start) || !Number.isSafeInteger(end)) throw new Error('Invalid range');
  return [start,end];
}

async function staticResponse(request, env, key, record, revision, historical) {
  const query = new URL(request.url).searchParams;
  const headers = headersFor(record,revision,query.has('r') || /^[a-f0-9]{64}$/.test(query.get('v') || ''));
  const ifMatch = request.headers.get('If-Match');
  if (ifMatch && !ifMatch.split(',').some(e=>e.trim()===headers.get('ETag') || e.trim()==='*')) return new Response(null,{status:412,headers});
  if ((request.headers.get('If-None-Match') || '').split(',').some(e => e.trim().replace(/^W\//,'') === headers.get('ETag') || e.trim() === '*')) return new Response(null,{status:304,headers});
  if (request.method === 'HEAD') return new Response(null,{headers});
  if (historical) {
    let range;
    if (request.headers.has('Range') && (!request.headers.has('If-Range') || request.headers.get('If-Range')===headers.get('ETag'))) {
      try {const [start,end]=rangeFor(request.headers.get('Range'),record.bytes);range={offset:start,length:end-start+1};}
      catch (_) {return new Response(null,{status:416,headers:{'Content-Range':`bytes */${record.bytes}`}});}
    }
    const object = await env.GENERATED_PDFS.get(record.key,range?{range}:undefined);
    if (!object) return fail(404,'This saved release is no longer retained.');
    if (range) {  // Not object.range: R2 describes even a whole object as a range.
      const {offset,length}=range;
      headers.set('Content-Length',String(length));
      headers.set('Content-Range',`bytes ${offset}-${offset+length-1}/${record.bytes}`);
      return new Response(object.body,{status:206,headers});
    }
    return new Response(object.body,{headers});
  }
  if (!record.parts) {
    const url = new URL(request.url); url.pathname = key; url.search = '';
    const assetHeaders = new Headers(request.headers);
    for (const name of ['If-Match','If-None-Match','If-Modified-Since','If-Unmodified-Since']) assetHeaders.delete(name);
    if (assetHeaders.has('If-Range')) {
      if (assetHeaders.get('If-Range')!==headers.get('ETag')) assetHeaders.delete('Range');
      assetHeaders.delete('If-Range');
    }
    const response = await env.ASSETS.fetch(new Request(url,{method:request.method,headers:assetHeaders}));
    if (!response.ok) return fail(503,'The static release is incomplete.');
    if (response.status === 206) {
      headers.set('Content-Range',response.headers.get('Content-Range'));
      headers.set('Content-Length',response.headers.get('Content-Length'));
    }
    return new Response(response.body,{status:response.status,headers});
  }
  let start,end;
  const range = request.headers.get('Range') && (!request.headers.has('If-Range') || request.headers.get('If-Range')===headers.get('ETag')) ? request.headers.get('Range') : null;
  try { [start,end] = rangeFor(range,record.bytes); }
  catch (_) { return new Response(null,{status:416,headers:{'Content-Range':`bytes */${record.bytes}`}}); }
  const size=16*1024*1024, first=Math.floor(start/size), last=Math.floor(end/size);
  let index=first;
  const stream = new ReadableStream({async pull(controller) {
    try {
      if (index<=last) {
        const url=new URL(record.parts[index],request.url);
        const part=await env.ASSETS.fetch(url);
        if (!part.ok) throw new Error('Missing reference segment');
        const bytes=new Uint8Array(await part.arrayBuffer());
        controller.enqueue(bytes.subarray(index===first?start-index*size:0,index===last?end-index*size+1:bytes.length));
        index++;
      }
      if (index>last) controller.close();
    } catch(error) { controller.error(error); }
  }});
  headers.set('Content-Length',String(end-start+1));
  if (range) headers.set('Content-Range',`bytes ${start}-${end}/${record.bytes}`);
  return new Response(stream,{status:range?206:200,headers});
}

// A browser that asks for a missing page gets the site's own 404 page. Scripts,
// images and other clients keep the short text answer.
async function missingPage(request, env, current, answer) {
  const record=current.files['/404.html'];
  if (!record || new URL(request.url).pathname.startsWith('/api/') || !['GET','HEAD'].includes(request.method)
      || !(request.headers.get('Accept') || '').includes('text/html')) return answer;
  const page=await env.ASSETS.fetch(new Request(new URL('/404.html',request.url)));
  if (!page.ok) return answer;
  return new Response(request.method==='HEAD'?null:page.body,{status:404,headers:{'Content-Type':record.type,
    'Cache-Control':'no-store','Vary':'Accept','X-Content-Type-Options':'nosniff','X-AMD-Release':current.revision}});
}

export async function handle(request, env, current = RELEASE) {
  const answer=await respond(request,env,current);
  return answer.status===404 ? missingPage(request,env,current,answer) : answer;
}

async function respond(request, env, current) {
  const url=new URL(request.url);
  const policyPath=canonicalPath(url.pathname,{});
  if (!policyPath) return fail(400,'Invalid path');
  if (WITHDRAWALS.schema!==1 || !Array.isArray(WITHDRAWALS.withdrawals)) return fail(503,'Invalid withdrawal policy');
  if (WITHDRAWALS.withdrawals.some(item=>policyPath===item.path || (item.path.endsWith('/') && policyPath.startsWith(item.path)))) {
    return fail(410,'This publication has been withdrawn.');
  }
  if (url.pathname.startsWith('/api/')) return fetch(request);
  if (url.pathname === '/.well-known/publication.json') {
    return new Response(request.method==='HEAD'?null:JSON.stringify({schema:1,revision:current.revision,sourceSha:current.sourceSha,runtimeFingerprint:current.runtimeFingerprint,buildReceiptKey:current.buildReceiptKey,studies:current.studies}),
      {headers:{'Content-Type':'application/json','Cache-Control':'no-store','X-AMD-Release':current.revision,'Access-Control-Allow-Origin':'*'}});
  }
  let manifest=current;
  const assetHash=url.searchParams.get('v');
  if (/^[a-f0-9]{64}$/.test(assetHash || '') && !url.pathname.startsWith('/References/')) {
    const assetPath=canonicalPath(url.pathname,{});
    if (!assetPath || !/\.(css|js|svg|png|jpg|jpeg|gif|webp|avif|ico|woff2?|ttf)$/.test(assetPath)) return fail(400,'Invalid immutable asset path');
    let asset=current.files[assetPath];
    if (!asset || asset.sha256!==assetHash) {
      const binding=await env.GENERATED_PDFS.get(`site/assets/${assetPath.slice(1)}/${assetHash}.json`);
      if (!binding) return fail(404,'Asset version is no longer retained');
      const data=await binding.json();
      if (data.schema!==1 || data.path!==assetPath) return fail(503,'Invalid asset binding');
      asset=data.record;
    }
    if (!asset || !asset.archive || asset.sha256!==assetHash || asset.key!==`site/objects/${assetHash}`) return fail(503,'Invalid asset record');
    if (request.method==='OPTIONS') return new Response(null,{status:204,headers:{Allow:'GET, HEAD, OPTIONS'}});
    if (!['GET','HEAD'].includes(request.method)) return fail(405,'Method Not Allowed');
    return staticResponse(request,env,assetPath,asset,current.revision,asset!==current.files[assetPath]);
  }
  const revision=url.searchParams.get('r');
  if (revision && !/^[a-f0-9]{64}$/.test(revision)) return fail(400,'Invalid release');
  if (revision && revision !== current.revision && !url.pathname.startsWith('/References/')) {
    const object=await env.GENERATED_PDFS.get(`site/releases/${revision}.json`);
    if (!object) return fail(404,'Release is no longer retained');
    manifest=await object.json();
    if (manifest.schema!==1 || manifest.revision!==revision) return fail(503,'Invalid release manifest');
  }
  const key=canonicalPath(url.pathname,manifest.files);
  if (!key) return fail(400,'Invalid path');
  if (references.has(key.slice(1))) return servePdf(request,env.REFERENCE_PDFS,key.slice(1));
  const record=manifest.files[key];
  if (!record || !/^[a-f0-9]{64}$/.test(record.sha256) || record.key!==`site/objects/${record.sha256}` || (manifest!==current && !record.archive)) return fail(404,'Not published');
  if (!['GET','HEAD','OPTIONS'].includes(request.method)) return fail(405,'Method Not Allowed');
  // Stable HTML obtains its release from this explicit URL. The redirect is
  // uncached; both retained reader navigation and offline saves remain pinned.
  if (!revision && manifest.deliveryVersion >= 2 && key.endsWith('.html') && record.archive && request.method!=='OPTIONS') {
    url.searchParams.set('r',manifest.revision);
    return new Response(null,{status:302,headers:{Location:url.href,'Cache-Control':'no-store','X-AMD-Release':manifest.revision}});
  }
  if (record.archive && key.endsWith('.pdf')) {
    const response=await servePdf(request,env.GENERATED_PDFS,record.key);
    const headers=new Headers(response.headers);
    headers.set('X-AMD-Release',manifest.revision);
    headers.set('Cache-Control',revision?'public, max-age=31536000, immutable, no-transform':'public, max-age=0, must-revalidate');
    return new Response(response.body,{status:response.status,headers});
  }
  if (request.method==='OPTIONS') return new Response(null,{status:204,headers:{Allow:'GET, HEAD, OPTIONS'}});
  return staticResponse(request,env,key,record,manifest.revision,manifest!==current);
}

export default {fetch:(request,env)=>handle(request,env)};
export {canonicalPath,rangeFor};
