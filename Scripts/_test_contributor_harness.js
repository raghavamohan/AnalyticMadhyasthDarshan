/* This file is injected only by _serve_contributor_fixture.py. */
(() => {
  const realFetch = window.fetch.bind(window), realIDB = window.indexedDB;
  // Milliseconds set in session storage, so that they apply from the first script of the next page.
  const delay = name => Number(sessionStorage.getItem('fixture-' + name + '-delay') || 0);
  // Hold back an event of a slow draft store, then send it again.
  const hold = (target, type, resend) => {
    target.addEventListener(type, event => {
      if (!event.isTrusted) return;
      event.stopImmediatePropagation();
      resend(() => target.dispatchEvent(new Event(type)));
    });
    return target;
  };
  const slow = request => {
    // While fixture-hold-writes is set in session storage, no draft save finishes.
    request.addEventListener('success', () => {
      const db = request.result, begin = db.transaction.bind(db);
      db.transaction = (stores, mode) => mode !== 'readwrite' ? begin(stores, mode) : hold(begin(stores, mode), 'complete', send => {
        const wait = () => sessionStorage.getItem('fixture-hold-writes') ? setTimeout(wait, 20) : send();
        wait();
      });
    }, {once:true});
    return delay('store') ? hold(request, 'success', send => setTimeout(send, delay('store'))) : request;
  };
  Object.defineProperty(window, 'indexedDB', {value:{open:(_,version) => { if(new URLSearchParams(location.search).get('storage') === 'blocked') throw new Error('Browser storage unavailable in this test. Download a backup before leaving.'); return slow(realIDB.open('amd-contributor-fixture-v2',version)); }}});
  const response = (data,status=200) => Promise.resolve(new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json'}}));
  const study = '# Test study\n\n**Author:** Alice\n\n## Introduction\n\nA comparison of approaches.\n\n## Table\n\n| Tradition | Claim |\n| --- | --- |\n| MD | Coexistence |\n\n## Equation\n\n$E=mc^2$ and $$x=\\frac{a}{b}$$\n\n```mermaid\nflowchart LR\n  A[Question] --> B[Study]\n```\n\n## References\n\n[Source](https://example.org)\n';
  const registry = {studies:[{slug:'Test-Study',root:'Studies',title:'Test study',notes:['Research-Note-Test.md'],presentations:['Test-Deck.pptx'],presenters:['Presenters-Companion-Test.md'],presenterDecks:{'Presenters-Companion-Test.md':'Test-Deck.pptx'}},{slug:'Second-Study',root:'Applications',title:'Second study',notes:[],presentations:[],presenters:[],presenterDecks:{}}]};
  let account = sessionStorage.getItem('fixture-account') || 'alice';
  const notificationPrefs = {
    alice:{configured:true,email:'alice@example.test',enabled:true},
    bob:{configured:true,email:null,enabled:false},
  };
  window.fetch = async (input, options={}) => {
    const url = new URL(typeof input === 'string' ? input : input.url,location.href);
    if (url.pathname === '/api/study-artifacts' || url.pathname.endsWith('/companion-artifacts.json')) {
      return response({success:true,studies:registry.studies,meta:{hasMore:false,nextOffset:null,total:registry.studies.length,limit:100,offset:0}});
    }
    if (!url.pathname.startsWith('/api/') && url.origin === location.origin) return realFetch(input,options);
    if (url.pathname === '/api/auth/me') {
      if (delay('auth')) await new Promise(resolve => setTimeout(resolve,delay('auth')));
      if (document.referrer.endsWith('/Studies/index.html')) {
        document.documentElement.dataset.fixtureAuthPending = 'true';
        await new Promise(resolve => setTimeout(resolve,1500));
        document.documentElement.dataset.fixtureAuthPending = 'false';
      }
      const prefs = notificationPrefs[account];
      return response({
        loggedIn:account !== 'signed-out',login:account,userId:account === 'alice' ? 1 : 2,
        notifications:prefs ? {configured:prefs.configured,hasEmail:Boolean(prefs.email),enabled:prefs.enabled} : undefined,
      });
    }
    if (url.pathname === '/api/auth/logout') { account = 'signed-out'; sessionStorage.setItem('fixture-account',account); return response({success:true}); }
    if (url.pathname === '/api/me/notifications') {
      const prefs = notificationPrefs[account] || {configured:true,email:null,enabled:false};
      if ((options.method || 'GET').toUpperCase() === 'POST') {
        const update = JSON.parse(options.body || '{}');
        if (update.email !== undefined) prefs.email = update.email || null;
        if (update.enabled !== undefined) prefs.enabled = Boolean(update.enabled);
        if (!prefs.email) prefs.enabled = false;
      } else if (document.referrer.endsWith('/Studies/index.html')) {
        document.documentElement.dataset.fixtureNotifyPending = 'true';
        await new Promise(resolve => setTimeout(resolve,1500));
        document.documentElement.dataset.fixtureNotifyPending = 'false';
      }
      return response({success:true,configured:prefs.configured,email:prefs.email,enabled:prefs.enabled});
    }
    if (url.pathname === '/api/me/submissions') {
      const requests = Number(document.documentElement.dataset.fixtureDashboardRequests || 0) + 1;
      document.documentElement.dataset.fixtureDashboardRequests = String(requests);
      return response({success:true,submissions:[{title:'Test study',slug:'Test-Study',stage:'changes_requested',kindLabel:'Study',catalogStatus:'draft',categories:['Ontology'],pullRequest:{number:123,url:'https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/123'},feedback:[{reviewer:'reviewer',body:'Clarify the comparison in §2. <script>alert(1)</script>',url:'https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/123#pullrequestreview-1'}],checks:{state:'failure',url:'https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/123/checks',details:[{name:'Study PR',conclusion:'failure',title:'Missing References section',summary:'Add ## References and run the reference verifier.',url:'https://github.com/raghavamohan/AnalyticMadhyasthDarshan/actions/runs/1'}]},actions:[]}],meta:{}});
    }
    if (url.pathname === '/api/me/submissions/status') return response({success:true,statuses:[{number:123,stage:'changes_requested',pullRequest:{number:123,url:'https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/123'},feedback:[],checks:{state:'success',url:'https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/123/checks',details:[]}}],meta:{}});
    if (url.pathname === '/api/study-source' || url.pathname === '/api/revision-source') {
      if (document.getElementById('fixture-delay')?.checked) await new Promise(resolve => setTimeout(resolve,2500));
      if (url.searchParams.get('artifactType') === 'asset') return response({success:false,error:'New fixture figure'},404);
      const content = url.searchParams.get('artifactType') === 'presenter' ? '# Slide 1\n\n## Delivering the slide\n\nDelivery text.\n' : study;
      return response({success:true,slug:url.searchParams.get('slug') || 'Test-Study',content,sourceSha:'a'.repeat(40),prNumber:123});
    }
    if (url.pathname === '/api/operation') {
      const saved = sessionStorage.getItem('fixture-operation-' + url.searchParams.get('id'));
      if (!saved) return response({success:false,operationId:url.searchParams.get('id'),state:'notStarted',notStarted:true,retryAllowed:true});
      const result=JSON.parse(saved);
      return response({...result,operationId:url.searchParams.get('id'),state:'complete',completed:true,retryAllowed:false,result});
    }
    if (['/api/submit','/api/revise','/api/propose','/api/status-change','/api/delete-artifact'].includes(url.pathname)) {
      const data = JSON.parse(options.body), mode = document.getElementById('fixture-submit').value;
      if (mode === 'not-reached') throw new Error('Simulated connection failure before arrival');
      if (mode === 'conflict') return response({success:false,error:'The source changed. Download your draft, load current source and compare.'},409);
      const result = {success:true,number:123,issueNumber:123,url:'https://github.com/raghavamohan/AnalyticMadhyasthDarshan/pull/123'};
      sessionStorage.setItem('fixture-operation-' + data.operationId,JSON.stringify(result));
      document.getElementById('fixture-payload').textContent = JSON.stringify(data,null,2);
      if (mode === 'lost') throw new Error('Simulated lost response after success');
      return response({...result,operationId:data.operationId,state:'complete',completed:true,retryAllowed:false,result});
    }
    if (url.pathname === '/api/proposal-status') return response({success:true,approved:true,ownedByYou:true,workspaceReady:true,slug:'Test-Study',state:'approved'});
    throw new Error('Fixture blocked unexpected request: ' + url.pathname);
  };
  addEventListener('DOMContentLoaded', () => {
    const bar = document.createElement('aside');
    bar.style.cssText='padding:12px;background:#fff4cf;color:#111;position:relative;z-index:1000';
    bar.innerHTML='<strong>LOCAL FIXTURE — no real submissions</strong> <label>Test account <select id="fixture-account"><option>alice</option><option>bob</option><option>signed-out</option></select></label> <label><input id="fixture-delay" type="checkbox">Delay source</label> <label>Submit outcome <select id="fixture-submit"><option value="success">Success</option><option value="lost">Lost response after success</option><option value="not-reached">Never reached server</option><option value="conflict">Source conflict</option></select></label><details><summary>Last mock payload</summary><pre id="fixture-payload"></pre></details>';
    document.body.prepend(bar);
    document.getElementById('fixture-account').value=account;
    document.getElementById('fixture-account').onchange=async event => {account=event.target.value;sessionStorage.setItem('fixture-account',account);await refreshAuthState();};
    for(const form of document.querySelectorAll('form')) {const input=document.createElement('input');input.type='hidden';input.name='cf-turnstile-response';input.value='fixture';form.append(input);}
    window.turnstile = {
      render(el, opts) { this._opts = opts; return 'fixture-widget'; },
      reset() {},
      execute() { queueMicrotask(() => this._opts?.callback?.('fixture-token')); },
    };
  });
})();
