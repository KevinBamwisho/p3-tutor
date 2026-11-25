# Dynamic Programming Resources

## Knowledge

- [Lecture notes: "Longest Common Subsequence" (Gustavus Adolphus College, CS 178)](https://homepages.gac.edu/~sskulrat/Courses/2016F-178/lectures/2016-10-31-lcs.html)
  Opened and read. Defines the table entry, the zero base case, the match case (diagonal + 1) and the mismatch case (max of two neighbours), and the argument for why the match case is safe. It indexes suffixes, the mirror image of the prefix version taught here. Use for: the recurrence and why it is right.
- [Lecture notes: "Dynamic Programming II" handout (Gustavus Adolphus College, CS 375)](https://homepages.gac.edu/~sskulrat/Courses/2014F-375/lectures/dp6.pdf)
  Seen in search results; opens, but its text could not be read here, so nothing in the lesson depends on it. Use for: a second treatment of the recurrence.
- [Lecture notes: "Dynamic Programming Solution to the Longest Common Subsequence Problem" (Northeastern University)](https://khoury.northeastern.edu/home/vip/teach/Algorithms/6_dyn_prog/notes/LCS/LCS.pdf)
  Seen in search results; derives the cases from the last elements of the two strings. Use for: the optimal-substructure argument.
- [Lecture notes: CSE 101 Lecture 16 (UC San Diego)](https://cseweb.ucsd.edu/~dakane/CSE101/Lecture16.pdf)
  Seen in search results; three-way split on the last characters. Use for: a second view of the same recurrence.

## Wisdom (Communities)

- [r/leetcode](https://www.reddit.com/r/leetcode/)
  Large community of interview candidates. Use for: asking how others design the state for a new DP problem. (Not opened this session; no preference against communities is recorded.)

## Gaps

- No source opened this session states the O(mn) runtime in readable text; the lesson derives it (cells times constant work) and says so. Find a readable source for O(mn) next time.
