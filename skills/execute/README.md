# execute

One command that takes a ticket to a reviewed pull request, plus the commands around it (PR review, sanity checks, releases, staging).

```
execute ENG-1234
```

## What a ticket run does

1. **Checks the ticket is yours.** If it isn't assigned to you, it stops.
2. **Explains before building.** You get the before, after and approach on a local page, and agree once.
3. **Builds it.** Behavior changes start with a failing test.
4. **Proves it.** Every acceptance criterion gets exercised on the running app, not only in tests.
5. **Opens a draft PR**, with steps you can follow to test it yourself.
6. **Sees it through.** Watches CI and reviews, fixes what's valid, and marks the PR ready once everything passes.

It never merges, and it doesn't update your tracker unless you say so.

## Commands

| Command | What it does |
| --- | --- |
| `execute <ticket ID, URL or name>` | The full run above |
| `execute pr review [PR_URL] [--sanity]` | Draft a review, optionally with a requirements check |
| `execute update-pr [PR_URL]` | Address reviewer feedback |
| `execute shepherd-pr [PR_URL] [--review-budget N]` | Wait, fix and re-request review until it passes or runs out |
| `execute pr summary` | Summarize your open PRs |
| `execute actionable pr` | Find PRs with unanswered feedback |
| `execute sanity check` | Have a fresh reviewer check finished work against its requirements |
| `execute e2e test [flow]` | Exercise a flow and write a test for it |
| `execute local-repro <ticket/PR>` | Start the local stack and reproduce it |
| `execute release-check <ticket/PR/sha>` | Is this change in the release? |
| `execute staging-check <ticket/PR/sha>` | Has this change reached staging? |
| `execute init project NAME` | Plan a project and its dependencies |
| `execute next task NAME` | Find the next task, without starting it |
| `execute update project NAME` | Refresh project docs |
| `execute docs [topic]` | Draft docs |
| `execute ops [question]` | Look up project operations notes |
| `execute clean worktrees` | Save local work, then remove stale worktrees |

`execute help` shows the list in the agent. [SKILL.md](SKILL.md) is the source of truth for routing and permissions.

## Setup

Install from the [repo root](../../README.md). Execute also calls these skills from the same repo: `brew-clear`, `brew-test`, `pr-description` and `pr-screenshots`.

Machine and company settings stay out of this folder. Put them in `~/.omp/agent/execute-local.md`, which execute reads first if it exists:

- which model to consult on plans, and which one reviews
- runbooks for your repos, including any paid review bot
- paths and demo recording tools

Without it, planning uses the current model and review uses Cursor's `/check`. A standalone sanity check needs a reviewer model named there.

Optional: `ponytail` for keeping review fixes small, and `playwright-demo-kit` for feature videos.

## Where the rules live

| File | Covers |
| --- | --- |
| [SKILL.md](SKILL.md) | Commands, permissions, how it talks to you |
| [planning.md](reference/planning.md) | Agreeing on the approach |
| [code-quality.md](reference/code-quality.md) | Tests first, edge cases, the quality bar |
| [sanity-check.md](reference/sanity-check.md) | Proving it works, repair limits, verdicts |
| [review-loop.md](reference/review-loop.md) | PR description, CI, review, when it's ready |

The other files in [reference/](reference) each cover one command. [scripts/](scripts) has the helpers for spotting weakened tests, waiting on AWS pipelines and cleaning worktrees.

## Changing execute

Give each rule one home. From the repo root:

```sh
python3 tests/budget.py          # fails if the instructions grow past their word budget
python3 tests/oracle_tripwire.py
python3 tests/execute_evals.py   # checks the eval runner, no model calls
python3 evals/execute/run.py --model claude            # your working tree
python3 evals/execute/run.py --model claude --ref HEAD # before your edit
python3 evals/execute/run.py --model claude --no-skill # does the skill matter?
```

The [evals](../../evals/execute/scenarios.json) replay decisions from real mistakes, three tries each. All three have to pass. They're a weak safety net: most also pass with no skill loaded, so read your diff for dropped rules too. Add a scenario for each new incident.
