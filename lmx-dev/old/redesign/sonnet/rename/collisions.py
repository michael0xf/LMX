"""Find every place where the new names of one scope are not distinct (DATA names, child groups, methods)."""
import os
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[3] / "lmx-dev/bootstrap"))
sys.setrecursionlimit(100000)
import rename_groups as rg
from compiler import analyze
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")

root = Path(sys.argv[1]) if len(sys.argv) > 1 else rg.DEFAULT_ROOT
common, files = rg.load_sources(root)
sources = [(p.relative_to(common).as_posix(), p.read_text(encoding="utf-8-sig")) for p in files]
scopes = {}
for target in ("linux", "win"):
    program = analyze(sources, abi=ABI, entry="DraftAcceptance\\run", target_os=target)
    for s in program.scopes:
        scopes.setdefault(s.path, s)
notes = []
plan = rg.Plan(rg.DEFAULT_TABLE, scopes, notes)

problems = []
for path, scope in scopes.items():
    names = defaultdict(list)
    for fname in scope.fields:
        names[fname].append("DATA")
    for cname, child in scope.children.items():
        if child.path in plan.merged_into:
            continue                      # the merged header disappears
        new = plan.rename(child.path)[-1]
        names[new].append("child " + cname)
    # methods that merged in from other groups become children of this group
    for source, target in plan.merged_into.items():
        if target == path:
            for cname, child in scopes[source].children.items():
                new = plan.rename(child.path)[-1]
                names[new].append("merged child " + "\\".join(source) + "\\" + cname)
    for name, owners in names.items():
        if len(owners) > 1:
            problems.append(("\\".join(path), name, owners))
print("scopes with a name used twice:", len(problems))
for p in problems:
    print("  ", p[0], "|", p[1], "|", p[2])
