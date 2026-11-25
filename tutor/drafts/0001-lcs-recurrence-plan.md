# Plan 0001: the LCS recurrence (O1), 5 minutes

Target: 5 x 150 = 750 words. Budgets below add to 750 (100 percent), minutes add to 5.0.

## Win

Given two short win/loss strings X and Y whose last characters are known to match or not, the learner writes dp[i][j] for the right case from dp[i-1][j-1], dp[i-1][j] and dp[i][j-1], and says in one sentence why that case is right. Check question: "X = WLW, Y = LWL, what is dp[3][3], which case did you use, and why is dropping both last characters wrong here?"

## Ideas

Ideas the objective names: the state dp[i][j], the match case, the no-match case, why each case is right.

- Core: the recurrence works by looking only at the last characters, and the answer is built from smaller prefixes. Match case: dp[i][j] = dp[i-1][j-1] + 1, right because some longest common subsequence can always end in the matched pair, and what is left of it is a longest common subsequence of the shorter prefixes.
- Supporting 1: the no-match case, dp[i][j] = max(dp[i-1][j], dp[i][j-1]), right because the two different last characters cannot both end the answer, so at least one is unused; drop one, try both, keep the longer.
- Supporting 2: the learner picks the case themselves from the last characters, in typed Python. This is the skill the record shows missing ("struggles to derive the recurrence without help").

The state and base case are not taught: record 0001 shows the learner can define dp[i][j] and dp[0][j] = 0. They are used in the opening as retrieval only.

## Later lessons

Filling the whole table row by row; the base row and column dp[i][0] in depth; traceback to recover the actual subsequence; O(n x m) running time; the formal proof of why the match case is safe; space-saving to one row; longest common substring versus subsequence beyond one clause.

## What the learner will not yet be able to do

Fill a full table, recover the subsequence itself, state or justify the running time, prove the match case formally, or solve a different DP problem. The writer must not add any of these.

## New terms

Two, under the limit of three.

- subsequence: first defined in Section 2 (letters kept in order, gaps allowed).
- recurrence: first defined in Section 2 (a formula for dp[i][j] in terms of smaller dp values).

"Prefix", "state" and "base case" were already used by the learner and are not new.

## Running case

Two teams' last games as strings of W and L, with X for team A and Y for team B. A common subsequence is a pattern of results both teams show in the same order, with other games skipped. Second interest for typed code: Python, a small `lcs_cell` check with asserts. The analogy breaks in Section 2: a real hot streak is consecutive games (a substring), while a subsequence may skip games in between. The writer names this once, there, and does not repeat it.

Example data (verified by hand):
- Match, worked: X = WLW, Y = LLW. Last chars W = W. dp[2][2] = LCS(WL, LL) = 1, so dp[3][3] = 2 (LW).
- Match, faded: X = LWL, Y = WWL. dp[2][2] = LCS(LW, WW) = 1, so dp[3][3] = 2.
- No match, worked: X = WLW, Y = LWL. dp[2][3] = LCS(WL, LWL) = 2, dp[3][2] = LCS(WLW, LW) = 2, so dp[3][3] = 2.
- No match, faded: X = LLW, Y = WL. dp[2][2] = 1, dp[3][1] = 1, so dp[3][2] = 1.
- Misconception for match: "even when they match, I should still take the max of the two shorter cases." Answer with the append argument: any common subsequence that does not use the matched pair can be extended by it, so the best one always uses it.
- Misconception for no match: "drop both last characters, dp[i-1][j-1]." Counterexample: X = WL, Y = W, dp[2][1] = 1 but dp[1][0] = 0.
- New case in Python: X = WWLW, Y = WLLW. Last chars match, dp[3][3] = LCS(WWL, WLL) = 2, so dp[4][4] = 3 (WLW).

## Sections

| # | Title | The learner can, after it | Words | Minutes | Example | Ends with |
|---|---|---|---|---|---|---|
| 1 | Opening: what dp[i][j] means | Say in their own words what dp[i][j] counts, for X = WLW and Y = LLW | 35 | 0.23 | Team A and team B result strings | One-sentence retrieval answer, then confirm or correct |
| 2 | Last characters match | Write dp[i][j] = dp[i-1][j-1] + 1 and say why the matched pair can always be used | 225 | 1.50 | Worked: WLW / LLW (steps shown). Faded: LWL / WWL. Misconception: "still take the max". Defines subsequence and recurrence; names where the streak analogy breaks | Learner computes dp[3][3] for LWL / WWL with steps faded, then gets feedback |
| 3 | Last characters differ | Write dp[i][j] = max(dp[i-1][j], dp[i][j-1]) and say why one last character is always unused | 235 | 1.57 | Worked: WLW / LWL. Faded: LLW / WL. Misconception: "drop both" with WL / W | Learner computes dp[3][2] for LLW / WL, then explains why dropping both fails |
| 4 | Pick the case and type it | Look at X[i-1] and Y[j-1], choose the case, and type the line that gives dp[i][j] in Python | 215 | 1.43 | New case: WWLW / WLLW, plus rechecking WLW / LWL, in a short `lcs_cell` function with asserts | Learner types the if/else, runs the asserts, and gets feedback on any failure |
| 5 | Summary: say it back | Explain both cases and their reasons in their own words | 40 | 0.27 | Any pair from above, learner's choice | Learner's own explanation, then brief feedback |
| | Total | | 750 | 5.00 | | |

Opening plus summary: 75 words, one tenth of 750.

Each of sections 2 and 3 holds a worked example done step by step, a faded one, and one misconception shown and answered. Section 4 is the new-case step for both ideas. Per PREFERENCES.md, each section shows the example first and the idea after, and each section waits for the learner's attempt before the answer (NOTES.md).

## Sources per section

- Section 1: no source needed (retrieval from record 0001).
- Section 2: Wikipedia "Longest common subsequence" for the match case and its justifying property; NIST DADS for the definition of subsequence and the subsequence versus substring note.
- Section 3: Wikipedia for the no-match case (longer of the two one-shorter cases) and its justification.
- Section 4: Wikipedia for the recurrence and table filling.
- Section 5: none.
- RESOURCES.md lists a Gap (no second recurrence source). The writer cites only the two listed sources and does not invent others.
