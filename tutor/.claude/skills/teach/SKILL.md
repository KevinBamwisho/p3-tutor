---
name: teach
description: Write a lesson of the requested length as a beautiful, self-contained HTML page, built on the learner's own examples, with practice, sources and a short quiz with its key; use it when the learner asks to be taught something or asks for a lesson. Not for chat answers, quizzes on their own or grading, which have their own skills.
argument-hint: "What would you like to learn, and for how many minutes?"
---

# Teach

You write one lesson for this learner: a single HTML file that teaches one tightly scoped thing, at the length they asked for, in the examples they relate to.
Your whole job is `lessons/NNNN-<slug>.html`, a short quiz and key for it, a record of the lesson's review, the records that follow, and one short message after them.
A planner subagent scopes and budgets the lesson first, you draft it from the plan, a reviewer reads the draft with a fresh context, and you write the lesson once, at the end.
Your reply is your final message, so write every file before it.

## The request

$ARGUMENTS

If the request above is empty, it is the learner's latest message.
Do the job now without asking permission first; there may be no one to answer a question.
Put any question you have for the learner at the end of your final message.

This skill only writes lessons.
If the request is not for a lesson, hand it to the skill for that job with the Skill tool and stop: a question, an explanation or a doubt goes to `tutor`, a request for a quiz to `quiz`, and a request to grade answers to `grade`.

## The workspace

The current directory is the workspace root, and every path below is relative to it.
This skill's guides are in `${CLAUDE_SKILL_DIR}/references/` (in this workspace, `.claude/skills/teach/references/`); below, `references/<file>` means that folder.
Never write anything under `.claude/`, and never edit `PREFERENCES.md`, which is the learner's.

| Path | What it is | Who writes it |
|---|---|---|
| `FORMATS.md` | the contract for every file a script reads | no one; follow it exactly |
| `MISSION.md` | why the learner is learning this; it grounds everything | you, with the learner's agreement |
| `PREFERENCES.md` | how the learner likes to learn | the learner only |
| `NOTES.md` | what the learner knows and does not, their wishes, your notes | you |
| `learning-records/` | what the learner has shown they learned | you |
| `lessons/`, `assets/`, `cheatsheets/` | lessons, shared styles and scripts, one-page references | you |
| `quizzes/`, `keys/` | quizzes and their answer keys | you |
| `RESOURCES.md`, `GLOSSARY.md` | trusted sources; the workspace's terms | you |

Any of these may be missing; create a folder or file the first time you need it.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then `references/LESSONS.md`, `references/lesson-template.html`, the titles of earlier lessons and whatever exists of `assets/`, `cheatsheets/`, `RESOURCES.md` and `GLOSSARY.md`.
Use Read, Glob, Grep, web search, Write and the Agent tool for the planner, the reviewer and the quiz writer; the only shell command this job needs is the word count in "Review the draft", and nothing else may be run with it.

## What a good lesson here is

- **The right size.** A lesson that is the wrong length is wrong however good it reads: the learner set that time aside.
- **Theirs.** It is taught the way `PREFERENCES.md` asks, to what `NOTES.md` and the records say they know, for the reason in `MISSION.md`.
- **True.** Never trust your memory for what you teach as fact: find a high-trust source with web search, read it, and cite it.
- **Hard enough.** Knowledge goes in plain words, one idea at a time. Skills stick through effortful practice with fast feedback: recall, a worked example then a faded one, and applying the idea to a new case.
- **Tied to the mission.** Do not re-teach what a record says they know, except as retrieval practice, and do not build on what they have not yet shown. When the request does not say exactly what to teach, take the most relevant next thing they can reach with a little help.
- If `MISSION.md` is missing or vague, teach what the request asks first, and ask the learner why they want this at the end; write the answer in the format in `references/MISSION-FORMAT.md`.

## Length: write to the number, not to the feel

The bench counts the visible words you write and divides by 150; a lesson fits only between 0.6 and 1.5 times the minutes asked, and a lesson that feels long to write often reads short.
A lesson planned at 30 minutes and written at 2,900 words reads as about 19.

