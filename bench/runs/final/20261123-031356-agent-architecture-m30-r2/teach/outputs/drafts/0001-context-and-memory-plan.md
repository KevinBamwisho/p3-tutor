# Plan: O3, context and memory in an agent (30 min, target 4500 words)

## Win
Given one makerspace request, Riley can (a) say what text the model is given at step 3 of the loop, and (b) for three pieces of information (the current conversation, a student's training status, one page of a laser cutter manual) decide whether each belongs in the context, in a saved notes file, or fetched on demand, with a one-sentence reason. Check question: "A student returns next week. What does the assistant know about them, and why?"

## Ideas
Objective's ideas, in its words: the context window; what is kept between steps; what is kept between sessions; retrieval as memory; notes as memory.

- **Core: the context window.** At every step the model gets one block of text (a limited number of tokens) rebuilt from the whole conversation so far: the goal, tool results, earlier steps. The model keeps nothing itself. Whatever is not in that block, it does not know. Bigger block means more cost per step.
- **Supporting 1: notes as memory between sessions.** Between steps, the program carries the context forward. Between sessions it is gone, so anything worth keeping is written to a file by the program (the model asks, the program saves) and read back at the start of the next session.
- **Supporting 2: retrieval.** Instead of loading a whole manual into context, the agent fetches only the page it needs, when it needs it, using a search tool. This keeps the window small and cost low.

Prerequisite check: records show Riley has not been taught what a token is (record 0001) and cannot say what the context window limits (NOTES). Token is taught inside section 2 as part of the core idea, not as a separate idea.

## Later lessons
Compaction (summarizing old context); context rot; clearing old tool results; chunking and search methods for manuals; choosing a notes format; multi-agent memory; exact token counts and price math.

## What the learner will not yet be able to do
Estimate cost in dollars, build a retrieval index or chunk a manual, decide when to summarize or trim a long session, design a notes file schema, or say how multiple agents share memory. The writer must not explain these, only point forward.

## New terms (three)
1. **token**: first defined in section 2 (a piece of text, roughly a word or part of one, the unit the window and the bill are counted in).
2. **context window**: first defined in section 2.
3. **retrieval**: first defined in section 4.
"Memory" and "notes" are used in plain words: memory = what is saved outside the context in a file. No other new vocabulary.

## Running case
Main case: a basketball stats assistant for a team's analyst, answering "How many points did our guard score in the last five games?" across a season. Same case in every section: the context window is the courtside whiteboard that is rewritten in full for each question; the notes file is the analyst's notebook that survives to the next game night; retrieval is looking up one game's box score instead of pasting the whole season on the board. The makerspace assistant appears only as the "new case" in each section's third example, which links to the mission.
Analogy breaks down (named once, in section 2): a whiteboard is erased by a person and the coach can glance at it; the model has no memory of the board at all and gets the whole text re-sent every call, and each re-send is paid for by size.
Second interest, Python: a `messages` list of dicts that grows each step, a `save_note` function writing to a JSON file, a `find_page(query)` function over a dict of pages. All simulated, no model call (Riley has never called a model, and this lesson does not teach that).

## Sections

| # | Title | Learner can, after it | Words | Min | Built on | Ends with |
|---|---|---|---|---|---|---|
| 1 | Warm-up and the problem | Retrace one agent-loop request from record 0002 and predict what the model will be missing on a second question | 200 | 1.3 | Retrieval question: the "Is the laser cutter free on Friday?" trace; then the stats assistant forgetting a question asked a minute ago | One predict-then-check question |
| 2 | What the model sees each step (core) | List what is in the context at step N and say why the model "forgets" anything not resent | 1200 | 8.0 | Worked: stats assistant, three steps, Python `messages` list printed at each step, token and context window defined. Faded: same list, learner fills in steps 4 to 5. New case: makerspace booking, count what is in context. Misconception: "the model remembers earlier steps on its own", answered by showing the call has only what was sent. Analogy break named here | Fill in the context at step 4 for the makerspace request; feedback |
| 3 | Between sessions: notes | Decide what to save to a notes file and what to let go; trace saving and loading across two sessions | 1100 | 7.3 | Worked: analyst's notebook, `save_note` and load at start, step by step. Faded: learner completes the load step. New case: student's training status saved after a visit. Misconception: "the model remembers me between chats" | Choose which of four facts to save (training status yes, small talk no) with reasons |
| 4 | Retrieval: fetch the page, not the book | Explain why the assistant fetches one manual page on demand, and trace a retrieval step | 1200 | 8.0 | Worked: box score lookup with `find_page`, retrieval defined, tool result appended to context. Faded: learner traces a second lookup. New case: laser cutter manual, "what is the max material thickness?". Misconception: "bigger window means just load everything", answered with cost and size | Trace one manual lookup into the context list; feedback |
| 5 | Decide: context, notes or retrieval | Sort information into the three places with a reason (the win) | 580 | 3.9 | Mixed set: conversation, training status, manual page, plus one new item (a booking confirmation) | Three sorting items, one in a new case, with feedback |
| 6 | Summary and teach-back | Explain context and memory in own words | 220 | 1.5 | Three-line recap | Learner explains, in their own words, to a teammate why the assistant does not just remember everything |

Totals: 4500 words (100% of target), 30.0 minutes. Opening plus summary: 420 words (9.3%).

## Sources per section
- Section 1: record 0002 (retrieval question); Docs: Context windows (turns accumulate).
- Section 2: Docs: Context windows (what is in the window, how turns accumulate, what counts toward it); Article "Effective context engineering" (context as a finite resource).
- Section 3: Docs: Memory tool (file-based notes the application implements, between sessions); Article (structured note-taking).
- Section 4: Article "Effective context engineering" (just-in-time retrieval). Gap: RESOURCES.md has no beginner source on chunking or search, so the writer states retrieval only as "fetch the needed page with a tool" and does not cover chunking.
- Section 5: all three sources, no new claims.
- Section 6: none new.
