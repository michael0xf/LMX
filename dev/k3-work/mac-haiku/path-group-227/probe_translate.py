#!/usr/bin/env python3
# probe_translate.py (mac-haiku, 27 December 2026): the translator's answer for each catalogue variant of one library snapshot, done the way
# docs/spec/patterns/LMX_Fn_Receivers/tools/kernel_status.py does its probe (the closure of the variant's group, the address of its method, the
# tool's C or its refusal words). The interpreter's answer is not asked here: no LM3 runner is built on this Mac yet, so the rows say so.
# The snapshot is a library folder (its tools/ and src/ are read from it, so ROOT is that snapshot). Work folders are kept under the work path
# (generated output, under build/mac-haiku/). Rows go to stdout as TSV: index, name, family, path, tool status, translation.
#   python3 -B probe_translate.py SNAPSHOT_LIBRARY_FOLDER TOOL WORK_FOLDER [LIMIT] > rows.tsv
import pathlib
import sys

LIB = pathlib.Path(sys.argv[1]).resolve()
TOOL = pathlib.Path(sys.argv[2]).resolve()
WORK = pathlib.Path(sys.argv[3]).resolve()
LIMIT = int(sys.argv[4]) if len(sys.argv) > 4 else 0
sys.path.insert(0, str(LIB / "tools"))
import kernel_status as ks  # noqa: E402  (its assemble import reads ROOT = LIB)

assert ks.ROOT == LIB, (ks.ROOT, LIB)
groups, dependencies = ks.declarations()
rows = ["index\tname\tfamily\tpath\ttool status\ttranslation"]
WORK.mkdir(parents=True, exist_ok=True)
for index, (name, variant) in enumerate(ks.catalogue()):
    if LIMIT and index >= LIMIT:
        break
    path = variant["api"]
    group, _ = path.split("\\", 1)
    graph, _ = ks.closure(groups, dependencies, group)
    address = f"        method :@ @({path})\n        return: method != 0"
    root = WORK / f"{index:03d}"
    (root / "examples").mkdir(parents=True, exist_ok=True)
    (root / "product").mkdir(parents=True, exist_ok=True)
    (root / "recipe.lm2").write_text(ks.RECIPE, encoding="utf-8")
    program = root / "case.lm2"
    program.write_text(graph + "\n" + ks.PROBE.format(body=address) + ks.ENTRY, encoding="utf-8")
    code, log = ks.run([str(TOOL), str(root / "recipe.lm2"), str(root), str(program), str(root / "product")], root, 120)
    if code == "0":
        translation = "C" if ks.has_definition(root / "product" / "lmx.c", path) else "no matching C definition"
    else:
        translation = ks.first_refusal(log)
    rows.append("\t".join([str(index), name, variant["family"], path, code, translation.replace("\t", " ")]))
    print(rows[-1], flush=True)
(WORK / "rows.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
