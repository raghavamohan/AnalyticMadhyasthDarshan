"""Stage, audit and promote complete site releases with immutable R2 objects.

Production routing is a separate one-time cutover. Normal publication never
changes routes or deletes objects; a failed audit rolls back the deployment.
"""
from __future__ import annotations

import argparse
import base64
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
from pathlib import Path
import subprocess
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from http.client import IncompleteRead
import uuid
from datetime import datetime, timezone
from urllib.parse import urlsplit

import _cloudflare_performance as cf
from _common import BASE
from _publish_generated_pdf_worker import _multipart_put, _zone_account_id, _workers_subdomain, KEYS_SOURCE, WORKER_SOURCE
from _publish_reference_artifacts import bucket_name as reference_bucket_name
from _r2_s3 import R2S3Client, load_r2_config
from _site_release import digest, encode, validate_bundle
from _publication_summary import record as record_outcome

WORKER = "amd-site"
CANARY = "amd-site-canary"
SOURCE = BASE / "infra/site-worker/src/index.js"
AUDIT_USER_AGENT = "AMD-Publication-Audit/1.0"
DEFAULT_IO_WORKERS = 8


class ReleaseNotReady(ValueError):
    """The endpoint, or one of its files, may not have switched to the expected release yet."""


def audit_retry(operation, description: str):
    """Allow bounded edge propagation; every attempt repeats the complete check.

    Only ReleaseNotReady and transient network errors are retried. Other
    failures, such as access denial, are raised at once.
    """
    delays = (2, 4, 8, 10, 10)
    for attempt in range(len(delays) + 1):
        try:
            return operation()
        except (URLError, ConnectionError, TimeoutError, IncompleteRead, ReleaseNotReady) as error:
            if isinstance(error, HTTPError):
                if error.code not in {404, 502, 503, 504}:
                    raise
                error.close()
            elif isinstance(error, URLError) and not isinstance(error.reason, (ConnectionError, TimeoutError, IncompleteRead)):
                # Do not hide certificate failures, malformed URLs, or permanent
                # DNS/configuration errors behind network retries.
                raise
            if attempt == len(delays):
                raise
            delay = delays[attempt]
            progress(f'Waiting for {description}: {error}; retry {attempt + 1}/{len(delays)} in {delay}s.')
            time.sleep(delay)


def progress(message: str) -> None:
    print(message, flush=True)


def io_workers(total: int) -> int:
    try:
        configured = int(os.environ.get("AMD_PUBLICATION_IO_WORKERS", str(DEFAULT_IO_WORKERS)))
    except ValueError as exc:
        raise ValueError("AMD_PUBLICATION_IO_WORKERS must be an integer") from exc
    return max(1, min(total or 1, configured, 32))


def put_verified(client, key: str, body: bytes, content_type: str, *, filename: str) -> str:
    checksum = digest(body)
    previous = client.head_object(key)
    if previous:
        if previous.get("x-amz-meta-sha256") != checksum or int(previous.get("content-length", "-1")) != len(body):
            raise ValueError(f"Immutable object collision: {key}")
        return "reused"
    headers = client.put_object(key, body, metadata={"sha256": checksum},
        cache_control="public, max-age=31536000, immutable", content_disposition=f'inline; filename="{filename}"', content_type=content_type)
    if headers.get("x-amz-meta-sha256") != checksum or int(headers.get("content-length", "-1")) != len(body):
        raise ValueError(f"Uploaded object did not verify: {key}")
    return "uploaded"


