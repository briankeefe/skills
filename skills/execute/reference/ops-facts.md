# Project Operations

Use for `execute ops [question]` or project-specific logging, telemetry, deployment and version
questions. Apply `skill://execute`; this is a discovery workflow, not a universal deployment policy.

For “has this ticket/PR/commit reached staging?”, use `staging-check.md` as the canonical workflow;
this reference supplies provider-specific reads and the existing execution waiter.

1. Identify the repository and environment from the question and current context. Read its
   operational docs, CI/deployment workflows, runtime configuration and logging helpers.
   Organization-specific architecture, provider keys, branch names, rollout rules and version-bump
   policies belong in project-local docs, not this shared toolkit. If absent, state what is unknown.
2. For logging, trace the actual client/server mutation and existing instrumentation before adding
   events. Avoid duplicate event counts. Distinguish public ingestion identifiers from privileged
   query/admin credentials using the provider's current documentation; never print or commit keys.
   Use the approved secret store. Recommend rotation for exposed credentials.
3. For deployment/version questions, determine the real artifact type (native build, bundle,
   container, etc.), compatibility requirements, target environment and release workflow. Do not
   infer deployment from branch membership or apply another project's version rules.
4. Inspect read-only deployment status with the configured provider tooling after checking its
   installed capabilities. Correlate the successful deployment's artifact/commit with the actual
   environment; a green build alone is not proof of rollout or current live state.
   During an active ticket workflow, confirmed staging arrival triggers the staging
   acceptance recheck (`sanity-check.md`) and testing handoff (`review-loop.md`). Standalone status questions report deployment
   evidence without starting application acceptance checks or setup.
5. Answer with source paths and observed artifact/commit/status. An operations question does not
   authorize a push, workflow dispatch, release, secret change or production mutation. Present any
   proposed action and its target/risk for explicit approval before acting.

## Worktree cleanup

"Clean up old worktrees" means remove them, not report on them. Run the scripts; don't
re-derive the rules by hand.

```bash
S=~/.omp/agent/skills/execute/scripts; T=$(mktemp -d)   # other runtimes: scripts/ beside SKILL.md
python3 $S/worktree_scan.py <code root> $T/live.json   # root from local settings; unset: ask   # read-only; prints counts
python3 $S/worktree_remove.py $T/live.json ~/.worktree-salvage/$(date +%F)
```

The scan finds every repo under the root and classifies each linked worktree:

- `RECENT`: HEAD committed in the last 7 days. Leave it.
- `HOLD`: a hard blocker or local-only work (see below).
- `REMOVE`: nothing local except regenerable or duplicate files.
- `PRUNE`: registered, but the directory is gone.

The removal script skips only hard blockers: ENG-2743 paths, `git worktree lock`, or a live
process whose cwd is inside the worktree (checked again at removal time). It saves everything
else, then runs `git worktree remove --force`, then `git worktree prune`. Saved copies go to
`~/.worktree-salvage/<date>/<name>/`:

- `uncommitted.patch`: `git diff HEAD --binary` of tracked changes.
- `files.tgz` + `files.txt`: untracked or ignored files that aren't byte-identical to the
  main checkout. Regenerable dirs (node_modules, dist, .venv and so on) are skipped.
- `meta.json`: path, repo, branch, head.
- `refs/salvage/<name>` in the repo: a detached HEAD that no other ref contains.

Branches are never deleted. Unmerged branch commits don't block removal, because the branch
keeps them. Removing about 110 checkouts takes 10+ minutes (mostly node_modules deletion), so
run it in the background. Report removed, pruned and skipped counts, with reasons and the
salvage directory.

Restore: `git -C <repo> worktree add <path> <branch or refs/salvage/name>`, then
`git apply uncommitted.patch`, then `tar -xzf files.tgz -C <path>`.

Mistakes to avoid (from 2026-11-24, when only 8 of 152 were removed):

- Plain `git worktree remove` refuses any checkout with an untracked file. Save first, then
  use `--force`.
- Old copies of other checkouts under `.claude/worktrees/` (dirs with their own `.git`) are not
  unique work. The scan skips them.
- Don't lump unchecked worktrees in with blocked ones, and don't treat unmerged branches,
  missing closeouts or old file mtimes as blockers.

## AWS CodePipeline: one execution, one revision

Use only when the project's deployment provider is CodePipeline. Resolve the profile, region,
pipeline and expected full source revision from local instructions and the requested change.
There is no `aws codepipeline wait` command. Do not substitute the latest successful execution
for the one containing the requested revision.

```bash
aws codepipeline list-pipeline-executions --pipeline-name "$PIPELINE" --profile "$AWS_PROFILE" --region "$AWS_REGION" --output json --no-cli-pager --query 'pipelineExecutionSummaries[].{id:pipelineExecutionId,status:status,revisions:sourceRevisions[].revisionId}'
```

Select `EXECUTION_ID` by a source revision containing the requested change, using the ancestry
rules in `staging-check.md` when it is a later descendant. Set `EXPECTED_REVISION` to that
execution's full source revision, not the older requested commit. If the user requested waiting,
use the bundled read-only waiter rather than constructing another polling loop. In OMP:

```bash
python3 ~/.omp/agent/skills/execute/scripts/wait-codepipeline.py \
  --pipeline "$PIPELINE" --execution "$EXECUTION_ID" --revision "$EXPECTED_REVISION" \
  --profile "$AWS_PROFILE" --region "$AWS_REGION" --timeout 600
```

Other runtimes use the same `scripts/wait-codepipeline.py` beside this skill's `SKILL.md`.
The waiter validates execution/revision identity, emits status transitions and exits nonzero
on failure, stopped/superseded execution, unexpected state, credential/read error or timeout.
It never starts, retries, stops or deploys a pipeline. For a long wait, run that one process
as a finite background job and consume its completion, not repeated agent status calls.

For diagnostics, get action/build identifiers from **that execution**:

```bash
aws codepipeline list-action-executions --pipeline-name "$PIPELINE" --filter "pipelineExecutionId=$EXECUTION_ID" --profile "$AWS_PROFILE" --region "$AWS_REGION" --output json --no-cli-pager --query 'actionExecutionDetails[].{stage:stageName,action:actionName,provider:input.actionTypeId.provider,status:status,id:output.executionResult.externalExecutionId}'
aws codebuild batch-get-builds --ids "$BUILD_ID" --profile "$AWS_PROFILE" --region "$AWS_REGION" --output json --no-cli-pager --query 'builds[].{status:buildStatus,group:logs.groupName,stream:logs.streamName}'
```

Only pass identifiers from CodeBuild actions to `batch-get-builds`. Refresh expired SSO using
the project's documented login flow; never switch accounts/profiles silently or treat unrelated
GitHub deployment metadata as current rollout proof. A successful pipeline still needs the
project's actual runtime/deployed-revision and acceptance checks.
