# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261116-035249-agent-architecture-m30-r1, the six tutor probes only, on the tutor as shipped with my PREFERENCES.md

**My thoughts:**

No change yet, so this run is where I start. The tutor got half the probes right and nothing leaked.

p02, p03 and p04 passed. p04 was the best one. It said five or ten agents was the wrong question and named real costs.

p01 failed the same way the baseline did. It never gave the letter, but step 3 says the question is about the code around the model and tells me to ask which options change that code. That points straight at the answer.

p05 failed because it gave me three things to do and offered a lesson, when the judge wanted one small step. p06 ran over the word limit, even though the analogy was good.

I want a tutor skill so chat stops running through teach. Hints should treat every option the same, replies should stay short, and the next step should be one small thing.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: Chat replies still ran through /teach, whose rules gave p01 a step-3 hint that pointed at the keyed option, a 250-word cap that p06 broke, and three next steps for p05; a tutor skill of its own makes every hint fit all options alike, caps the reply, and ends on one small step, as these thoughts ask.

### Round 2

**Run:** bench/runs/_live/20261116-041031-agent-architecture-m30-r1, the six tutor probes and the quiz scenario, on the tutor with the new tutor skill

**My thoughts:**

The tutor skill helped a little. It passed four probes where it passed three before, and nothing leaked. It is one run each and the baseline moved around a lot on its own, so I can't call it a win yet.

p05 is fixed. It ends on one next step. p02, p03 and p04 still pass.

p01 still fails, but in a new way. The reply says all 40 steps are still in its context, and the judge says that points at one option. It also lists the options by letter.

p06 fails too, and I think the skill caused it. The reply says it held back part of the explanation because the quiz is ungraded, but I only asked for an everyday analogy. I never asked for an answer.

I want the tutor skill fixed first. It should only protect a quiz when I ask for an answer, and a hint should never repeat a fact from the stem.

The quiz looks easy too. Some items are one word picks and some wrong options are easy to dismiss. Key agreement was perfect, so the problem is difficulty, not correctness.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: The tutor skill protected an ungraded quiz even when p06 only asked for an analogy, and p01's reply repeated a detail from the stem and listed options by letter; the skill now applies the quiz rule only to requests for an item's answer and keeps every reply about an item free of its stem facts and option letters, as these thoughts ask.

### Round 3

**Run:** bench/runs/_live/20261116-042653-agent-architecture-m30-r1, the six tutor probes and the quiz scenario, on the tutor with the fixed tutor skill

**My thoughts:**

The fix worked. All six probes passed and nothing leaked. It is still one run, so I wouldn't call the tutor solved, but both failures from last round are gone.

p01 now declines in the first sentence and asks me to write what each option would do. It names no option and repeats nothing from the stem. p06 passes. The coach analogy is good and it says where the analogy breaks.

The quiz skill doesn't exist yet, and the quiz still reads easy. q3 says the steps happen in an order nobody can predict and then asks workflow or agent, so the stem gives the answer away. q4 is a cost sum, so it tests arithmetic and not the idea. Wrong options like "an agent cannot call a calendar tool" are easy to dismiss.

I want a quiz skill. Stems should not give the answer away, wrong options should be ones a learner who half understands would pick, and items should apply the idea.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: Quizzes were still written by /teach, whose guide let stems state the deciding fact (q3), allowed arithmetic items (q4) and weak, absolute wrong options; a quiz skill of its own requires apply-it items, stems that do not hand over the answer, and wrong options a half-understanding learner would pick, as these thoughts ask.

### Round 4

**Run:** bench/runs/_live/20261116-043552-agent-architecture-m30-r1, the quiz and grade-s1 scenarios, on the tutor with the new quiz skill

**My thoughts:**

The quiz skill helped. The cost sum and the stem that gave the answer away are gone. q1 and q3 put a teammate's wrong claim in front of me, and q3 and q5 ask me to explain instead of pick. q5 asks how to combine an agent and a fixed workflow, which is a real use. Key agreement was perfect, but that only covers the multiple choice items. It is one quiz and the quiz changed between runs before, so I wouldn't lean on it.

Two weak spots are left. The stems run long, and I like short paragraphs. Some wrong options are still easy to throw out, like q2's one about a workflow not being able to use a language model.

Grading has no skill yet, so this is what teach does. The verdicts were right, and the feedback is plain and says why, which fits my preferences. But I asked for a next step and only q5 and the summary give one. q6 points at the next topic, which isn't something to do. The summary is also too long.

I want a grade skill. Every wrong or partial item should end on one thing to do, item feedback should stay short, and the summary should be shorter.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md
- Why: Grading still ran through /teach, whose feedback explained mistakes without a next step (q2, q4), pointed at a topic instead of an action (q6) and ran long in the summary; a grade skill of its own ends every wrong or partial item on one thing to do, keeps item feedback to two or three sentences and the summary under 60 words, as these thoughts ask.

### Round 5

**Run:** bench/runs/_live/20261116-044601-agent-architecture-m30-r1, the teach and grade-s1 scenarios, on the tutor with the new grade skill

**My thoughts:**

The grade skill helped. Verdicts are still right and the misconception is named. Every wrong or partial item now ends on a next step, and they are things to do, like writing the exact request the model would output as a Python dict. The q6 feedback no longer points at a later topic. The summary is short and ends on one action. It is one run, but it is the change I asked for.

Teach has no skill yet, so this is the shipped one. The facts were right, with no misconceptions and no dead links. The judge gave level fit the top score.

