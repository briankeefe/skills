---
name: execute
description: Project-neutral development workflows for `execute <command>`: tickets, PR summaries/reviews/updates, E2E tests, sanity checks, project planning, documentation, release membership and local reproduction. Also use for questions about whether an issue/PR/commit is in a release, how to reproduce a change locally, or project operations. Discover the repository, issue provider and tools from current context rather than assuming an organization or stack.
---

# Execute Toolkit

Use the matching workflow with active harness/repository rules and the user's current authorization.

## Dispatch

Match the longest named command prefix below before interpreting a ticket and pass remaining
arguments unchanged. Empty input or `help` shows this table without starting work.
A bare PR URL routes to `pr-review.md`; a bare issue URL, provider-recognized ID (for example
`ENG-2612`, not a required prefix), or resolvable ticket name routes to `ticket.md`.
Resolve names with the configured tracker and ask when a name is ambiguous. Unknown commands or
unrecognized URLs show help. An explicit command wins: `local-repro <PR_URL>` reproduces; it
does not post a review.

| Invocation | Reference doc | Purpose |
|---|---|---|
| `execute help` | (this file) | Show commands |
| `execute <ticket-ID/name/issue-URL>` | `reference/ticket.md` | Fetch, plan, implement, verify, review, PR |
| `execute pr summary [scope]` | `reference/pr-summary.md` | Summarize your open PRs |
| `execute pr review [PR_URL]` | `reference/pr-review.md` | Review with Conventional Comments |
| `execute pr review [PR_URL] --sanity` | `reference/pr-review.md` | Review plus the canonical requirements sanity assessment |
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

Reference paths resolve as `skill://execute/reference/<doc>`.

"Has this commit landed on staging?" routes to `staging-check.md`: `release-check` proves branch
reachability, while `staging-check` correlates the change with actual deployment provenance.

Standalone `execute sanity check` runs in one fresh Sonnet 5.6 reviewer session; see **Fresh reviewer for
standalone checks** in `reference/sanity-check.md`. Built-in acceptance verification and
`pr review --sanity` stay in the working session, except for the one fresh assessment required
before marking an executed PR ready.

## How the gates fit together

Read-only commands (reviews, sanity checks, release/staging checks, summaries) stay read-only and
end at their verdict or answer, unless the user authorizes further action. Authorized
implementation owns its work through acceptance. The verification sections below share one
evidence pass per relevant state rather than each adding its own round of checks, and none of
them grants data, spend, publication or tracker-write authority beyond what the user gave.

## Consult Opus 5.5 before planning

Only Opus 5.5, Sonnet 5.5 and DeepSeek V4.1 Flash are approved, plus Sonnet 5.6 for the sanity
check reviewer, and all Anthropic models run through Bedrock (AWS profile `kubera`). Direct
Anthropic and OpenAI accounts stay signed out.
Before settling a substantive plan, gather minimal read-only context and get one read-only
planning consultation from Opus 5.5:

1. **T3 first.** If T3 tools are available, use `delegate_task` with the `omp` provider and the
   advertised Bedrock Opus 5.5 model from `orchestrator_capabilities`. Follow the returned
   waiting contract and read the completed result before finalizing the plan.
2. **Vanilla Claude Code fallback.** If T3 or that model is unavailable or the consultation
   fails on access/model availability, use the installed `claude` CLI, which is configured for
   Bedrock in `~/.claude/settings.json` (`--model opus` resolves to Opus 5.5). It needs a live
   `aws sso login --profile kubera` session. When the CLI supports these options, run it as a
   background job in the assigned worktree:

   ```sh
   env -u ANTHROPIC_OAUTH_TOKEN -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u ANTHROPIC_BASE_URL \
     claude --model opus --print --permission-mode plan --output-format json "<planning brief>"
   ```

   Model access is proven only by a consultation that succeeds without substitution. Wait for that
   process to exit and read its full output and exit status. Leave out `--bare`, permission bypass,
   `--resume`, `--continue`, credential extraction and any second session to retrieve the result.
3. **Normal model last.** If neither route provides Opus 5.5, note the concrete failures in the
   plan and plan with the current model. Keep going without retrying, switching the session's
   model or asking the user for access.

Brief the consultant with the request, requirements/invariants, inspected code flow, repo/worktree
and base, applicable instructions, unrelated changes to preserve, and evidence constraints. Ask for
the simplest complete approach, material risks and missing decisions, and limit it to reading:
no edits, setup, tests, services, data changes, tracker writes, publication or delegation. Its
advice is input: check claims against evidence, own the plan and take product questions to the
user. The consultation does not authorize implementation or replace user agreement, acceptance
checks or required PR reviews. Reuse a completed consultation on resume; consult again only after a
material change.

