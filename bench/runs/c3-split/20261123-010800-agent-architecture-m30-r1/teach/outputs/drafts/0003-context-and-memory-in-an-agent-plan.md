# Plan for O3: context and memory in an agent (30 minutes, target 4500 words)

Objective O3: "Explain context and memory in an agent: the context window, what is kept between steps and between sessions, and retrieval and notes as memory."

## Win

Given three pieces of information in the makerspace assistant (the student's current question, a 200-page laser cutter manual, and "Riley has passed laser training"), the learner can say for each whether it belongs in the context, is retrieved when needed, or is saved as a note between sessions. The learner gives a one-sentence reason for each, using the window limit or cost.
Check question: "A student returns next week and asks how to set the cutter for 3 mm acrylic. What does the model see on that first call, and where did each part come from?"

## Ideas

Ideas the objective names: context window; what is kept between steps; what is kept between sessions; retrieval as memory; notes as memory.

- **Core idea: the context window.** The model sees only the text in its window on each call. That text is everything the program sends, and it is limited and paid for per token.
- **Supporting idea 1: what is kept, and when.** The model keeps nothing itself. Between steps the program resends the growing history. Between sessions nothing survives unless the program saves it outside the window.
- **Supporting idea 2: retrieval and notes as memory.** Both are ways to put the right text into the window at the right time. Retrieval fetches from a large store (the manuals) when the question needs it. Notes are short facts the agent writes down for a later session.

Prerequisites from the records: record 0001 gives "the model knows only its training plus the text it is given", and record 0002 gives the loop. Neither covers tokens, so the token is taught here, briefly, as part of the core idea.

## Later lessons

How retrieval works inside (chunks, embeddings, contextual retrieval, RAG pipelines); compaction (summarising a long history); context rot in depth; just-in-time versus up-front loading as a design trade-off; the cost arithmetic for the sponsor's budget; sub-agents with their own windows.

## What the learner will not yet be able to do

- Build a retrieval system or choose chunk sizes.
- Compute a request's cost in money.
- Design a compaction strategy.
- Decide a full memory architecture for the assistant.

The writer must not sneak any of these back in. Compaction and chunking get at most a pointer to "later".

## New terms (three)

1. **Token**: defined in section 2, as a piece of text the model reads, roughly a short word or word fragment.
2. **Context window**: defined in section 2, as the limited amount of text the model can see in one call.
3. **Retrieval**: defined in section 4, as fetching the relevant piece of a large store and placing it in the window.

"Notes" and "session" are used as plain words and need no definition beyond one sentence. Do not introduce RAG, chunk, embedding or compaction.

## Running case

Basketball. The window is the whiteboard in the locker room at halftime. It has limited space, and every player reads all of it each time the coach turns to it. The stat binder in the gym office is the manual store (retrieval). The coach's notebook, which stays between games, is the notes. The makerspace assistant is the matching engineering case, and the tie from basketball to it is stated in each section.
The analogy breaks down once, in section 3. A coach glances at part of the board and remembers the rest. The model rereads the whole window on every call, and every token costs money each time, so a long history is expensive to carry.

Second interest for typed code: Python. The learner types a `messages` list of dicts and a small `build_context(history, notes, retrieved)` function that joins the pieces and counts words as a stand-in for tokens. Use makerspace data in the code and no real model call, since the learner has never called one.

## Sections

| # | Title | After it the learner can | Words | Min | Example it is built on | Practice it ends with |
|---|---|---|---|---|---|---|
| 1 | Warm-up | Recall the loop from record 0002 and say what the model needs to answer "Is the laser cutter free Friday?" | 150 | 1.0 | The loop trace of the Friday booking question | One retrieval question: "What came back from the tool, and what happened next?" |
| 2 | The whiteboard: context window and tokens | Say what is in the window on one call and why a longer window costs more | 1050 | 7.0 | Worked: a halftime whiteboard with the score, the play and the foul count, then the same items as a Python list. Faded: the learner lists what the model sees on the Friday call. New case: the window for a manual question. Misconception: "a bigger window means I can paste the whole manual in." | Count the words of three pieces of context in Python, then say which one to cut and why. Feedback follows. |
| 3 | What is kept between steps and between sessions | Explain that the program resends history each step and that a new session starts empty | 900 | 6.0 | Worked: two loop steps, showing the `messages` list growing (step 1, step 2). Faded: step 3 with the learner filling in the list. New case: a student returns next week and the list is empty. Misconception: "the model remembers me from last time." The analogy break is named here. | Predict what the model sees at the start of session 2, then check against the typed code. |
| 4 | Retrieval: finding the right page | Decide when to fetch a page from a manual rather than hold it in the window | 1000 | 6.67 | Worked: the stat binder, where the coach pulls one player's page for one question, then the laser cutter manual with one page pulled for "3 mm acrylic settings." Faded: the learner picks the page for a bandsaw question. New case: a manual short enough to skip retrieval. Misconception: "retrieval means the model searches by itself." The program fetches and the model is shown the result. | Sort four manual questions into "retrieve" or "just put it in", with a reason each. |
| 5 | Notes: remembering a student between visits | Choose what to save as a note and write one note in the right form | 1100 | 7.33 | Worked: the coach's notebook ("Player 7 favours the left side"), then the matching note "Riley: passed laser training, 2026-11-10". Faded: the learner writes the note for a completed bandsaw training. New case: decide which of five facts are worth saving (training status yes, a one-off greeting no). Misconception: "save everything, then nothing is lost." Notes crowd the window and cost tokens. | Write two notes and the Python line that puts them into `build_context`, then sort the three pieces from the win. |
| 6 | Summary and explain it back | Explain context and memory in their own words and answer the win's check question | 300 | 2.0 | The whiteboard, binder and notebook set against the makerspace assistant | Teach-back: the learner explains in 4-5 sentences, with feedback saying what was right, what was wrong and what to do next. |

Totals: 4500 words, 30.0 minutes. The opening and summary together are 450 words, 10% of the budget. Sections 2 to 5 hold 4050 words, which is 90%, spent on depth.

Each of sections 2 to 5 follows the same order: example first, then the idea, then the term defined where it first appears. Then comes the worked example step by step, a similar one with steps faded, and one in a new case, each followed by brief plain feedback. Keep paragraphs short.

## Sources per section

- Section 1: no new claims, so no source needed.
- Section 2: "Context windows" (Claude Platform docs) for the contents of the window, tokens and why longer conversations cost more. "Effective context engineering" for the limited attention budget, in one sentence only.
- Section 3: "Context windows" docs for how each turn's input includes earlier turns. "Effective context engineering" for state that lives outside the window.
- Section 4: "Introducing Contextual Retrieval" for what retrieval is and for skipping it when the knowledge base is small. "Effective context engineering" for just-in-time retrieval.
- Section 5: "Effective context engineering" for structured note-taking, and for why a note must be short and selective.
- Section 6: all three, with no new claims.
