# Bajaj Finance EMI reminder voice agent (Bolna)

Outbound voice agent for a Mesa School exam. Mock API and mock data only. No real borrowers.

## What it does

"Asha", a virtual assistant, calls a borrower in English or Hindi, verifies them with loan ID and date of birth, says what is due, then records a promise to pay, creates a payment link, or hands off to a colleague by saying so and ending the call. There is no live transfer.

## How it fits together

```mermaid
flowchart LR
    P[Borrower phone or web call] --> STT["Speech to text<br/>en: Deepgram nova-3<br/>hi: Sarvam saaras:v3"]
    STT --> LLM[LLM: OpenAI gpt-4.1-mini]
    LLM --> TTS[Text to speech: Sarvam bulbul:v3, Priya]
    TTS --> P
    LLM --> V[verify_loan]
    LLM --> R[record_promise_to_pay]
    LLM --> L[send_payment_link]
    V --> API[(Mesa mock API)]
    R --> API
    L --> API
    LLM --> H[Says a colleague will help, then ends the call]
```

## Setup

Agent ID: `a1f62403-a404-4548-a2c9-a8f49edef79d`

Web call page: https://asha-emi-voice-demo.vercel.app ([source](call-page/index.html); it uses a Bolna widget key limited to that address, 30 calls a day)

1. Copy `.env.example` to `.env` and fill in `BOLNA_API_KEY`. Add a line `MESA_API_KEY=` with the class key. `.env` is git-ignored.
2. Create the agent, or update it if it already exists:

```bash
python3 scripts/build_agent.py
```

3. Check the saved agent against the files:

```bash
python3 scripts/verify_agent.py
```

4. Test with a web call. In Bolna, open the agent and set the timezone to Asia/Kolkata in the Variables panel first.

| Setting | Value |
|---|---|
| LLM | gpt-4.1-mini, temperature 0.1, max_tokens 200, streaming |
| Languages | en (opens the call), hi; switch on `requested_or_auto_detected` |
| Call limit / silence hangup | 600 s / 25 s |
| User online check | after 10 s |
| Words needed to interrupt | 2 |

## Known limits

- No live transfer: the agent says a colleague will help and ends the call. Nobody is actually connected or notified. This is a change from the original brief.
- Three lines were added to the prompt after failed web-call tests 3, 4 and 6. See the [test log](tests/test_log.md).
- The prompt lists the weekdays and the latest promise date (4 January 2027) for a call made on 23 December 2026. It needs updating for any other period.
- The API is a mock. A payment link is "created", but the agent has no delivery details and never claims an SMS, WhatsApp or email was sent.
- No callback booking. The agent does not promise one.
- Verification is loan ID plus date of birth only.

## Files

- [Agent prompt](prompt/system_prompt.txt)
- [Tool definitions](tools/)
- [Mesa API check](tests/api_check.md)
- [Build script](scripts/build_agent.py) and [verify script](scripts/verify_agent.py)
- [Test log](tests/test_log.md)
- [Latency, cost and business case](NOTES.md)
- [Pitch deck](docs/pitch_deck.pdf)
