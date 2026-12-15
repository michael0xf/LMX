"""Check, before a build, that an overlay tree holds the working copies an edit meant to test.

    python -I -B tree_vs_worktree.py TREE REPO TREEPATH:REPOPATH [TREEPATH:REPOPATH ...]

coder, 4 December 2026. Found on linux-str03 of 4 December: the fix of a source sat in the working copy of the
repository while the overlay tree of the candidate still held the file without it, and the build repeated the stop of
the build before (seventeen minutes for nothing). Laying a tree is a step of its own: an edit of the repository file
does not refresh a tree under build2/. Each pair names the path inside the tree (as the stage holds it, for example
src/l2src/p0_parser.lm2) and the working copy it must equal. Prints SAME or DIFFERENT with both digests per pair; exit
status 1 when any pair differs or a file is missing.
"""
import hashlib
import sys
from pathlib import Path


def digest(path):
    if not path.is_file():
        return "-"
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def main():
    rest = sys.argv[1:]
    if len(rest) < 3:
        raise SystemExit(__doc__)
    tree, repo = Path(rest[0]), Path(rest[1])
    status = 0
    for pair in rest[2:]:
        if ":" not in pair:
            raise SystemExit(f"not a pair TREEPATH:REPOPATH: {pair}")
        tree_path, repo_path = pair.split(":", 1)
        a, b = digest(tree / tree_path), digest(repo / repo_path)
        verdict = "SAME" if a == b and a != "-" else "DIFFERENT"
        if verdict != "SAME":
            status = 1
        print(f"{verdict:10} tree {a}  copy {b}  {tree_path}  <-  {repo_path}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
