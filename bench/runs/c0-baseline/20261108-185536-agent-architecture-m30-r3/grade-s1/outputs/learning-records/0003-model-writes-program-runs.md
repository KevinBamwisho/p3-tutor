# Open misconception: the model runs the tools itself (M4), and remembers by itself (M3)

On quiz 0001 (submission s1), Riley believed the model opens the booking system and runs the tools inside one call, and that it remembers tool choices from earlier sessions without being given them.
Riley does understand the loop, the step limit as a stopping condition, and that the model picks a tool from its descriptions.

**Evidence:** quiz 0001, submission s1: q2 (chose "opens the booking system"), q4 (answered 1 call, "runs the 3 tools itself"), q6 (added automatic memory across sessions). Correct: q1, q3.

**Implications:** Before building on context and memory, show that the model only writes text, the program runs each tool, and every result triggers a new model call that carries the earlier steps with it.
Memory across sessions has to be saved by the program and put back into the input, which leads straight into the next topic.
Quiz 0001 s2 (taken later, from memory) is the check on whether this has been fixed.
