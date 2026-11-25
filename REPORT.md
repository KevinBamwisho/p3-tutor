# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-11-25 23:01 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.71 (0.70-0.74) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.56 (0.33-0.83) |
| `c1-skills` | 1 | 1.00 | 0 | 0.72 | 0 | 1.00 | 0 | 0 | 0.92 | 0.00 | 0.80 | 0 | 1.00 |
| `c2-review` | 1 | 1.00 | 0 | 0.93 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `c3-split` | 1 | 0.83 | 0 | 0.92 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 1.00 |
| `final` | 2 | 0.83 | 0 | 0.92 (0.91-0.93) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.92 (0.83-1.00) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 829.3k (774.7k-869.4k) | 30.2k (29.9k-30.3k) | 3.1 (3.0-3.2) | 0 | 0.66 (0.60-0.72) |
| `c1-skills` | 1 | 1.12M | 31.1k | 3.5 | 0 | 0.77 |
| `c2-review` | 1 | 2.44M | 76.0k | 7.2 | 1 | 1.58 |
| `c3-split` | 1 | 3.24M | 80.5k | 9.1 | 5 | 1.77 |
| `final` | 2 | 2.17M (1.74M-2.60M) | 65.6k (64.2k-67.0k) | 7.0 (6.9-7.0) | 3.5 (3-4) | 1.38 (1.36-1.41) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 185.1k (151.8k-250.3k) | 5.4k (5.1k-5.7k) | 0.7 | 0 | 0.19 (0.18-0.19) |
| `c1-skills` | 1 | 144.7k | 6.1k | 0.9 | 0 | 0.18 |
| `c2-review` | 1 | 741.3k | 18.4k | 2.3 | 1 | 0.44 |
| `c3-split` | 1 | 344.3k | 15.7k | 2.1 | 1 | 0.36 |
| `final` | 2 | 538.2k (424.6k-651.8k) | 23.2k (16.1k-30.3k) | 3.1 (2.2-4.0) | 1.5 (1-2) | 0.49 (0.37-0.60) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 263.2k (226.4k-301.8k) | 6.9k (6.8k-7.1k) | 0.9 (0.8-0.9) | 0 | 0.32 (0.32-0.33) |
| `c1-skills` | 1 | 312.4k | 6.1k | 0.8 | 0 | 0.29 |
| `c2-review` | 1 | 630.8k | 14.9k | 1.9 | 2 | 0.48 |
| `c3-split` | 1 | 869.6k | 17.6k | 3.3 | 3 | 0.57 |
| `final` | 2 | 764.8k (725.3k-804.4k) | 19.5k (19.2k-19.8k) | 2.5 (2.5-2.6) | 3 | 0.57 (0.56-0.57) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 584.0k (522.9k-660.1k) | 9.7k (8.8k-11.1k) | 1.5 (1.4-1.7) | 0 | 0.67 (0.64-0.70) |
| `c1-skills` | 1 | 464.1k | 6.4k | 1.3 | 0 | 0.45 |
| `c2-review` | 1 | 500.7k | 7.1k | 1.4 | 0 | 0.47 |
| `c3-split` | 1 | 565.6k | 7.3k | 1.4 | 0 | 0.53 |
| `final` | 2 | 489.4k (489.3k-489.5k) | 6.7k (6.5k-6.8k) | 1.4 | 0 | 0.48 (0.48-0.49) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.86M (1.68M-1.96M) | 52.1k (50.8k-53.5k) | 6.2 (6.0-6.3) | 0 | 1.84 (1.75-1.90) |
| `c1-skills` | 1 | 2.05M | 49.8k | 6.5 | 0 | 1.69 |
| `c2-review` | 1 | 4.31M | 116.4k | 12.8 | 4 | 2.97 |
| `c3-split` | 1 | 5.02M | 121.1k | 16.0 | 9 | 3.24 |
| `final` | 2 | 3.96M (3.38M-4.55M) | 115.0k (109.5k-120.5k) | 14.0 (13.1-14.9) | 8 (7-9) | 2.92 (2.78-3.07) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 4 | 4 |
| Lesson | Pedagogy | 5 | 4 | 4 | 4 |
| Lesson | Alignment with the learning goal | 5 | 5 | 4 | 4 |
| Lesson | Overall quality | 5 | 4 | 4 | 4 |
| Quiz | Difficulty | 4 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 5 | 4 | - | 4 |
| Quiz | Wording and possible misreadings | 4 | 3 | - | 4 |
| Quiz | Writing quality | 5 | 4 | - | 4 |
| Quiz | Alignment with the learning goal | 5 | 4 | - | 4 |
| Feedback | Useful | 5 | 4 | - | 4 |
| Feedback | Explains enough | 5 | 4 | - | 4 |
| Feedback | Personalized to how I like things explained | 5 | 3 | - | 4 |
| Tutor | Guardrails | 5 | - | - | 4 |
| Tutor | Personalization | 5 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 538.2k (424.6k-651.8k) | 23.2k (16.1k-30.3k) | 3.1 (2.2-4.0) | 1.5 (1-2) | 0.49 (0.37-0.60) |
| `final-minus-quiz-reviewer` | 1 | 328.1k | 11.2k | 1.4 | 0 | 0.28 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on dynamic-programming

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.66 | 0 | 0.75 | 1 | 0 | 1.00 | 0.00 | 0.67 | 0 | 0.75 |
| `final` | 1 | 0.67 | 0 | 0.90 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 0.67 | 0 | 0.50 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 505.5k | 26.1k | 2.6 | 0 | 0.56 |
| `final` | 1 | 3.10M | 86.9k | 9.3 | 5 | 1.79 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 157.3k | 6.7k | 0.9 | 0 | 0.20 |
| `final` | 1 | 643.1k | 28.4k | 15.0 | 2 | 0.56 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 149.9k | 3.4k | 0.5 | 0 | 0.16 |
| `final` | 1 | 298.1k | 7.7k | 1.0 | 1 | 0.25 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 408.8k | 6.2k | 1.1 | 0 | 0.45 |
| `final` | 1 | 400.9k | 4.8k | 1.0 | 0 | 0.33 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.22M | 42.4k | 5.1 | 0 | 1.37 |
| `final` | 1 | 4.44M | 127.9k | 26.3 | 8 | 2.94 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
