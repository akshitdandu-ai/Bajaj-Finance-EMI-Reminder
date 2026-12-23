"""Builds the Bolna agent payload from prompt/ and tools/. Secrets come from .env or the environment."""
import json, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENT_NAME = "Bajaj Finance EMI Reminder"
WELCOME = {
    "en": "Hello, this is Asha, a virtual assistant calling from Bajaj Finance. Am I speaking with the borrower?",
    "hi": "नमस्ते, मैं Bajaj Finance से Asha, एक virtual assistant बोल रही हूँ। क्या मेरी बात borrower से हो रही है?",
}
ONLINE = {"en": "Hello, are you still there?", "hi": "हैलो, क्या आप लाइन पर हैं?"}
HANGUP_PROMPT = (
    "The call is complete only if the assistant has already said its final goodbye, and one of these is true: "
    "the borrower replied with a closing such as \"bye\", \"thank you\", \"okay\", \"धन्यवाद\" or \"ठीक है\", or "
    "the borrower has nothing more to ask. The call is NOT complete if the assistant's last message was a question, "
    "a tool is running, the borrower is waiting for a confirmation, or the borrower has "
    "just asked something new. The call is ALSO complete, at once, if the assistant's last message said, as a "
    "statement and not a question, that it is connecting the borrower to a colleague: no goodbye or reply is needed."
)
CUSTOM_TOOLS = ["verify_loan", "record_promise_to_pay", "send_payment_link"]


def env():
    values = {}
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text().splitlines():
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                values[k.strip()] = v.strip()
    values.update({k: os.environ[k] for k in ("BOLNA_API_KEY", "MESA_API_KEY") if os.environ.get(k)})
    return values


def prompt():
    return (ROOT / "prompt" / "system_prompt.txt").read_text(encoding="utf-8").rstrip("\n")


def api_tools():
    class_key = env().get("MESA_API_KEY")
    if not class_key:
        raise SystemExit("Set MESA_API_KEY (the class key) in .env")
    tools, params = [], {}
    for name in CUSTOM_TOOLS:
        t = json.loads((ROOT / "tools" / f"{name}.json").read_text(encoding="utf-8"))
        value = t.pop("value")
        tools.append(t)
        params[name] = {
            "method": value["method"],
            "url": value["url"],
            "api_token": "Bearer " + class_key,
            "headers": value["headers"],
            "param": json.dumps(value["param"]),
        }
    return {"tools": tools, "tools_params": params}


def voice(lang):
    return {
        "provider": "sarvam",
        "provider_config": {"voice": "Priya", "voice_id": "priya", "model": "bulbul:v3", "language": lang},
        "stream": True,
        "buffer_size": 250,
        "audio_format": "wav",
    }


def stt(provider, model, lang):
    return {"provider": provider, "model": model, "language": lang, "stream": True,
            "encoding": "linear16", "sampling_rate": 16000, "endpointing": 250}


def payload():
    text = prompt()
    transcribers = {"en": stt("deepgram", "nova-3", "en"), "hi": stt("sarvam", "saaras:v3", "hi")}
    languages = {
        lang: {"transcriber": transcribers[lang], "synthesizer": voice(lang),
               "system_prompt": text, "welcome_message": WELCOME[lang]}
        for lang in ("en", "hi")
    }
    tools_config = {
        "llm_agent": {
            "agent_type": "simple_llm_agent",
            "agent_flow_type": "streaming",
            "llm_config": {"provider": "openai", "model": "gpt-4.1-mini", "temperature": 0.1,
                           "max_tokens": 200, "agent_flow_type": "streaming"},
        },
        "transcriber": transcribers["en"],
        "synthesizer": voice("en"),
        "input": {"provider": "plivo", "format": "wav"},
        "output": {"provider": "plivo", "format": "wav"},
        "api_tools": api_tools(),
        "multilingual_config": {"enabled": True, "active_language": "en",
                                "language_switch_trigger": "requested_or_auto_detected",
                                "languages": languages},
    }
    task_config = {
        "call_terminate": 600,
        "hangup_after_silence": 25,
        "check_if_user_online": True,
        "trigger_user_online_message_after": 10,
        "check_user_online_message": ONLINE,
        "number_of_words_for_interruption": 2,
        "hangup_after_LLMCall": True,
        "call_cancellation_prompt": HANGUP_PROMPT,
        "call_hangup_message": None,
    }
    return {
        "agent_config": {
            "agent_name": AGENT_NAME,
            "agent_welcome_message": WELCOME["en"],
            "tasks": [{
                "task_type": "conversation",
                "toolchain": {"execution": "parallel", "pipelines": [["transcriber", "llm", "synthesizer"]]},
                "tools_config": tools_config,
                "task_config": task_config,
            }],
        },
        "agent_prompts": {"task_1": {"system_prompt": text}},
    }
