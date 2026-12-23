"""Fetch the saved agent and compare it with the local files. Exit code 1 on any mismatch."""
import json, sys
import agent_config as cfg
from bolna import call, find_agent

agent_id = find_agent() or sys.exit("agent not found")
a = call("GET", f"/v2/agent/{agent_id}")
want = cfg.payload()
wtask = want["agent_config"]["tasks"][0]
wtc = wtask["tools_config"]
task = a["tasks"][0]
tc = task["tools_config"]
ml = tc.get("multilingual_config") or {}
langs = ml.get("languages") or {}
failures, count = [], 0


def check(label, got, expected):
    global count
    count += 1
    if got != expected:
        failures.append(label)
        secret = any(s in label for s in ("api_token", "transfer"))
        print("FAIL", label, "" if secret else f"\n  got:      {got!r:.300}\n  expected: {expected!r:.300}")
    else:
        print("ok  ", label)


def loads(v):
    return json.loads(v) if isinstance(v, str) else v


check("agent name", a.get("agent_name"), cfg.AGENT_NAME)
check("welcome message (en, agent level)", a.get("agent_welcome_message"), cfg.WELCOME["en"])
check("multilingual enabled, opens in en", (ml.get("enabled"), ml.get("active_language"), sorted(langs)), (True, "en", ["en", "hi"]))
check("switch trigger", ml.get("language_switch_trigger"), "requested_or_auto_detected")
base_prompt = ((a.get("agent_prompts") or {}).get("task_1") or {}).get("system_prompt")
if base_prompt is not None:
    check("base prompt", base_prompt.rstrip("\n"), cfg.prompt())
for lang, (provider, model) in {"en": ("deepgram", "nova-3"), "hi": ("sarvam", "saaras:v3")}.items():
    entry = langs.get(lang, {})
    text = entry.get("system_prompt") or ((a.get("agent_prompts") or {}).get("task_1") or {}).get(lang)
    check(f"{lang} prompt, character for character", (text or "").rstrip("\n"), cfg.prompt())
    check(f"{lang} welcome message", entry.get("welcome_message"), cfg.WELCOME[lang])
    t = entry.get("transcriber", {})
    check(f"{lang} transcriber", (t.get("provider"), t.get("model"), (t.get("language") or "")[:2]), (provider, model, lang))
    s = entry.get("synthesizer", {})
    pc = s.get("provider_config", {})
    check(f"{lang} voice", (s.get("provider"), pc.get("model"), pc.get("voice"), pc.get("voice_id"), (pc.get("language") or "")[:2]),
          ("sarvam", "bulbul:v3", "Priya", "priya", lang))
llm = tc["llm_agent"].get("llm_config", {})
for k, v in {"provider": "openai", "model": "gpt-4.1-mini", "temperature": 0.1, "max_tokens": 200}.items():
    check(f"llm {k}", llm.get(k), v)
check("llm streaming", tc["llm_agent"].get("agent_flow_type"), "streaming")
for k, v in wtask["task_config"].items():
    check(f"task_config {k}", task["task_config"].get(k), v)
api = tc.get("api_tools") or {}
tools = {t["name"]: t for t in loads(api.get("tools") or [])}
params = api.get("tools_params") or {}
check("tool names", sorted(tools), sorted(t["name"] for t in wtc["api_tools"]["tools"]))
for w in wtc["api_tools"]["tools"]:
    name = w["name"]
    got, gp, wp = tools.get(name, {}), params.get(name, {}), wtc["api_tools"]["tools_params"][name]
    for k in ("key", "description", "parameters", "pre_call_message"):
        check(f"{name} {k}", got.get(k), w[k])
    for k in ("method", "url", "api_token"):
        check(f"{name} {k}", gp.get(k), wp[k])
    check(f"{name} transfer number" if name == "transfer_call" else f"{name} param", loads(gp.get("param")), loads(wp["param"]))
if not cfg.transfer_number():
    print("NOTE transfer_call is missing: no valid TRANSFER_NUMBER")
print(f"\nagent_id: {agent_id}\n{count - len(failures)}/{count} checks passed")
sys.exit(1 if failures else 0)
