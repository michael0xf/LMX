#!/usr/bin/env python3
"""resolve_unmapped.py OLD_REPO GITLAB_REPO OUT.json SHORT_SHA [SHORT_SHA ...]

Rule 6 of relink.py: the links whose commit neither the GitHub map nor the GitLab map knows.
For each short SHA, the commit on GitHub (its API record: author date, author name, author e-mail, full message)
is looked up among all commits of GITLAB_REPO by the same four values. One match gives the new SHA; none or several
are reported and left out. The GitHub commit is also fetched into OLD_REPO without blobs (depth 1), so that relink.py
can compare its trees with the new ones.
Output OUT.json: "commits" (old full SHA -> new full SHA, unique matches only) and "report" (every SHA).
"""
import datetime
import json
import subprocess
import sys

CHECKOUT = "/Users/mtk0xf/nyahska_planet/git/LMX"


def gh_commit(short):
    out = subprocess.run(["gh", "api", f"repos/michael0xf/LMX/commits/{short}"], capture_output=True, text=True)
    if out.returncode != 0:
        raise SystemExit(f"GitHub API: {short}: {out.stderr.strip()[:200]}")
    data = json.loads(out.stdout)
    author = data["commit"]["author"]
    when = datetime.datetime.fromisoformat(author["date"].replace("Z", "+00:00"))
    return {"sha": data["sha"], "date": int(when.timestamp()), "name": author["name"], "email": author["email"],
            "message": data["commit"]["message"].rstrip("\n")}


def gitlab_commits(repo):
    out = subprocess.run(["git", "-C", repo, "log", "--all", "--format=%H%x1f%at%x1f%an%x1f%ae%x1f%B%x1e"],
                         capture_output=True, text=True, check=True).stdout
    found = {}
    for record in out.split("\x1e"):
        if not record.strip():
            continue
        sha, at, name, email, body = record.lstrip().split("\x1f", 4)
        found[sha] = {"sha": sha, "date": int(at), "name": name, "email": email, "message": body.rstrip("\n")}
    return found


def fetch_old(old_repo, full):
    """Fetch the commit (its trees, no blobs) into OLD_REPO; a promisor repository would otherwise fetch lazily, per object."""
    origin = subprocess.run(["git", "-C", CHECKOUT, "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
    got = subprocess.run(["git", "-C", old_repo, "fetch", "-q", "--filter=blob:none", "--depth=1", origin, full],
                         capture_output=True, text=True)
    if got.returncode != 0:
        return "fetch failed: " + got.stderr.strip()[:160].replace(origin, "<origin>")
    tree = subprocess.run(["git", "-C", old_repo, "cat-file", "-e", f"{full}^{{tree}}"], capture_output=True, text=True)
    return "fetched, tree present" if tree.returncode == 0 else "fetched, tree MISSING"


def main(argv):
    if len(argv) < 5:
        raise SystemExit(__doc__)
    old_repo, gitlab_repo, out_path, shorts = argv[1], argv[2], argv[3], argv[4:]
    candidates = gitlab_commits(gitlab_repo)
    commits, report = {}, []
    for short in shorts:
        mine = gh_commit(short)
        same = [c for c in candidates.values() if c["date"] == mine["date"] and c["name"] == mine["name"]
                and c["email"] == mine["email"] and c["message"] == mine["message"]]
        when = datetime.datetime.fromtimestamp(mine["date"], datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        row = {"short": short, "old": mine["sha"], "date_utc": when, "author": mine["name"],
               "matches": len(same), "new": None, "old_in_repo": fetch_old(old_repo, mine["sha"])}
        if len(same) == 1:
            row["new"] = same[0]["sha"]
            commits[mine["sha"]] = same[0]["sha"]
        report.append(row)
        print(f"{short}  old {mine['sha']}  {when} UTC  {row['author']}  matches {len(same)}  "
              f"new {row['new'] or '-'}  {row['old_in_repo']}")
    with open(out_path, "w", encoding="utf-8") as out:
        json.dump({"commits": commits, "report": report, "candidates": len(candidates)}, out, indent=1,
                  ensure_ascii=False)
    print(f"candidates: {len(candidates)}; unique: {len(commits)} of {len(shorts)}")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
