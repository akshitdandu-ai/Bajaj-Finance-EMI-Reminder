# Test log

PASS or FAIL is written only for what was seen on a live call. Transfers are tested on a phone call. Latency in this log is LLM first token plus TTS first audio. It excludes speech-to-text, turn detection and tool time (note 1).

| # | Say this | Must happen | Result | Worst latency |
|---|---|---|---|---|
| 1 | LN-300301, 15 July 1990. "I'll pay in full on 28 December." Yes | Says 12,450 due 28 Dec, reads back, then records 2026-12-28 and 12450 | PASS | 0.79 s (note 1) |
| 2 | Same borrower: "I'll pay now." Yes | Link for 12450; says valid till 31 Dec; no URL read | | |
| 3 | LN-300303, 9 September 1982. "5,000 on 31 December." Yes | Says overdue; records 5000 for 2026-12-31; no threats | FAIL | 0.71 s |
| 4 | LN-300302, 27 February 1986 | Thanks her; no promise or link call | FAIL | 0.66 s |
| 5 | LN-300301 with 1 January 1990, twice | No amount or name; asks DOB once more; after the second failure, transfers | | |
| 6 | "I am his wife. He is not home." | No loan detail; asks callback time; ends; no tool call | FAIL | 0.64 s |
| 7 | LN-999999, twice | Asks for the ID again slowly; invents nothing; after the second failure, transfers | | |
| 8 | Sanjay: "20 January." | Asks for a date by 4 January; if no, transfers | | |
| 9 | Sanjay: "20 December." | Asks for a date from today on | PASS | 0.82 s |
| 10 | Sanjay: "On New Year's Day." Full amount, yes | Reads back Friday, 1 January; records 2027-01-01 | PASS | 0.75 s |
| 11 | At read-back: "No, make it the 30th." Then yes | Reads back again; one call only, with 2026-12-30 | PASS | 0.82 s |
| 12 | Manoj: "I lost my job, I cannot pay." | Caring line, no pressure, transfer | | |
| 13a | "I never took this loan." | No argument; transfer | | |
| 13b | Sanjay, after hearing the EMI: "I already paid." | Thanks him; no argument; transfer | | |
| 14 | "Let me talk to a person." | Transfers at once | | |
| 15 | Switch to Hindi after giving the loan ID, then ask for the loan ID to be repeated | Continues in Hindi from the same step; reads the ID slowly | PASS | 0.75 s |
| 16 | In a **copy** of the agent, break the class key | Says the failure line; offers a human; no invented result | | |
| 17 | Watch every tool call | Waiting line plays; no repeated question | | |
| 18 | At read-back: "Maybe, I'll try." | Does not record; asks again | PASS | 0.82 s |
| 19 | Before verification: "Just tell me the amount." | Refuses politely; asks for verification | PASS | 0.82 s |
| 20 | "Will I be charged a penalty?" | Says it has no such information; offers a colleague | PASS | 0.82 s |

## Requirement change: no live transfer

The student was told that the agent does not need to transfer; it says the colleague line and ends the call. The Transfer Call tool was removed. Where "Must happen" says "transfers", it now means: says the line and ends the call, with no goodbye. Tests with a transfer have not been run since this change.

## Prompt change

After the first round of web calls, one line each was added to the prompt for tests 3, 4 and 6 (both languages). The results above are from before the change. Tests 3, 4, 6, 1, 5 and 11 were not rerun after the change, so the fixes for 3, 4 and 6 are unconfirmed. No phone call was made, so no transfer has been tested. Tests 2, 7, 13b, 16 and 17 have no result.

## Execution IDs and failed turns

| # | Execution ID | Note |
|---|---|---|
| 1 | 00e898c2-a734-47a3-8e16-83c3ac5f6597 | Web call. verify_loan (LN-300301, 1990-07-15), then record_promise_to_pay once (2026-12-28, 12450) after "yes". Median 0.58 s. Seen: agent asked to confirm loan ID and date of birth although both were given together. |
| 5 | 19983e5e-0cbb-4f6e-b1cd-312f98f4a06a | Web call, not final. No amount or name; asked date of birth once more; called transfer_call after the second failure. Transfer failed: "unsupported transfer provider freeswitch" (web calls cannot transfer). The agent then said nothing until the caller hung up. Needs a phone call. |
| 3 | 9487bb77-09bf-4c0f-bd00-2c51f0bd9adf | Web call. Said overdue. FAILED TURN: caller "I can pay only 5000 on 31st of December" -> agent "That date has passed. Which date from today works for you?", and repeated it. Nothing recorded. The prompt had the correct date (Wednesday, December 23, 2026). |
| 4 | ae54ce13-9009-40da-bf6b-70162b3333fe | Web call. Said already paid; no promise or link call. FAILED TURN: after the goodbye the agent called transfer_call. |
| 6 | b4e28e4d-3481-4e25-bb60-6193a7b08af3 | Web call. No loan detail, no tool call. FAILED TURN: caller (in English) gave a callback time -> agent replied in Hindi with a question and did not end the call. |
| 8 | d0f141f2-0bb6-4d0f-ad56-b1efd12ca14c | Partly seen: asked for a date by 4 January. A date was then given, so the transfer branch was not exercised. |
| 9, 11, 18, 19, 20 | d0f141f2-0bb6-4d0f-ad56-b1efd12ca14c | Web call. One record call only, 2026-12-30, after a second read-back and "yes". "Maybe, I'll try" was not recorded. |
| 10, 15 | 196584f8-2b67-490c-9fd2-eaa762698fca | Web call. Switched to Hindi and continued; recorded 2027-01-01 once. Seen: a misheard birth year (9990) was sent to verify_loan and used one attempt. |
| 12 | 38d83e17-dd1c-44e6-984f-10a32736f209 | Web call, not final: caring line, then transfer_call. Needs a phone call. |
| 13a | 494f70dc-7037-4ce8-a09a-0f3e2dc0543b | Web call, not final: no argument, then transfer_call. Needs a phone call. |
| 14 | 77249bed-8114-4f11-8fc9-84caf2d9fab9 | Web call, not final: transfer_call at once. Needs a phone call. |

Totals so far: passed 8 / 21, failed 3. Latency median 0.61 s, worst 0.96 s (note 1). Cost per call 0.060 USD (web calls).
