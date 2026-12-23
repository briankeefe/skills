# Sanity Check and Acceptance

`execute sanity check [scope]` assesses completed work against its requirements; this file also
governs acceptance during ticket work and PR revisions. A check is read-only: it reports; edits and
publication come from an already authorized execution.

## Fresh reviewer for standalone checks

An explicit `execute sanity check` runs in one fresh reviewer session with a self-contained brief
and no inherited conversation (no fork, resume or reuse). If isolation is unavailable, report that
blocker; don't check in the current conversation. Isolation covers conversation only. Use the
reviewer model named in local settings, set or confirmed in the delegation; if it is unavailable,
report that blocker rather than substituting (none named: report that too).

The parent hands over sources, not a verdict:

- request/ticket, requirement sources, approved decisions and scope changes;
- repo/worktree, base, exact head, and any in-scope uncommitted diff labeled as such;
- applicable instructions and authorization limits, this workflow, the complete diff;
- verification records (actions, results, environment/revision, gaps), testing guide, frozen
  baseline and repair history;
- the oracle-change list and the output of `python3 <execute skill dir>/scripts/oracle-tripwire.py
  --base <base> --baseline-dir <acceptance dir>/oracle-baseline --oracle <guide> --oracle
  <acceptance record> --list <oracle-change list>`. The reviewer checks each flagged path against
  its source; an UNDECLARED path or an unsourced declared one is a finding.

Leave out the implementer's conclusions, proposed verdict, reassurance and why-it-works narrative.
Where records mix facts and conclusions, pass the facts and keep approved decisions, known
failures and required cases; a reviewer handed a hypothesis tends to confirm it. Pass approved revisions and reasons as claims to verify. The reviewer reads sources and change
itself, checks evidence applicability, stays read-only and returns stage, verdict, sourced
findings, observed verification and gaps. The parent relays it as-is and never launches another
reviewer for a better verdict on the same head. An unchanged invocation returns the prior verdict.
The assessment resets neither repair history nor review budget.

`pr review --sanity` and built-in ticket/revision verification run in the working session, except
the **readiness gate**: before marking an executed PR ready, run this fresh assessment once on the
final head. **Independent verdicts stand:** an independent FAIL or BLOCKED holds for that head, and
the implementer's recheck or explanation can't overturn it. After an evidence-backed repair, a
fresh assessment of the new head (affected cases plus the original finding) replaces it. Label
self-verification as such; only a fresh-session verdict is independent. Your own checks are
self-graded and built around the change, so they never replace the readiness gate.

## Acceptance gate for publishing and revisions

Runbooks own helper syntax, not this policy.

- **Bind evidence to a settled state:** finish code, generated output, formatting and mutating
  hooks, then commit (if authorized) or explicitly bind the uncommitted state without claiming a
  committed head. Capture final evidence once, not repeatedly while things change; later changes
  invalidate affected evidence, and required checks are never skipped to avoid recapture.
- **Before the draft PR,** list every criterion from the ticket and later decisions and personally
  exercise each feasible one on the running surface where it is observable, including named
  negative, scope and persistence cases. Required cases are sourced criteria and named cases. For
  stateful work follow one record through edit, visible result, save, reload and reopen. Record
  result and environment per criterion. Tests, builds, demos, code reading and approvals support
  this; they don't replace it.
- A criterion still failing or unexercisable after an in-scope fix attempt doesn't block the draft
  PR: publish (if authorized) with it marked FAIL/BLOCKED in the guide and PR body. Required
  verification and current-head reviews do block readiness.
