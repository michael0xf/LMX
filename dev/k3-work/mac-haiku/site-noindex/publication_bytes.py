#!/usr/bin/env python3
"""Megabytes that one publication of the search index adds to git, measured on the history of html/search-index.

For each commit that touched the folder: the blobs it added or modified (their sizes as stored; gzip files do not shrink in git)
and the blobs it removed. Read-only: git log, git diff-tree, git cat-file.

    python3 -B publication_bytes.py <head> [count]
"""
import subprocess
import sys

MIB = 1048576


def git(*args):
    return subprocess.check_output(["git", *args], cwd="/Users/mtk0xf/nyahska_planet/git/LMX").decode("utf-8", "replace")


def blob_size(blob):
    return int(git("cat-file", "-s", blob).strip())


def main():
    head = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    commits = git("log", f"-n{count}", "--format=%H", head, "--", "html/search-index").split()
    print("commit      files_changed  added_or_modified_MiB  removed  parts_added_or_modified  routing_manifest_MiB")
    for commit in commits:
        listing = git("diff-tree", "-r", "--no-commit-id", "--no-renames", "-z", "--root", commit, "--", "html/search-index")
        fields = listing.split("\0")
        added_bytes = removed = changed = parts = 0
        routing_manifest = 0
        i = 0
        while i + 1 < len(fields):
            meta, path = fields[i], fields[i + 1]
            i += 2
            if not meta.startswith(":"):
                continue
            old_blob, new_blob, status = meta[1:].split()[2], meta[1:].split()[3], meta[1:].split()[4][:1]
            changed += 1
            if status in "AM":
                size = blob_size(new_blob)
                added_bytes += size
                if "/routing-" in path or "/manifest.json" in path:
                    routing_manifest += size
                if "/shard-" in path:
                    parts += 1
            elif status == "D":
                removed += 1
        print(f"{commit[:10]}  {changed:>13}  {added_bytes / MIB:>21.1f}  {removed:>7}  {parts:>23}  {routing_manifest / MIB:>19.1f}")


if __name__ == "__main__":
    main()
