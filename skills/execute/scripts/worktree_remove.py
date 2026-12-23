#!/usr/bin/env python3
"""Salvage local-only content, then remove worktrees classified by worktree_scan.py. Usage: worktree_remove.py live.json SALVAGE_DIR"""
import json, subprocess, sys, re
from pathlib import Path
from worktree_scan import unique_files

HARD = ("live process", "ENG-2743 pinned", "locked")
rows, out = json.load(open(sys.argv[1])), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
cwds = {l[1:] for l in subprocess.run(["lsof", "-a", "-d", "cwd", "-Fn"], capture_output=True, text=True).stdout.splitlines() if l.startswith("n/")}

def git(p, *a):
    return subprocess.run(["git", "-C", p, *a], capture_output=True, text=True, check=True).stdout

log, mains = [], set()
for r in rows:
    if r["kind"] == "PRUNE":
        mains.add(r["repo_main"]); continue
    if r["kind"] not in ("REMOVE", "HOLD") or any(b in HARD for b in r["blockers"]):
        continue
    p, main = r["path"], r["repo_main"]
    if any(c == p or c.startswith(p + "/") for c in cwds):
        log.append({"path": p, "result": "skipped: process started in it"}); continue
    name = re.sub(r"[^\w.-]+", "_", p.removeprefix("/Users/brian/").strip("/"))
    d = out / name
    d.mkdir(exist_ok=True)
    # Full re-check at removal time (state may have changed since the scan).
    st = git(p, "status", "--porcelain=v1", "-z").split("\0")
    unt = [e[3:] for e in st if e.startswith("??")]
    if any(e and not e.startswith("??") for e in st):
        (d / "uncommitted.patch").write_text(git(p, "diff", "HEAD", "--binary"))
    keep = sorted(set(r["archive"] + unique_files(p, main, unt)))
    if keep:
        lst = d / "files.txt"; lst.write_text("\n".join(keep) + "\n")
        subprocess.run(["tar", "-czf", d / "files.tgz", "-C", p, "--exclude=node_modules", "-T", lst], check=True)
    head = git(p, "rev-parse", "HEAD").strip()
    if r["branch"] == "(detached)" and not git(main, "for-each-ref", "--contains", head, "--count=1",
                                                "refs/heads", "refs/remotes", "refs/tags").strip():
        git(main, "update-ref", f"refs/salvage/{name}", head)  # keep detached commit reachable
    (d / "meta.json").write_text(json.dumps({"path": p, "repo": main, "branch": r["branch"], "head": head,
                                             "blockers": r["blockers"]}, indent=1))
    git(main, "worktree", "remove", "--force", p)
    log.append({"path": p, "result": "removed", "salvage": str(d)})
for m in mains:
    git(m, "worktree", "prune", "-v")
    log.append({"path": m, "result": "pruned stale registrations"})
json.dump(log, open(out / "log.json", "w"), indent=1)
print(sum(l["result"] == "removed" for l in log), "removed;", [l for l in log if l["result"].startswith("skipped")])
