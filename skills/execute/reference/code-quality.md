# Code Quality Standard

Applies while planning, implementing, self-reviewing and reviewing PRs, including E2E generation
and project planning. Adapted from Cursor's
[Thermo-Nuclear Code Quality Review](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md).
It complements, never replaces, the post-PR gate in `reference/review-loop.md`.

## Red/green TDD

Behavior changes use red/green, since a test that never failed proves nothing:

1. **Red:** before editing production code, add the smallest behavior test or throwaway check and
   watch it fail for the intended reason. Encode a reported failure directly; don't reproduce it
   manually just to confirm it.
2. **Green:** make the minimum change and rerun that exact check until it passes.
3. **Refactor** and rerun.

Keep the test only if it meets the repo's test-value bar; otherwise remove it and report the smoke
check and its limits. Docs, metadata and mechanical changes are exempt; refactors use a
characterization check passing before and after.

## Evidence before edge-case escalation

Before raising a speculative edge case, adding defensive code or making it a required case:

- Check requirements, reported incidents, code/tests and existing evidence. A user-reported failure
  is already evidence.
- If occurrence is uncertain, look for a real example with a narrow authorized read-only query
  (bounded by environment, tenant, dates, predicates, rows; counts and minimal fields). This grants no new data access. No broad
  production scans, mutations, fixtures or paid calls for hypotheticals.
- Found: report a sanitized example, count with search scope, and impact.
- Not found: record **not observed in the searched scope** and, absent a sourced requirement or
  concrete correctness/security/data-integrity concern, skip it. Missing access or an incomplete
  search is **unverified**, not absent: name the limit and ask only what an in-scope decision needs.
- Explicit requirements and concrete correctness/security/data evidence stay actionable without a
  production occurrence; an empty search never dismisses a reported bug.

Keep patient/customer data and credentials out of chat, PRs and docs.

## Plan before adding complexity

Trace callers, state/data ownership, contracts and canonical helpers first. Ask whether a different
framing deletes branches, modes, wrappers or layers. Briefly record in the task plan:

- the canonical owner/helper to reuse and callers/contracts that change;
- the simpler framing considered, or why the direct change is best;
- material branching, type/boundary, file-growth and partial-update risks, with verification.

For a shared gate, service or state transition, name affected consumers and interacting states
before editing, including an unchanged consumer and the likeliest boundary (no
binding/pending/terminal; allowed/denied; transport failure). Reuse must keep callers' contracts,
including visibility and read-only access; check normal, abort and fast completion, and automatic
activity versus user actions. Verify them together. If one repair breaks another branch, revisit
the shared state decision rather than stacking exceptions. This is targeted preservation, not an
exhaustive matrix, broader scope or an additional review.

A change taking a file from ≤1000 to over 1000 lines needs a cohesive split or a compelling reason.
Large files aren't exempt, but size alone authorizes no rewrite. Split by responsibility. For
project planning record only evidenced risks.

## The bar

1. **Delete complexity:** prefer the behavior-preserving move that removes concepts, conditionals,
   duplicate state or indirection; moving it to more files isn't simpler.
2. **No spaghetti growth:** challenge ad-hoc feature checks, nullable modes, one-off booleans,
   scattered special cases and repeated condition chains. A local necessary guard is fine.
3. **Cohesive files:** crossing 1000 lines is a presumptive blocker.
4. **Direct, boring code:** no magical generic handling, identity wrappers, pass-through helpers or
   speculative factories/frameworks. Reuse utilities, stdlib and platform.
5. **Explicit contracts:** challenge needless optionality, `any`, `unknown`, casts and ad-hoc
   shapes. Validate unknown input at the trust boundary; no silent fallbacks hiding invalid state.
   Use the shared typed contract and migrate callers.
6. **Canonical ownership:** logic lives in the layer that owns the concept; no leaked internals or
   near-duplicate helpers; delete obsolete paths.
7. **Simple orchestration:** challenge needless serial work when truly independent, after checking
   ordering and error semantics. Related writes use the existing transaction; parallel isn't
   atomic.

Preserve behavior, permissions, failure handling and persistence, and re-exercise affected criteria
after restructuring. Ambition means simpler, not a broader ticket; material scope changes need the
user; nearby pre-existing debt isn't a blocker.

## Review the complete change before publication

Before the draft PR and each revision push, review the whole base-to-head change, not only the
latest fix, against the seven points. Green builds and demos don't excuse structural regressions.
Prioritize: structural regressions, dramatic simplifications, spaghetti, boundaries/ownership, file
growth, modularity, legibility. Record finding, location, consequence, simpler remedy and
disposition (`fixed`, `justified`, `unresolved`), with calibrated confidence and static versus
exercised verification. No invented findings or cosmetic floods.

Demonstrated structural regressions, an obvious simplification deleting substantial complexity,
unjustified threshold crossings, tangled special cases, cast-heavy contracts, ownership leaks and
helper duplication are presumptive blockers: fix or substantiate before publishing or approving
(for sanity checks they mean **FAIL**). Speculation, style preference or unrelated rewrites don't
block. Working behavior alone never earns approval of a demonstrably worse design. Read-only
reviews report remedies; they don't edit.
