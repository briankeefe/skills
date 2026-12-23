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

- **[execute](skills/execute/README.md):** Takes a ticket to a reviewed PR, plus PR review, sanity checks, release and staging checks. Start with its [README](skills/execute/README.md).
- **execute-update:** `/skill:execute-update <change>` updates execute locally in its canonical source, verifies it, then commits and pushes only the scoped change to the owning personal repos. Keeps the pipeline in skills and personal configuration/shims in dotfiles.
- **execute-audit:** `/skill:execute-audit this week` reviews dated execute histories for token churn, repeated corrections, redundant checks and conflicting instructions. Separates actual uncached/output/cache usage from qualitative waste, preserves useful safeguards, and recommends changes without editing the pipeline or starting another verification loop.
- **provision-account:** Create and invite tenant-scoped accounts using project runbooks; verify identity membership and application roles without exposing temporary passwords.
- **brian-voice:** Brian's writing style.
- **pr-description:** Fresh, stateless PR drafting from the current diff and observed verification. First-person reviewer notes, compact testing and preserved material risks, without internal process logs. Includes synthetic trial examples, a claim/audience check and saved-body readback; applies to create, revisions and readiness, not a CLI/CI enforcement gate.
- **pr-screenshots:** Captures comparable Before and After images for visual PRs, stores reviewed synthetic PNGs in private S3, and verifies seven-day CloudFront links display inline in GitHub.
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

## Standup collector and PR descriptions

For standup, set `CODE_ROOT` to a repository or the directory containing your checkouts:

```sh
python3 ~/.omp/agent/skills/standup/scripts/collect.py --root "$CODE_ROOT"
```

The collector emits timestamped evidence separately from untimed worktree/assignment context,
and reports unavailable or truncated sources. Use its records with session/memory evidence;
it does not write issues or decide what work is complete. Python 3.9+ and the existing Git,
GitHub CLI and optionally Linear CLI are used; no new Python dependencies are needed.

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
