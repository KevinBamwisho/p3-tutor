# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** `bench/runs/_live/20261122-211135-agent-architecture-m30-r1`

**My thoughts:**

My main issue is the quiz, especially q3. Several wrong options are easy to rule out, so a student could get it right without understanding workflows versus agents. Make the wrong options more believable. The lesson is on length, so I wouldn't shorten it.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The quiz's q3 had wrong options that could be ruled out without understanding workflows versus agents; a quiz-writer with a fresh context now writes the lesson's quiz, building each wrong option from a named misconception first and then testing that no two can be ruled out by wording, length or pairing, and the teach skill hands the quiz step to it and no longer writes the quiz itself.

### Round 2

**Run:** `bench/runs/_live/20261122-214617-agent-architecture-m30-r1`

**My thoughts:**

I think the quiz writer helped. The wrong answers are more believable now, especially in q3.

My bigger concern is the lesson, which packs four ideas into 30 minutes: the context window, growing history, notes and retrieval. Simplify it first. After that, q1 is still easy, and c and d in q3 are close enough that both could be right.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/agents/lesson-reviewer.md
- Why: The lesson packed four ideas into 30 minutes (the context window, growing history, notes and retrieval); a lesson-planner now picks the one win, one core idea and at most two supporting ideas the win needs, puts the rest on a Later lessons line and budgets the words, the teach skill writes the lesson to that plan, and the lesson-reviewer's scope limits (two supporting ideas, three terms) and objective check follow it.

## Major review

**Run:** `bench/runs/c3-split/20261123-010800-agent-architecture-m30-r1`

**Live tries:**

None (optional at this step).

### Lesson

#### Technical correctness and facts

Rating: 4

The main explanations are correct. I like that it makes clear the model doesn't remember things on its own and that the program has to provide the context each time. The examples I checked also worked.

One issue is that the lesson explains how history grows but never really explains what to do about it. It also makes retrieval sound necessary for larger manuals, when that depends on the situation.

#### Pedagogy

Rating: 4

I think the planner helped here. The lesson follows the same makerspace example throughout and uses the basketball whiteboard analogy to explain context. I like that it shows worked examples, then has students try similar problems before revealing the answers.

It's still a little repetitive in places, especially with counting words and explaining what goes into the window. But overall, the lesson is easier to follow and doesn't feel too long.

#### Alignment with the learning goal

Rating: 4

The lesson covers most of the goal well. It explains the context window, what happens between steps and sessions, retrieval, and saving notes.

The main thing missing is how agents manage growing history. The lesson explains why longer histories cost more and can hurt recall, but leaves out basic solutions like summarizing older messages or dropping old tool results. That's part of the objective and should at least be introduced.

#### Overall quality

Rating: 4

Overall, I think this is a good lesson. It's organized, the examples are relevant, and the practice questions help reinforce the ideas. The length is also reasonable at 4,125 words for 30 minutes.

I wouldn't make major changes to the structure. The bigger concern is making sure the lesson covers the full objective without adding too much more material.

### Compared with the previous step

I think the lesson planner helped. The new lesson is more focused and follows a clearer structure. It also uses simpler Python examples and gives students more chances to practice.

The previous lesson did a better job explaining how to manage growing context. The new version removed that part even though it's still in the objective. The new lesson also has 6 code blocks compared to 4 before, so the improvement is more about organization than reducing the amount of material.

### What the next step should fix

I'd focus on bringing back a simple explanation of how agents manage growing history. The lesson says "what to do when a history grows too long" is for later, but that's part of what students are supposed to learn here. I'd briefly show how summarizing old messages or removing unnecessary tool results helps keep the context useful. There's already some repetition in the word counting examples, so that could be shortened to make room without increasing the lesson length.