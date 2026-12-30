import {
  GENERATED_PDF_KEYS,
  REFERENCE_PDF_KEYS,
  RETAINED_REFERENCE_PDF_KEYS,
} from "./generated-pdf-keys.js";

const ALLOWED_KEYS = new Set(GENERATED_PDF_KEYS);
const ALLOWED_REFERENCE_KEYS = new Set(REFERENCE_PDF_KEYS);
const RETAINED_REFERENCE_KEYS = new Set(RETAINED_REFERENCE_PDF_KEYS);
const PDF_CONTENT_TYPE = "application/pdf";

function objectKey(pathname) {
  try {
    const key = decodeURIComponent(pathname.replace(/^\/+/, ""));
    if (key.includes("\\") || (!key.startsWith("Studies/") && !key.startsWith("Applications/") && !key.startsWith("References/"))) {
      return null;
    }
    return key;
  } catch {
    return null;
  }
}

function isPdfPath(key) {
  return key !== null && key.toLowerCase().endsWith(".pdf");
}

function baseHeaders(object) {
  const headers = new Headers();
  object.writeHttpMetadata(headers);
  headers.set("Content-Type", PDF_CONTENT_TYPE);
  headers.set("ETag", object.httpEtag);
  headers.set("Accept-Ranges", "bytes");
  headers.set("Access-Control-Allow-Origin", "*");
  headers.set("Access-Control-Allow-Methods", "GET, HEAD, OPTIONS");
  headers.set("X-Content-Type-Options", "nosniff");
  headers.set("X-AMD-PDF-Origin", "r2");
  if (object.customMetadata?.sha256) {
    headers.set("X-AMD-PDF-SHA256", object.customMetadata.sha256);
  }
  if (object.uploaded instanceof Date) {
    headers.set("Last-Modified", object.uploaded.toUTCString());
  }
  return headers;
}

function errorResponse(status, message, extraHeaders = {}) {
  return new Response(message, {
    status,
    headers: {
      "Cache-Control": "no-store",
      "Content-Type": "text/plain; charset=utf-8",
      "X-Content-Type-Options": "nosniff",
      ...extraHeaders,
    },
  });
}

function etagMatches(header, etag) {
  if (!header) return false;
  return header.split(",").some((candidate) => {
    const value = candidate.trim();
    return value === "*" || value === etag || value.replace(/^W\//, "") === etag;
  });
}

function headPreconditionStatus(request, object) {
  const ifMatch = request.headers.get("If-Match");
  if (ifMatch && !etagMatches(ifMatch, object.httpEtag)) return 412;
  const ifNoneMatch = request.headers.get("If-None-Match");
  if (etagMatches(ifNoneMatch, object.httpEtag)) return 304;

  const uploaded = object.uploaded instanceof Date ? object.uploaded.getTime() : NaN;
  const unmodifiedSince = Date.parse(request.headers.get("If-Unmodified-Since") || "");
  if (Number.isFinite(uploaded) && Number.isFinite(unmodifiedSince) && uploaded > unmodifiedSince) {
    return 412;
  }
  const modifiedSince = Date.parse(request.headers.get("If-Modified-Since") || "");
  if (!ifNoneMatch && Number.isFinite(uploaded) && Number.isFinite(modifiedSince) && uploaded <= modifiedSince) {
    return 304;
  }
  return 200;
}

function conditionalFailureStatus(request) {
  return request.headers.has("If-None-Match") || request.headers.has("If-Modified-Since")
    ? 304
    : 412;
}

// A resumed download names the version it already has (If-Range). When the file has
// been replaced since, a part of the new one would corrupt it: send the whole file.
async function asksForPart(request, bucket, key) {
  if (!/^bytes=/i.test(request.headers.get("Range") || "")) return false;
  const version = request.headers.get("If-Range");
  if (!version) return true;
  const object = await bucket.head(key);
  return object !== null
    && (version === object.httpEtag || version === object.uploaded?.toUTCString());
}

// R2 describes even a whole object as a range, so only the request tells them apart.
function rangeHeaders(headers, object, partial) {
  if (!partial || !object.range) {
    headers.set("Content-Length", String(object.size));
    return 200;
  }
  const offset = Number(object.range.offset);
  const length = Number(object.range.length);
  if (!Number.isFinite(offset) || !Number.isFinite(length) || length <= 0) {
    throw new RangeError("R2 returned an invalid range");
  }
  headers.set("Content-Length", String(length));
  headers.set("Content-Range", `bytes ${offset}-${offset + length - 1}/${object.size}`);
  return 206;
}

async function servePdf(request, bucket, key) {
  if (request.method === "OPTIONS") {
    return new Response(null, {
      status: 204,
      headers: {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, HEAD, OPTIONS",
        "Access-Control-Allow-Headers": "Range, If-Range, If-Match, If-None-Match, If-Modified-Since, If-Unmodified-Since",
        "Access-Control-Max-Age": "86400",
      },
    });
  }
  if (request.method !== "GET" && request.method !== "HEAD") {
    return errorResponse(405, "Method Not Allowed", { Allow: "GET, HEAD, OPTIONS" });
  }

  if (request.method === "HEAD") {
    const object = await bucket.head(key);
    if (object === null) return errorResponse(404, "Generated PDF not published");
    const headers = baseHeaders(object);
    headers.set("Content-Length", String(object.size));
    return new Response(null, { status: headPreconditionStatus(request, object), headers });
  }

  const partial = await asksForPart(request, bucket, key);
  let object;
  try {
    object = await bucket.get(key, {
      onlyIf: request.headers,
      ...(partial ? { range: request.headers } : {}),
    });
  } catch (error) {
    if (partial) {
      const existing = await bucket.head(key);
      if (existing === null) return errorResponse(404, "Generated PDF not published");
      return errorResponse(416, "Requested range not satisfiable", {
        "Content-Range": `bytes */${existing.size}`,
        "Accept-Ranges": "bytes",
      });
    }
    throw error;
  }
  if (object === null) return errorResponse(404, "Generated PDF not published");

  const headers = baseHeaders(object);
  if (!("body" in object)) {
    return new Response(null, { status: conditionalFailureStatus(request), headers });
  }
  try {
    const status = rangeHeaders(headers, object, partial);
    return new Response(object.body, { status, headers });
  } catch (error) {
    if (error instanceof RangeError) {
      return errorResponse(416, "Requested range not satisfiable", {
        "Content-Range": `bytes */${object.size}`,
        "Accept-Ranges": "bytes",
      });
    }
    throw error;
  }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const key = objectKey(url.pathname);
    if (!isPdfPath(key)) {
      if (url.hostname.endsWith(".workers.dev")) return errorResponse(404, "Not Found");
      return fetch(request);
    }
    const isReference = key.startsWith("References/");
    if (isReference && RETAINED_REFERENCE_KEYS.has(key)) return fetch(request);
    const allowed = isReference ? ALLOWED_REFERENCE_KEYS : ALLOWED_KEYS;
    if (!allowed.has(key)) return errorResponse(404, "PDF not published");
    const bucket = isReference ? env.REFERENCE_PDFS : env.GENERATED_PDFS;
    if (!bucket) return errorResponse(503, "PDF storage is not configured");
    return servePdf(request, bucket, key);
  },
};

export { etagMatches, headPreconditionStatus, objectKey, rangeHeaders, servePdf };
