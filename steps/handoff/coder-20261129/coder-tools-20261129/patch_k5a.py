"""Apply the K5a patch (the ordered subsequence of the hot kinds in the arena's list of arrays) to the package's
out/ copies from its base/ copies (HEAD), and place the results into the repository working tree.

    python patch_k5a.py           base/ -> out/
    python patch_k5a.py --place   also out/ -> the repository (which must hold HEAD's bytes or the candidate's)

Decision of Astra relayed by Sol (SOL-ASTRA-V3-CALL-COST-20261125-01): arena.arrays stays the owner; for the hot
kinds PRIMITIVE and STRUCT an ordered subsequence of it is kept (one more head in the arena record, one link in the
pool record); the four lookups of these kinds walk it and answer the same first matching array; other kinds keep the
whole list; the arrays of slots stay one per Structure. Invariant: the subsequence equals the filtering of the list.
Every anchor must be found exactly once. LMX text is kept in raw strings.
"""
import hashlib
import shutil
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PKG = (REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
       "w21-7-k5-arena-hot-arrays-coder")
ARENA = "selfbuild/src/l2src/lmx_arena.lm2"
ROOT = "selfbuild/src/l2src/lmx_root.lm2"
BUILD = "selfbuild/tools/build.lm2"

HOT = r'''# The hot kinds of the arena's arrays (K5a, 2026-11-25): PRIMITIVE and STRUCT, the kinds every taking of a cell
# looks for. Their arrays also form an ordered subsequence of the list of arrays (arena\hot_arrays, linked through
# hot_next): a Structure made at run time brings an array of slots of its own into the list
# (lmx_arena_refs_open_profiled), and a lookup that walks the whole list pays for every Structure made before it.
# The subsequence equals the filtering of the list by the hot kind: an array joins it as it joins the list
# (lmx_arena_array), leaves it as it leaves the list, before its storage goes (lmx_arena_array_drop: a sweep, a
# revert, a release), it is emptied as the list is emptied (lmx_arena_release) and at an attach the donor's
# subsequence is prepended as its list is (lmx_arena_attach). 1 for a hot kind, else 0.
fn: lmx_arena_hot_kind (int: kind) int
    if: kind = c.LMX_KIND_PRIMITIVE || kind = c.LMX_KIND_STRUCT
        return: 1
    return: 0
end: lmx_arena_hot_kind

# The list a lookup of arrays of a kind walks: the subsequence of the hot kinds, the whole list for every other kind.
# The subsequence keeps the order of the list (the same joins, leaves and attaches make it), so the first array that
# suits is the same. The fields a lookup compares (role, pointer_read, pointer_write, scalar_abi) are written after
# the array joined the list, so they are read from the array at every lookup and kept nowhere else.
fn: lmx_arena_kind_list (c.LmxArena@: arena; int: kind) c.LmxPool@
    if: lmx_arena_hot_kind(kind) != 0
        return: (cast: (LmxPool@) arena\hot_arrays)
    return: (cast: (LmxPool@) arena\arrays)
end: lmx_arena_kind_list

'''