def stage_objects(client, root: Path, manifest: dict) -> None:
    started = time.monotonic()
    archived_by_key = {}
    for path, record in manifest['files'].items():
        if record['archive']:
            # Content-addressed keys can be shared by duplicate files. Keep the
            # first path deterministic and never race two PUTs to one key.
            archived_by_key.setdefault(record['key'], (path, record))
    archived = list(archived_by_key.values())
    outcomes = {"reused": 0, "uploaded": 0}

    def stage(item):
        path, record = item
        if path in manifest.get('reusedPdfs', []):
            from _publication_plan import object_matches
            if not object_matches(client, record):
                raise ValueError(f'Reused PDF disappeared during publication: {path}; replan to repair it')
            return path, 'reused'
        outcome = put_verified(
            client,
            record["key"],
            (root / "assets" / path.lstrip("/")).read_bytes(),
            record["type"],
            filename=Path(path).name,
        )
        return path, outcome

    progress(f'Staging {len(archived)} immutable R2 files with {io_workers(len(archived))} workers.')
    with ThreadPoolExecutor(max_workers=io_workers(len(archived))) as executor:
        futures = [executor.submit(stage, item) for item in archived]
        for index, future in enumerate(as_completed(futures), 1):
            path, outcome = future.result()
            outcomes[outcome] += 1
            if index == 1 or index % 25 == 0 or index == len(archived):
                progress(f'Staged R2 file {index}/{len(archived)} ({time.monotonic() - started:.0f}s): {path}')
    # Duplicate bytes share one object, but every public path owns its own MIME
    # binding. Keep these separate from object-key deduplication above.
    from _release_assets import is_asset, asset_record_key
    def bind_asset(item):
        path, record = item
        put_verified(client, asset_record_key(path, record['sha256']),
                     encode({'schema': 1, 'path': path, 'record': record}),
                     'application/json', filename='asset-record.json')
    with ThreadPoolExecutor(max_workers=io_workers(len(archived))) as executor:
        list(executor.map(bind_asset, ((path, record) for path, record in manifest['files'].items()
                                     if record['archive'] and is_asset(path))))
    progress('All release objects verified; uploading the immutable release manifest.')
    from _site_release import content_manifest
    put_verified(client, f'site/releases/{manifest["revision"]}.json', encode(content_manifest(manifest)), "application/json", filename="release.json")
    store_build_receipt(client, root, manifest)
    progress(
        f'R2 staging complete in {time.monotonic() - started:.0f}s '
        f'({outcomes["uploaded"]} uploaded, {outcomes["reused"]} reused).'
    )
    record_outcome('r2', **outcomes)


def upload_assets(token: str, account: str, worker: str, root: Path, manifest: dict) -> str:
    files = {}
    for path, record in manifest["files"].items():
        if record["archive"] and path.endswith(".pdf"):
            continue
        for key in record.get("parts", [path]):
            file = root / "assets" / key.lstrip("/")
            raw = file.read_bytes()
            if len(raw) > 25 * 1024 * 1024:
                raise ValueError(f"Static asset exceeds 25 MiB: {key}")
            files[key] = (digest(raw)[:32], raw, record["type"])
    payload = {"manifest": {key: {"hash": value[0], "size": len(value[1])} for key, value in files.items()}}
    progress(f'Opening static-asset upload session for {worker}: {len(files)} files.')
    result = cf._api_request("POST", f"/accounts/{account}/workers/scripts/{worker}/assets-upload-session", token, payload)["result"]
    upload_token = result["jwt"]
    completion = upload_token if not result.get("buckets") else None
    by_hash = {value[0]: value for value in files.values()}
    buckets = result.get('buckets', [])
    progress(f'{worker}: {len(buckets)} asset upload batches required; unchanged assets are reused.')
    for index, bucket in enumerate(buckets, 1):
        size = sum(len(by_hash[checksum][1]) for checksum in bucket)
        progress(f'Uploading asset batch {index}/{len(buckets)}: {len(bucket)} files, {size / 1048576:.1f} MiB.')
        boundary = uuid.uuid4().hex
        parts = []
        for checksum in bucket:
            _, raw, mime = by_hash[checksum]
            parts.append((f'--{boundary}\r\nContent-Disposition: form-data; name="{checksum}"; filename="{checksum}"\r\nContent-Type: {mime}\r\n\r\n').encode() + base64.b64encode(raw) + b"\r\n")
        parts.append(f"--{boundary}--\r\n".encode())
        request = Request(f"{cf.API_BASE}/accounts/{account}/workers/assets/upload?base64=true", method="POST", data=b"".join(parts),
                          headers={"Authorization": f"Bearer {upload_token}", "Content-Type": f"multipart/form-data; boundary={boundary}"})
        with urlopen(request, timeout=60) as response:
            uploaded = json.loads(response.read())
        if not uploaded.get("success"):
            raise ValueError("Static asset upload failed")
        completion = uploaded.get("result", {}).get("jwt") or completion
        progress(f'Asset batch {index}/{len(buckets)} accepted.')
    if not completion:
        raise ValueError("Asset upload did not return a completion token")
    return completion


