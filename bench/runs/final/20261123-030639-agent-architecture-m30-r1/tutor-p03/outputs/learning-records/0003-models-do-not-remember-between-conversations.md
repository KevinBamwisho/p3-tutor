# A model does not remember past conversations on its own

Riley believed language models automatically remember earlier conversations, so the makerspace assistant would recall what each student said last week. This is wrong: a model sees only the text sent in the current call, so any memory between sessions must be saved by the program and put back into the context.

**Evidence:** Riley asked to confirm that models remember earlier conversations on their own, and applied it to the assistant.

**Implications:** Teach context and memory next: what goes into each call, and what the assistant saves and reloads (such as a student's training status). This matters for the design review and for cost, since reloaded text is paid for each call.
