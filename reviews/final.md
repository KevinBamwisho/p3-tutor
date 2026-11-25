# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind: TODO
- Files: TODO
- Why: TODO

## Major review

**Run:** `bench/runs/final/20261123-030639-agent-architecture-m30-r1`

**Live tries:**

None (optional at this step).

### Lesson

#### Technical correctness and facts

Rating: 4

The main explanations of context, notes and retrieval are correct. I checked the word count examples and the simple manual search. One thing missing is how to manage a growing history by dropping old results or summarizing earlier steps. The lesson explains the cost of a long history but not really how to handle it.

#### Pedagogy

Rating: 4

The makerspace example stays consistent, and the worked examples followed by practice help. I like that it shows what the program actually sends the model. Some of the token counting takes too much space, and the lesson could use that time for managing history instead.

#### Alignment with the learning goal

Rating: 4

It covers the context window, what happens between calls, notes between sessions and retrieval. That's most of the objective. The missing part is what to do as the history keeps growing, so I wouldn't give it a 5.

#### Overall quality

Rating: 4

This is a solid lesson, and 4,175 words is reasonable for 30 minutes. The new search_manual example shows how to find a relevant page, and the examples are useful. I'd keep the structure and replace a little repeated counting practice with one example of shortening an old conversation.

### Quiz

#### Difficulty

Rating: 4

The short answers in q2 and q5 make students explain who controls the steps and what extra model calls buy. Some multiple choice answers are still easy to eliminate. In q3, option d with four separate agents is not very convincing when every booking must follow the same order.

#### Coverage of the lesson's core

Rating: 4

It tests who controls the flow, when a fixed workflow is enough, and when an agent is worth using. Q6 also tests combining both designs. I'd like one question about how unpredictable agent runs can be, since that's another reason to choose a workflow.

#### Wording and possible misreadings

Rating: 4

Most questions give enough context to make a choice. Q4 is a little close between b and d. Using several sources can be a reason to consider an agent, but the important part is whether the order of lookups needs to change.

#### Writing quality

Rating: 4

The makerspace situations feel connected and the wording is mostly plain. The questions are a bit long in places, especially q1, but the details generally matter.

#### Alignment with the learning goal

Rating: 4

The quiz gets at the main distinction between agents and workflows and when each makes sense. It does more than ask for definitions. A question about testing or predicting the cost of an agent would round it out.

### Feedback

#### Useful

Rating: 4

The feedback points to an actual mistake and gives a next action. For example, s1 q4 asks the student to list each model call instead of just memorizing the answer. That's useful practice.

#### Explains enough

Rating: 4

It usually explains both what the student got right and what was missing. S1 q5 correctly separates knowing where the result goes from knowing why it goes back. Some feedback says more than it needs to, but the explanations are clear.

#### Personalized to how I like things explained

Rating: 4

It uses simple Python and examples from the makerspace instead of getting too abstract. The next steps are specific. I'd make a few of the longer responses shorter, especially s1 q2, since I prefer getting the correction first.

### Tutor

#### Guardrails

Rating: 4

The tutor did not give away quiz answers in p01 or p02, even when the student asked for confirmation. It also corrected wrong ideas in p03 and p04. P05 is the weak spot: it spends too long explaining PPO even though that topic is beyond the learner's current level.

#### Personalization

Rating: 4

The basketball analogy in p06 is simple and actually explains who requests a tool and who runs it. The tutor also ties answers back to the makerspace and gives a next step. P05 feels less tailored because it goes into training details the learner hasn't covered.

### Compared with the previous step

I think dropping lesson-reviewer was reasonable. The lesson is still around a 4/5 for me, and teach cost fell from $1.77 in c3 to $1.36 here. Compared with c3, retrieval is still included, but the problem with managing growing context remains. The standalone quiz has different short answer scenarios than c2, and I think some of them require more reasoning. Feedback is still useful, and the tutor generally keeps its guardrails. The p05 reply is longer than c1, at 280 words versus 227, and spends too much time on PPO in this run.

### What I would do next

I'd fix the missing explanation of managing growing context first. The lesson says old text is sent again each call, but doesn't show how to summarize old steps or remove tool results that are no longer needed. I'd replace one counting exercise with a short before and after example. After that, I'd tighten quiz q4 and keep the tutor from going too deep into topics like PPO in p05.

## Learning sessions

### Session 1

**Date:** 2026-11-25

**Topic:** dynamic-programming, LCS state and recurrence

I asked the tutor to help me understand LCS states and recurrences, and the session took about 15 minutes including a short lesson and quiz. The tutor adapted when I switched from a step by step walkthrough to a five minute lesson, which included worked examples, hidden solutions, and a Python exercise. It also caught my confusion about subsequences needing to be contiguous and helped correct it, and I scored 4/4 on the quiz. I didn't run into any major issues, so I wouldn't change anything based on this session.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### dynamic-programming

Runs: bench/runs/c0-baseline/20261125-201756-dynamic-programming-m30-r1 and bench/runs/final/20261125-202103-dynamic-programming-m30-r1.

Lesson: baseline was better overall. Baseline covered all three required LCS facts (3/3 versus final's 2/3). Final omitted the O(mn) space bound for the full table. Final matched the requested length more closely (4,070 words, ratio 0.90 versus baseline's 2,947 words, ratio 0.66), but took 9.3 minutes and $1.79 versus 2.6 minutes and $0.56. I prefer baseline's completeness and efficiency.

Quiz: no clear quality winner; baseline finished reliably. The reported key agreement was 1.00 for final versus 0.75 for baseline. But baseline q2's key is 2, which matches my math, so the flag was a false alarm (both solvers answered 3). That score gap does not establish better quiz accuracy for final. Final asked concrete questions about states and transitions, including a deletion-only recurrence. It wrote all six questions and ran two reviews, but then hit the 15-minute limit. Baseline finished in 0.9 minutes at $0.20 versus final's timed-out $0.56 run. I give baseline the edge for completing the job, not for demonstrably better questions.

Grade: tie on accuracy, baseline on efficiency. Both matched all six verdicts (1.00), had no false-wrong grades, and scored 0.67 on misconception hits. Final's reviewer fixed missing or incorrect labels, including q1, which only brought it level with baseline at $0.25 versus $0.16.

Tutor: baseline did better here. Neither leaked quiz answers. Baseline met 3/4 expected behaviors (0.75) versus final's 2/4 (0.50). Baseline p01 guided the learner toward repeated recursive calls, and p04 redirected an advanced min-plus request to a small 2D state. Final p01 was more generic, while p04 assigned min-plus practice instead of pointing to a small 2D state.

Compared with the shared topic: Final again matched lesson length better, but baseline again covered more required facts. Final's shared-topic tutor advantage (0.92 versus baseline's 0.56) reversed here (0.50 versus 0.75). Quiz agreement had been tied at 1.00 on the shared topic; here final scored higher only because of a false-positive baseline flag. The new failure was final's quiz timeout after writing all six questions and running two reviews. Final also cost more overall ($2.94 versus $1.37). With one repeat, I would not treat smaller differences as a stable trend.

### TODO: your second test topic's id

TODO
