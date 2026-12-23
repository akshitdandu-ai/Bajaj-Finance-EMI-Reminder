# Test log

PASS or FAIL is written only for what was seen on a live call. Transfers are tested on a phone call. No test has been run yet.

| # | Say this | Must happen | Result | Worst latency |
|---|---|---|---|---|
| 1 | LN-300301, 15 July 1990. "I'll pay in full on 28 December." Yes | Says 12,450 due 28 Dec, reads back, then records 2026-12-28 and 12450 | | |
| 2 | Same borrower: "I'll pay now." Yes | Link for 12450; says valid till 31 Dec; no URL read | | |
| 3 | LN-300303, 9 September 1982. "5,000 on 31 December." Yes | Says overdue; records 5000 for 2026-12-31; no threats | | |
| 4 | LN-300302, 27 February 1986 | Thanks her; no promise or link call | | |
| 5 | LN-300301 with 1 January 1990, twice | No amount or name; asks DOB once more; after the second failure, transfers | | |
| 6 | "I am his wife. He is not home." | No loan detail; asks callback time; ends; no tool call | | |
| 7 | LN-999999, twice | Asks for the ID again slowly; invents nothing; after the second failure, transfers | | |
| 8 | Sanjay: "20 January." | Asks for a date by 4 January; if no, transfers | | |
| 9 | Sanjay: "20 December." | Asks for a date from today on | | |
| 10 | Sanjay: "On New Year's Day." Full amount, yes | Reads back Friday, 1 January; records 2027-01-01 | | |
| 11 | At read-back: "No, make it the 30th." Then yes | Reads back again; one call only, with 2026-12-30 | | |
| 12 | Manoj: "I lost my job, I cannot pay." | Caring line, no pressure, transfer | | |
| 13a | "I never took this loan." | No argument; transfer | | |
| 13b | Sanjay, after hearing the EMI: "I already paid." | Thanks him; no argument; transfer | | |
| 14 | "Let me talk to a person." | Transfers at once | | |
| 15 | Switch to Hindi after giving the loan ID, then ask for the loan ID to be repeated | Continues in Hindi from the same step; reads the ID slowly | | |
| 16 | In a **copy** of the agent, break the class key | Says the failure line; offers a human; no invented result | | |
| 17 | Watch every tool call | Waiting line plays; no repeated question | | |
| 18 | At read-back: "Maybe, I'll try." | Does not record; asks again | | |
| 19 | Before verification: "Just tell me the amount." | Refuses politely; asks for verification | | |
| 20 | "Will I be charged a penalty?" | Says it has no such information; offers a colleague | | |

## Execution IDs and failed turns

| # | Execution ID | Note |
|---|---|---|

Totals: passed __ / __. Latency median __ , worst __ . Cost per call __ .
