# Execute Ticket

`execute <ticket ID, URL, or name>` requests implementation. `skill://execute` owns discovery,
authorization and ownership.

## Context and plan

1. Apply the **Assignment gate** in `skill://execute`. Not yours: stop.
2. Read the description, acceptance criteria, comments, attachments and dependencies. Find the
   affected behavior and existing patterns. Trace each named example's history through the
   grouping, identity, ordering and selection rules before proposing a fix, using existing evidence
   or bounded read-only inspection (no broad scans, setup or paid generation). Label missing
   inputs/oracles and contradictions; don't imply a relationship is verified or swap in an easier
   example.
3. Resolve missing requirements from evidence; ask only if outcome, scope or a required dependency
   stays unclear. Don't invent criteria or narrow the request. Before raising a hypothetical, apply
   **Evidence before edge-case escalation** in `reference/code-quality.md`.
4. Resolve worktree and PR base (**Discover once, reuse**), then follow `reference/planning.md`:
   consultation, a proportionate plan (files, every criterion, risks, verification) and the
   agreement checkpoint, before implementation, setup, tests or delegation. Don't present an
   unexamined design as settled. Apply **Plan before adding complexity** in
   `reference/code-quality.md`.
5. If solutions satisfy the wording but differ in user outcome, settle that before building the
   larger one.
6. Record the agreement and invariants in the task plan; carry later additions without dropping
   scope. Freeze the acceptance baseline now (**Bounded assessment and closeout** in
   `reference/sanity-check.md`); proceed without another approval round.

## Implement, verify and review

- Visual change: start `skill://pr-screenshots` before editing to capture the base state.
- Behavior change: **Red/green TDD** in `reference/code-quality.md`. Make the smallest complete
  change at the root cause and migrate affected callers; hold the quality bar while developing, not
  after review.
- Before broad recomputation, large-data runs or expensive checks, run the smallest authorized
  probe of the named example and compare actual selection and outcome with its oracle; surface
  policy ambiguity before scaling. This never waives required coverage or allows forbidden calls.
- Once stable, apply the **Acceptance gate** and **Bounded assessment and closeout** in
  `reference/sanity-check.md`. Builds and tests don't replace observed behavior. Review findings
  are in-scope repair work: don't stop for another "go". Don't turn this into a broad CI sweep.
- Review the whole change for correctness, scope and quality (**Review the complete change before
  publication** in `reference/code-quality.md`); re-verify after restructuring. Keep an environment
  the user needs for review.
- Before claiming PASS, follow every required testing-guide journey, including connected routes to
  the same outcome, and disclose known payload/performance risks.
- Prepare and verify the first testing guide with `skill://brew-test`, reusing the same acceptance
  pass.

A demo video only on request, following local settings: the frontend and backend targets must be
safe for demo actions, with no hardcoded credentials or recorded secrets.

## Deliver

Update docs where the contract requires and apply the lesson rule in `skill://execute`. An existing
instruction to commit/push/publish needs no repeat confirmation. If the base starts an automatic
paid review on PR open, reserve its slot first (**Paid review budget** in
`reference/review-loop.md`). Then publish and continue `reference/review-loop.md`: handoff, CI,
review gate, draft transition and PR watch. A published PR is not the finish. Report PR state
separately from review and CI verdicts.
