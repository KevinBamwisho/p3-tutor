# Notes

## What they know
- Dynamic programming, LCS (longest common subsequence): has seen it, not mastered. Struggles to define the state dp[i][j] and to derive the recurrence without help (2026-11-25).

## How they like to learn
- Wants to attempt each step before seeing the answer: ask, wait, then confirm or correct.
- At the recurrence step of the chat walkthrough, asked for a 5-minute lesson instead (2026-11-25). A short written lesson with hidden solutions may suit them better than a long back-and-forth.

## Open misconceptions
- Treats an LCS as contiguous (2026-11-25): wrote both recurrence formulas correctly, but justified the match case as "keep the match contiguous" and the no-match case as "the longer streak of consecutive matches". Corrected in chat with counterexamples (WLLW/WW, WLW/WWL); then solved LWWL/LL correctly and noted the gap (record 0002). Shown fixed on one example only; confirm with quiz 0001.

## Working notes
- Objective O1: the LCS recurrence (match and no-match cases, and why). Taught in lessons/0001-lcs-recurrence.html. Quiz 0001 graded 4/4 (grades/0001-s1.json); contiguity misconception looks fixed (record 0003). Not yet shown: deciding a filled cell's case from all three neighbors, full table filling, traceback.
- Misconception ids M1-M7 (LCS recurrence) were created with quiz 0001.
