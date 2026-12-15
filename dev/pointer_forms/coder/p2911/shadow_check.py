"""For every path of a list, compare the file the OVERLAY TREE holds with the working-tree file we edited.

    python -I -B dev/pointer_forms/coder/p2911/shadow_check.py TREE PATH...

coder, 4 December 2026. A path of the repository is mapped to its tree path by the overlay rule (selfbuild/<rest> is
<rest>; a file of an overlay folder is the tail from its stage directory on). If the tree holds another content at that
tree path, a later overlay folder shadows our file: the build would read something else. Prints SHADOWED for such a
path (and where the tree's copy sits: every overlay folder of the chain holding it), SAME otherwise; a path the tree
does not hold is reported `from base` (the stage copy or selfbuild when it equals the manifest). Exit 1 on SHADOWED.
"""
import sys
from pathlib import Path

tree = Path(sys.argv[1])
STAGE_DIRS = ("src", "tools", "tests", "headers", "l1src", "l2src")
OVERLAYS = [
    "dev/leaf_writer/opus/l1/tree1c",
    "dev/leaf_writer/sonnet/l1_3",
    "dev/leaf_writer/helper/l1_3",
    "dev/leaf_writer/haiku/l1_3",
    "dev/pointer_forms/sonnet",
    "dev/pointer_forms/helper",
    "dev/pointer_forms/haiku",
    "dev/pointer_forms/sonnet/s5",
    "dev/pointer_forms/helper/s5",
    "dev/pointer_forms/haiku/s5",
    # 17.6 (5 Dec): astra_port removed from the overlays - the ten files moved into tree1c and s5
]
repo = Path(sys.argv[0]).resolve().parents[4]


def tree_path(repo_path):
    parts = repo_path.split("/")
    if parts[0] == "selfbuild":
        return "/".join(parts[1:])
    # The longest overlay prefix wins: a folder may lie inside another one (…/sonnet and …/sonnet/s5).
    best = ""
    for overlay in OVERLAYS:
        if repo_path.startswith(overlay + "/") and len(overlay) > len(best):
            best = overlay
    if best:
        return repo_path[len(best) + 1:]
    for i in range(len(parts) - 2, 0, -1):
        if parts[i] in STAGE_DIRS:
            return "/".join(parts[i:])
    return None


def holders(rel):
    found = []
    for overlay in OVERLAYS:
        candidate = repo / overlay / rel
        if candidate.is_file():
            found.append(overlay + "/" + rel)
    return found


shadowed = 0
for name in sys.argv[2:]:
    source = repo / name
    rel = tree_path(name)
    if rel is None:
        print("UNMAPPED  %s" % name)
        shadowed += 1
        continue
    in_tree = tree / rel
    if not in_tree.is_file():
        print("from base %s" % name)
        continue
    if source.is_file() and in_tree.read_bytes() == source.read_bytes():
        print("SAME      %s" % name)
        continue
    shadowed += 1
    digest = in_tree.read_bytes()
    same = [h for h in holders(rel) if (repo / h).read_bytes() == digest]
    print("SHADOWED  %s  ->  the tree holds the copy of %s" % (name, ", ".join(same) if same else "an unknown folder"))
print("shadowed: %d" % shadowed)
raise SystemExit(1 if shadowed else 0)
