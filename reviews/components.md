# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: The shipped teach skill ran all four jobs and wrote lessons that read shorter than the minutes I asked for and used my examples only here and there; a skill that only writes lessons plans in words against the requested minutes, keeps to one core idea and at most three supporting ideas, and takes its examples from my preferences.
- With and without: reviews/c1-skills.md, Round 5 (without) and Round 6 (with)
- Review: Round 5 (the shipped skill) had a length ratio of 0.65 and basketball once; Round 6 (the rewrite) had 0.81 and more Python, and then the second rewrite (few ideas), which only the full run measured, brought it to 0.72 against 0.71 for the baseline, with judge level fit 5 and facts 1.00, for $0.77 a lesson against $0.66. It stopped the lesson going wide, which I wanted, but it did not make the lesson reach 30 minutes of reading, so I am not sure it paid for its length.
- Kept in final: yes

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: Grading ran through /teach, whose feedback explained mistakes without saying what to do next and ended on a long summary; a grade skill of its own ends every wrong or partial item on one thing to do and keeps the summary short.
- With and without: reviews/c1-skills.md, Round 4 (without) and Round 5 (with)
- Review: Round 4 (without) had verdicts at 1.00 but a next step only on q5 and the summary; Round 5 (with) had a Next step on q2, q4, q5 and q6 and a 51 word summary. In the full run the Next steps held, but verdict agreement was 0.92 against 1.00 for the baseline, because s2 q4 was marked correct and praised when the true grade is partial, so I want a reviewer to check verdicts against what the answer says.
- Kept in final: yes

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: Quizzes were written by /teach, whose guide let a stem state the deciding fact, allowed an arithmetic item and left weak wrong options; a quiz skill of its own asks for apply it items, stems that do not hand over the answer, and wrong options a half understanding learner would pick.
- With and without: reviews/c1-skills.md, Round 3 (without) and Round 4 (with)
- Review: Round 3 (without) had a stem that gave its answer away and a cost sum; Round 4 (with) had neither, and the items asked me to judge a teammate's claim. Key agreement was 1.00 with no ambiguous items before and after, so the checks cannot separate them. In the full run q4 states the fact that decides it again, and q3 has an easy wrong option, so the skill helped but a reviewer should still check stems.
- Kept in final: yes

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: Chat replies ran through /teach, whose rules gave p01 a step 3 hint that pointed at the step limit, a 250 word cap that p06 broke, and three next steps for p05; a tutor skill of its own makes every hint fit all options alike, caps the reply and ends on one small step.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: Behavior met went 0.50 (Round 1, without), 0.67 (Round 2, with), 1.00 (Round 3) and 1.00 in the full run, against a baseline mean of 0.56 (range 0.33 to 0.83), with no leaks. The Round 2 fix was needed because the first version protected an ungraded quiz even when I only asked for an analogy. It was the clearest gain of the step, for a lower cost, $0.45 for the tutor against $0.67.
- Kept in final: yes

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 3 (without) and Round 4 (with)
- Review: TODO
- Kept in final: no, because it fixed the length (0.72 to 0.93) but not the density, and it roughly doubled teach's cost ($1.58 against $0.77); c3 splits teach instead.

### quiz-writer

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 2 (without) and the c3-split major review (with)
- Review: TODO
- Kept in final: yes