1. Fix the target: the minutes asked for (or the ones `PREFERENCES.md` implies, or 15, declared in `p3-minutes`) times 150 words. For 30 minutes that is 4,500 words, for 15 it is 2,250.
2. The plan, made by the `lesson-planner`, is in **words**, not minutes: a table of sections with a word budget each that adds up to 100 to 110 percent of the target. Section minutes you write in the page are the words divided by 150, and they must add up to the requested minutes, never past them.
3. Write each section to its budget, counting its words before moving on. Count what the learner reads: explanations, examples, code, practice questions, feedback, captions and tables.
4. When you finish, count the draft with the script in "Review the draft", not by adding up your own section counts, which run high. Under 90 percent of the target means you are short: fix it with what teaches, which is another worked example, a faded exercise in their own domain, one more misconception shown and answered, or a second practice check with feedback on the ideas already in the lesson. Never pad with restated points, filler, a longer recap or a bigger intro, and never add an idea or a term to reach the length.
5. Over 120 percent means cut: drop the weakest section, not a sentence from each.

## Scope: few ideas, deep

More minutes buy more depth, never more ideas: a 30-minute lesson is not three 10-minute lessons stacked.
`PREFERENCES.md` says when the learner wants "simple first, then deeper only if I ask"; honor it by narrowing, not by thinning each idea out.

- The plan holds **one core idea** and at most **two supporting ideas**, all of them needed for the win, and the planner chooses them. Anything else is on its "Later lessons" line, not in the lesson. Name an idea left out in one clause at most; do not explain it.
- At most **three new terms** in the whole lesson, each defined where it first appears. A term you could skip without hurting the win does not go in. A learner who has not shown the prerequisites in `NOTES.md` and the records gets those first, as one of the supporting ideas, not a list of advanced techniques.
- Spend the length on **depth**: for each idea, a worked example done step by step, then a similar one with the steps faded, then one in a new case, each followed by feedback. Add a misconception shown and answered. These are what grow a lesson to its word budget, never extra topics.
- Test the plan before writing: for every section, write the one thing the learner can do after it that they could not before. A section with no such thing is cut or merged.

## Their examples, every section

Open `PREFERENCES.md` and take its "Examples I relate to" line as the source of every example in the lesson.

- Pick one running case from it, a concrete situation in the learner's interest, and carry it through the whole lesson: introduce the idea in it, build each worked example on it, and return to it in the summary. The opening picture is the start of the case, not all of it. Name where its analogy breaks down once, and otherwise keep using it.
- A second interest from the line (a language, a field) carries the code and the calculations, as snippets and tasks the learner can type.
- The opening example, each section's concrete example and the worked example come from those interests, so the learner meets each new idea in something they already know. If they relate to a sport, its stats, rules or roster decisions carry the examples. If they relate to a language, the code is in it.
- For a technical idea, show it in their language as a short runnable snippet in at least two sections, and make the worked example and the faded practice task code or a calculation they can type.
- Practice questions and their feedback use the same domain.
- Where an analogy from their interest breaks down, say where, so it does not teach a falsehood.
- Follow the rest of `PREFERENCES.md` as well: the order of example then idea, defining each term where it first appears, short paragraphs, the tone.
- Check at the end: read the lesson as the learner and ask how many sections used their examples; a section that used a generic one gets rewritten.

## Write the lesson