EDITS = {
    ARENA: [
        # The handle must be clear, the new head included.
        (r'''    if: arena\blocks != 0 || arena\arrays != 0 || lmx_arena_index_data(arena) != 0
        return: 1
''',
         r'''    if: arena\blocks != 0 || arena\arrays != 0 || arena\hot_arrays != 0 || lmx_arena_index_data(arena) != 0
        return: 1
'''),
        # The lookups of the hot kinds start from the subsequence.
        (r'''fn: lmx_arena_find_profiled (c.LmxArena@: arena; int: kind; int: type; c.Lmx@: pool_profile) c.LmxPool@
    c.LmxPool@: pool 0
    if: arena = 0
        return: 0
    pool := (cast: (LmxPool@) arena\arrays)
    while: pool != 0
        if: pool\scalar_abi != 0
''',
         HOT + r'''fn: lmx_arena_find_profiled (c.LmxArena@: arena; int: kind; int: type; c.Lmx@: pool_profile) c.LmxPool@
    c.LmxPool@: pool 0
    if: arena = 0
        return: 0
    pool := (cast: (LmxPool@) lmx_arena_kind_list(arena, kind))
    while: pool != 0
        if: pool\scalar_abi != 0
'''),
        # Join.
        (r'''    array\next := arena\arrays
    arena\arrays := array
    return: 0
end: lmx_arena_array
''',
         r'''    array\next := arena\arrays
    arena\arrays := array
    if: lmx_arena_hot_kind(array\kind) != 0
        array\hot_next := arena\hot_arrays
        arena\hot_arrays := array
    else:
        array\hot_next := 0
    ---
    return: 0
end: lmx_arena_array
'''),
        # Leave: both lists, before the storage goes.
        (r'''    slot := @ arena\arrays
    pool := \slot
    while: pool != 0
        if: pool = array
            \slot := pool\next
            pool\next := 0
            return: 0
        ---
        slot := @ pool\next
        pool := \slot
    ---
    return: 1
end: lmx_arena_array_drop
''',
         r'''    slot := @ arena\arrays
    pool := \slot
    while: pool != 0
        if: pool = array
            \slot := pool\next
            pool\next := 0
            lmx_arena_hot_unlink(arena, array)
            return: 0
        ---
        slot := @ pool\next
        pool := \slot
    ---
    return: 1
end: lmx_arena_array_drop

# The array leaves the subsequence of the hot kinds too (K5a): it is in it exactly when it is in the list and its
# kind is hot. The subsequence is short -- the arrays of slots are not in it -- so the walk is by pointer, and an
# array of another kind ends it without a find.
sub: lmx_arena_hot_unlink (c.LmxArena@: arena; c.LmxPool@: array)
    c.LmxPool@@: slot 0
    c.LmxPool@: pool 0
    slot := @ arena\hot_arrays
    pool := \slot
    while: pool != 0
        if: pool = array
            \slot := pool\hot_next
            pool\hot_next := 0
            return
        ---
        slot := @ pool\hot_next
        pool := \slot
    ---
end: lmx_arena_hot_unlink
'''),
        (r'''            lmx_arena_array_drop(arena, pool)
            pool\head := 0
            pool\tail := 0
            pool\chain_gen := pool\chain_gen + 1U
            pool\next := 0
''',
         r'''            lmx_arena_array_drop(arena, pool)
            pool\head := 0
            pool\tail := 0
            pool\chain_gen := pool\chain_gen + 1U
            pool\next := 0
            pool\hot_next := 0
'''),
        (r'''    pool := (cast: (LmxPool@) arena\arrays)
    while: pool != 0
        if: pool\kind = c.LMX_KIND_STRUCT && pool\type = physical_type && pool\profile = pool_profile && pool\role = role && pool\stride = c.sizeof(c.Lmx)
''',
         r'''    pool := (cast: (LmxPool@) lmx_arena_kind_list(arena, c.LMX_KIND_STRUCT))
    while: pool != 0
        if: pool\kind = c.LMX_KIND_STRUCT && pool\type = physical_type && pool\profile = pool_profile && pool\role = role && pool\stride = c.sizeof(c.Lmx)
'''),
        (r'''    pool := (cast: (LmxPool@) arena\arrays)
    while: pool != 0
        if: pool\kind = c.LMX_KIND_PRIMITIVE && pool\type = type && pool\profile = pool_profile && pool\stride = stride''',
         r'''    pool := (cast: (LmxPool@) lmx_arena_kind_list(arena, c.LMX_KIND_PRIMITIVE))
    while: pool != 0
        if: pool\kind = c.LMX_KIND_PRIMITIVE && pool\type = type && pool\profile = pool_profile && pool\stride = stride'''),
        (r'''    pool := (cast: (c.LmxPool@) arena\arrays)
    while: pool != 0
        if: pool\kind = c.LMX_KIND_PRIMITIVE && pool\type = type && pool\profile = pool_profile && pool\stride = abi\size''',
         r'''    pool := (cast: (c.LmxPool@) lmx_arena_kind_list(arena, c.LMX_KIND_PRIMITIVE))
    while: pool != 0
        if: pool\kind = c.LMX_KIND_PRIMITIVE && pool\type = type && pool\profile = pool_profile && pool\stride = abi\size'''),
        # Attach: the donor's subsequence is prepended as its list is, which reverses the donor's order.
        (r'''        pool := next
    ---
    other\arrays := 0
    lmx_arena_index_set_len(other, 0U)
''',
         r'''        pool := next
    ---
    other\arrays := 0
    pool := (cast: (LmxPool@) other\hot_arrays)
    while: pool != 0
        next := (cast: (LmxPool@) pool\hot_next)
        pool\hot_next := arena\hot_arrays
        arena\hot_arrays := pool
        pool := next
    ---
    other\hot_arrays := 0
    lmx_arena_index_set_len(other, 0U)
'''),
        (r'''    arena\arrays := 0
    if: lmx_arena_index_data(arena) != 0
''',
         r'''    arena\arrays := 0
    arena\hot_arrays := 0
    if: lmx_arena_index_data(arena) != 0
'''),
    ],
    ROOT: [
        (r'''    arena\blocks := 0
    arena\arrays := 0
''',
         r'''    arena\blocks := 0
    arena\arrays := 0
    arena\hot_arrays := 0
'''),
    ],
    BUILD: [
        # LmxPool: the link of the subsequence.
        (r'''    @: LmxPool next\n    # Counts the times a chunk left this array's chain''',
         r'''    @: LmxPool next\n'''
         r'''    # The ordered subsequence of the hot kinds of that list (lmx_arena_hot_kind, K5a):\n'''
         r'''    # the next hot array of the list, as next is the next array.\n'''
         r'''    @: LmxPool hot_next\n'''
         r'''    # Counts the times a chunk left this array's chain'''),
        # LmxArena: the head of the subsequence.
        (r'''struct: LmxArena\n    @: LmxArenaBlock blocks\n    @: LmxPool arrays\n''',
         r'''struct: LmxArena\n    @: LmxArenaBlock blocks\n    @: LmxPool arrays\n'''
         r'''    # The ordered subsequence of the hot kinds of the list of arrays (lmx_arena_hot_kind, K5a).\n'''
         r'''    @: LmxPool hot_arrays\n'''),
    ],
}


