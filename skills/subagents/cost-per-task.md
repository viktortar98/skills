# Cost per task: benchmark and local reference

Companion evidence for the effort knees and price traps in [SKILL.md](SKILL.md). Per-token prices do not predict task cost because models differ 2–7× in tokens spent per task.

All dollar figures are API list prices, not subscription quotas. Treat 1–2 point benchmark differences as ties, do not compare scores across different benchmark versions or harnesses, and note that Claude 5.6 scores are from newly published runs and may shift.

## AA Coding Agent Index v2.1

Multi-step coding agents (FrontierCode-AA 2.0, Terminal-Bench 4.1, SWE-Atlas-QnA; [Artificial Analysis Coding Agents](https://artificialanalysis.ai/agents/coding-agents)). Cell format: **score / $ per task / output tokens (k)**.

| Harness, model | `low` | `medium` | `high` | `xhigh` | `max` |
| --- | --- | --- | --- | --- | --- |
| Claude Code, Opus 5.6 | 57.5 / $1.56 / 25k | 57.6 / $1.64 / 29k | 58.7 / $2.06 / 37k | 59.7 / $3.11 / 60k | 59.8 / $10.92 / 206k |
| Claude Code, Sonnet 5.6 | 48.5 / $0.51 / 19k | 50.2 / $0.66 / 25k | 53.6 / $1.00 / 40k | 57.2 / $1.68 / 69k | 57.3 / $3.93 / 146k |
| Claude Code, Fable 5.2 | 48.0 / $2.49 / 27k | 53.0 / $2.89 / 33k | 58.2 / $7.51 / 94k | 58.5 / $15.47 / 207k | 55.7 / $44.22 / 627k |
| Codex, GPT-6.3 Astra | 34.4 / $0.52 / 3k | 50.0 / $1.05 / 6k | 53.6 / $2.15 / 12k | 53.6 / $3.35 / 19k | 55.3 / $6.20 / 37k |
| Codex, GPT-6.2 Sol | 37.2 / $0.33 / 7k | 45.4 / $0.57 / 14k | 47.5 / $0.76 / 20k | 49.8 / $0.90 / 26k | 48.6 / $1.22 / 40k |
| Antigravity, Gemini 4 Neon | – | – | 55.2 / $4.10 / 80k | 58.8 / $6.86 / 126k | – |
| Antigravity, Gemini Helium | 13.8 / $0.22 / 12k | 33.8 / $0.63 / 29k | 46.9 / $1.27 / 58k | 50.1 / $1.72 / 82k | – |

Single-effort rows (score / $ per task): Claude Haiku 5.5 `max` 29.6 / $2.25; GPT-6.1 Terra `max` 48.6 / $1.53; GPT-6 Luna `max` 25.9 / $0.19; Gemini 4 Carbon `high` 55.5 / $9.75; Gemini 4 Hydrogen `high` 50.4 / $2.25.

## Cross-checks

Sources: [AA Intelligence Index v5.1](https://artificialanalysis.ai/leaderboards/models) (general ability, 9 evals), [Vals Terminal-Bench 4.1](https://www.vals.ai/benchmarks/terminal-bench-4-1) (effort not shown), [SWE-rebench](https://swe-rebench.com/) (`high`), and [Sun et al. (arXiv:2610.34491)](https://arxiv.org/pdf/2610.34491) (controlled effort scaling and retry-up study).

| Model | AA Intel v5.1 (`med` → `high`) | Vals Terminal-Bench (score / $ / tok) | SWE-rebench `high` (resolved / $) |
| --- | --- | --- | --- |
| Claude Opus 5.6 | 58.9/$1.62 → 61.2/$2.20 | 67.2 / $2.56 / 2.42M | – |
| Claude Sonnet 5.6 | 49.1/$0.74 → 54.2/$1.42 | 62.6 / $1.85 / 3.66M | – |
| Claude Fable 5.2 | 53.5/$4.61 → 58.1/$11.00 | 66.2 / $14.56 / 20.6M | 78.0% / $6.83 |
| GPT-6.3 Astra | 53.7/$1.20 → 57.6/$2.39 | 71.7 / $5.53 / 4.59M | 79.3% / $1.87 |
| GPT-6.2 Sol | 47.9/$0.47 → 51.1/$0.65 | 58.1 / $1.13 / 3.24M | 72.7% / $0.51 |
| Gemini 4 Neon | 50.5/$2.18 → 56.8/$4.39 | 63.6 / $6.42 / 16.3M | 82.7% / $3.93 |

Other AA Intel v5.1 rows (`med` → `high`): GPT-6.1 Terra 33.7/$0.20 → 37.9/$0.31; Gemini Helium 39.9/$0.91 → 49.8/$2.28; Claude Haiku 5.5 22.1/$0.46 → 26.3/$0.84; GPT-6 Luna 16.3/$0.05 → 18.8/$0.11.

## Local T3 turn-cost check

Measured from `~/.t3/userdata/statev2.sqlite` across real turns on Viktor's repositories (API-equivalent USD). Task difficulty is not equal across models (harder work is routed to stronger models), so read this for relative verbosity and turn cost rather than raw quality.

| Model | Effort | Turns (`n`) | Median out (reasoning) | Median $/turn | Mean $/turn |
| --- | --- | ---: | ---: | ---: | ---: |
| `gpt-6.3-astra` | `high` | 74 | 2,488 (259) | $0.36 | $0.69 |
| `gemini-4-neon` | `high` | 2,686 | 5,086 (2,562) | $0.28 | $0.65 |
| `gemini-4-neon` | `xhigh` | 6 | 88,808 (54,426) | $5.33 | $5.04 |
| `claude-opus-5-6` | `high` | 113 | 1,321 (164) | $0.16 | $0.49 |
| `claude-sonnet-5-6` | `high` | 32 | 3,671 (1,528) | $0.14 | $0.91 |
| `gpt-6.1-terra` | `high` | 70 | 2,721 (294) | $0.09 | $0.12 |
| `gpt-6-luna` | `xhigh` | 33 | 135,004 (93,445) | $0.29 | $0.36 |
| `claude-haiku-5-5` | `xhigh` | 282 | 39,532 (28,304) | $0.04 | $0.07 |