## Pre-work Socratic checkpoint

Before an implementation or other mutating workflow, the user and agent agree on the task's
before, after and architecture. This is a discussion that builds understanding, not repeated
"is this ok?" rounds. Read-only commands skip it.

Until it closes, limit work to the read-only discovery needed to ground it (request, ticket,
relevant code, existing evidence, the Opus consultation) plus creating and locally previewing the
explanation page. Answer repository facts yourself rather than asking the user.

Always explain on a local Brew page written per `reference/explain-approach.md`: context, a
before/after worked example, a flowchart and the recommendation. An inline chat explanation does
not replace it. Chat carries the takeaway, link and the agreement question.

Ask about unresolved requirements or material tradeoffs; otherwise ask once for agreement to the
complete approach. Agreement must be explicit: silence, a preselected option or the original
execute request does not count, but a go-ahead reply to it ("ok", "go", "do that") does. Don't
repeat that implementation is paused while waiting. Once agreed, record the before, after and architecture
in the task plan and proceed; reuse that agreement on resume and reopen only for a material change.
A request to skip the quiz waives only this checkpoint.

## Working agreement and handoffs

### Messaging default

Applies to every execute command, including reviews, status answers and testing handoffs:

- Answer in 1–3 short lines. Lead with the result or decision in plain words, defining any term
  the reader hasn't seen. Include only material risks, blockers or required action. End with the
  PR URL for any PR, review, CI or merge state, and the ticket URL in completion and staging
  handoffs. Keep reviewer labels (P1/P2), run IDs and SHAs in the task record unless asked.
- No preamble, progress narration, recap, repeated user request or unsolicited explanation.
  The user will ask for more context. Send required publication/staging handoffs, not routine
  milestone updates; keep working without narrating tool calls or waits.
- Keep required evidence and detailed workflow outputs in the existing task record, report or
  testing guide, not a chat checklist. A reference's required output fields are a completeness
  contract for that artifact, not a reason to expand chat. Surface material verification gaps
  and decisions in chat; never hide them behind a link.
- Expand only when the user asks for detail or the requested deliverable requires it.
  Brevity changes presentation, not scope, verification, authorization or ownership.

### Task records and ownership

- Put substantive explanations, plans, decisions and reports on concise local Brew pages; chat
  carries the takeaway, link and exact question or blocker. Brief acknowledgments can stay in
  chat, and an explicit request for inline content wins. Reuse the task's page. A local page grants
  no publication authority.
- Keep **Must deliver**, **Must preserve** and **Not included** in the task plan, sourced from the
  request, ticket/comments and later decisions, and carry the full scope through implementation
  and sanity checking. An approved change to one expectation leaves the others in force. Record
  source-backed invariants (grouping/order, identity, precedence, preserved behavior), known
  failures and working verification commands there too. Consult them before a repair or handoff
  so settled contracts and failed invocations are not rediscovered; update only facts that new
  evidence invalidates.
- Own authorized execution through acceptance under **Bounded assessment and closeout** in
  `reference/sanity-check.md`: failures, stale evidence and review findings are work to resolve.
  A progress update, finished review or milestone does not end that ownership. Before yielding, name one of: completion, an evidence-backed no-progress stop, the exact user
  decision needed, or the external prerequisite blocking all remaining work. Something you can
  start, retry or fix in scope (a local service, a PR, a CI wait) is not a blocker until tried.
  A user question about an in-scope next step ("should we put up the PR?") means do it, except
  sensitive actions under **Scope and authorization** (tracker writes, merge/deploy, spend,
  production data, outreach), which need an explicit yes. Never end on "want me to…?" for in-scope
  work. Continue independent work when only one criterion is blocked. Read-only commands complete
  on their verdict.
- When the user corrects one instance, restate the general rule in one line and apply it to every
  instance in scope before rebuilding, re-recording or re-verifying.
- After a verified fix, ask yourself (not the user) what was learned that code and tests won't
  explain. Capture only a non-obvious, durable, material lesson whose loss risks a repeated mistake
  or rediscovery; most tasks yield none. Prefer a regression test or runbook update; otherwise
  update the repo's canonical lessons location (fallback `docs/lessons/<topic>.md`) with
  constraint, evidence, failed and working approach, and retirement condition, written with the
  change before final evidence binds. Project knowledge stays in the project within existing
  authorization; machine coordinates stay in local runbooks; credentials and patient/customer data
  stay out of both. No new document, agent or gate. Read-only commands may only name a candidate.
