---
name: execute
description: Project-neutral development workflows for `execute <command>`: tickets, PR summaries/reviews/updates, E2E tests, sanity checks, project planning, documentation, release membership and local reproduction. Also use for questions about whether an issue/PR/commit is in a release, how to reproduce a change locally, or project operations. Discover the repository, issue provider and tools from current context rather than assuming an organization or stack.
---

# Execute Toolkit

Use the matching workflow with active harness/repository rules and the user's current authorization.

**Local settings:** if `~/.omp/agent/execute-local.md` exists, read it first. It names planning and
reviewer models, repository runbooks (including review gates) and demo tooling; such settings never
go in this skill.

## Dispatch

Match the longest command prefix before reading anything as a ticket, and pass remaining arguments
unchanged. Empty input or `help` shows this table and starts nothing. A bare PR URL routes to
`pr-review.md`; a bare issue URL, provider-recognized ID (`ENG-2612`, any prefix) or resolvable
ticket name routes to `ticket.md` (resolve names with the configured tracker; ask if ambiguous).
Unknown commands or URLs show help. An explicit command wins: `local-repro <PR_URL>` reproduces;
it does not post a review.

| Invocation | Reference doc | Purpose |
|---|---|---|
| `execute help` | (this file) | Show commands |
| `execute <ticket-ID/name/issue-URL>` | `reference/ticket.md` | Fetch, plan, implement, verify, review, PR |
| `execute pr summary [scope]` | `reference/pr-summary.md` | Summarize your open PRs |
| `execute pr review [PR_URL]` | `reference/pr-review.md` | Review with Conventional Comments |
| `execute pr review [PR_URL] --sanity` | `reference/pr-review.md` | Review plus the requirements sanity assessment |
| `execute update-pr [PR_URL]` | `reference/update-pr.md` | Address actionable reviewer feedback |
| `execute shepherd-pr [PR_URL] [--review-budget N]` | `reference/review-loop.md` | Wait, fix and re-review through the repository's review gate |
| `execute actionable pr [scope]` | `reference/actionable-pr.md` | Find PRs with unaddressed feedback |
| `execute e2e test [flow]` | `reference/e2e-test.md` | Exercise a flow and generate a test |
| `execute sanity check` | `reference/sanity-check.md` | Check completed work against requirements |
| `execute init project NAME` | `reference/init-project.md` | Plan project dependencies and execution |
| `execute next task NAME` | `reference/next-task.md` | Identify the next available task, do not start it |
| `execute update project NAME` | `reference/update-project.md` | Refresh project documentation |
| `execute docs [topic]` | `reference/docs.md` | Draft project documentation |
| `execute release-check <ticket/PR/sha> [target]` | `reference/release-check.md` | Check release membership or missing changes |
| `execute staging-check <ticket/PR/sha>` | `reference/staging-check.md` | Check whether a change has deployed to staging |
| `execute local-repro <ticket/PR>` | `reference/local-repro.md` | Bring up the relevant local stack and verify |
| `execute ops [question]` | `reference/ops-facts.md` | Consult project-local operational guidance |
| `execute clean worktrees` | `reference/ops-facts.md` § Worktree cleanup | Save local work, then remove stale worktrees |

Reference paths resolve as `skill://execute/reference/<doc>`. "Has this landed on staging?" is `staging-check.md` (deployment provenance), not `release-check.md` (branch reachability).

## Where shared rules live

Mutating work reads these as it reaches them:

| When | Read |
|---|---|
| Before any mutating workflow | `reference/planning.md`: agreement checkpoint, consultation, explanation |
| Before writing or reviewing code | `reference/code-quality.md`: red/green TDD, edge-case evidence, quality bar |
| From the start of implementation | `reference/sanity-check.md`: acceptance gate, evidence, repair limits, verdicts |
| Before publishing and until mergeable | `reference/review-loop.md`: PR description, handoffs, CI, review gate, PR watch |

## Scope and authorization

**Assignment gate.** `execute <ticket>` starts only if the live tracker shows the ticket assigned
to the current user. Check first, before planning, consultation, setup, worktrees or edits. If it
is unassigned or someone else's, stop with one line naming the assignee. Assigning it is a tracker
write needing explicit authorization. Read-only commands (`pr review`, `sanity check`,
`pr summary`, `next task`, status answers) are exempt. If the tracker can't be read, report that
and stop.

- `execute <ticket>` authorizes implementation once the planning checkpoint closes. Ask again only
  for unresolved requirements, material changes to the agreement, or unauthorized sensitive
  actions: tracker writes, merge/deploy, spend, production data, outreach.