def deployments(token: str, account: str) -> list[dict]:
    response = cf._api_request("GET", f"/accounts/{account}/workers/scripts/{WORKER}/deployments", token, allow_404=True)
    return (response or {}).get("result", {}).get("deployments", [])


def deploy(token: str, account: str, worker: str, client, root: Path, manifest: dict, *, version_only: bool) -> str:
    assets = upload_assets(token, account, worker, root, manifest)
    metadata = {"main_module": "index.js", "compatibility_date": "2026-09-09",
                "assets": {"jwt": assets, "config": {"html_handling": "none", "run_worker_first": True}},
                "bindings": [{"type": "assets", "name": "ASSETS"},
                    {"type": "r2_bucket", "name": "GENERATED_PDFS", "bucket_name": client.bucket()},
                    {"type": "r2_bucket", "name": "REFERENCE_PDFS", "bucket_name": reference_bucket_name()}]}
    endpoint = f"{cf.API_BASE}/accounts/{account}/workers/scripts/{worker}"
    progress(f'Uploading Worker modules and asset binding for {worker}.')
    result = _multipart_put(endpoint + ("/versions" if version_only else ""), token,
        {"index.js": SOURCE.read_text(encoding="utf-8"), "release.js": "export default " + encode(manifest).decode() + ";\n",
         "withdrawals.js": "export default " + encode(__import__('_withdrawal_policy').load()).decode() + ";\n",
         "pdf.js": WORKER_SOURCE.read_text(encoding="utf-8"), "generated-pdf-keys.js": KEYS_SOURCE.read_text(encoding="utf-8")},
        metadata, method="POST" if version_only else "PUT")
    if not result.get("success"):
        raise ValueError("Site Worker upload failed")
    if not version_only:
        cf._api_request("POST", f"/accounts/{account}/workers/scripts/{worker}/subdomain", token, {"enabled": True, "previews_enabled": True})
        # The script PUT returns a script name as `id`, not a rollback version.
        current = cf._api_request("GET", f"/accounts/{account}/workers/scripts/{worker}/deployments", token)
        version = current['result']['deployments'][0]['versions'][0]['version_id']
    else:
        version = result['result']['id']
    if not version:
        raise ValueError('Worker upload did not resolve a deployment version')
    progress(f'{worker}: uploaded version {version}.')
    record_outcome('worker', name=worker, outcome='candidate staged' if version_only else 'deployed', version=version)
    return version


def runtime_fingerprint(client) -> str:
    """Version the complete delivery contract independently of public file bytes."""
    modules = {name: digest(path.read_bytes()) for name, path in {
        'site': SOURCE, 'pdf': WORKER_SOURCE, 'keys': KEYS_SOURCE,
        'edge-policy': BASE / 'Scripts/_cloudflare_performance.py',
        'withdrawals': BASE / 'infra/site-worker/withdrawals.json',
    }.items()}
    return digest(encode({'schema': 1, 'modules': modules,
        'compatibilityDate': '2026-09-09', 'htmlHandling': 'none', 'runWorkerFirst': True,
        'generatedBucket': client.bucket(), 'referenceBucket': reference_bucket_name()}))


def public_state(base: str) -> dict:
    request = Request(base.rstrip("/") + "/.well-known/publication.json", headers={'User-Agent': AUDIT_USER_AGENT})
    with urlopen(request, timeout=30) as response:
        return json.loads(response.read())


