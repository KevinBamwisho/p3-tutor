# Models do not remember between calls; memory is something the assistant's code provides

Riley believed a language model remembers earlier conversations by itself, so the makerspace assistant would recall what each student said last week. This was corrected: the model sees only the text sent in each call, so anything it should "remember" must be saved by the program and put back into the prompt.
This sets up the context and memory lesson: what to save between sessions, where, and how much to load back given the budget.
