#!/usr/bin/env python3
"""Usage: worktree_scan.py ROOT OUT.json. Classifies every linked worktree of repos under ROOT; mutates nothing."""
import json, os, subprocess, sys, time, filecmp
from pathlib import Path

REGEN = {"node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next", ".turbo",
         ".cache", "coverage", ".pytest_cache", ".mypy_cache", ".ruff_cache", "target",
         "test-results", "playwright-report", ".parcel-cache", "out", "_", ".expo", ".nx",
         "storybook-static", "htmlcov", ".tox", ".eggs", "tmp", ".vite"}
WEEK = 7 * 86400
now = time.time()

def git(p, *a, ok=False):
    r = subprocess.run(["git", "-C", p, *a], capture_output=True, text=True)
    if r.returncode and not ok:
        raise RuntimeError(f"{p}: git {' '.join(a)}: {r.stderr.strip()}")
    return r.stdout

def live_cwds():
    out = subprocess.run(["lsof", "-a", "-d", "cwd", "-Fn"], capture_output=True, text=True).stdout
    return {l[1:] for l in out.splitlines() if l.startswith("n/")}

def regen(rel):
    return any(part in REGEN or part.endswith(".tsbuildinfo") for part in Path(rel).parts)

def unique_files(wt, main, entries):
    """Files under entries (relative) not byte-identical to main's copy; skips regenerable."""
    uniq = []
    for rel in entries:
        rel = rel.rstrip("/")
        if regen(rel) or Path(wt, rel, ".git").exists():
            continue  # regenerable, or a stale nested checkout copy (content lives in git)
        p = Path(wt, rel)
        files = [p] if not p.is_dir() else []
        for r_, ds, fs in (os.walk(p) if p.is_dir() else ()):
            ds[:] = [d for d in ds if d not in REGEN and not Path(r_, d, ".git").exists()]  # skip nested checkouts
            files += [Path(r_, f) for f in fs if not regen(os.path.relpath(Path(r_, f), wt))]
        for f in files:
            if f.is_symlink():
                continue
            m = Path(main, os.path.relpath(f, wt))
            try:
                if not (m.is_file() and filecmp.cmp(f, m, shallow=False)):
                    uniq.append(os.path.relpath(f, wt))
            except OSError:
                uniq.append(os.path.relpath(f, wt))
    return uniq

def scan(main, cwds):
    rows, cur = [], {}
    for line in git(main, "worktree", "list", "--porcelain").splitlines() + [""]:
        if not line:
            if cur: rows.append(cur); cur = {}
            continue
        k, _, v = line.partition(" ")
        cur[k] = v or True
    out = []
    for i, w in enumerate(rows):
        if i == 0:
            continue  # main checkout
        p = w["worktree"]
        r = {"repo_main": main, "path": p, "branch": w.get("branch", "(detached)").removeprefix("refs/heads/"),
             "head": w.get("HEAD", "")[:10], "blockers": [], "archive": []}
        if "prunable" in w or not Path(p).is_dir():
            r["kind"] = "PRUNE"; out.append(r); continue
        if "locked" in w: r["blockers"].append("locked")
        if "2743" in p: r["blockers"].append("ENG-2743 pinned")
        if any(c == p or c.startswith(p + "/") for c in cwds): r["blockers"].append("live process")
        ct = int(git(p, "log", "-1", "--format=%ct", "HEAD", ok=True).strip() or 0)
        r["head_age_days"] = round((now - ct) / 86400, 1)
        if now - ct < WEEK: r["kind"] = "RECENT"; out.append(r); continue
        if r["branch"] == "(detached)" and not git(main, "for-each-ref", "--contains", w["HEAD"], "--count=1",
                                                    "refs/heads", "refs/remotes", "refs/tags").strip():
            r["blockers"].append("detached commit on no ref")
        st = git(p, "status", "--porcelain=v1", "--ignored=matching", "-z").split("\0")
        mod = [e[3:] for e in st if e and not e.startswith(("??", "!!"))]
        unt = [e[3:] for e in st if e.startswith("??")]
        ign = [e[3:] for e in st if e.startswith("!!")]
        if mod: r["blockers"].append(f"{len(mod)} modified tracked"); r["modified"] = mod[:10]
        uu = unique_files(p, main, unt)
        if uu: r["blockers"].append(f"{len(uu)} untracked unique"); r["untracked"] = uu[:40]
        r["archive"] = unique_files(p, main, ign)
        r["kind"] = "HOLD" if r["blockers"] else "REMOVE"
        out.append(r)
    return out

if __name__ == "__main__":
    cwds = live_cwds()
    res = []
    # Main checkouts (.git is a directory) up to 3 levels under the root.
    mains = sorted({str(g.parent) for pat in ("*/.git", "*/*/.git", "*/*/*/.git")
                    for g in Path(sys.argv[1]).glob(pat) if g.is_dir()})
    for m in mains:
        res += scan(m, cwds)
    json.dump(res, open(sys.argv[2], "w"), indent=1)
    from collections import Counter
    print(Counter(r["kind"] for r in res))
