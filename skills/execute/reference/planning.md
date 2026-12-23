# Planning

Applies before an implementation or other mutating workflow. Read-only commands skip it.

## Agreement checkpoint

You and the user agree on the task's before, after and architecture: a discussion that builds
understanding, not repeated "is this ok?" rounds. Until it closes, limit work to read-only
discovery (request, ticket, code, existing evidence, the consultation below) plus the explanation
page. Answer repository facts yourself.

- Always explain on a local Brew page (below). An inline chat explanation does not replace it. Chat
  carries the takeaway, link and the agreement question.
- Ask about unresolved requirements or material tradeoffs; otherwise ask once for agreement to the
  whole approach. Agreement must be explicit: silence, a preselected option or the original execute
  request don't count; a go-ahead reply ("ok", "go", "do that") does. Don't repeat that
  implementation is paused.
- Before proposing live or paid checks, apply **Feasible live verification** in
  `sanity-check.md`: name them, their bounds and a stop condition in the plan.
- Once agreed, record before, after and architecture in the task plan and proceed. Reuse the
  agreement on resume; reopen only for a material change. A request to skip the quiz waives only
  this checkpoint.

## Planning consultation

Before settling a substantive plan, get one read-only consultation from the planning model named in
local settings (none named: plan with the current model).

1. **T3 first:** `delegate_task` with that model as advertised by `orchestrator_capabilities`;
   follow the returned waiting contract and read the completed result.
2. **Vanilla Claude Code fallback** when T3 or the model is unavailable or fails on access, run as
   a background job in the assigned worktree:

   ```sh
   env -u ANTHROPIC_OAUTH_TOKEN -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u ANTHROPIC_BASE_URL \
     claude --model <planning model> --print --permission-mode plan --output-format json "<brief>"
   ```

   Only a consultation that succeeds without substitution proves access. Wait for exit and read all
   output and status. No `--bare`, permission bypass, `--resume`, `--continue`, credential
   extraction or second session to retrieve the result.
3. **Current model last:** note the concrete failures in the plan and continue, without retrying,
   switching the session's model or asking for access.

Brief it with the request, requirements/invariants, inspected code flow, repo/worktree and base,
applicable instructions, unrelated changes to preserve and evidence limits. Ask for the simplest
complete approach, material risks and missing decisions, reading only: no edits, setup, tests,
services, data, tracker writes, publication or delegation. Its advice is input: check claims, own
the plan, take product questions to the user. It doesn't replace agreement, acceptance checks or PR
reviews. Reuse it on resume; consult again only after a material change.

## Explanation page

Write it with `skill://brew-clear`, verify the rendered page, keep it separate from the UI testing
guide. The reader is a developer who can follow code but is new to this domain: they should be able
to say what normally happens, what goes wrong, why, and how the fix changes the result.

In order:

1. **Context and normal behavior:** the few concepts needed, defined at first use as relationships,
   not synonyms (money versus reports describing that money; a policy versus its dated revisions).
2. **Before:** one concrete example from starting facts through current behavior to the wrong
   result and why it matters, naming the causal step in visible behavior. Separate reported facts
   from assumptions; label invented numbers.
3. **After:** the same example with the change: why the failure is gone, what stays the same, how
   success is recognized. Don't invent a missing real amount or imply new extraction where content
   already exists. For discovery work, separate what is investigated from a later product change.
4. **Flow and proposed fix:** one small labeled flowchart of product behavior (not the agent's
   schedule, review queue or unproposed branches), then the short engineering explanation,
   recommendation and decision needed. Callers, tradeoffs and verification stay in the task plan or
   an optional technical section.

Size to understanding and say each fact once: cut repeated safeguards, process language, test and
file lists before context. Name code PR, data repair or both; keep material uncertainty, risk and
the approval boundary brief. Reread as a newcomer and add missing bridges ("two reports may
describe one payment"). When the approach changes, update the same page. "Confusing", "too
complex" or "poorly worded" means rework and re-verify the page, not suggest prose in chat; a
rewrite request isn't a stop request, and an explicit stop-all is honored.
