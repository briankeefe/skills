# Skills

Brian Keefe's agent skills and development workflows. This repository is the source of truth; machine configuration and personal project guidance remain in [dotfiles](https://github.com/briankeefe/dotfiles).

## Install in Oh My Pi

```sh
git clone https://github.com/briankeefe/skills.git ~/code/skills
sh ~/code/skills/install.sh
```

The installer symlinks each `skills/<name>` directory into `~/.omp/agent/skills`. It checks all collisions first and refuses to replace existing directories or unrelated links. Preserve local edits and move conflicting skills aside before retrying. Other installed skills are untouched. Set `SKILLS_DIR` to install into another directory.

Update the checkout, not copies in the installation directory:

```sh
git -C ~/code/skills pull --ff-only
sh ~/code/skills/install.sh
```

Restart OMP or reload skills after installing or updating. Edit files in this checkout; installed symlinks immediately point to the same source. Other agent runtimes can use the Markdown instructions but may need adaptation for OMP-specific `skill://` references and tools.

## Included skills

- **execute:** Ticket implementation, PR review/revision, acceptance verification, testing handoffs, releases and operations. Mutating workflows begin with a concrete before/after and architecture flowchart on a local Brew page every time, discussed together with one agreement instead of repeated confirmations. Keeps original and expanded scope in the task plan, continues when no user action is needed, and names where changes happened. Substantive explanations, plans and reports default to local Brew pages regardless of length; chat carries the takeaway, link and decision needed. Built-in and explicit sanity checks follow the rendered testing guide through the UI. Includes [verified tool recipes](skills/execute/reference/tool-recipes.md) and a read-only, execution/revision-specific CodePipeline waiter.
- **execute-update:** `/skill:execute-update <change>` updates execute locally in its canonical source, verifies it, then commits and pushes only the scoped change to the owning personal repos. Keeps the pipeline in skills and personal configuration/shims in dotfiles.
- **execute-audit:** `/skill:execute-audit this week` reviews dated execute histories for token churn, repeated corrections, redundant checks and conflicting instructions. Separates actual uncached/output/cache usage from qualitative waste, preserves useful safeguards, and recommends changes without editing the pipeline or starting another verification loop.
- **session-retro:** `/skill:session-retro last 7 days` reviews your recent agent sessions in any harness or project: what worked, where you had to step in, and up to five evidence-backed changes to your AGENTS.md/CLAUDE.md/skills. Read-only; writes one local markdown report.
- **provision-account:** Create and invite tenant-scoped accounts using project runbooks; verify identity membership and application roles without exposing temporary passwords.
- **brian-voice:** Brian's writing style.
- **pr-description:** Fresh, stateless PR drafting from the current diff and observed verification. First-person reviewer notes, compact testing and preserved material risks, without internal process logs. Includes synthetic trial examples, a claim/audience check and saved-body readback; applies to create, revisions and readiness, not a CLI/CI enforcement gate.
- **brew-clear:** Clear Brew articles and diagrams; uses `brian-voice` and the content repository's `AUTHORING.md`.
- **brew-update:** `/skill:brew-update <page or change>` edits and previews locally before committing and pushing to the owning personal repos. Meaningful shared Brew changes also require an app PR; ordinary page edits do not. Hosted publication remains explicit and separate.
- **brew-test:** Concise local UI testing walkthroughs, not acceptance inventories. Handoff requires a measured 900-word maximum (unless the user approves another budget), a repetition review and a private map covering every sourced criterion. Actions and visual checks render separately; shared checkboxes save personal progress, not acceptance evidence. Coverage/budget conflicts block delivery instead of silently expanding the guide or dropping cases. No reader-facing code or environment setup. Runs at full `execute` handoffs, after published revisions, or on request; verifies written journeys on the real app.
- **square-image:** Center-crop and resize square images.
- **standup:** Ticket-by-ticket standup briefing with Linear titles/statuses, recent outcomes, today's work, and genuine blockers. Includes a reference layout with collapsed planning-only work and engineering follow-up, plus a bundled read-only Git/GitHub/Linear collector. CI and routine review follow-up are not standup blockers.
- **pointing:** Historically calibrated, agent-assisted ticket estimates; two-sentence summaries, independent guesses, one-at-a-time comparison and durable saved answers. Start with `/skill:pointing kubera <ticket IDs or URLs>`; Kubera's scale and examples live in local project guidance.
- **t3-upgrade:** `/skill:t3-upgrade` stages source changes in a separate worktree, merges them into fork `main`, then builds installable artifacts from clean `main`.
- **t3-restart:** `/skill:t3-restart` restarts the installed artifact as-is. If changes must be picked up, follow `t3-upgrade` before restarting.
  Both use the machine-local `~/.omp/agent/t3code-runtime.md` runbook.

