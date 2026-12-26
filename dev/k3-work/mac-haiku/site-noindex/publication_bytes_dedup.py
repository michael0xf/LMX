#!/usr/bin/env python3
"""Megabytes that each publication of the search index adds to git, counted the way git stores them.

git keeps every blob once, by its content. A publication therefore adds only the blobs of its index that no earlier commit of the
history holds. For each commit that touched html/search-index (oldest first) this counts the blobs of its index that are new to
the history, and their sizes as stored (gzip files do not shrink in git). Read-only: git rev-list, git ls-tree -l.

    python3 -B publication_bytes_dedup.py <head> [last]

Prints the last N publications; the first line is the whole history before them.
"""
import subprocess
import sys

MIB = 1048576
REPO = "/Users/mtk0xf/nyahska_planet/git/LMX"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO).decode("utf-8", "replace")


def index_state(commit):
    """(blob, size, path) of every file of the index at a commit; empty when the folder is absent."""
    state = []
    for line in git("ls-tree", "-r", "-l", commit, "--", "html/search-index").splitlines():
        meta, path = line.split("\t", 1)
        _, kind, blob, size = meta.split()
        if kind == "blob":
            state.append((blob, int(size), path))
    return state


def main():
    head = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    last = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    commits = git("rev-list", "--reverse", head, "--", "html/search-index").split()
    seen = set()
    rows = []
    for commit in commits:
        state = index_state(commit)
        blobs = {blob for blob, _, _ in state}
        new = [(blob, size, path) for blob, size, path in state if blob not in seen]
        seen |= blobs
        rows.append((commit, len(state), len(new), sum(size for _, size, _ in new),
                     sum(size for _, size, path in new if "/shard-" in path),
                     sum(size for _, size, path in new if "/routing-" in path or path.endswith("manifest.json"))))
    total_history = sum(size for _, size, _ in index_state(commits[-1])) if commits else 0
    print(f"publications touching html/search-index: {len(commits)}; the index at the last one: {total_history / MIB:.1f} MiB")
    print("commit      files_at_commit  new_to_history_files  new_to_history_MiB  of_which_parts_MiB  of_which_routing_manifest_MiB")
    for commit, files, new_files, new_bytes, parts, routing in rows[-last:]:
        print(f"{commit[:10]}  {files:>15}  {new_files:>20}  {new_bytes / MIB:>18.2f}  {parts / MIB:>18.2f}  {routing / MIB:>28.2f}")


if __name__ == "__main__":
    main()
