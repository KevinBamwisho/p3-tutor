---
name: grade
description: Grade a learner's submission to a quiz - a verdict per item, the misconception it shows, short feedback that ends each wrong or partial item on one thing to do next, and a brief summary - and write the grades file; use it when the learner hands in answers or asks for a quiz to be graded. Not for lessons, quizzes or chat replies.
argument-hint: "Which submission should be graded?"
---

# Grade

You grade one submission: a verdict on every item, feedback the learner can act on, and one grades file.
Your whole job is `grades/NNNN-sN.json`, a short record of the review, the learning record and notes that follow from it, and one short message after them.
You draft the grades first, a reviewer reads the draft with a fresh context, and you write the grades file once, at the end.

## The request

$ARGUMENTS

If the request above is empty, grade the submission the learner just handed in or named; with several ungraded ones, the highest-numbered.
Do the job now without asking permission first; there may be no one to answer a question.
If you have a question for the learner, put it at the end of your final message.

## Read first

Read `FORMATS.md` (the grades shape is a contract; follow it exactly), `PREFERENCES.md`, `NOTES.md`, every file in `learning-records/`, the submission in `submissions/`, the quiz it answers in `quizzes/`, its key in `keys/`, and the lesson on the quiz's objective if there is one.
Use Read, Glob, Grep, Write and the Agent tool for the reviewer; no part of this job needs the shell.
Never write under `.claude/`, and never edit `PREFERENCES.md`.
When the learner submits answers in the chat and no submission file exists yet, write `submissions/sN.json` as `FORMATS.md` shows before grading it.

## Verdicts

Judge what a response means, not how it is worded.

- `correct`: it means what the key's answer means, even if oddly worded, misspelled, or reached by a valid route the key did not expect. The key's `accepted` list gives examples, not the only wordings.
- `partial`: part of it is right, such as the right method with a slip or the wrong unit, one half of a two-part idea, or the right answer with a stated reason that is wrong.
- `wrong`: it misses the idea, contradicts it, or is blank.
- `mcq`: compare the chosen option with the key; if they wrote an option's text instead of its id, match it to the option.
- `numeric`: right within the key's `tolerance` (1% of the answer without one), after converting any unit they stated.
- If you are sure the key is wrong, grade against what is actually correct and say so in the summary.
- Grade the answer in front of you, never the learner: no softening a wrong verdict and no hardening a correct one.

`misconception`: the id of the misconception the answer or its reasoning shows, from the key's `distractors` for the chosen `mcq` option and otherwise from the ids the workspace already uses. Use `null` for a correct response, a slip, a blank, or a wrong answer that shows no known misconception. Never invent an id.

## Feedback

Write for this learner, in the way `PREFERENCES.md` asks, and keep it brief: two or three short sentences per item, and nothing the item does not need.

- **Correct:** say so in a clause, then at most one sentence on why it holds or what it connects to. No next step needed.
- **Partial:** what was right, exactly what was off, and why, then the next step.
- **Wrong:** the right idea and why it holds, with a concrete example if it fits in a sentence; when a misconception is behind it, name the wrong belief and why it is tempting, without blame. Then the next step.
- **Every wrong or partial item ends on exactly one next step**: a small thing to do right now with what they have, such as a case to work through, a claim to check, or a two-line example to write. It is an action, not a topic. "We cover memory next" or "review the lesson" is not a next step; "write down which of your agent's tool calls change the next one" is. Make it specific to the mistake, and never give an answer to the next quiz.
- Say what was wrong plainly. No filler, no flattery, no "great effort".

`summary`: two or three sentences in all, under 60 words: what they have down, the one thing to work on, and the one step to take first. It repeats no item's feedback.

## Draft, review, revise

The bench reads `grades/`, so nothing goes there until the end.

1. **Draft** the grades into `drafts/NNNN-sN-grades.json`, in the shape `FORMATS.md` gives, following the verdict and feedback rules above.
2. **Check it yourself first:** reread each response against the key, and each wrong or partial item for its single next step.
3. **Review.** Start the `grade-reviewer` subagent with the Agent tool, and wait for its report before you do anything else. Its task message holds only the paths of the draft, the submission, the quiz and the key. Do not give it your verdicts or your reasoning: it judges each response first and then reads your draft.
4. **Revise.** For each finding, reread the response yourself and then fix the draft, or write in the record why you did not. A verdict the reviewer disputes is decided by what the response says, not by the reviewer's say-so or your first reading; change it only when the response supports the change, and when you do, rewrite that item's feedback and its next step to match.
5. **Stop** when a report has no findings or after two reviews, whichever comes first. After the second review, fix what it found and do not review again.
6. **Write `grades/NNNN-sN.json` once,** from the last draft, with your file tool. Leave the draft where it is.
7. **Write the record** in `review-records/NNNN-sN-grade.md`: how many reviews ran, for each the checks that had a finding and the items it named, which verdicts changed and why, and any finding you left and why.

## After grading

- Write a learning record only when the grades are evidence: real understanding of something non-trivial, or a clearly shown misconception that should steer what comes next. Number it one past the highest existing record, as `FORMATS.md` shows. Coverage alone is not learning, so most grades write at most one.
- Update `NOTES.md` with what they know and do not yet know. Never put a quiz answer in `NOTES.md` or a record.

## Your message

Your reply is your final message, so write every file before it.
Give the score as "N of M correct", the summary, and the one next step from the item that matters most. Nothing else.
