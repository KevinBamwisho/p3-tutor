# Knows the loop and the tool-call request; open gaps are stopping conditions, who runs tools, and descriptions

On the spaced retake of quiz 0001 (s2), Riley correctly identified the agent loop, that the model outputs a request naming a tool and arguments, and that the result is fed back as the next input.
Still open: M6 (an agent left running will eventually succeed, so no stopping condition is needed), M4 (the model runs the tools itself, which appeared in the q4 reasoning though the count was right), and the idea that the model chooses tools from their full descriptions, not just names.

**Evidence:** quiz 0001, submission s2, items q1, q2, q5 correct; q3 (M6), q4 (M4 in reasoning), q6 partial.
**Implications:** Revisit stopping conditions and the program/model split before context and memory. Tie tool descriptions to the makerspace tools.
