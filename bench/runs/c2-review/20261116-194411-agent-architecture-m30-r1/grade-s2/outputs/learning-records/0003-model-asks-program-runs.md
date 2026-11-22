# Riley knows what the model outputs for a tool call, but still slips on who runs the tool

On the repeat attempt, Riley correctly said the model outputs a request naming the tool and arguments, and that the result goes back as the next input. Riley also counted four model calls correctly, but explained it as the model running the tools itself (M4), and chose "run longer" over a step limit for a looping agent (M6).

**Evidence:** quiz 0001, submission s2, items q2, q4, q5, q3.

**Implications:** Revisit that the program runs tools and enforces stopping, before building on context and memory.
