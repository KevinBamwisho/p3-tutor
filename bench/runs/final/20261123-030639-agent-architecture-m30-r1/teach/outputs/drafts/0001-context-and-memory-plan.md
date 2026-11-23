# Plan: lesson 0001, objective O3 (context and memory), 30 minutes

## Win
After the lesson, Riley can take one makerspace request, say what is in the model's context at step 3 and what is gone after the session ends, and decide for two facts (a student's training status, a 200-page laser cutter manual) whether each is kept in context, saved as a note, or retrieved, with a reason for each.
Check question: "A student returns next week and asks how to change the laser lens. What is in the context, what was saved, what was retrieved?"

## Ideas
Ideas the objective names: context window; what is kept between steps; what is kept between sessions; retrieval as memory; notes as memory.

- **Core idea: the context window.** Each model call sees only the text sent in that call (instructions, tool descriptions, the whole transcript so far, tool results), and that text has a size limit measured in tokens. Between steps, the program resends the growing transcript; the model keeps nothing itself. This also answers "what do tokens cost" at the level of "more text sent = more cost".
- **Supporting 1: notes between sessions.** When a session ends the context is gone. Anything to remember (a student's training status) must be written to storage by the program and loaded into a later context. This is "memory".
- **Supporting 2: retrieval.** A manual too long for the context stays outside; the assistant searches and pulls in only the relevant page when needed (just-in-time).

## Later lessons
Compaction (summarizing a long transcript); context rot in detail; chunking and embeddings for search; counting tokens and budgeting cost per request; deciding what the agent writes to notes by itself versus what the program writes; workflows versus agents; multi-agent splits.

## What the learner will not yet be able to do
Estimate or compute a cost in dollars; choose chunk sizes or a search method; write a retrieval tool description; shrink a long transcript; argue workflow versus agent or multi-agent. The writer must not teach or hint at these beyond naming "later".

## New terms (three)
1. **token**: first defined in section 2 (a small piece of text, roughly a word or part of one, that the model reads and writes; seen only in passing in record 0001).
2. **context window**: first defined in section 2 (all the text the model sees in one call, with a maximum size in tokens).
3. **retrieval**: first defined in section 5 (searching stored text and putting only the relevant part into the context).
"Memory" and "notes" are used in their everyday meaning (a file the program writes and reads) and explained by example in section 4, not as new terms. Do not introduce "compaction", "context rot", "chunk", "embedding", "RAG".

## Running case
The makerspace assistant answering "Is the laser cutter free Friday, and how do I change the lens?", as in record 0002's loop trace. Analogy: a basketball team's huddle whiteboard (the context window: limited space, only what is written there is visible), the coach's scouting binder (notes and manuals kept outside, brought in when needed). The analogy breaks in section 2 (named once there): a coach remembers the last huddle, but the model reads the whole board fresh every call and remembers nothing on its own.
Second interest, typed code (Python): a `messages` list that grows with `append` each step and its `len`/word count; a `notes.json` file written with `json.dump` and read at session start; a small function that searches a dict of page number to text by keyword and returns one page. No model call is needed; all code is plain Python Riley already knows.

## Sections
Target 4500 words (30 min x 150). Budgets sum to 4500 (100%). Opening plus summary = 450 (10%).

| # | Title | Learner can do after it | Words | Min | Example it is built on | Practice it ends with |
|---|-------|-------------------------|-------|-----|------------------------|-----------------------|
| 1 | Warm-up | Recall from record 0002 the loop steps for "Is the laser cutter free Friday?" and say where the result of the calendar tool goes | 200 | 1.3 | Riley's own trace of the Friday question | Retrieval question: "Where does the tool result go after it comes back?" with brief feedback |
| 2 | What the model sees at each step | List what is in the context at step 3 of a request; define token and context window; say why a step does not "remember" the last one | 1050 | 7.0 | Worked: the Friday question, 3 steps, `messages` list growing in Python, step by step. Faded: the lens question with half the steps left to Riley. New case: a basketball stats lookup ("Who led the team in assists last game?") on the same pattern. Misconception answered: "the model remembers earlier steps by itself" (also names where the whiteboard analogy breaks) | Write the contents of the context at step 3 for the lens question; feedback |
| 3 | The window is limited, and size costs | Explain what happens as the transcript grows (limit reached, more text sent each step) and why a 200-page manual cannot just be pasted in every call | 900 | 6.0 | Worked: counting words in the `messages` list at each step and in a 200-page manual (rough tokens as words times about 1.3, stated as rough). Faded: the same for a second request. New case: a season's box scores versus one game. Misconception answered: "a bigger window means no memory design is needed" | Estimate whether manual plus transcript fits a stated window, and say which of the two grows each step; feedback |
| 4 | Notes: memory between sessions | Say what is lost when a session ends; decide what to save for a student and write the save and load in Python | 1050 | 7.0 | Worked: student's training status written to `notes.json` at the end of session 1 and loaded into the context at the start of session 2, step by step. Faded: saving "student booked laser Friday". New case: a coach's scouting note on a player carried to the next game. Misconception answered: "the model saves things automatically" (the program writes and reads the file) | Choose three facts to save versus drop for the makerspace assistant, with a reason each; feedback |
| 5 | Retrieval: finding the right page | Define retrieval; trace how the assistant finds the lens page in a long manual and puts only that page in context; choose note versus retrieval for a fact | 1050 | 7.0 | Worked: keyword search function over a dict of manual pages, finds "lens" page, appends only that page to the context. Faded: a question about the 3D printer bed temperature. New case: finding one game in a season of stats. Misconception answered: "retrieval always finds the right page" (a poor query returns the wrong page, so the answer is grounded in the wrong text) | Sort four facts (training status, lens procedure, Friday booking result, the assistant's instructions) into in context / saved note / retrieved, with reasons; feedback |
| 6 | Summary and explain it back | Explain in own words what the model sees, what survives a session, and how notes and retrieval differ | 250 | 1.7 | The whole Friday and lens case in three lines | Riley explains the idea in their own words, answering the check question from the Win; brief feedback |

Minutes sum: 1.3 + 7.0 + 6.0 + 7.0 + 7.0 + 1.7 = 30.0.
Each of sections 2 to 5 follows: worked example with steps, a similar one with steps faded, one in a new case, feedback after each, one misconception shown and answered.

## Sources per section
- Section 1: none needed (Riley's record 0002).
- Section 2: "Context windows" (Claude Platform docs) for the definition of the context window and that earlier turns and tool results count toward it; "Effective context engineering for AI agents" for the definition of context.
- Section 3: "Context windows" docs for the limit and what counts toward it; the engineering article for why more text in context is not free. Keep rough token ratios labelled as approximations, not sourced figures.
- Section 4: "Effective context engineering for AI agents" (structured note-taking: saving notes outside the context and reading them back later).
- Section 5: "Effective context engineering for AI agents" (just-in-time retrieval). Gap: RESOURCES.md has no beginner source on chunking or search, so the writer states only the simple keyword idea and defers the rest to Later lessons.
- Section 6: both sources, no new claims.