- When reporting applied changes, name where (local worktree, isolated data branch, staging or
  production) rather than saying only "applied".

## Discover once, reuse

- Read repository instructions and relevant project docs before editing. Resolve the repo/host
  from an explicit URL, the assigned worktree, remotes and ticket links; a URL naming a different
  repo wins over the current one. The assigned project/worktree is the default; ask which
  repository only when evidence conflicts or leaves the target ambiguous, not because a new
  session began.
- Resolve the issue provider, workspace and ID format from the URL and local configuration. Use
  verified local recipes and `reference/tool-recipes.md` for issue/PR reads, Linear 2.6.0 and
  managed OMP browsers. Check versions once; read targeted `--help` only for an unfamiliar
  operation, version drift or a contradictory result. Authentication, issue/review state and
  deployment evidence always need fresh reads; verify that auth, flags, JSON fields and database
  integrations exist before relying on them.
- Reuse the assigned branch/worktree. Otherwise discover the base from repository metadata and any
  documented project branch rather than assuming `master`, `main` or a release name. Verify remotes
  before network writes. If release timing changes the strategy and is unstated, ask whether this
  targets the normal next release or something faster.
- Derive runtime, package manager, commands and doc locations from repo instructions, manifests,
  lockfiles and pinned versions; never install a runner to fit this toolkit. Reuse instructions
  already in context; after compaction or changed guidance, reload only what is missing and keep
  its source pointer in the task record. Never cache authorization, auth or live task state.
- Before planning, retrieve relevant durable lessons from where the repo keeps them (regression
  tests, runbooks, docs, agent guidance, `docs/lessons/`) and machine facts from local runbooks.
  A lesson is a lead: validate it against the current tree. Fix or retire a stale record under the
  closeout rule in **Working agreement and handoffs**, only within authorized execution; retrieval
  grants no write authority.
- Missing context: exhaust repo/tool evidence, then ask one focused question. Report unavailable
  credentials or services without guessing values or exposing secrets.

## Evidence before edge-case escalation

Before raising a speculative edge case, adding defensive logic for it, or making it a required
acceptance case, look for evidence:

- Check requirements, reported incidents, relevant code/tests and existing evidence first. A
  user-reported failure is already evidence; it needs no reproduction or new data example.
- If occurrence is still uncertain, search for a real example with existing tools and a narrow,
  authorized read-only query bounded by environment, tenant, dates, predicates and rows; prefer
  counts and minimal fields. Skip broad production scans, mutations, fixtures and paid calls for
  hypotheticals. This grants no new data access.
- If found, report a sanitized example, count with its search scope, and impact. Keep credentials
  and patient/customer data out of chat, PRs and docs.
- If not found, record **not observed in the searched scope** and, absent a sourced requirement
  or concrete correctness/security/data-integrity concern, skip the defensive code and keep the
  baseline unchanged. Missing access or incomplete searches mean **unverified**, not absent.
  Name that limit and continue independent work, asking only the focused question an in-scope
  decision needs.
- Explicit requirements and concrete correctness/security/data-integrity evidence stay actionable
  without a production occurrence; an empty search never dismisses a reported bug or material risk.

## Feasible live verification

Before proposing live/paid verification limits or admitting the first case:

- Use the smallest complete set of required cases and existing API/UI/database observations.
  Name the remaining checks and a stop condition in the plan. Cover each criterion with one
  representative sample first; scale only when a criterion requires volume. Estimate any check
  over ~15 minutes up front and report progress as observed counts, not ETAs.
- Nondeterministic journeys need the three-run batch under **Three independent runs for
  nondeterministic acceptance** in `reference/sanity-check.md`; one good output is not acceptance.
- Check whole-path resource bounds, including retries and already-admitted async work. Separate
  observed usage from a conservative bound, and stopping admissions from enforcing a ceiling inside
  a running job. Unknown or unenforceable bounds are not guarantees.
- Settle feasibility/spending tradeoffs before requesting approval. If a limit cannot be honored,
  pause new admissions and present concrete options rather than exceeding it, dropping cases or
  building accounting/telemetry to justify the trial. Spending approval is not a PASS: unexercised
  cases stay unverified while independent work continues.

## Proactive thermo-nuclear quality

For ticket implementation, PR revisions/shepherding, E2E generation, project planning, PR reviews
and sanity checks, read `reference/code-quality.md` before planning or evaluating code. Apply its
bar during design, then review the complete in-scope change before initial publication and each
code revision. Record material decisions and finding dispositions in the existing plan or review
report. This local pass complements the repository's post-PR gate in `reference/review-loop.md`;
it does not replace it.

## Red/green TDD