def apply(rel, edits):
    text = (PKG / "base" / rel).read_bytes().decode("utf-8")
    for number, (old, new) in enumerate(edits, 1):
        count = text.count(old)
        if count != 1:
            raise SystemExit("%s edit %d: anchor found %d times:\n%s" % (rel, number, count, old[:160]))
        text = text.replace(old, new)
    (PKG / "out" / rel).parent.mkdir(parents=True, exist_ok=True)
    (PKG / "out" / rel).write_bytes(text.encode("utf-8"))
    base = (PKG / "base" / rel).read_bytes()
    print("%s: %d edits; base %s... -> out %s...; lines %d -> %d" % (
        rel, len(edits), hashlib.sha256(base).hexdigest()[:16], hashlib.sha256(text.encode("utf-8")).hexdigest()[:16],
        base.count(b"\n"), text.count("\n")))


def main():
    place = "--place" in sys.argv[1:]
    for rel, edits in EDITS.items():
        apply(rel, edits)
        if place:
            data = (PKG / "out" / rel).read_bytes()
            have = (REPO / rel).read_bytes()
            if have not in (data, (PKG / "base" / rel).read_bytes()):
                raise SystemExit("neither HEAD nor the candidate in the repository: " + rel)
            shutil.copyfile(PKG / "out" / rel, REPO / rel)
    if place:
        print("placed into the repository")


if __name__ == "__main__":
    main()