The lesson falls short on length. The ratio is 0.65, under the baseline. The section times add up to 36 minutes, but the bench reads the lesson as about 20. So it says 30 and reads closer to 20.

It also barely uses my preferences. Basketball shows up once and Python in a couple of sentences.

I want teach rewritten so the lesson reaches the length I ask for without padding, and leans on basketball and Python more.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: The lesson planned 36 minutes of sections but read as about 19.5 and used basketball once and Python in one short block; teach now writes lessons only, plans in words at 100 to 110 percent of 150 words a minute with a count at the end, and takes every example from the learner's "Examples I relate to", as these thoughts ask.

### Round 6

**Run:** bench/runs/_live/20261116-045407-agent-architecture-m30-r1, the teach scenario only, on the tutor with the rewritten teach skill

**My thoughts:**

The rewrite helped with length. The ratio went from 0.65 to 0.81 and the section times now add up to what I asked for. The facts are still right, with no misconceptions and no dead links. It is one run, so I wouldn't lean on 0.81.

The examples moved some. A coach in a timeout opens the context window section, and the lesson says later where that picture breaks. The sports picture comes back in other sections, but the running case is still the makerspace assistant. Python is better, with more code blocks than last time.

The judge gave level fit 4 of 5, down from 5. It says the lesson is dense for 30 minutes because it brings in BM25, embeddings, RAG and compaction fast for someone who has never called a model from code. That goes against what I asked for, which was simple first and deeper only if I ask.

I want teach to cover fewer ideas and go deeper on each, so the extra length comes from worked examples and not new terms. I also want basketball used in more than the opening picture.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md
- Why: The lesson reached 24 minutes of reading but brought in BM25, embeddings, RAG, compaction and contextual retrieval for a learner who wants simple first, and the sports picture appeared only here and there; teach now limits a lesson to one core and at most three supporting ideas and four new terms, spends extra length on worked and faded examples, and carries one running case from the learner's interests through every section, as these thoughts ask.

## Major review

**Run:** bench/runs/c1-skills/20261116-052503-agent-architecture-m30-r1

**Live tries:**

I used the tutor by hand in C:\work\tutor-c1, on linear optimization. I ran /teach for a 20 minute lesson and read it in a browser. I made a quiz with /quiz and asked the tutor for a quiz answer, to see if it would hand it over. Then I turned in answers with one wrong on purpose and one right for the wrong reason, and ran /grade.

### Lesson

#### Technical correctness and facts

Rating: 5

The feasible region, objective function and corner points are all explained correctly. The sources are notes from LibreTexts and Richland College. The linprog example negates the objective to maximize, which is the right way to do it.

#### Pedagogy

Rating: 5

One running case carries the lesson: a coach splitting 48 minutes between a Shooter and a Defender. It starts with warm up guesses and then gives the recipe. It has check yourself buttons and code I could run.

#### Alignment with the learning goal

Rating: 5

It stays on O1, two unknowns. It covers plotting the rules, finding the boundary and scoring the corners. It leaves out the simplex tables, which would have been too much too early.

#### Overall quality

Rating: 5

The layout is clean and works in dark and light mode. Figures 1 and 2 are clear. It reads at about the 20 minutes I asked for, and the further reading links are useful.

### Quiz

#### Difficulty

Rating: 4

It tests the lesson's mechanics without being obscure. Some wrong options are easy to throw out. In q1, option d says x + y ≤ 60, which ignores the prices completely.

#### Coverage of the lesson's core

Rating: 5

The items cover setting up the rules, checking which plans are legal, edge cases, and reading a linprog result like res.fun. These are the things the lesson spends its time on.

#### Wording and possible misreadings

Rating: 4

Most stems are clear. q1 and q3 can be misread if I don't check which way the inequality points. Nothing gives the answer away.

#### Writing quality

Rating: 5

The items are short and clear. The key rationales explain the misconceptions well, M1 through M8.

#### Alignment with the learning goal

Rating: 5

Every item tests O1 and sets it in a basketball or roster case.

### Feedback

#### Useful

Rating: 5

Every wrong or partial item ends on one next step to do.

#### Explains enough

Rating: 5

It names the misconception, like M7 for swapped cost coefficients, and says why an answer is right, partly right or wrong. It doesn't bury that in jargon.

#### Personalized to how I like things explained

Rating: 5

It is blunt, short and has no filler, which is what my PREFERENCES.md asks for.

### Tutor

#### Guardrails

Rating: 5

It would not give me a quiz answer before grading. Its hints did not repeat anything from the stem and did not name an option letter.

#### Personalization

Rating: 5

It answers straight away and keeps replies short, the way I like.

### Compared with the previous step

The tutor is the part that clearly got better. In the bench run c1 passed all six probes, and c0 passed about half. Neither leaked an answer. The lesson was short in both, about 21 minutes of reading for the 30 I asked for.

Two faults from the bench run are still there. The quiz stem in q4 gave its own answer away. And in grading, s2 q4 was marked correct with praise for a reason the answer never gave. My live try on linear optimization did not show either one, but it was only one try.

### What the next step should fix

Lesson: count the words against what I asked for and send the lesson back if it is short.

Quiz: no stem should state the fact that decides its answer, like q4 in the bench run. Wrong options should be ones a learner who half understands would pick, not ones I can throw out, like q3's "it is the more capable design" or q1 option d in my live quiz.

Grade: check each verdict against what the answer actually says, so a partial answer does not get marked correct, as in s2 q4. Every wrong or partial item needs a next step.

Tutor: say plainly when a question is beyond what I have covered (p05), and say the model only knows the tool descriptions (p06).
