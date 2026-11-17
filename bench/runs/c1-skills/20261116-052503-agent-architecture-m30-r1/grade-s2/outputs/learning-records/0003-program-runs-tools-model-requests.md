# The model requests tools; the program runs them, one model call per step

On the repeat attempt, the learner correctly said the model only outputs a request naming the tool, the program runs it, and the result goes back as the next input. They counted four model calls for three tool requests plus the final answer. This corrects the earlier belief that the model runs the tools itself (M4).
Still open: an agent needs a stopping condition (M6), and the model picks tools from their full descriptions, not just names.

**Evidence:** quiz 0001, submission s2, items q2, q4 and q5 (compare s1, where q2 and q4 showed M4).