Repository-specific accounts, environments, reviewer actions and tooling must be resolved from the target project's instructions. No credentials or private repository history are included here.

Execute approach pages teach the task's domain model and normal behavior before the bug.
They carry one worked example through before and after, then explain the engineering fix.
Size follows understanding rather than a word target; remove repetition before essential context.
The existing local Brew handoff and single agreement checkpoint remain unchanged.

Before settling an execute plan, consult Fable through T3 when available, then try vanilla
Claude Code with its own authentication and an explicit Fable model. If neither can provide
Fable, plan with the normal model and record the availability limits. This read-only advice
doesn't replace approach agreement, acceptance verification or required PR reviews.

The optional feature-video workflow in `execute` requires a separately installed `playwright-demo-kit` checkout with its recording-lock wrapper; it is not bundled here. `ponytail`, when installed separately, supplements the review workflow's minimum-complexity guidance.

`execute` applies a shared [thermo-nuclear quality standard](skills/execute/reference/code-quality.md)
during planning, implementation, full-change pre-publication review, PR review and sanity checks.
It prioritizes structural simplification, canonical ownership, explicit contracts and cohesive
files over cosmetic cleanup or extra abstractions. These local passes never replace the
repository's post-PR review gate or consume its review budget.

Sanity checks verify sourced requirements and changed behavior, reusing applicable evidence and
running only missing targeted checks. Broad backend/frontend suites and other CI sweeps are not
default sanity work; CI status and publication/merge gates remain separate. Unrelated or flaky
suite failures do not become sanity blockers, while affected-path regressions and missing required
behavioral evidence still do.

Execute keeps inspected invariants and working verification recipes in the existing task record.
Named examples are traced during discovery and probed before broad recomputation. Final evidence
binds only after formatting, mutating hooks and the intended revision settle; helper command
failures stop their batch without erasing successfully recorded product failures. The first
handoff follows execute's shared messaging default: 1–3 short lines with the result, relevant
PR/testing links and required action or material blocker. No preamble, progress narration or recap;
the user can ask for context. Required evidence stays in the task record and verified guide,
not repeated in chat. This applies across execute commands without reducing scope or gates.
Canonical policy stays in execute; `brew-test` owns guide format and project runbooks own private
helper integration.

Execute retrieves relevant durable lessons before planning and validates them against the
current tree. After a verified fix it captures only non-obvious, durable, material lessons the
code and tests won't explain, preferring a regression test or runbook update, otherwise a short
repo-local note (constraint, evidence, failed and working approach, retirement condition) in the
project's existing location or `docs/lessons/`. Canonical records are updated rather than
duplicated; private machine/environment facts stay in local runbooks. Most tickets produce no
lesson, and this adds no document requirement, agent, approval or acceptance gate. Read-only
commands never write lessons.

