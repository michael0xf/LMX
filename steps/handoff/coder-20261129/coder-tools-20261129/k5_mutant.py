"""Prepare a mutant of the K5a kernel (the ordered subsequence of the hot kinds) in an isolated copy (never in the
repository tree).

    python k5_mutant.py prepare J|O|D|A|R|F      -> R2 = <tmp>/k5-mutant-<M>/repo, S2 = CF/coder-k5-mutant-<m>
    bash k5_mutant.sh J|O|D|A|R|F                -> runtime of the mutant (guarded build), then the self-test row

Mutants, each one edit of lmx_arena.lm2 of the candidate:
  J: an array joins the list but not the subsequence (the subsequence stays empty).
  O: an array of a hot kind is appended at the tail of the subsequence (its order is the list's reversed).
  D: an array that leaves the list is not taken out of the subsequence.
  A: at an attach the donor's subsequence is not prepended and its head is not cleared.
  R: release does not clear the head of the subsequence.
  F: lmx_arena_find_profiled walks the whole list again (correct, and slow): no test can see it; the probe must.
The repository's working tree is only read.
"""
import hashlib
import shutil
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
CF = REPO / "build2/codex_fix250generationchain01"
CAND = CF / "coder-k5-build-01"
TMP = Path("C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble")
SRC = "selfbuild/src/l2src/lmx_arena.lm2"

JOIN = r'''    if: lmx_arena_hot_kind(array\kind) != 0
        array\hot_next := arena\hot_arrays
        arena\hot_arrays := array
    else:
        array\hot_next := 0
    ---
    return: 0
end: lmx_arena_array
'''
JOIN_HEAD = r'''fn: lmx_arena_array (c.LmxArena@: arena; c.LmxPool@: array; c.LmxArenaBlock@: record) int
'''
LEAVE = r'''            pool\next := 0
            lmx_arena_hot_unlink(arena, array)
            return: 0
'''
ATTACH = r'''    pool := (cast: (LmxPool@) other\hot_arrays)
    while: pool != 0
        next := (cast: (LmxPool@) pool\hot_next)
        pool\hot_next := arena\hot_arrays
        arena\hot_arrays := pool
        pool := next
    ---
    other\hot_arrays := 0
'''
RELEASE = r'''    arena\arrays := 0
    arena\hot_arrays := 0
'''
FIND = r'''    pool := (cast: (LmxPool@) lmx_arena_kind_list(arena, kind))
'''
EDITS = {
    "J": [(SRC, JOIN, "    array\\hot_next := 0\n    return: 0\nend: lmx_arena_array\n")],
    "O": [(SRC, JOIN,
           r'''    if: lmx_arena_hot_kind(array\kind) != 0
        array\hot_next := 0
        if: arena\hot_arrays = 0
            arena\hot_arrays := array
        else:
            tail := arena\hot_arrays
            while: tail\hot_next != 0
                tail := tail\hot_next
            ---
            tail\hot_next := array
        ---
    else:
        array\hot_next := 0
    ---
    return: 0
end: lmx_arena_array
'''),
          (SRC, JOIN_HEAD, JOIN_HEAD + "    c.LmxPool@: tail 0\n")],
    "D": [(SRC, LEAVE, "            pool\\next := 0\n            return: 0\n")],
    "A": [(SRC, ATTACH, "")],
    "R": [(SRC, RELEASE, "    arena\\arrays := 0\n")],
    "F": [(SRC, FIND, "    pool := (cast: (LmxPool@) arena\\arrays)\n")],
}


def apply(root, edits, staged=False):
    for rel, old, new in edits:
        path = root / (rel.replace("selfbuild/", "", 1) if staged else rel)
        text = path.read_bytes().decode("utf-8")
        if text.count(old) != 1:
            raise SystemExit("mutant anchor found %d times in %s:\n%s" % (text.count(old), path, old[:120]))
        path.write_bytes(text.replace(old, new).encode("utf-8"))


def prepare(name):
    edits = EDITS[name]
    r2 = TMP / ("k5-mutant-%s" % name) / "repo"
    s2 = CF / ("coder-k5-mutant-%s" % name.lower())
    if s2.exists():
        raise SystemExit("the mutant stage exists: " + str(s2))
    if r2.parent.exists():
        shutil.rmtree(r2.parent)
    r2.mkdir(parents=True)
    shutil.copytree(REPO / "selfbuild", r2 / "selfbuild")
    shutil.copytree(CAND, s2)
    apply(r2, edits)
    apply(s2, edits, staged=True)
    print("%s  repo %s  mutant %s" % (SRC, hashlib.sha256((REPO / SRC).read_bytes()).hexdigest()[:16],
                                      hashlib.sha256((r2 / SRC).read_bytes()).hexdigest()[:16]))
    print("R2", r2)
    print("S2", s2)


def main():
    if sys.argv[1] == "prepare":
        prepare(sys.argv[2])
    else:
        raise SystemExit("prepare NAME only")


if __name__ == "__main__":
    main()
