# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261116-052503-agent-architecture-m30-r1, the full run of the tutor as c1-skills left it, nothing in tutor/ changed since the snapshot

**My thoughts:**

There is no reviewer yet, so this is the quiz without one, and it is the starting point for the quiz reviewer. The standalone quiz has six items, four multiple choice and two short. Key agreement was 1.00 with no ambiguous items and no wrong keys, but the solvers only check the multiple choice items, so the short ones had no check at all.

Two faults got through. The q4 stem says "which check comes next depends on what the previous one shows", and the key says an agent because the next step depends on what each result shows, so the stem gives the answer away. That is the same fault I flagged in Round 3 of c1-skills, so the quiz skill did not stop it. Some wrong options are also easy to throw out, like q3's "it is the more capable design, and a booking is worth the best one available".

I want a quiz reviewer with a fresh context. It should check that no stem states the fact that decides its answer, that each wrong option is one a half understanding learner would pick, and that every short item has one defensible answer. It should check coverage against the lesson when there is one, and against the objective and my learner files when there is not. The quiz skill should draft into a folder of its own, fix what the reviewer finds, and stop after two passes or when nothing is left to fix.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: The standalone quiz had a q4 stem that states what decides its answer, wrong options that are easy to throw out and short items nobody checked; a quiz-reviewer with a fresh context checks those and coverage against the lesson, or the objective and your learner files when there is none, and the quiz skill now drafts into drafts/, revises, stops after two reviews or none left, and writes the final files and a review-records/ note once.

### Round 2

**Run:** bench/runs/_live/20261116-182434-agent-architecture-m30-r1, the quiz and grade-s1 scenarios, on the tutor with the new quiz reviewer

**My thoughts:**

The quiz reviewer works the way I asked. The quiz skill started it twice, wrote the final files after the second report, and left a record in review-records/. It did not run a third time. Key agreement is 1.00 with no ambiguous items and no wrong keys, the same as before, so those checks cannot tell this quiz from the one without a reviewer.

Stems still give things away. q3 says all 200 booking requests made the same three tool calls in the same order, with only the machine and time changing, and the answer is a workflow because the steps never change. q2 says "the model called check_calendar", which already rules out the options that say the program picked the step. q1 opens by saying control flow is which step runs next and who decides it, and its correct option says the model never chooses what the bot does next. The record says the skill kept that option on purpose. It also says q1 was reworded to avoid saying who runs the steps, but the stem still says who decides it. So the reviewer helped, but it did not stop the fault I flagged in Round 1.

The quiz uses my basketball example in q1, which is good. It also costs more. The quiz took 3.3 minutes and $0.51 at list price against 0.9 minutes and $0.18 in the c1 full run, about 2.8 times the price for the same agreement.

The grade-s1 session came out fine. Verdict agreement is 1.00, misconception hit is 1.00, and every wrong or partial item ends on a Next step. That does not help the grade fault from c1, because it was on s2 q4, which this run does not include. I still want a grade reviewer. A verdict is the thing I would act on, and a fresh reader can check each one against what the answer says. It should also check that every wrong or partial item ends on one Next step and that the feedback is written the way my PREFERENCES.md asks. The grade skill should draft into its own folder, fix what the reviewer finds, and stop after two passes.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: A verdict is what you act on, and the c1 grade of s2 q4 was marked correct with praise for a reason the answer did not give; a grade-reviewer with a fresh context judges each response itself before it reads the draft, then checks each verdict, the praise, the misconception ids, that every wrong or partial item ends on one Next step, and the feedback against your PREFERENCES.md, and the grade skill now drafts into drafts/, revises, stops after two reviews or none left, and writes grades/ and a review-records/ note once.

### Round 3

**Run:** bench/runs/_live/20261116-183259-agent-architecture-m30-r1, the teach and grade-s2 scenarios, on the tutor with the new grade reviewer

**My thoughts:**