- Read-only commands (reviews, sanity checks, release/staging checks, summaries) end at their
  verdict or answer unless the user authorizes more. No verification section grants data, spend,
  publication or tracker-write authority.
- Tracker updates are never automatic. Publishing needs authorization once. Create draft PRs, keep
  the author assigned and use the assigned publication mechanism. Never merge.
- Reviewer identities and triggers are repository-local: report a missing optional reviewer and
  proceed without borrowing another project's. Distinguish a posted trigger, a recorded request
  and a completed review.
- Follow harness delegation rules, inline first; native subagents aren't Foreman workers. Keep an
  assigned worker's worktree. Give delegates narrow ownership and open cases; ask for short
  evidence. In long sessions record what is verified and what remains.

## Ownership

Own authorized execution through acceptance; a progress update or finished review doesn't end it. Before yielding, name one of:
completion, an evidence-backed no-progress stop, the exact user decision needed, or the external
prerequisite blocking all remaining work. Something you can start, retry or fix in scope (a local
service, a PR, a CI wait) is not a blocker until tried. A user question about an in-scope next step
("should we put up the PR?") means do it, except sensitive actions, which need an explicit yes.
Never end on "want me to…?" for in-scope work. Keep doing independent work when one criterion is
blocked.

When the user corrects one instance, state the general rule in one line and apply it to every
instance before rebuilding or re-verifying.

## Task records

- Put substantive explanations, plans, decisions and reports on one concise local Brew page per
  task; chat carries the takeaway, link and exact question or blocker. Brief acknowledgments, or an
  explicit request for inline content, stay in chat. A local page grants no publication authority.
- Keep **Must deliver**, **Must preserve** and **Not included** in the task plan, sourced from the
  request, ticket/comments and later decisions. Changing one expectation leaves the others. Record
  invariants (grouping/order, identity, precedence, preserved behavior), known failures and working
  verification commands, and consult them before a repair or handoff; update only what new evidence
  invalidates.
- After a verified fix, ask yourself what was learned that code and tests won't explain. Record
  only a non-obvious, durable lesson whose loss risks a repeated mistake (most tasks yield none):
  prefer a regression test or runbook, else the repo's lessons location (fallback
  `docs/lessons/<topic>.md`) with constraint, evidence, failed and working approach, and retirement
  condition, written before final evidence binds. Project knowledge stays in the project; machine
  coordinates in local runbooks; credentials and patient/customer data in neither. Read-only
  commands may only name a candidate.
- When reporting applied changes, name where (local worktree, isolated data branch, staging or
  production).

## Messaging default

Applies to every command:

- 1–3 short lines. Lead with the result or decision in plain words, defining any term the reader
  hasn't seen. Include only material risks, blockers or required action.
- End with the PR URL for any PR, review, CI or merge state, and the ticket URL in completion and
  staging handoffs. Reviewer labels (P1/P2), run IDs and SHAs stay in the task record unless asked.
- No preamble, progress narration, recap or unsolicited explanation. Send required publication and
  staging handoffs, not milestone updates.
- Required evidence and detailed outputs go in the task record, report or testing guide. A
  reference's required fields are a completeness contract for that artifact, not for chat. Surface
  material verification gaps in chat; never hide them behind a link.
- Expand only when asked or the deliverable requires it. Brevity changes presentation, not scope,
  verification, authorization or ownership.

## Discover once, reuse

- Read repository instructions and relevant docs before editing. Resolve repo/host from an explicit
  URL, the assigned worktree, remotes and ticket links; a URL naming another repo wins. Ask which
  repository only when evidence conflicts, not because a session is new.
- Resolve issue provider, workspace and ID format from the URL and local configuration. Use
  `reference/tool-recipes.md` and verified local recipes; check versions once and read targeted
  `--help` only for unfamiliar operations, drift or contradictions. Auth, issue/review state and
  deployment evidence are always read fresh; confirm flags, fields and integrations exist before
  relying on them.
- Reuse the assigned branch/worktree; otherwise discover the base from repository metadata or
  documented project branches rather than assuming one. Verify remotes before network writes. If
  release timing changes the strategy and is unstated, ask: normal next release, or faster?
- Derive runtime, package manager, commands and doc locations from repo files and pins; never
  install a runner to fit this toolkit. Never cache authorization, auth or live task state.
- Before planning, retrieve durable lessons (tests, runbooks, docs, `docs/lessons/`) and machine
  facts. A lesson is a lead: validate it against the current tree, and fix or retire a
  stale one only within authorized execution.
- Missing context: exhaust repo/tool evidence, then ask one focused question. Never guess or
  expose credentials.