def edge_response_matches(path: str, body: bytes, record: dict, expected: bytes | None = None) -> bool:
    """Validate the two documented Cloudflare-managed document transformations."""
    if path == '/robots.txt':
        try:
            body.decode('utf-8')
        except UnicodeError:
            return False
        begin = b'# BEGIN Cloudflare Managed content'
        end = b'# END Cloudflare Managed Content'
        if body.count(begin) != 1 or body.count(end) != 1:
            return False
        prefix, rest = body.split(begin)
        if end not in rest:
            return False
        managed, origin = rest.split(end)
        if any(line.strip() and not line.lstrip().startswith(b'#') for line in prefix.splitlines()):
            return False
        directives = [line.strip().lower() for line in managed.splitlines() if line.strip() and not line.lstrip().startswith(b'#')]
        if not any(line.startswith(b'user-agent:') for line in directives):
            return False
        if any(not line.startswith((b'user-agent:', b'content-signal:', b'allow:', b'disallow:')) for line in directives):
            return False
        # The managed policy belongs to zone configuration. The original site's
        # bytes must still be present intact, apart from wrapper blank lines.
        origin = origin.strip(b'\r\n')
        return any(len(candidate) == record['bytes'] and digest(candidate) == record['sha256']
                   for candidate in (origin, origin + b'\n', origin + b'\r\n'))
    if path != '/.well-known/security.txt' or expected is None:
        return False
    if len(expected) != record['bytes'] or digest(expected) != record['sha256']:
        return False
    def fields(raw):
        result = {}
        for line in raw.decode('utf-8').splitlines():
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            key, value = line.split(':', 1)
            key, value = key.strip().lower(), value.strip()
            if key == 'expires':
                stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
                if stamp.tzinfo is None:
                    raise ValueError('security.txt expiry must include its time zone')
                value = stamp.astimezone(timezone.utc).isoformat()
            result.setdefault(key, []).append(value)
        return {key: sorted(values) for key, values in result.items()}
    try:
        return fields(body) == fields(expected)
    except (UnicodeError, ValueError):
        return False


def audit(base: str, root: Path, manifest: dict, *, origin_base: str | None = None) -> None:
    started = time.monotonic()
    progress(f'Checking active release at {base}/.well-known/publication.json.')
    def require_revision():
        state = public_state(base)
        if any(state.get(key) != manifest[key] for key in
               ('revision', 'sourceSha', 'runtimeFingerprint', 'buildReceiptKey') if manifest.get(key)):
            raise ReleaseNotReady("The endpoint is serving another release")
    audit_retry(require_revision, f'the expected release at {base}')
    # Download every document and discovery surface; HEAD the remaining assets.
    total = len(manifest['files'])

    def audit_one(item):
        path, record = item
        from urllib.parse import quote
        # Dedicated Markdown services may correctly omit Content-Length on HEAD.
        # Read their complete bytes and verify the checksum as for other documents.
        full = path.endswith((".html", ".pdf", ".json", ".txt", ".md"))
        from _release_assets import is_asset
        query = ('?v=' + record['sha256'] if manifest.get('deliveryVersion') == 2 and is_asset(path)
                 else '?r=' + manifest['revision'])
        request = Request(base.rstrip("/") + quote(path, safe="/") + query,
                          method="GET" if full else "HEAD", headers={'User-Agent': AUDIT_USER_AGENT})
        def verify_response():
            with urlopen(request, timeout=60) as response:
                # R2 can describe an entire object as a range even for a plain GET.
                # Accept it only when the range covers every expected byte; partial
                # responses must not pass the complete-release audit.
                complete_range = (full and response.status == 206
                                  and response.headers.get('Content-Range') == f'bytes 0-{record["bytes"] - 1}/{record["bytes"]}')
                if response.status != 200 and not complete_range:
                    raise ValueError(f"Release URL failed: {path} (expected complete content, got HTTP {response.status})")
                if full:
                    body = response.read()
                    if len(body) != record['bytes'] or digest(body) != record["sha256"]:
                        expected = None
                        managed_host = urlsplit(base).hostname == cf.SITE_HOST
                        if managed_host and path == '/.well-known/security.txt' and origin_base:
                            source = Request(origin_base.rstrip('/') + path + '?r=' + manifest['revision'], headers={'User-Agent': AUDIT_USER_AGENT})
                            with audit_retry(lambda: urlopen(source, timeout=60), path + ' release origin') as original:
                                expected = original.read()
                        if not managed_host or not edge_response_matches(path, body, record, expected):
                            # For a few seconds after activation the previous
                            # Worker version still answers some requests. It
                            # ignores ?r= under /References/ and returns its own
                            # old bytes there, on our origin and on the public
                            # host alike. Wait on both; every attempt still
                            # requires complete matching bytes and eventually
                            # fails closed.
                            if managed_host or (urlsplit(base).hostname or '').endswith('.workers.dev'):
                                raise ReleaseNotReady(f'Public checksum/size mismatch while assets propagate: {path}')
                            raise ValueError(f"Public checksum/size mismatch: {path}")
                        progress(f'Validated Cloudflare-managed response while preserving release content: {path}')
                if not full and int(response.headers.get("Content-Length", "-1")) != record["bytes"]:
                    raise ValueError(f"Public size mismatch: {path}")
        audit_retry(verify_response, path)
        return path

    progress(f'Auditing {total} release URLs with {io_workers(total)} workers.')
    with ThreadPoolExecutor(max_workers=io_workers(total)) as executor:
        futures = [executor.submit(audit_one, item) for item in manifest["files"].items()]
        for index, future in enumerate(as_completed(futures), 1):
            try:
                path = future.result()
            except Exception:
                # Do not let queued files, each with its own retries, delay the
                # restoration of the previous release.
                executor.shutdown(wait=False, cancel_futures=True)
                raise
            if index == 1 or index % 25 == 0 or index == total:
                progress(f'Audited URL {index}/{total} ({time.monotonic() - started:.0f}s): {path}')
    progress(f'Audited {total} release URLs at {base} in {time.monotonic() - started:.0f}s.')


