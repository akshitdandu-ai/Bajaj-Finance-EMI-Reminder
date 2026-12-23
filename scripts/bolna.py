import json, urllib.request, urllib.error
import agent_config as cfg


def call(method, path, body=None):
    headers = {"Content-Type": "application/json", "User-Agent": "emi-agent-build"}
    key = cfg.env().get("BOLNA_API_KEY")
    if key:  # in a cloud session the network proxy adds the header instead
        headers["Authorization"] = "Bearer " + key
    req = urllib.request.Request("https://api.bolna.ai" + path, method=method, headers=headers,
                                 data=json.dumps(body).encode() if body else None)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{method} {path} -> {e.code}\n{e.read().decode()}")


def find_agent():
    found = call("GET", "/v2/agent/all")
    items = found if isinstance(found, list) else found.get("agents", found.get("data", []))
    ids = [a.get("id") or a.get("agent_id") for a in items if a.get("agent_name") == cfg.AGENT_NAME]
    if len(ids) > 1:
        raise SystemExit(f"More than one agent named {cfg.AGENT_NAME!r}: {ids}")
    return ids[0] if ids else None