The grade reviewer caught the fault it was built for. On s2 the skill drafted q4 as correct again. The reviewer called it partial in both reviews, because the answer says the model "runs" each tool. The skill first kept correct and called it a wording slip, and only changed it to partial with M4 after the second review. The final feedback says the 4 is right, the reason is off, and ends on one Next step. Verdict agreement is 1.00 and misconception hit is 1.00, against 0.92 and 0.80 in the c1 full run. Every wrong or partial item (q3, q4, q6) ends on a Next step, and the summary is 46 words. One run does not say it is fixed, but this is the item the reviewer was for, and the skill nearly argued past it. The grade session took 1.5 minutes and $0.33 at list price. grade-s1 without a reviewer took 0.4 minutes and $0.14 in the last run, a different submission, so that is only a rough comparison.

The lesson has no reviewer yet. It is 3,355 words, a length ratio of 0.75, so about 22 minutes of reading for the 30 I asked for. That is under the 90 percent line I wrote down after c1. The judge scored facts at 0.83, because it says the lesson never states how to shrink a context that grows too big, and the summary pushes that to a next lesson. The judge also gave level fit 5 and found no misconceptions, and no link is dead. The lesson opens with a recall question, uses the coach whiteboard picture in its first section, and its summary asks me to explain it in my own words. The word coach shows up 19 times, so I want to see whether the later sections use it or just repeat it.

I want a lesson reviewer with a fresh context. One reviewer with four sections is cheaper than four reviewers, and the sections match my four ratings: facts, pedagogy, alignment, and overall. It should check the length against the minutes asked and send back a lesson under 90 percent. It should check that every idea the objective names is in the lesson. It should check the facts and the sources, which means it can search the web. It should check the examples come from my preferences. The teach skill should draft into its own folder, fix what the reviewer finds, and stop after two passes. I know this makes teach much slower and more expensive, and I will look at the cost in the full run.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The lesson read 22 minutes for the 30 asked, left out how to shrink a context that grows too big, and repeated the coach picture more than it used it; one lesson-reviewer with four sections (facts and sources, pedagogy, alignment with the goal, overall and length) estimates the words section by section against 4,500 and sends back a lesson under 90 percent, checks every idea the objective names, checks the facts against sources it opens, and checks each section's example against your PREFERENCES.md, and the teach skill now drafts into drafts/, revises, stops after two reviews or none left, and writes lessons/ and a review-records/ note once.

### Round 4

**Run:** bench/runs/_live/20261116-191423-agent-architecture-m30-r1, the teach scenario only, on the tutor with the new lesson reviewer

**My thoughts:**

The lesson reviewer ran, but only once. The skill wrote the lesson and stopped, even though the first report had findings on eight checks. The record says no second review was run. It also says about 950 words were added after that report, and nobody read them again.

Length is the problem that keeps coming back. The reviewer estimated 3,600 words, 80 percent of 4,500, before the changes. The skill's record says about 4,500 after them, "not measured by script". p3 counted 3,667 words, a length ratio of 0.81, so about 24 minutes of reading for the 30 I asked for, and still under the 90 percent line. The skill tried to count the words itself and the count was blocked by permissions, and the reviewer has no shell, so neither one can really count.

The judge scored facts at 0.83 again, with level fit 5, no misconceptions and no dead links. It says the lesson only mentions summarizing as a later topic, which is the same gap as Round 3. The reviewer had no finding on the objective check, so it did not catch it.

The cost is real. This one session took 6.0 minutes and $1.13 at list price, against 3.4 minutes and $0.67 for teach in the Round 3 run. That is about 1.7 times with one review, and a second review would add more.

