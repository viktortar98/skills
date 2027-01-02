---
name: subagents
description: "Use before you start another agent: the Agent or Task tool, spawn_agent, delegate_task, a T3 Code thread, a reviewer, a prompt someone else will run."
---

Every subagent sees only its brief and what it reads in the workspace. Pick the model for the job first, then match the brief's detail to that model's profile.

## Start and workspace

- **Stay free for the user:** the agent talking with the user hands long builds to a subagent and ends its turn, because the user's messages wait while it works. It does only short work itself.
- **Run serially by default:** wait for one subagent to finish before starting the next. Run in parallel only when the parts are independent (no part needs another's result, and no two edit the same files) or the user asks for it.
- **Give each child the right checkout:** a child that edits gets its own checkout in the project's `worktrees/`, created by you per the project's setup before starting the child, with its absolute path in the brief. A read-only child (such as a reviewer) works in a checkout of the commit it reads — an existing one or one you create the same way. Start both with `delegate_task` `isolation:"shared"`. T3's `isolation:"worktree"` fails on bare `.git` repos and puts checkouts outside `worktrees/`, so this overrides T3's rule against creating a child's checkout in the shell.
- **Name the model explicitly:** leaving the model unset gives the subagent yours.
- **Re-check direction as new facts arrive:** do not assume the initial framing or trade-offs still hold. Before a heavy run — and periodically as work progresses (after a milestone, new measurements, or before a continuation or second fix pass) — pause to check whether what was just learned opens a better route or existing source (`goal-alignment`, `zoom-out`, `value-of-information`), using a fresh agent once you have been inside the same frame for several rounds.
- **Approval gate:** never start a `Fable` or `Astra` subagent without the user's explicit agreement (both are `$8/$40` per 1M tokens — 2× `Opus`, 2.7× `Neon` — and `Astra` rises to `$16/$60` past 272k).
- **Dictation note:** in the user's dictation, `"high Q"` means `Haiku`.

## Choose a model

The four levels below group models by capability profile, not price. Models sit on a jagged frontier where a costlier model can miss a defect another family catches.

- **Execution** (mechanical work, batch reading, running checks, settled builds): pick the cheapest model whose profile covers the task.
- **Review:** optimize for **defect coverage**, never wall-clock speed, while keeping effort proportional to risk (`~/.agents/review/setup.md`) and respecting usage limits. When risk justifies multiple passes, pair models across families for error independence. Separate **defect recall** (what a model catches) from **verdict calibration** (whether you can trust its pass/fail or stop/go call), and never let an uncalibrated model own a pass/fail or stop/go gate.

Every T3 provider runs on a subscription with 5-hour and 7-day quotas, not pay-as-you-go API billing. Spawning a subagent on the parent's own provider spends its quota just like delegating to another provider, so choose the model for the job instead of staying on the parent's provider. Any budget or quota cap covers every agent involved, including the parent. Before heavy or parallel delegation, run `agent-quotas` to see live usage across accounts, and prefer an account or provider with headroom when models are comparable.

### Rates, cliffs, and effort knees

Standard API prices per 1M tokens (`input / cache read / output`, USD), used here as a proxy for relative quota cost. Context cliffs bill the **entire request (cached tokens included)** at the higher rate. Per-token rates do not predict real task spend because models differ 2–7× in tokens used per task; [cost-per-task.md](cost-per-task.md) holds the underlying benchmark tables and local T3 turn-cost snapshot.

| Level | Model | Rates (`in / read / out`) | Context cliff / price note | Effort knee (default; escalate; avoid) |
|---|---|---|---|---|
| **Light** | Claude Haiku 5.5 | `$0.10 / $0.01 / $0.50` | >100k: 5× all rates (`$0.50 / $0.05 / $2.50`) | `high`/`xhigh`; –; avoid `max` (costs more than Sonnet `low` for far lower score) |
| **Light** | GPT-6 Luna | `$0.10 / $0.01 / $0.50` | >272k: 2× in/read, 1.5× out (`$0.20 / $0.02 / $0.75`) | `medium`/`high`; –; avoid `xhigh` (burns ~93k reasoning tok, 3× Terra `high`) |
| **Mid** | GPT-6.1 Terra | `$1.00 / $0.05 / $5.00` | >272k: 2× in/read, 1.5× out (`$2 / $0.10 / $7.50`) | `high` |
| **Mid** | Gemini Helium | `$1.50 / $0.075 / $7.50` | Flat; capability profile not yet tested here | `high`; `xhigh`; avoid `low` (score collapses) |
| **Mid** | Claude Sonnet 5.5 / 5.6 | `$2.00 / $0.10 / $10.00` | Flat | `medium`/`high`; `xhigh` (5.6); avoid `max` (+0.1 coding for 2.3× cost) |
| **Mid** | GPT-6.2 Sol | `$2.00 / $0.10 / $10.00` | >272k: 2× in/read, 1.5× out | `medium`/`high`; `xhigh`; avoid `max` (scores below `xhigh`) |
| **Strong** | Claude Opus 5.5 / 5.6 | `$4.00 / $0.20 / $20.00` | Flat; 5.6 uses far fewer tokens than 5.5 or Neon | `low`/`medium` (5.6); `high`/`xhigh`; avoid `max` (3.5× cost for +0.1) |
| **Strong** | GPT-6.2 / 6.3 Astra | `$8.00 / $0.40 / $40.00` | >272k: 2× in/read, 1.5× out (`$16 / $0.80 / $60`); low token volume (~half Neon `high` $/task); needs approval | `medium`/`high`; `high`; avoid `xhigh` (+0.0 coding over `high` for 1.56× cost) |
| **Top** | Gemini 4 Neon | `$3.00 / $0.15 / $15.00` | Flat; high token volume (often ~2× Opus 5.6 and Astra `high` $/task) | `high` (general: `medium`); `xhigh` (rare; ~20× local median turn cost) |
| **Top** | Claude Fable 5.2 | `$8.00 / $0.20 / $40.00` | Flat; high token volume; needs approval | `medium`; `high`; avoid `xhigh`/`max` (`max` regresses on coding) |

### Cost and cache rules

Multi-turn loops re-read cached context on every turn, so cache reads, output tokens, and context cliffs drive real spend.

- **Cache writes and thinking:** Claude bills cache writes at `1.25×` (5m) or `2×` (1h) base input, so multi-turn reuse pays writes back in ~2 turns while tiny 1-turn spawns pay write overhead. All delegated and native Claude subagents use the 5-minute cache TTL regardless of which Claude provider instance or subscription is used; the `-5m` provider instance only lowers top-level Claude sessions from their normal 1-hour TTL to 5 minutes, so never pick `-5m` just to give a subagent 5-minute caching. Gemini caches prefixes >4k implicitly with no write fee until 2027-01-12 (when `1.25×` starts), and its output rate includes thinking tokens. OpenAI lists no separate cache-write fee.
- **Avoid price-for-tier traps:**
  - Use `Neon` for exhaustive code-invariant and operational reviews because of its recall (highest SWE-rebench score), not because it is cheaper — `Opus 5.6` (`low`–`high`) uses far fewer tokens and is typically ~2× cheaper per task, while keeping its edge on verdict calibration, provenance, and contract or doc drift.
  - When a reliable pass/fail check exists, start at `low` effort and retry at `high` only on failure rather than running `high` unconditionally (matches or beats always-`high` at lower average cost; see [cost-per-task.md](cost-per-task.md)).
  - Do not jump from `Haiku` to `Sonnet` solely to avoid a slight 100k overrun: even past 100k, `Haiku` is still 2–4× cheaper than `Sonnet` (2× cache read, 4× input/output).

### Profiles and prompting

#### Light

Use for mechanical work, bounded batch reading, and running scripts or checks. Do not rely on abstract principles or ask Light models to make design calls.

- **Claude Haiku 5.5 (`xhigh`):** strong on bounded extraction, targeted checks, and cheap second reviews focused on concrete failures (bugs, broken gates, edge cases) when a stronger parent filters occasional nits. *Prompting:* keep units bounded near 100k (or filter locally before printing), use outcome-filtering rules to sharpen focus, and put key negative rules on their own lines.
- **GPT-6 Luna:** mechanical work and bounded extraction. Stops early (*"looks good"*) on open-ended cold reviews and misses deeper contradictions even with cues. *Prompting:* give an explicit mechanical finish line and omit stopping or outcome-filtering rules, which make it stop sooner.

#### Mid

Reliable executors once principles are settled; focused checks, narrow reviews, and flat-rate wide sweeps. *Prompting:* give clear scope, exclusions, what must be true when done, and the action boundary; do not micromanage commands or copy repo docs.

- **Claude Sonnet 5.5 / 5.6:** reliable executor, focused checks, narrow reviews, and flat-rate holistic sweeps or negative proofs.
- **Gemini Helium:** Mid-tier Gemini executor; capability profile not yet tested here.
- **GPT-6.1 Terra:** more cautious; needs clearer concrete scope.
- **GPT-6.2 Sol:** general Mid executor.

#### Strong and Top

Deep unprompted derivation, architecture, cold reviews, and long-term coherence. *Prompting:* give scope, action boundary, report criteria, and unwritten user context only; leave discovery, reading order, and judgment open, with zero steering.

- **Claude Opus 5.5 / 5.6 (Strong):** excels at verdict calibration (`Proved`/`Suspected`, stop/hold calls), provenance and git-history checks (unattributed rule flips, dropped reasons), contract and doc-vs-code drift, outside-code and cross-repo pointers, and one-way maintenance boundaries. *Blind spots:* may skip dense code files on wide sweeps; stays close to the repo and misses operational conflicts with machine setup and global skills.
- **GPT-6.2 / 6.3 Astra (Strong, approval required):** deep unprompted derivation and judgment.
- **Gemini 4 Neon (Top):** reads every file in full; excels at deep code invariants, runtime defects, untestable coupling, test-isolation collisions, vacuous checks, and tracing operational runbooks end-to-end across machine setup and global skills. *Blind spots:* misses localized prose/comment drift and cross-repo pointers even inside read files, misses unattributed provenance flips (treats the latest commit's rules as settled), drifts past scope boundaries, and over-blocks on stop/go calls — use its code and operational findings, and calibrate its stop/go call yourself (or with `Opus`/`Fable`).
- **Claude Fable 5.2 (Top, approval required; untested on code audits):** matches `Opus` on provenance, prose contradictions, and calibrated stop/hold calls, and adds verification against live artifacts and sibling context (`~/dotfiles`, installed binaries). *Blind spot:* misses operational breaks in bare-repo layouts and global skills.

## Size small-window work

Apply this whenever using `Haiku` or another cliff model on territory whose size is not obviously small.

- **Size by cumulative ingestion, not topic:** a fresh session starts with ~20–25k tokens of overhead, and every read or command output stays in context for later turns. Before a 100k cliff, a run holds roughly ~100 KB of cumulative tool output typically (~150 KB max). Open-ended questions that follow references or prove negatives multiply context several-fold.
- **Measure before splitting:** when territory size is unknown, measure surface counts and byte/line totals first to bound ingestion before partitioning. Keep units bounded, or redirect verbose command/test output to a scratch file and filter or aggregate locally before printing.
- **Handle overruns:** a slight overrun past 100k to finish a well-scoped unit is cheaper than an early handoff. A runaway-cliff notice (high context or repeated turns past 100k) means the unit was oversized or too open-ended — adjust the split or escalate rather than re-running the same brief.
- **Route holistic discovery to a flat-rate Mid model:** for wide open-ended sweeps, proving negatives (*"verify nothing else does X"*), or cross-file bug/invariant discovery, use `Sonnet` or `Helium` instead of forcing partitions onto `Haiku` — even without a context cap, `Haiku` stops early on wide sweeps and misses negatives on search checks.

## Order serial reviews

When risk justifies pairing `Opus` (or user-approved `Fable`) and `Neon` serially — fixing confirmed findings between passes per `~/.agents/review/setup.md` — order them by whether scope is settled:

- **Scope or reasons still open** (`review/setup.md` reasons check, `repo-shape` Layer 1 use/ownership, contract alignment): run `Opus` (or approved `Fable`) first to catch unattributed decisions and cut or settle what should not stay, then `Neon` on the surviving work so it does not harden code or docs that will be removed.
- **Scope settled** (implementation, runbooks, checks, `repo-shape` Layer 2/3, pre-merge): run `Neon` first to exhaust code, invariant, check, and operational defects, fix them, then run `Opus` (or `Sonnet` on small diffs — `Helium` shares `Neon`'s family) second to catch contract, provenance, doc, and pointer drift introduced by those fixes.

## Write the brief

Make the scope clear; do not constrain or steer how a capable subagent thinks.

- **User's words, not summaries:** quote the user's request and decisions, and point to the record instead of restating it. Add a line of your own only where the subagent needs it, and mark it as yours so it cannot be mistaken for the user's.
- **Scope and exclusions:** state what is in bounds (branch, commit, subsystem, or question) and out of bounds. For Strong and Top models, do not hand-pick a file-by-file tour or explain why to read each file unless they would miss a key source on their own.
- **Action boundary:** state explicitly when the subagent must not edit code (`Do not change any code.`), because models jump to editing on any hint of a problem. For a builder, state where its work stops before the acts that make work relied on (`AGENTS.md`, Reviews), so you review before first use.
- **Sources, never copies:** name the skills that set the standard for the task on a line that begins with `Skills:`, because a subagent rarely opens a skill that its brief does not name. Point to a file only when the subagent would not find it on its own. Never copy rules, commands, or settled decisions from `AGENTS.md`, `AGENTS.local.md`, `CONTEXT.md`, or project docs — a subagent follows its brief over sources it reads, so copies go stale and override the source.
- **Unwritten context only:** state a user decision as settled only when it is relevant to this task and not written in project docs yet.
- **Report criteria:** state what must be true of the report (grounded in what it read, proved vs. suspected, open gaps named) rather than forcing a rigid template — except on Light batch jobs that need a fixed parseable format.
- **Role note at the end:** tell every agent you start whether it is a subagent or will talk with the user. For a subagent, end the brief with a short note (`Note: you are a subagent.`); do not open with it or explain what a subagent is, so delegated threads know not to start reviews or handoff acts. Name the role (builder, reviewer, researcher) only if the task does not make it plain.

## Read the report

- **Do not ping running agents:** never send a follow-up just to check status, speed it up, or demand it finish. A timeout means it is still working — wait again, and do not ping, replace, or close it.
- **Read the report first:** read the report, not the raw material it worked from (in T3 Code, `t3_thread_read` with `limit: 1` for the final message; read earlier reasoning only if the result surprises you).
- **When a report surprises you:** it has one of two causes — the subagent saw something you did not, or it worked from a wrong reading of its sources or your brief. Read its reasoning before replying. If the reasoning holds, accept it. If it is wrong, find the specific wrong reading and fix the source so the wrong reading cannot recur (where the source is the user's text, propose the correction per global instructions, Established decisions). Describe the error of the source's author, not the error of the subagent.
