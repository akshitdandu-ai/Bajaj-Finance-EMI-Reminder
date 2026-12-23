# Notes

## Latency per turn (from Bolna executions)

| Median | Worst |
|---|---|
| 0.61 s | 0.96 s |

54 turns from 11 web calls on 23 December 2026. This is LLM first token plus TTS first audio. It excludes speech-to-text, turn detection, tool time and network, so the caller waits longer than this.

## Cost per call

| Average per call | Average per minute |
|---|---|
| 0.060 USD | 0.051 USD |

Bolna's `total_cost` over the same 11 web calls (66.44 in total, read as US cents), 790 seconds in all. Web calls only: phone calls were not measured.

## Business case (estimate)

All figures in this section are estimates built on assumptions, not measurements. Replace them with real data.

- Problem: reminder calls for EMIs are repetitive; human agents spend time on calls that only need a date or a link.
- What the agent takes over: identity check, EMI status, promise-to-pay capture, payment link creation.
- What should go to people (no live transfer is built): disputes, hardship, complaints, "already paid" claims and failed verification.
- Assumption (estimate): 1,000 reminder calls a day, 2 minutes each by a human agent, is about 33 agent-hours a day.
- Assumption (estimate): if 60% of calls finish without a transfer, about 20 agent-hours a day are freed.
- Money saved = hours freed x hourly agent cost, minus calls x cost per call.
- Agent cost (estimate): 1,000 calls x 0.060 USD = about 60 USD a day, based on web-call cost. Phone calls were not measured.
- Risks: wrong-party disclosure, speech recognition errors on digits and dates, and collections-conduct rules. The test log covers the first two.
