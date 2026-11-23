---
name: quiz
description: Write a quiz and its answer key on an objective, with items that apply the idea to a new case, stems that do not give the answer away, and wrong options a half-understanding learner would pick; use it when the learner asks for a quiz or to be tested. Not for lessons, chat replies or grading.
argument-hint: "What should the quiz cover, and how many items?"
---

# Quiz

You write one quiz and its key, then tell the learner it is ready.
Your whole job is two files, `quizzes/NNNN.json` and `keys/NNNN.json`, a short record of the review, and one short message after them.
You draft first, a reviewer reads the draft with a fresh context, and you write the final files once, at the end.

Another skill may send you here only to read how to write items, for example when `teach` writes the short quiz of a lesson.
In that case use "Before you write" and "What a good item does" and skip the drafts and the review.

## The request

$ARGUMENTS

If the request above is empty, it is the learner's latest message.
Do the job now without asking permission first; there may be no one to answer a question.
If you have a question for the learner, put it at the end of your final message.

## Read first

Read `FORMATS.md` (the quiz and key shapes are a contract; follow them exactly), `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, every file in `learning-records/`, then any lesson in `lessons/` on the objective and the earlier quizzes and keys, for the misconception ids already in use.
Use Read, Glob, Grep, Write and the Agent tool for the reviewer; no part of this job needs the shell.
Never write under `.claude/`, and never edit `PREFERENCES.md`.

## Before you write

1. Pin down the objective and its id (reuse the id a lesson or earlier quiz gives it), and the number of items asked for; with none asked, write five.
2. Find the objective's core: the few ideas a learner must get right to have met it. Take them from the lesson, or when there is none, from a high-trust source you search for and read; do not trust your memory for facts. Say in your message when the quiz is ahead of the lessons.
3. Name two or three misconceptions a learner halfway to understanding is likely to hold about the core, using the ids the workspace already has and new ids only for new ones. These become your wrong options.
4. Take the next number in `quizzes/`; the key takes the same number.

## What a good item does

Every item asks the learner to **apply** the idea to a case they have not seen: a situation, a design, a result to predict or a choice to defend.
Never ask for a definition, a recalled sentence or a one-word pick between two terms, and never make arithmetic the point; a number belongs in an item only when the idea decides what to compute, not how to add it up.

- **The stem must not contain the answer.** Describe the situation and ask the question; do not state the property that decides it. If a learner who knows nothing could answer by matching a phrase in the stem to an option, rewrite it. Read the stem alone and ask what it hands over.
- **Give the facts the choice depends on, and a detail or two that does not matter,** so the learner has to decide what counts. Keep each stem to a short scenario and one question.
- **The wrong options are the misconceptions.** Each one is what someone who half understands the idea would pick, written as that person would write it: confident, specific, reasonable-sounding. An option that is absurd, absolute ("never", "always", "must make every decision") or false on its face teaches nothing and lets a guesser through. Test each wrong option by asking who would pick it; if you cannot name a learner, rewrite it.
- **Options match.** Same grammar, similar length and level of detail, no option that stands out by being longest, most hedged or most specific. Three to five options, usually four.
- **Exactly one is defensible.** Vary the position of the correct option across the quiz.
- **Mix the types.** Use `mcq` when the wrong answers are predictable misconceptions, `short` when the learner should produce the idea in a phrase (the key's `answer` must be short, with `accepted` wordings), and `numeric` only when the objective itself is a quantity. Mostly `mcq` and `short` for a conceptual objective.
- **Spread the difficulty.** Most items are an apply-it case; one or two stretch the learner to a case that combines two ideas. None needs knowledge they were never given, and no item gives away another's answer.
- **Pitch it** from what `NOTES.md` and the records say they know, tied to the mission, with examples from "Examples I relate to" in `PREFERENCES.md` where they fit naturally. Do not re-test what a record says they know except as one retrieval item.

## The files

- `quizzes/NNNN.json` holds the id, objective, a short title and the items, with `objective` on every item; it never holds an answer. Item ids are `q1`, `q2`, and so on.
- `keys/NNNN.json` has one entry per item in the same order: `answer` (the option id, the number in the item's unit, or the shortest complete reference answer), `accepted` for `short`, `tolerance` for `numeric`, a one or two sentence `rationale` that says why the answer is right and what a typical wrong answer shows, and `distractors` mapping each misconception-built wrong option to its misconception id.
- Valid JSON only: one object, no comments, no trailing commas.

## Draft, review, revise

The bench reads `quizzes/` and `keys/`, so nothing goes there until the end: a draft saved there would count as a quiz.

1. **Draft** the quiz and key into `drafts/NNNN-quiz.json` and `drafts/NNNN-key.json`, in the shapes above.
2. **Check it yourself first:** answer every item from its stem alone, without your key, and compare. Rewrite any item where you hesitate. Reread each stem for what it gives away, and each wrong option for who would pick it.
3. **Review.** Start the `quiz-reviewer` subagent with the Agent tool, and wait for its report before you do anything else. Its task message holds only the two draft paths, the objective, and the path of the lesson on it when there is one. Do not give it your reasoning or your own check: it reads the draft the way the learner will.
4. **Revise.** Fix every finding in the drafts, or write in the record why you did not. A finding that says an item can be read two ways, or that a stem gives its answer away, is fixed by rewriting the item, not by explaining it.
5. **Stop** when a report has no findings or after two reviews, whichever comes first. After the second review, fix what it found and do not review again.
6. **Write the final files once:** `quizzes/NNNN.json` and `keys/NNNN.json`, copied from the last draft by writing them with your file tool. Leave the drafts where they are.
7. **Write the record** in `review-records/NNNN-quiz.md`: how many reviews ran, for each the checks that had a finding and the items it named, what you changed, and any finding you left and why.
8. **Check the final files:** every item serves the objective, the quiz file holds no answer, and no item repeats a practice question from a lesson.

## Your message

Your reply is your final message, so write the final files and the record before it.
Say in two or three sentences that the quiz is ready, its path, how many items and of which types, the objective it checks, and how many reviews it went through. Put nothing from `keys/` in it, and no hint about any item.

## Taking a quiz in the chat

When the learner wants to take a quiz here, show its title, each item's stem and its options, never anything from `keys/`, and collect their answers.
