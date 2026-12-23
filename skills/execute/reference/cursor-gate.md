# Cursor `/check` Gate

Used by `review-loop.md` when no runbook defines another gate; its triage, readiness checks and
finish rules apply.

Hard limit: **two completed thermo-nuclear rounds.** After the second, post no more `/check`; if
the gate doesn't hold, leave the PR draft and hand over unresolved blockers.

1. Confirm the repo supports `/check`, identify its two Cursor actions from check/review metadata,
   and confirm the head is pushed.
2. Post a comment containing exactly `/check`, verify it, and record head SHA and timestamp so
   stale reviews can't count. Count a round only when this invocation's latest `/check` produces a
   completed thermo-nuclear review.
3. Wait, without busy-waiting, for both actions on that head, alongside CI. A green run proves only
   that automation ran: read each review state/conclusion, formal reviews, inline and general
   comments and thread state (**Collect feedback** in `reference/update-pr.md`).
4. Confirm the head is unchanged; if another authorized actor pushed, refresh bindings without
   overwriting their work.
5. Triage (**Triage and respond** in `review-loop.md`). After fixes, if fewer than two rounds are done, `/check` the new head; never
   re-review an unchanged head for a better verdict. An action that fails without a review: fix an
   in-scope cause, else retrigger once; repeated failure, missing authentication, an unavailable
   action or the same unsupported finding recurring is a blocker (keep draft, report links).

Gate passes when, for the current head and latest cycle, the risk analysis action explicitly
approves, the thermo-nuclear review approves or states no blocking changes, no newer
`CHANGES_REQUESTED` or substantive finding is open, and the **Independent readiness checks** in `review-loop.md` pass. One action never
substitutes for the other; an old approval, green run, reply, dismissed review or outdated thread
doesn't count.