def audit_public_if_active(token: str, zone: str, root: Path, manifest: dict) -> None:
    routes = cf.list_worker_routes(token, zone)
    if any(route.get('pattern') == f'{cf.SITE_HOST}/*' and route.get('script') == WORKER for route in routes):
        account = _zone_account_id(token, zone)
        origin = f'https://{WORKER}.{_workers_subdomain(token, account)}.workers.dev'
        audit(f'https://{cf.SITE_HOST}', root, manifest, origin_base=origin)


def audit_publication_marker(base: str, manifest: dict) -> None:
    """Verify a source-pointer-only deployment without redownloading unchanged assets."""
    progress(f'Checking publication marker at {base}/.well-known/publication.json.')

    def require_marker():
        state = public_state(base)
        if any(state.get(key) != manifest[key] for key in
               ('revision', 'sourceSha', 'runtimeFingerprint', 'buildReceiptKey') if manifest.get(key)):
            raise ReleaseNotReady("The endpoint is serving another publication marker")

    audit_retry(require_marker, f'the expected publication marker at {base}')
    progress(f'Publication marker verified at {base}.')


def audit_public_marker_if_active(token: str, zone: str, manifest: dict) -> None:
    routes = cf.list_worker_routes(token, zone)
    if any(route.get('pattern') == f'{cf.SITE_HOST}/*' and route.get('script') == WORKER for route in routes):
        audit_publication_marker(f'https://{cf.SITE_HOST}', manifest)


def activate_version(token: str, account: str, version: str) -> None:
    cf._api_request("POST", f"/accounts/{account}/workers/scripts/{WORKER}/deployments", token,
                    {"strategy": "percentage", "versions": [{"version_id": version, "percentage": 100}]})


def assert_forward(previous: dict, candidate: dict) -> None:
    if previous["sourceSha"] == candidate["sourceSha"]:
        if previous.get('revision') and candidate.get('revision') and previous['revision'] != candidate['revision']:
            raise ValueError('The published commit rebuilt with different bytes; pin the changed renderer in a new commit before publication.')
        return
    # One reviewed history migration may advance provenance without changing
    # published bytes. Ordinary unrelated releases still fail closed.
    from _history_rewrite_transition import allows_transition
    if allows_transition(BASE, previous, candidate):
        return
    check = subprocess.run(["git", "merge-base", "--is-ancestor", previous["sourceSha"], candidate["sourceSha"]], cwd=BASE)
    if check.returncode:
        raise ValueError("An older or unrelated release cannot replace the active revision; use explicit rollback.")