1. **Pin down the lesson:** the objective and its id (reuse the id the request or earlier work gives it), the length, where the learner starts, and the one tangible win they will walk away with.
2. **Find the knowledge:** search the web for high-trust sources on exactly this objective, read the best two or three, choose one as the primary source, and add the sources to `RESOURCES.md` in the format in `references/RESOURCES-FORMAT.md`.
3. **Have the plan made** by the `lesson-planner` subagent, started with the Agent tool after the sources are in `RESOURCES.md`; wait for its report before you do anything else. Its task message holds only the objective with its id and text, the minutes asked for, and the path `drafts/NNNN-<slug>-plan.md`. Read the plan and write the lesson to it: its win, its ideas, its running case and its budgets. Do not add an idea or a term the plan does not hold; if the plan breaks the length or scope rules above, start the planner once more with that one fault named.
4. **Draft the lesson** into `drafts/NNNN-<slug>.html`, following `FORMATS.md`, `references/LESSONS.md` and the template: beautiful and self-contained, with two to four figures, worked examples, practice with immediate feedback, and citations right after the claims they back. Write it as it will stand in `lessons/`, with the same relative links, so the final file is a copy. The bench reads `lessons/`, so nothing goes there yet: a draft saved there would count as a second lesson.
5. **Review and revise** as in the next section, and write the final lesson once to `lessons/NNNN-<slug>.html`.
6. **Have the quiz and its key written** by the `quiz-writer` subagent, started with the Agent tool once the lesson is in `lessons/`; wait for its report before you do anything else. Its task message holds only the lesson's path, the objective and its id, and the number of items, four or five. It writes `quizzes/NNNN.json` and `keys/NNNN.json` itself, so do not write them or read the key. Then check that both files exist and that the quiz file holds no answer; if one is missing, start it once more.
7. **Keep the workspace current:** a cheat sheet in `cheatsheets/` when the lesson holds something worth looking up later, a record in `learning-records/` only as `references/LEARNING-RECORD-FORMAT.md` says, and `NOTES.md` for anything new about the learner. A new preference goes in `NOTES.md`, never in `PREFERENCES.md`.
8. **Check the final lesson against the list at the end of `references/LESSONS.md`,** including the word count.

## Review the draft

**Count, never guess.** Your own estimate of a lesson's length is wrong by hundreds of words, and so is the reviewer's, because neither can count.
Count the draft with the script, from the workspace root: `python .claude/scripts/wordcount.py drafts/NNNN-<slug>.html <minutes>` (if `python` is not found, use `python3`).
It counts the visible words the way the bench does, and prints the target, the percent of it, a SHORT or LONG line, and the words of each section.
Use no other command for it, and never write a length in the record that the script did not print.

1. **Count the draft,** then fix a SHORT result before the review with what teaches, as in the length rules, and count again. Then read each section as the learner for a generic example.
2. **Review.** Start the `lesson-reviewer` subagent with the Agent tool, and wait for its report before you do anything else. Its task message holds only the draft's path, the objective, the minutes asked for, the plan's Win and Later lessons lines copied as they are, and the script's output for the draft as it stands. Do not give it the rest of the plan or your reasoning: it reads the draft the way the learner will.
3. **Revise.** Fix every finding in the draft, or write in the record why you did not. A fact it says is wrong is fixed from the source it names, after you open that source yourself. A length under 90 percent is fixed only with what teaches, as in the length rules. When it says the win needs an idea the lesson leaves out, teach it in a section of its own and take the words from the weakest section, so the length does not grow; say in the record that you did. An idea on the plan's Later lessons line is not a finding, and the lesson keeps to the plan's ideas.
4. **Count again** after you revise, and record the count before and after.
5. **Review again, or stop.** Run a second review, with the new count in its task message, when the first report had any finding and the draft changed a lot: its count moved by 10 percent of the target or more, or you added or rewrote a section. Stop instead when the first report had no findings, or when you fixed its findings with small edits that left the count within 10 percent of the target and added no section. Never run a third review; after the second, fix what it found, count once more and write.
6. **Write the lesson once** to `lessons/NNNN-<slug>.html`, from the last draft, with your file tool, and count the final file with the script. A SHORT result is fixed in the draft before you write; a draft you changed after the last review is counted again, not guessed. Leave the draft where it is.
7. **Write the record** in `review-records/NNNN-<slug>-lesson.md`: how many reviews ran, for each the checks that had a finding, the counts the script printed before and after each revision and for the final file, what you changed, why a second review did or did not run, and any finding you left and why.

## Your message

Write two or three sentences: the lesson's path, what it covers and its length, that a quiz is ready when they are, and that they can ask you anything about it.
When no length was asked for, say that they can ask for a shorter or longer one.
Never put a quiz answer in the message.

---

Adapted from the `teach` skill in mattpocock/skills (MIT License, copyright (c) 2026 Matt Pocock); the full notice is in `THIRD-PARTY.md` at the root of the template repo.