- If the next credible remedy exceeds authorized architecture, scope, spend or a stated constraint,
  pause only that remedy and report: criterion and source, failing evidence, fixes tried, why the
  next step is out of bounds, what remains unproven (failed trials don't prove impossibility).
  Offer: authorize it, revise the criterion or constraint, or split/defer. Never quietly narrow. An
  approved revision is a sourced requirements change: keep the history and re-exercise affected
  evidence; a decision is not a passing check.
- **After a revision,** re-exercise affected criteria and connected behavior on the running
  surface, including named negative and stateful cases, record result and environment (user
  testing doesn't replace this), and reconcile the
  full list against the current head before accepting it, replying that feedback is addressed, or
  marking ready. A green check or a previous head's evidence isn't enough. Repeat on staging when
  the change reaches it; staging catches environment differences, not skipped checks.

### Feasible live verification

Before proposing live/paid limits or admitting the first case:

- Use the smallest complete set of required cases and existing API/UI/database observations; name
  them and a stop condition in the plan. One representative sample per criterion, scale only when
  volume is the criterion. Estimate checks over ~15 minutes up front; report observed counts, not
  ETAs.
- Bound the whole path, including retries and already admitted async work. Separate observed usage
  from a conservative bound, and stopping admissions from enforcing a ceiling inside a running job.
  Unknown or unenforceable bounds are not guarantees.
- Settle feasibility and spend tradeoffs before asking approval. If a limit can't be honored, pause
  admissions and give concrete options; never exceed it, drop cases or build telemetry to justify
  the trial. Spend approval is not a PASS.

## Bounded assessment and closeout

Keep this in the task plan, acceptance record or PR report.

- **Freeze the baseline.** At the start, record sourced A/C, decisions, named examples and material
  affected-behavior checks. Add a required check only for a new sourced requirement or a material
  defect or correctness/safety gap in the changed path, with its evidence. Suggestions, polish and
  pre-existing debt are nonblocking. Removing or downgrading a case needs a sourced owner-approved
  revision. Keep the original failing action/input and independent expected outcome, including
  natural requests and conversation order for LLM behavior; "adjust" a failure means repair it, not
  swap the journey. When guide and record exist, snapshot them with `scripts/oracle-tripwire.py
  --freeze --baseline-dir <acceptance dir>/oracle-baseline --oracle <guide> --oracle <record>`;
  snapshots are never overwritten.
- **Oracles are locked.** Guide expectations, acceptance cases, fixtures, and assertions, inputs
  and waits of tests that existed at the base are the grader; editing it to reach green is how
  agents hide regressions. Navigation/copy corrections keeping action and outcome are fine. Any
  other change to an existing oracle (including an added wait/retry) goes in the **oracle-change
  list** with its source; changed expectations or required actions need owner approval, and your
  own reading of a contract is only a proposal. Run the tripwire (same `--baseline-dir`/`--oracle`)
  before each handoff and revision and report the list. Several old tests needing the same new
  wait or mock means the product likely gained an unwanted gate: diagnose the product first.
- **Keep blockers local.** Name the exact input, oracle, access or authorization each BLOCKED case
  needs and keep checking the others. Named examples use their source-backed expectations; a
  quantitative benchmark needs an approved corpus, denominator, rubric and threshold, or it blocks
  whole-scope readiness until revised or split. In authorized execution, starting an owned local
  service and running ordinary checks are your job: attempt them or name the access/safety boundary
  before calling something external. An unsafe fixture probe blocks only that probe. Read-only
  checks gain no setup, paid-call or mutation authority.
- **One evidence pass per relevant state.** Reuse an observation only after code, requirements,
  fixtures/data, runtime/role and model/prompt/context still match. Retry a transient
  infrastructure failure once, keeping the interrupted attempt; a completed behavioral failure is
  never infrastructure. Don't regenerate paid output or relaunch reviewers to get green. Safety
  preflight and evidence integrity still apply, and stale receipts stay unverified. Exercise missing
  feasible deterministic cases once; after a relevant change or new evidence, reassess only affected
  cases.
- **Three independent runs for nondeterministic acceptance.** Each required affected journey with
  nondeterministic behavior needs three end-to-end runs at the same implementation, runtime, model
  and prompt state. Predeclare inputs, action sequence, expectations and configuration. Start each
  from a fresh chat or safe reset (replays, reopened answers and fixed seeds aren't independent).
  Check each run's visible result and every required downloaded/persisted artifact: values,
  identities, rows and columns, not counts. All three pass, or the batch fails: stop, keep every
  outcome, diagnose; no coaching, tuning, discarding or outvoting. After an evidence-backed repair
  run a new batch; never combine states. Deterministic checks still apply; reuse a complete
  applicable batch. If limits allow fewer than three, the criterion stays unverified. Three is a
  minimum, not statistical proof.
- **Own repairs.** The authorized owner fixes in-scope defects and guide/verification gaps without
  asking again, looping until every required criterion passes or an evidence-backed blocker
  remains. No default repair-round cap; owner limits, scope, spend and sensitive-action boundaries
  hold. If a repair breaks connected behavior, reconcile both through the shared owner/state
  contract before another edit; a narrower green check isn't progress while preserved behavior is
  broken.
- **Bound attempts by evidence, not a counter.** Before each grouped repair record the failing
  criterion, supported cause, remedy and recheck; keep attempts and outcomes across heads, agents
  and invocations. Progress is new evidence for a materially different remedy, not a new commit,
  rerun or rewording. With no credible authorized remedy, stop that criterion, finish other work
  and report evidence, attempts, the missing decision and smallest options. PASS comes only from
  passing evidence. None of this consumes or resets the PR review budget or substitutes for
  approvals or publication gates; at the review cap, hand off blockers and start no further cycle.

A standalone check ends at its verdict; that completes the assessment, not the ticket, and resumes
no earlier authorization. Inside an active execution the owner continues repairs unless a pause or
report-only handoff was requested.

## 1. Establish what is being checked

Read the request/ticket, approved plan and later decisions, instructions, complete change and
evidence. Derive base and files from the assignment or PR, not the last commit. Reconcile **Must
deliver / Must preserve / Not included** with sources and approved changes. If requirements or
scope can't be established, **STOP** and ask for the specific missing information; code style never
earns PASS.

### PR readiness versus rollout completion

By default assess **implementation readiness**, not production rollout. A data-repair PR can PASS
when demonstrated against every in-scope A/C on representative isolated data, with reviewed
record selection, preserved invariants, an operator procedure, exercised
stale-input/repeat/resume/recovery behavior and a backup or rollback path. A script's existence or
unit tests alone aren't enough. Production execution and approval are separate **pending rollout**
items: they don't cause WARNING/FAIL, grant no production writes and claim no live change.
Incomplete coverage, unreviewed mappings and unapproved exclusions still block. State the stage.
For explicit rollout/operational checks, require actual results in the named target; correct a
baseline's stage only with owner approval. A blocked row passes only on evidence.

## 2. Requirements, correctness and scope

- Account for **every criterion** as satisfied, missing or unverified, with source and evidence
  level (unit, real API/database, local UI, staging, unverified). Code inspection and deploy status
  are not runtime proof; neither is a checklist or reviewer opinion.
- Re-check every approved revision that weakens a sourced expectation, especially the ticket's own
  example: verify its premise against real data. If data contradicts it or the result is still
  wrong by the ticket's intent, report a material finding and the decision needed: an approval records
  what was decided, not that it is correct.
- Check happy paths, boundaries, failures, preserved behavior, security and authorization, state ownership, data
  integrity and performance-sensitive paths.
- Judge against repository patterns, not universal style; separate defects from suggestions. Flag
  unnecessary features, abstractions, dependencies and unrelated edits without reverting user work.
- Separate in-scope from pre-existing; cite files, observable impact and calibrated confidence.
- Apply `code-quality.md` to the complete change; unresolved blocking quality findings are FAIL.

## 3. Verification

Reuse applicable results; otherwise run the smallest relevant check in a safe isolated environment
with documented commands and report the outcome.

### Keep sanity separate from broad CI

Sanity checks changed behavior against requirements; CI is a separate gate. Run broad suites,
builds, lint/typecheck sweeps or CI reruns only when the request, a sourced requirement or a repo
instruction mandates it (name it and why targeted evidence can't satisfy it); a CI job's existence isn't a mandate. Report CI status and
known unrelated or flaky failures (with evidence) separately, without rerunning them. Required CI
still gates readiness. A demonstrated regression or missing behavioral evidence blocks sanity even
if a fragile suite found it.

For bugs, confirm the original failure is prevented. For UI, inspect the actual surface and
screenshots. For stateful behavior look for one same-record journey through save, reload and
reopen/cancel, affected summary and unchanged peers, plus the likeliest boundary or negative case;
if it can't run before staging, say so. Exercise preserved consumers of shared behavior. For
polling UI observe repeated automatic checks in healthy and recovery states; a manual click doesn't
prove it. Simulated streams or state transitions prove their seams, not live model or worker
behavior.

### Walk the testing guide

For UI work the rendered testing guide is the route through the real app. Ticket work prepares it
with `skill://brew-test`; a read-only check inspects the existing one, reports a missing one and
edits only on request.

- Follow numbered actions from the stated link, tenant/role and record state (not a prefilled tab),
  using links, filters and control names as written; compare each expected result.
- Record wrong or missing navigation, prerequisites, labels or results with the step; don't
  compensate with implementation knowledge. Classify: instruction defect, app defect or unavailable
  prerequisite.
- Map each journey to criteria with results, environment/revision and blocked steps. Reuse evidence
  only if it followed these exact actions at the current state. Re-walk affected steps after guide
  or app changes.
- Do only authorized actions on safe records, restoring as needed; no production mutation, paid
  calls or destructive steps.
- A required journey that can't be followed is not PASS: inside authorized work, fix and re-verify;
  read-only, report the smallest correction.

## 4. Verdict

Lead with the stage and **PASS**, **WARNING** or **FAIL**. If a check used a simulation or another
environment, name what's unverified before what worked. Include only material findings.

- **PASS:** every requirement for the stage has evidence, relevant checks passed, no blocking
  correctness, structural or scope issue.
- **WARNING:** only nonblocking concerns or optional gaps; name them.
- **FAIL:** required behavior missing, a blocking defect, or required verification failed or
  blocked.

For each finding give criterion/source, location, evidence, impact, kind (`defect`,
`verification gap`, `suggestion`), blocking disposition and reason, and smallest next action. List
checks run and unverified criteria. A failed evidence gate is a verification gap, not proof of a
defect, and still prevents PASS/WARNING.