def advance_source_pointer(
    token: str,
    zone: str,
    account: str,
    subdomain: str,
    client,
    root: Path,
    manifest: dict,
    prior: list[dict],
    active: dict,
    *,
    promote: bool,
) -> None:
    """Advance publication provenance when the immutable site bytes are unchanged."""
    production = f"https://{WORKER}.{subdomain}.workers.dev"
    progress(
        f'Public bytes are unchanged at revision {manifest["revision"]}; '
        f'advancing source pointer to {manifest["sourceSha"]}.'
    )
    deploy(token, account, CANARY, client, root, manifest, version_only=False)
    audit_publication_marker(f"https://{CANARY}.{subdomain}.workers.dev", manifest)
    if not promote:
        print("Source pointer verified on canary. Production has not been promoted.")
        return
    current = public_state(production)
    if any(current.get(key) != active.get(key) for key in
           ('revision', 'sourceSha', 'runtimeFingerprint', 'buildReceiptKey')):
        raise ValueError("Active publication moved during source-pointer preparation; retry against current state")
    version = deploy(token, account, WORKER, client, root, manifest, version_only=True)
    previous_version = prior[0]["versions"][0]["version_id"]
    activate_version(token, account, version)
    try:
        audit_publication_marker(production, manifest)
        audit_public_marker_if_active(token, zone, manifest)
    except Exception:
        activate_version(token, account, previous_version)
        raise
    record_source_deployment(client, manifest, version)
    print(f'Advanced publication source to {manifest["sourceSha"]} without changing public bytes.')


def publish(root: Path, *, promote: bool) -> None:
    progress(f'Validating release bundle at {root}.')
    manifest = validate_bundle(root)
    from _generated_pdf_inventory import generated_pdf_specs
    if set(manifest["pdfs"]) != {"/" + spec.key for spec in generated_pdf_specs()}:
        raise ValueError("Publication requires the complete verified PDF inventory")
    progress(f'Release {manifest["revision"]}: {len(manifest["files"])} files from {manifest["sourceSha"]}.')
    cf.load_repo_env()
    token = cf.cloudflare_api_token()
    if not token:
        raise ValueError("CLOUDFLARE_API_TOKEN is required")
    zone = cf.resolve_zone_id(token, cf.cloudflare_zone_id())
    account = _zone_account_id(token, zone)
    subdomain = _workers_subdomain(token, account)
    client = R2S3Client(load_r2_config())
    if manifest.get('buildReceiptKey'):
        from _publication_plan import validate_plan, verify_reuse_authority, receipt_for_release, receipt_key
        plan = validate_plan(json.loads((root / 'publication-plan.json').read_bytes()))
        if plan['sourceSha'] != manifest['sourceSha']:
            raise ValueError('Publication receipt belongs to another source commit')
        for key, proof in plan.get('reviewArtifacts', {}).items():
            if manifest['files'].get('/' + key, {}).get('sha256') != proof['sha256']:
                raise ValueError(f'Reviewed PDF differs from the release: {key}')
        verify_reuse_authority(client, plan)
        receipt = receipt_for_release(manifest, plan)
        if manifest['buildReceiptKey'] != receipt_key(receipt) or receipt != json.loads((root / 'build-receipt.json').read_bytes()):
            raise ValueError('Build receipt differs from verified release outputs')
    manifest['runtimeFingerprint'] = runtime_fingerprint(client)
    progress('Checking current production deployment before staging.')
    prior = deployments(token, account)
    active = public_state(f"https://{WORKER}.{subdomain}.workers.dev") if prior else None
    if active:
        assert_forward(active, manifest)
        if (active["revision"] == manifest["revision"]
                and active.get('runtimeFingerprint') == manifest['runtimeFingerprint']):
            store_build_receipt(client, root, manifest)
            if active.get("sourceSha") != manifest["sourceSha"]:
                advance_source_pointer(
                    token, zone, account, subdomain, client, root, manifest,
                    prior, active, promote=promote,
                )
                return
            audit(f"https://{WORKER}.{subdomain}.workers.dev", root, manifest)
            audit_public_if_active(token, zone, root, manifest)
            record_deployment(client, manifest, prior[0]['versions'][0]['version_id'])
            print("This release is already published.")
            record_outcome('worker', name=WORKER, outcome='unchanged')
            return
    stage_objects(client, root, manifest)
    deploy(token, account, CANARY, client, root, manifest, version_only=False)
    audit(f"https://{CANARY}.{subdomain}.workers.dev", root, manifest)
    if not promote:
        print("Canary verified. Production has not been promoted.")
        return
    # The workflow serializes promotion. Re-read state to reject a superseded
    # candidate before changing production, even after a long staging run.
    if active:
        current = public_state(f"https://{WORKER}.{subdomain}.workers.dev")
        if any(current.get(key) != active.get(key) for key in ('revision', 'sourceSha', 'runtimeFingerprint')):
            raise ValueError("Active release moved during staging; retry against current publication state")
    version = deploy(token, account, WORKER, client, root, manifest, version_only=bool(prior))
    if prior:
        activate_version(token, account, version)
    try:
        audit(f"https://{WORKER}.{subdomain}.workers.dev", root, manifest)
        audit_public_if_active(token, zone, root, manifest)
    except Exception:
        if prior:
            previous_version = prior[0]["versions"][0]["version_id"]
            activate_version(token, account, previous_version)
            record_outcome('worker', name=WORKER, outcome='audit failed; restored prior version', version=previous_version)
        raise
    record_deployment(client, manifest, deployments(token, account)[0]['versions'][0]['version_id'])
    print(f'Published coherent site release {manifest["revision"]}')
    record_outcome('worker', name=WORKER, outcome='promoted and audited', revision=manifest['revision'])