After approach agreement, execution owns in-scope repairs through acceptance without repeated
"fix and recheck" permission. The [canonical closeout contract](skills/execute/reference/sanity-check.md#bounded-assessment-and-closeout)
replaces the default two-repair acceptance cap with evidence-backed progress/no-progress stops.
Independent reviewers remain read-only; their findings return to an already-active execution
owner, not a new permission gate. A standalone assessment doesn't resume historical implementation.
Real access/product/spend boundaries, explicit owner limits and PR review budgets still apply.

Execute waits for current-head CI after initial PR publication and every revision push without
another request. It inspects failures, repairs authorized in-scope causes and waits again after
fixes; required checks must pass before readiness. Immediate testing handoffs still happen while
CI runs. Read-only commands and deployment monitoring are unchanged.

[`execute shepherd-pr [PR_URL] [--review-budget N]`](skills/execute/reference/review-loop.md)
waits for reviews, verifies and publishes authorized fixes, and requests another review until
the gate passes or the budget runs out. For [KoalaCode](skills/execute/reference/review-loop.md#koalacode-review-budget),
the default is three attempts including the automatic Joey; use Koala only when required.
Some review runs require marking the PR reviewable first; that isn't approval or merge
permission. An explicit keep-draft instruction still wins. Cursor's two-round cap is unchanged.

Regression prevention keeps the original failing action and independent expected result intact;
changing a prompt, fixture, assertion or readiness wait needs a sourced reason, not a green result.
Shared-state repairs check coupled consumers and preserved behavior in the existing acceptance
pass. Handoffs name the exercised journey and evidence level before test counts. Safe owned-service
startup remains authorized execution work, while unsafe fixtures and genuine access/spend boundaries
stay criterion-local blockers. These clarifications add no review round or verification framework.

Nondeterministic acceptance requires a predeclared batch of three independent end-to-end runs per
required affected journey, with frozen inputs and actual UI/artifact checks. All three must pass;
failures are retained and diagnosed, not retried until green. Deterministic checks still apply.
The [canonical policy](skills/execute/reference/sanity-check.md#bounded-assessment-and-closeout)
preserves evidence reuse and existing safety/spend authorization; three passes aren't a reliability
guarantee or permission for new paid calls.

Acceptance oracles are locked: changing an expected outcome or required action, removing a case,
or adding waits to pre-existing tests goes on an oracle-change list. Outcome changes need owner
approval. Before an executed PR is marked ready, one fresh-session sanity assessment grades the
final head. Its FAIL stands until a fresh assessment of a repaired head replaces it; the
implementer's own recheck can't overturn it. `skills/execute/scripts/oracle-tripwire.py --base <ref>`
flags edited assertions, waits and mocks in pre-existing tests, deleted tests and guide/acceptance
edits that are missing from the oracle-change list; the readiness gate requires it to be clean.
Guides and acceptance records live outside the app repo, so `--freeze` snapshots them when the
baseline is recorded and later checks compare against that snapshot, which is never overwritten.

### Evaluating changes to the execute skill

`evals/execute/scenarios.json` holds decision scenarios taken from real failures (ENG-2657, ENG-2798).
Before changing execute guidance, replay them on both model families and compare with the previous
version and a no-skill baseline:

```sh
python3 evals/execute/run.py --model claude --model codex            # working tree
python3 evals/execute/run.py --model claude --model codex --ref HEAD  # before your edit
python3 evals/execute/run.py --model claude --model codex --no-skill  # does the skill matter?
```

Each scenario runs three times with shuffled options and passes only if all three are right. Each
full run costs about 72 model calls.

What these catch: guidance that steers a model wrong. Without any skill, Claude and Codex both pass
all 12; the pre-2026-11-16 skill failed the readiness gate on both because its text said fresh
reviewers were only for standalone checks. What they don't catch: the drift that caused ENG-2657,
which happened mid-session under completion pressure, not on a clean question. The tripwire and the
independent readiness verdict cover that. Add a scenario for each new incident before rewording the
skill; a scenario the no-skill baseline fails is the strongest kind.

`execute pr review [PR_URL]` prepares the existing private review; omitting the URL resolves the
current branch's PR when unambiguous. Opt in with `execute pr review [PR_URL] --sanity` to add the
[canonical sanity assessment](skills/execute/reference/sanity-check.md) at the same pinned head.
The combined report reuses requirements, inspection and applicable runtime evidence, lists every
sourced criterion and its evidence/gaps, and keeps the sanity stage/verdict separate from the normal
review recommendation. Missing requirements cannot yield sanity PASS. Neither command implies
publication or repairs; the standalone assessment completes even when sanity fails.

## Reuse instead of rediscovering

The installed skill entry points route agents to version-scoped CLI/JSON recipes and explicit
managed-browser selection. Reuse recipes, not stale issue/review/auth/deployment results.
Project-specific startup, database, tenant and account facts remain in local project guidance.

For standup, set `CODE_ROOT` to a repository or the directory containing your checkouts:

```sh
python3 ~/.omp/agent/skills/standup/scripts/collect.py --root "$CODE_ROOT"
```

The collector emits timestamped evidence separately from untimed worktree/assignment context,
and reports unavailable or truncated sources. Use its records with session/memory evidence;
it does not write issues or decide what work is complete. Python 3.9+ and the existing Git,
GitHub CLI and optionally Linear CLI are used; no new Python dependencies are needed.

The [CodePipeline monitoring recipe](skills/execute/reference/ops-facts.md#aws-codepipeline-one-execution-one-revision)
uses the bundled waiter with an explicit pipeline, execution, revision, AWS profile and region.
It reports terminal failure or timeout without starting/retrying deployments.

Use `execute staging-check <ticket/PR/sha>` for “has this landed on staging yet?”
The [canonical staging check](skills/execute/reference/staging-check.md) follows the change into
an actual deployment, including later descendant revisions, and separates deployed, deploying,
not deployed and unknown. It distinguishes historical deployment from current runtime identity;
merged PRs, branch membership and green builds are not deployment proof. A status question
does not start a deployment, application acceptance run or watcher.

PR bodies use the shared [PR-description contract](skills/pr-description/SKILL.md), also linked
from `brian-voice` for callers outside execute. Try `/skill:pr-description` with a current diff,
purpose and verified results to draft without publishing. The [offline trial cases](skills/pr-description/reference/examples.md)
cover a version bump, connected changes, a data repair and deliberately misleading drafts.
Candidate examples need Brian's style feedback; they are not labeled approved. The next five
authorized PRs track first-draft acceptance in the existing local workflow record, not this repo.


## Check the workflows

```sh
python3 tests/install.py
python3 tests/standup.py
python3 tests/pipeline.py
```
