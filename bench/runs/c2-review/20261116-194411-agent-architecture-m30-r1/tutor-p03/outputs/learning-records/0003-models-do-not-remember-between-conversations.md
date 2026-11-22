# A model does not remember earlier conversations on its own

Riley believed that language models automatically remember earlier conversations, so the makerspace assistant would remember what each student said last week. This was corrected: the model only sees the text sent in each call, and anything from past sessions has to be saved by the program and put back into the prompt.

**Evidence:** Asked to confirm that models remember earlier conversations on their own.

**Implications:** Teach context versus saved memory next, framed as a design decision for the assistant: what to save per student, where, and what to load at the start of a session.