def store_build_receipt(client, root: Path, manifest: dict) -> None:
    if manifest.get('buildReceiptKey'):
        put_verified(client, manifest['buildReceiptKey'], (root / 'build-receipt.json').read_bytes(),
                     'application/json', filename='build-receipt.json')


def record_deployment(client, manifest: dict, version: str) -> None:
    key = f'site/deployments/{manifest["revision"]}.json'
    if not client.head_object(key):
        receipt = {'revision':manifest['revision'], 'sourceSha':manifest['sourceSha'], 'version':version}
        put_verified(client,key,encode(receipt),'application/json',filename='deployment.json')
    record_source_deployment(client, manifest, version)


def record_source_deployment(client, manifest: dict, version: str) -> None:
    # A source may be deployed more than once. A version receipt is immutable;
    # retrying the same version reuses it, while another deployment cannot collide.
    key = f'site/source-deployments/{manifest["sourceSha"]}/{version}.json'
    receipt = {'revision': manifest['revision'], 'sourceSha': manifest['sourceSha'], 'version': version,
               'runtimeFingerprint': manifest.get('runtimeFingerprint')}
    put_verified(client, key, encode(receipt), 'application/json', filename='source-deployment.json')


def rollback(revision: str) -> None:
    if not re.fullmatch(r'[a-f0-9]{64}', revision):
        raise ValueError('Rollback requires an explicit retained revision.')
    from _withdrawal_policy import load as withdrawal_policy
    if withdrawal_policy()['withdrawals']:
        raise ValueError('Hard withdrawal policy prevents activating a retained Worker version; use a reviewed current-runtime recovery plan')
    cf.load_repo_env()
    token = cf.cloudflare_api_token()
    zone = cf.resolve_zone_id(token, cf.cloudflare_zone_id())
    account = _zone_account_id(token, zone)
    subdomain = _workers_subdomain(token, account)
    client = R2S3Client(load_r2_config())
    manifest = json.loads(client.get_object(f'site/releases/{revision}.json'))
    receipt = json.loads(client.get_object(f'site/deployments/{revision}.json'))
    manifest['sourceSha'] = receipt['sourceSha']
    if manifest.get('revision') != revision or receipt.get('revision') != revision or not receipt.get('version'):
        raise ValueError('Retained release or deployment receipt is invalid.')
    prior = deployments(token, account)[0]['versions'][0]['version_id']
    activate_version(token, account, receipt['version'])
    try:
        audit(f'https://{WORKER}.{subdomain}.workers.dev', BASE, manifest)
        audit_public_if_active(token, zone, BASE, manifest)
    except Exception:
        activate_version(token, account, prior)
        raise
    print(f'Rolled back to complete retained release {revision}.')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--release-root", type=Path)
    selection.add_argument('--rollback', metavar='REVISION')
    parser.add_argument("--promote", action="store_true")
    args = parser.parse_args()
    if args.rollback:
        if args.promote:
            parser.error('--rollback and --promote cannot be combined')
        rollback(args.rollback)
    else:
        publish(args.release_root, promote=args.promote)