Behavior-changing implementation must use red/green TDD, because a test that never failed proves
nothing about the fix:

1. **Red:** Before editing production code, add the smallest behavior-level test or throwaway
   check and confirm it fails for the intended reason. Encode a user-reported failure directly.
2. **Green:** Make the minimum source change and rerun the exact red check until it passes.
3. **Refactor:** Clean up after green, then rerun the affected check.

Keep the test only if it meets the repository's test-value bar; otherwise remove the throwaway
check after verification. Documentation, metadata and
mechanical changes are exempt; behavior-preserving refactors use a characterization check that
passes before and after.

## Acceptance gate for publishing and revisions

**Bounded assessment and closeout** and **PR readiness versus rollout completion** in
`reference/sanity-check.md` are the canonical policy for baselines, locked oracles, evidence reuse,
blockers, repairs and stage. Required verification and current-head reviews block readiness; a
draft PR may publish with named FAIL/BLOCKED criteria (below). Runbooks own helper syntax, not policy.

Bind final evidence to a settled state: finish code, generated output, formatting and mutating
hooks first, then commit (when authorized) or explicitly bind the uncommitted state without
claiming a committed head. Capture final evidence once the state is settled rather than
repeatedly while it changes; later changes invalidate affected evidence under the reuse policy,
and required checks are never skipped to avoid recapture.

Before creating a draft PR, list every acceptance criterion from the ticket and later decisions and
personally exercise each feasible one on the running surface where it is observable, including
named negative, scope and persistence cases. Required cases are sourced criteria and named cases;
derived edge cases follow **Evidence before edge-case escalation**. For stateful work, follow the
same record through edit, visible result, save, reload and reopen. Record the result and environment
per criterion. Tests, builds, demos, code reading and reviewer approvals support this pass; they do
not replace it. A criterion still failing or unexercisable after an in-scope fix attempt does not
block the draft PR: publish it within existing publication authorization, with that criterion
marked FAIL/BLOCKED in the testing guide and PR body.

If a criterion stays unmet and the next credible remedy exceeds authorized architecture, scope,
spend or a stated constraint, pause that remedy and report a feasibility blocker: criterion and
source, failing evidence, fixes tried, why the next step is out of bounds and what remains unproven
(failed trials do not prove impossibility). Pause only that remedy and continue ordinary authorized
fixes. Offer: authorize the remedy, revise the criterion or constraint, or split/defer the work.
Unmet criteria stay FAIL/BLOCKED, never quietly narrowed or reported as complete. Record an
approved revision as a requirements change with its source, keep the original history, update
affected cases and re-exercise affected evidence; a decision is not passing verification.

After a PR revision, re-exercise the affected criteria and connected behavior the edit could
change, and reconcile the full criterion list against the current head before accepting a
revision, replying that feedback is addressed or marking ready. A green check or a previous
head's evidence is not enough for any of those. Repeat on staging when the change reaches it; staging
catches environment differences, not skipped pre-PR checks.

## PR descriptions

Write every new or updated PR body with `skill://pr-description`, as a fresh draft from the current
diff and verified results. It owns the writing contract, claim check and saved-body readback for
initial publication, revisions and readiness.

For user-visible changes, use `skill://pr-screenshots` before editing to plan and capture the
base state, then publish verified inline Before and After screenshots with the authorized PR.

## Testing handoffs

Send a testing handoff in chat when the initial draft PR is published, after each published
revision, and when deployment evidence confirms the change reached staging, without waiting for
the review loop or a request. Authorized work and the agent's own verification continue.

For full ticket executions, `skill://brew-test` owns the guide's content, format, coverage and
verification. Prepare and verify it before the first draft-PR handoff and refresh the same page for
revisions, completion/blockers and staging. Read-only commands inspect an existing guide and
create one only on request.

Follow **Messaging default**: result/environment and PR state/link; testing guide link with the
first action; material gap or decision, if any. Put revision binding, exercised original journey
and preserved control, acceptance result and evidence level (self-verified or independent),
oracle changes, changed journeys and connected checks in the same guide/task record.
Tenant/role, prepared records, numbered journeys and backend-only limits belong there too.
Use only real URLs and confirmed deployments; a build does not prove deployment and an
unreachable runtime is not ready. Keep source tests, simulated transitions, real saved results
and live generation distinct; test counts alone do not establish behavior.

Guide walkthroughs share the acceptance pass under **Walk the testing guide** in
`reference/sanity-check.md`. Confirm deployment provenance before the staging handoff. The PR body
stays short per `skill://pr-description`; link longer instructions only when reviewers can access them.
Handoffs add no deployment authority; PR monitoring ends per **Watch open PRs until mergeable**.

