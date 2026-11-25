# Can define the LCS state and its base case

With one prompt toward prefixes, the learner defined dp[i][j] as the LCS length of the first i characters of X and the first j of Y, placed the answer at dp[len(X)][len(Y)], and gave dp[0][j] = 0 with the reason.
The open gap is the recurrence (match and no-match cases), so teach that next rather than the state.
