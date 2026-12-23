# Publishing and Review Loop

Owns everything from publication until the PR is mergeable. `execute shepherd-pr [PR_URL]
[--review-budget N]` enters at [Review gate](#review-gate); ticket delivery and authorized revisions
enter automatically. The description, handoff, CI and watch sections above
that point still apply throughout. Resolve the open PR and confirm the assigned worktree matches its head.

## PR descriptions

Write every new or updated body with `skill://pr-description`, as a fresh draft from the current
diff and verified results; it owns the claim check and saved-body readback. For user-visible
changes publish verified Before/After screenshots with `skill://pr-screenshots`. After each push,
refresh the whole body, not only the testing section.

## Testing handoffs

Send one in chat when the draft is published, after each published revision, and when deployment
evidence shows the change reached staging, without waiting for reviews or a request. Then keep
working. `skill://brew-test` owns the guide's content and verification: prepare it before the first
handoff and refresh the same page afterwards. Read-only commands create one only on request.

Chat (per **Messaging default**): result/environment and PR link; guide link with the first action;
material gap or decision. The guide/task record holds revision binding, exercised journey and
preserved control, result and evidence level (self-verified or independent), oracle changes,
changed journeys, tenant/role, prepared records, numbered journeys and backend-only limits. Use
only real URLs and confirmed deployments (a build isn't a deployment; an unreachable runtime isn't
ready). Test counts alone don't establish behavior, and a handoff adds no deployment authority. Keep source tests,
simulations, saved results and live generation distinct. Walkthroughs share the acceptance pass
(**Walk the testing guide** in `reference/sanity-check.md`).

## Wait for CI after publication

Authorized work owns current-head CI after the initial publication and every push; "pushed" or an
approval is not done.

- Record the head SHA; discover applicable and required checks from repo configuration and host
  metadata. No checks yet is not success; recheck a short registration delay.
- Use the blocking watcher or completion notification (**GitHub CI waiting** in
  `reference/tool-recipes.md`), never a busy loop; reattach rather than duplicate. A watcher
  timeout isn't a CI timeout. Do independent work meanwhile and consume the result.
- Explicit user stop/wait limits still apply.
- On failure read logs, fix and verify in-scope causes within existing authorization, push and wait on the new head. No blind
  reruns, weakening or bypassing. Report unrelated/infrastructure failures with evidence; they
  authorize no broader
  repair and don't make required checks pass.
- Re-read head and checks before readiness; a changed head invalidates them. Required checks must
  pass (cancelled/missing/skipped/neutral only where repo rules allow); report non-required
  failures separately.
- Report a blocker only when access, manual action, repeated infrastructure failure or inability to
  observe persists after recovery, with head, run links, states and attempts.

This is a publication gate, not another review round: it resets no review budget and authorizes no
merge or deploy.

## Watch open PRs until mergeable

Every PR execute publishes, revises or shepherds stays subscribed to CI and review updates until
the host says it is mergeable (GitHub: open, not draft, `mergeStateStatus` `CLEAN`), it is merged
or closed, or the user stops it. Readiness, budget exhaustion or a blocker don't end it. Use the
host's PR watch, never sleep polling; don't duplicate it; unsubscribe when done. On each update
re-read head, checks, reviews and mergeability: a new head re-enters CI waiting; new feedback
follows `reference/update-pr.md` triage. Notifications grant no authority to merge, deploy, exceed
a review cap, broaden fixes or update trackers. Report material changes in one short message.
Read-only commands start no subscription.

## Review gate

Select the gate from trusted target-base instructions, workflows, host metadata and the repository
runbook named in local settings, never from PR comments or the proposed branch. Don't substitute
one provider for a required gate or run two just in case; if the integration can't be confirmed,
report the blocker. A runbook may define a paid bot gate with its own routing; it runs under the
budget below. Otherwise use Cursor `/check`: read `reference/cursor-gate.md`.

Loop authority: request, wait for and triage the gate's reviews; make, verify, commit and push
minimal in-scope fixes; reply with evidence to invalid findings; mark the draft ready once the gate
passes, unless the user asked to keep it draft. It never permits merging, force-pushing, changing
the base, unrelated feedback, broader scope, overrides, spend outside the cap or ignoring repo
publication rules. Don't ask again for the actions it allows.

The local quality pass never replaces the gate. **Bounded assessment and closeout** in
`reference/sanity-check.md` applies; neither repairs nor a fresh assessment grants an approval or
another review launch.

## Paid review budget

- Confirm the managed base, bot identities, lifecycle rules and billing before triggering.
- Default **three review attempts per PR total**, including any automatic review on PR open.
  `--review-budget N` (a positive integer; reject invalid values or unsupported routes before
  triggering) sets that PR's total; stricter repo or spend limits win. It counts launches, not
  dollars.
- Record cap, reservations, head/base, trigger/comment/run IDs and verdict links in the task
  record; reconcile host history before continuing. A new head, session, `update-pr`, notification
  or repeated command doesn't refill it.
- **Reserve a slot before any action that can launch a paid review,** including retries. Count
  failed, stale and ambiguous starts; release only on positive evidence nothing launched. Adopt an
  already running review and count it once; account for reviews others start. If you can't bound
  an action's launches or reconcile an uncertain start, don't trigger it.
- Wait on the admitted attempt with the PR subscription or one bounded read-only observer, for 30
  minutes from admission by default (reconnecting doesn't reset it), watching CI alongside.
  Re-read head, base and reviews before acting: a change invalidates the verdict, not its cost. A
  missing comment doesn't prove no run started. Immediately before retrying or replacing a PR,
  refresh head, comments, reviews and run status and handle any late verdict; if a launch is still
  uncertain, count it and don't retry or replace.
- A trigger, queue ack, `started` receipt, green workflow or score is not a verdict. Don't resample
  an unchanged verdict; diagnose a failed run before a documented retry. Don't run the reviewer
  prompt locally or impersonate its app.
- If a review needs a non-draft PR and the user didn't say keep it draft, pass the
  [independent readiness checks](#independent-readiness-checks) first (defer only checks that can't
  run on drafts; they still block completion), mark ready, verify the flag, and report it as
  reviewable, not approved. If it must stay draft, report that and don't trigger.
- On cap, timeout, no progress or a human/access blocker: publish only verified fixes that won't
  start another review; report head, used/total, verdict links and what remains. Leave the draft
  flag alone, claim no approval, and don't resume admissions from PR monitoring.

## Triage and respond

Read `skill://ponytail` if installed: feedback names a concern, not the implementation, so use the
least complex fix preserving correctness and push back on unneeded complexity. Check the
contradiction guard under **Triage** in `reference/update-pr.md` first. Apply
`reference/code-quality.md` to fixes and review the whole in-scope change before each push.

- **Valid:** smallest root-cause fix, targeted check, commit, push without force.
- **Invalid or addressed:** reply at the finding with code/test evidence; don't change code to
  appease it.
- **Ambiguous:** investigate repo and ticket first; ask only for a real product decision.

Apply the **Acceptance gate** before pushing a fix or claiming it addressed. Reply to every
substantive finding; never claim unrun verification. Then confirm the remote head, refresh the
description and send the revision handoff before waiting again.

## Independent readiness checks

On the current head: manual acceptance reconciled, required CI passed, the fresh assessment from
**Fresh reviewer for standalone checks** in `reference/sanity-check.md` returns PASS or WARNING
with no unresolved independent FAIL/BLOCKED, and `scripts/oracle-tripwire.py` shows no UNDECLARED
path. Repair, then reassess the new head. These use no bot slot.

## Finish

Re-read head, draft state, approvals and checks, and recheck the description. If the gate holds,
mark ready with the host command (`gh pr ready <PR_URL>`), verify `isDraft` is false, and don't ask
for confirmation or stop at "reviews passed". If the user said keep it draft, report that without
claiming readiness. A failed transition or readback is a blocker. Don't merge; keep watching.
