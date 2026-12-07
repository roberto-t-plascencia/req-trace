"""A small web service: a webhook that re-runs traceability when a spec changes.

Run it with:  uvicorn req_trace.api:app --reload
"""

import hashlib
import hmac
import json
import os

from fastapi import FastAPI, HTTPException, Request

app = FastAPI(title="req-trace")
_seen_events: set[str] = set()   # in production: a database table with a unique constraint


def get_secret() -> bytes:
    return os.environ.get("WEBHOOK_SECRET", "dev-secret").encode()


def compute_signature(secret: bytes, body: bytes) -> str:
    """Return the hex HMAC-SHA256 of `body` using `secret`.

    Hint: hmac.new(secret, body, hashlib.sha256).hexdigest()
    """
    return hmac.new(secret, body, hashlib.sha256).hexdigest()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/webhooks/spec-updated")
async def spec_updated(request: Request):
    """Receive a "spec updated" event: {"id": "evt_123", "spec_path": "samples/..."}.

    - Read the raw body and the X-Signature header.
    - Compare with compute_signature() using hmac.compare_digest; mismatch -> 401.
    - If the event id was already seen, return {"status": "duplicate"}.
    - Otherwise remember the id and return {"status": "accepted", "event_id": <id>}.
    - Stretch: parse the spec and recompute the coverage report.
    """
    body = await request.body()                       # raw bytes, needed for the signature
    signature = request.headers.get("X-Signature", "")

    if not hmac.compare_digest(signature, compute_signature(get_secret(), body)):
        raise HTTPException(status_code=401)          # unauthorized

    event = json.loads(body)
    event_id = event["id"]
    if event_id in _seen_events:
        return {"status": "duplicate"}
    _seen_events.add(event_id)
    return {"status": "accepted", "event_id": event_id}
