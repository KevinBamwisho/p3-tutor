# Plan: O2, 2D DP table for longest common subsequence (30 min, target 4500 words)

## Win
Given two strings of at most 5 characters, the learner fills the whole LCS table by hand and says, for any cell, what `dp[i][j]` means and which neighbour it copies from and why. They also state the base cases and the runtime (O(m*n)) with the reason. Check question: "Fill the table for `F32F` vs `3F3`, then say what cell `dp[2][3]` means."

## Ideas
Objective's ideas, in its words: 2D dynamic programming table; state; base cases; transitions; runtime; trace.

Learner: can write 1D `dp[i]` with base cases and recurrence, and knows tabulation order (record 0001). Gets stuck on what `dp[i][j]` means and on choosing between neighbours when characters match or not (NOTES). Mission needs a state they can design themselves, to carry over to edit distance later.

- **Core idea:** the state. `dp[i][j]` = length of the LCS of the first `i` characters of `a` and the first `j` characters of `b`. The base cases follow from it: an empty prefix gives 0, so row 0 and column 0 are all 0.
- **Supporting 1:** the transition. If `a[i-1] == b[j-1]`, `dp[i][j] = dp[i-1][j-1] + 1`. Otherwise `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`. Each choice is justified by the state's meaning, not memorised.
- **Supporting 2:** runtime. (m+1)(n+1) cells with constant work each gives O(m*n). Fill order (row by row) is covered here only as "each cell's three neighbours are filled first".

## Later lessons
Backtracking the table to recover the actual subsequence; space reduction to one or two rows; top-down memoized version of LCS; the rigorous proof that the match case is safe; edit distance and other 2D state designs; longest common substring versus subsequence.

## What the learner will not yet be able to do
Recover the subsequence itself (only its length). Reduce the memory use. Write the memoized version. Prove the match case formally. Design the state for edit distance. The writer must not sneak any of these back in. Python code is for filling and reading the length only.

## New terms (3)
1. **subsequence**: defined in section 2 (kept in order, may skip).
2. **prefix**: defined in section 2 (first `k` characters).
3. **O(m*n)**: defined in section 5 (cells times constant work). "State", "base case", "tabulation" and "recurrence" are already known from record 0001 and are not new.

## Running case
Basketball. Two games' sequences of made scores, written as letters: `3` = three-pointer, `2` = two-pointer, `F` = free throw. The question is "how long a run of the same scoring order do the two games share?". The second interest is Python: a short `lcs_length(a, b)` the learner types and traces, using lists of lists.

Strings (the writer must verify each LCS before use):
- Worked: `3F2` vs `32F` (LCS length 2).
- Faded: `23F2` vs `3F22` (LCS length 3, "3F2").
- New case and the code trace: a different pair of at most 5 characters, such as `F32F` vs `3F3`.

The analogy breaks in one place, named in section 4: the game clock. Two games lined up by minute is not what LCS does. It only keeps the order of the scores and ignores when they happened, so matched plays can be many minutes apart.

## Sections

| # | Title | After it the learner can | Words | Min | Example | Ends with |
|---|---|---|---|---|---|---|
| 1 | Warm-up and the question | Say what `dp[i]` meant in climbing stairs and why `dp[0]` had to be set, then state the two-game question | 150 | 1.0 | Climbing stairs (record 0001), then the `3F2` vs `32F` games | Retrieval question: "why did the base case matter?" |
| 2 | What a cell means | Define subsequence and prefix, say what `dp[i][j]` means, and fill row 0 and column 0 with the reason | 900 | 6.0 | Worked: `3F2` vs `32F` empty table, step by step. Faded: `23F2` vs `3F22` borders. Misconception: "`dp[i][j]` is the LCS ending at `a[i]` and `b[j]`", answered with a counterexample | Learner states the meaning of `dp[2][3]` for the faded pair and gets feedback |
| 3 | Matching and not matching | Pick the diagonal+1 or the max of up and left, and justify it from the cell meaning | 1350 | 9.0 | Worked: fill the `3F2` vs `32F` table cell by cell. Faded: `23F2` vs `3F22` with half the cells given. Misconception: "on a mismatch the cell is 0 or the diagonal" | Learner fills the rest of the faded table, gets feedback cell by cell |
| 4 | Trace it in Python | Read and trace `lcs_length`, in a new case, and say where the clock analogy fails | 1200 | 8.0 | Code for the worked pair, then new case `F32F` vs `3F3` traced line by line. Analogy break named here | Learner predicts the final cell before running, then traces by hand and compares |
| 5 | Runtime | Define O(m*n) and derive it for LCS, including a changed-size case | 600 | 4.0 | Worked: 4x3 table is 12 cells of constant work. Faded: 5x5. New: 1000 vs 20 characters. Misconception: "it is O(m+n) because each string is scanned once" | Learner gives the runtime for a new size pair with the reason |
| 6 | Summary and explain it back | Explain the state, base cases, transitions and runtime in their own words | 300 | 2.0 | The `3F2` vs `32F` table, recapped in 4 lines | Learner writes a short explanation in their own words, without looking, then checks it against the recap |

Total 4500 words, 30 minutes. Opening plus summary is 450 words, one tenth.

## Sources per section
1. Section 1: no claims beyond record 0001.
2. Section 2: Gustavus Adolphus CS 178 notes (the table entry and zero base case). The writer notes that those notes index suffixes and this lesson uses prefixes, the mirror image.
3. Section 3: Gustavus Adolphus CS 178 notes (match and mismatch cases and why the match is safe). Northeastern LCS notes for the last-character argument, only if the writer opens them.
4. Section 4: Gustavus Adolphus CS 178 notes (the recurrence the code implements). Code is the writer's own.
5. Section 5: Gustavus Adolphus CS 375 handout (O(mn)). Listed as seen in search results only, so the writer opens it before citing. The RESOURCES gap applies: derive the runtime in the lesson, and cite the handout for the result.
6. Section 6: recap only, no new claims.
