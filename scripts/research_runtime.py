"""Shared call-ledger, budget, and request-identity helpers for research clients.

All caps are sourced from .research/state.json. Request identity is the complete
canonical request (including filters/sort/page-size). A sent request reserves
budget immediately; terminal outcomes remain charged to preserve audit history.
"""
import hashlib
import json
import os
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TERMINAL = {"ok", "empty", "fail", "timeout", "unknown"}
ROOT = Path(__file__).resolve().parents[1]


def now_iso():
    from datetime import datetime
    return datetime.now().astimezone().isoformat(timespec="seconds")


def normalize_text(value):
    value = (value or "").lower()
    value = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def canonical_request(identity):
    if isinstance(identity, str) and identity.startswith(("http://", "https://")):
        p = urlsplit(identity)
        query = urlencode(sorted(parse_qsl(p.query, keep_blank_values=True)), doseq=True)
        return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path, query, ""))
    return json.dumps(identity, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def request_key(kind, tool, identity):
    canonical = canonical_request(identity)
    digest = hashlib.sha256(f"{kind}\0{tool}\0{canonical}".encode("utf-8")).hexdigest()[:20]
    return f"{kind}:{tool}|{digest}"


def load_calls(root=ROOT):
    path = Path(root) / ".research" / "call_history.json"
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))["calls"]


def save_calls(calls, root=ROOT):
    path = Path(root) / ".research" / "call_history.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps({"calls": calls}, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def counters(calls=None, root=ROOT):
    calls = load_calls(root) if calls is None else calls
    result = {"exa_search": 0, "discovery_total": 0, "verify_external": 0}
    for call in calls:
        # A sent request has already consumed external budget; only not-yet-sent
        # records are free. This also prevents duplicate in-flight oversubscription.
        status = call.get("status")
        if status not in TERMINAL and status != "sent":
            continue
        if call.get("kind") in ("exa", "discovery"):
            result["discovery_total"] += 1
            if (call.get("tool") or "").startswith("exa"):
                result["exa_search"] += 1
        elif call.get("kind") in ("verify", "download"):
            result["verify_external"] += 1
    return result


def budget_caps(root=ROOT):
    path = Path(root) / ".research" / "state.json"
    if not path.exists():
        raise RuntimeError(f"budget source missing: {path}")
    caps = json.loads(path.read_text(encoding="utf-8")).get("budget_caps")
    required = {"exa_search", "discovery_total", "verify_external"}
    if not isinstance(caps, dict) or not required.issubset(caps):
        raise RuntimeError("state.json budget_caps is incomplete")
    return {key: int(caps[key]) for key in required}


def _record_attribution(call, intent, metadata):
    attr = {"intent": intent}
    if metadata:
        attr.update(metadata)
    attrs = call.setdefault("attributions", [])
    if attr not in attrs:
        attrs.append(attr)


def _legacy_verify_match(calls, kind, tool, url, canonical, root):
    if kind != "verify" or tool != "crossref_doi" or "/works/" not in canonical:
        return None
    doi = canonical.split("/works/", 1)[1].lower()
    raw = Path(root) / ".research" / "raw" / ("crossref_doi_" + hashlib.sha1(doi.encode()).hexdigest()[:10] + ".json")
    if not raw.is_file():
        return None
    # Old Crossref DOI calls used a normalized-DOI hash, independent of URL escaping.
    for call in reversed(calls):
        if call.get("kind") == kind and call.get("tool") == tool and call.get("status") in TERMINAL:
            old_url = call.get("url", "")
            if "/works/" in old_url and old_url.rsplit("/works/", 1)[1].lower() == doi:
                return call
    return None


def reserve_call(kind, tool, intent, identity, url=None, query=None, metadata=None, root=ROOT):
    """Return (decision, call_id, counters): new, reused, refused_budget, refused_unclosed."""
    calls = load_calls(root)
    canonical = canonical_request(identity)
    rid = request_key(kind, tool, identity)
    matching = None
    for call in reversed(calls):
        if call.get("kind") != kind or call.get("tool") != tool:
            continue
        if call.get("request_key") == rid or call.get("request_canonical") == canonical:
            matching = call
            break
        old_url = call.get("url")
        if old_url and canonical_request(old_url) == canonical:
            matching = call
            break
    if matching is None:
        matching = _legacy_verify_match(calls, kind, tool, url, canonical, root)
    if matching:
        if matching.get("status") == "sent":
            matching["status"] = "unknown"
            matching["closed_at"] = now_iso()
            matching["note"] = "prior request remained sent; marked unknown, refusing automatic resend"
            _record_attribution(matching, intent, metadata)
            save_calls(calls, root)
            return "refused_unclosed", matching["id"], counters(calls)
        if matching.get("status") in TERMINAL:
            actual_raw = matching.get("raw_file")
            if not actual_raw:
                for attr in matching.get("attributions", []):
                    if attr.get("raw_file"):
                        actual_raw = attr["raw_file"]
                        break
            if metadata and metadata.get("raw_file"):
                metadata = dict(metadata)
                if actual_raw:
                    metadata["raw_file"] = actual_raw
                elif not (Path(root) / metadata["raw_file"]).is_file():
                    metadata.pop("raw_file", None)
            _record_attribution(matching, intent, metadata)
            save_calls(calls, root)
            return "reused", matching["id"], counters(calls)

    caps = budget_caps(root)
    count = counters(calls)
    if (kind == "exa" or tool.startswith("exa")) and count["exa_search"] >= caps["exa_search"]:
        return "refused_budget", rid, count
    cap_kind = "discovery_total" if kind in ("exa", "discovery") else "verify_external"
    if count[cap_kind] >= caps[cap_kind]:
        return "refused_budget", rid, count

    call = {"id": rid, "request_key": rid, "kind": kind, "tool": tool, "intent": intent,
            "query_norm": normalize_text(query) if query else None, "url": url,
            "request_canonical": canonical,
            "raw_file": metadata.get("raw_file") if metadata else None,
            "status": "sent", "sent_at": now_iso(), "attributions": []}
    _record_attribution(call, intent, metadata)
    calls.append(call)
    save_calls(calls, root)
    return "new", rid, counters(calls)


def terminal_request(kind, tool, identity, root=ROOT):
    canonical = canonical_request(identity)
    for call in reversed(load_calls(root)):
        if call.get("kind") != kind or call.get("tool") != tool:
            continue
        if call.get("request_canonical") == canonical:
            return call
        old_url = call.get("url")
        if old_url and canonical_request(old_url) == canonical:
            return call
    return None


def finish_call(call_id, status, note="", root=ROOT):
    if status not in TERMINAL:
        raise ValueError(f"invalid terminal call status: {status}")
    calls = load_calls(root)
    matches = [c for c in calls if c.get("id") == call_id and c.get("status") == "sent"]
    if not matches:
        raise RuntimeError(f"no sent ledger entry for {call_id}")
    for call in matches:
        call["status"] = status
        call["closed_at"] = now_iso()
        call["note"] = note
    save_calls(calls, root)
    return counters(calls)