I want the length to be measured, not guessed. The skill should be able to count the words of its draft, so it knows when it is under 90 percent, and it should run the second review when the first report had findings and the draft changed a lot. I am leaving the missing summarizing idea for a later round.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/scripts/wordcount.py, tutor/.claude/settings.json
- Why: The skill and the reviewer both guessed the lesson's length and were 800 words off, and the skill stopped after one review although the first report had findings on eight checks and it added about 950 words; the teach skill now counts its draft with a script that gives the bench's word count (an allow rule lets it run only that script), hands the count to the reviewer, and runs a second review when the first report had findings and the count moved by 10 percent of the target or a section was added or rewritten.

## Major review

**Run:** bench/runs/c2-review/20261116-194411-agent-architecture-m30-r1

**Live tries:**

None (optional at this step).

### Lesson

#### Technical correctness and facts

Rating: 5

The explanations and code blocks look right. The token math in #s2 ("Call 1 input: 620... Total input: 8,720") adds up, and the Python examples for pathlib.Path (#s3) and set intersection retrieval scoring (#s4) look correct.

#### Pedagogy

Rating: 4

The courtside stats assistant carries through every section, and basketball examples come before terms like context window (#s1) and retrieval (#s4). The faded worked examples and "Check yourself" buttons give good practice. It still feels dense, because it packs in too many supporting ideas at once.

#### Alignment with the learning goal

Rating: 5

Every section serves Objective O3, the three placement choices: context window, saved notes and retrieval. The practice sections (#practice and #practice2) tie those back to the makerspace assistant mission.

#### Overall quality

Rating: 4

The layout, SVG figures and interactive checks make it easy to read and test myself. It would be stronger with fewer supporting ideas and shorter paragraphs.

### Quiz

#### Difficulty

Rating: 4

The difficulty fits. Items like q1 (classifying a three line Python script) and q4 (an enclosure request that needs several lookups) test whether I understand control flow, not just definitions.

#### Coverage of the lesson's core

Rating: 4

The six items cover fixed workflows (q1, q3, q6) against model steered agents (q2, q4), plus the cost tradeoff (q5). They hit the main ideas of Objective O4 and not trivial side details.

#### Wording and possible misreadings

Rating: 3

Most items read clearly, but q5 gives its answer away. The stem lists the steps, "(check the calendar, write the booking, send the confirmation)", which hands over why a fixed workflow is better before it asks for the cost of making it an agent.

#### Writing quality

Rating: 4

The stems use concrete scenarios, like an NBA game recap bot (q3) and the makerspace assistant (q1, q4). The options are short. A few stems, like q4, run long for one paragraph.

#### Alignment with the learning goal

Rating: 4

Every item is tagged to Objective O4 and applies the workflow versus agent choice to the makerspace mission and basketball examples.

### Feedback

#### Useful

Rating: 4

Every wrong or partial item ends on one concrete thing to do. s2 q3 tells me to write one line of Python that stops a while loop after 10 passes, and s1 q4 asks me to list the inputs in a trace of the laser cutter question and count them.

#### Explains enough

Rating: 4

The feedback separates what I got right from what was wrong without burying me in text. In s2 q6 it says the model gets the whole tool description, not only the name, and in s1 q2 it says the program runs the tool, not the model.

#### Personalized to how I like things explained

Rating: 3

The tone is direct and skips filler, which matches my preferences, and s2 q3 uses Python. But the feedback leans on the makerspace assistant and has no basketball examples.

### Compared with the previous step

The reviewers helped some. s2 q4, the grading miss from c1, is now marked partial because the answer says the model runs the tools itself. Grading still ends every wrong or partial item on a next step. One review was not enough to catch every stem that gives its answer away, like q5 in the quiz. The lesson is still dense, and a reviewer on one teach skill did not fix that.

### What the next step should fix

The next step, c3 split, should break up the teach skill so the lesson stays focused. The current one kept more than three supporting ideas even after the reviewer flagged it. It should also tighten quiz writing so stems do not give the answer away, like q5 listing "check the calendar, write the booking, send the confirmation". Last, watch the cost. Teach went from $0.77 in c1 to $1.58 here, so consider whether the quiz and grade skills need more than one review pass.