## Wait for CI after publication

Authorized ticket execution, PR revisions and shepherding own current-head CI through completion
after initial PR publication and every subsequent push. Do not stop at "pushed", "checks running"
or reviewer approval, and do not wait for the user to request monitoring. Send the immediate
testing handoff as usual, then continue the work.

- Record the published head SHA; discover applicable workflows and required checks from repo
  configuration and fresh host metadata. Wait until they finish; no checks yet is not success, and
  a short registration delay is not a blocker (recheck at the normal interval).
- Wait with the host's blocking watcher or completion notifications (**GitHub CI waiting** in
  `reference/tool-recipes.md`), never a busy loop; reattach rather than duplicate. A watcher
  timeout is not a CI timeout: re-read state and resume without rerunning jobs. Do independent
  authorized work meanwhile, and consume the result before the completion handoff.
- On failure, inspect jobs and logs, fix and verify in-scope causes within existing authorization,
  push and wait on the new head. Never blindly rerun, weaken or bypass required CI. Report
  unrelated/infrastructure failures with evidence; they authorize no broader repair and don't make
  required checks pass.
- Re-read head and checks immediately before readiness/completion; a changed head invalidates the
  binding. Required checks must pass (cancelled/missing/skipped/neutral only where repo rules allow);
  report non-required failures separately rather than calling all CI green.
- Report a blocker only when access, manual action, repeated infrastructure failure or inability
  to observe CI persists after these recovery steps, with head, run links, states and attempts.
  Never treat a timeout as success or claim readiness with a required check pending.

This is a publication gate, not another acceptance/review round or deployment watcher. It does
does not reset the PR review budget, authorize merging/deployment or start monitoring for read-only
status/review/sanity commands. Explicit user stop/wait limits still apply.

## Watch open PRs until mergeable

Every PR that execute publishes, revises or shepherds stays subscribed to CI and review/approval
updates until the host reports it explicitly mergeable (on GitHub: open, not draft and
`mergeStateStatus` `CLEAN`), it is merged or closed, or the user stops monitoring. Reaching
ready-for-review, review budget exhaustion or a reported blocker does not end the subscription.

- Use the host's PR watch/subscription or supported completion notifications, never a busy loop
  or sleep polling. Reattach to an existing subscription rather than duplicating it, and
  unsubscribe once an end condition holds.
- On each update, re-read the current head, checks, reviews and mergeability, then act only
  within existing authorization: a new head re-enters **Wait for CI after publication**; new
  feedback follows `reference/update-pr.md` triage; anything else is reported.
- Notifications are information, not authority. They never authorize merging, deployment,
  new review attempts past the applicable cap, broader fixes or tracker updates.
- Report a material change (new failure, new blocking review, conflicts, became mergeable) in
  one short message; stay silent on noise. Read-only status/review/sanity commands do not start
  a subscription.

## Scope and authorization

**Assignment gate.** `execute <ticket>` starts only if the ticket is assigned to the current user
in the tracker. Read the live assignee first, before planning, consultation, setup, worktrees or
edits. If it is unassigned or assigned to someone else, stop with one line naming the assignee and
do no work. Do not assign it yourself; assigning is a tracker write and needs the user's explicit
authorization for that ticket. Read-only commands (`pr review`, `sanity check`, `pr summary`,
`next task`, status answers) are exempt. If the tracker can't be read, report that and stop rather
than assuming assignment.

`execute <ticket>` authorizes implementation once the **Pre-work Socratic checkpoint** closes.
After that, proceed without further approval rounds; ask again only for unresolved requirements,
material changes to the agreement, or sensitive actions not yet authorized.

Follow the harness's tool and delegation rules, inline first. Native task subagents are not Foreman
workers; keep an assigned worker's worktree/session. Give delegates narrow ownership, the symbols
already inspected and the open acceptance cases, and ask for a short evidence handoff. In long
sessions, keep a compact record of what is verified and what remains.

Tracker updates are never automatic. Publishing needs authorization once, not repeated confirmation.
Create draft PRs, keep the author assigned and use the assigned publication mechanism unless told
otherwise. Reviewer identities/triggers are repository-local: report a missing optional reviewer
and proceed, without borrowing another project's configuration, and distinguish a posted trigger,
a recorded request and a completed review. Never merge. `reference/review-loop.md` grants its exact
review comments, fixes, pushes, replies and the conditions for changing the draft flag.
The draft-to-ready transition is automatic at the point specified by that workflow, unless the
user explicitly asked to keep it draft. Some integrations require a non-draft PR before starting
review; GitHub's draft flag is not Execute's review verdict. Never merge.
