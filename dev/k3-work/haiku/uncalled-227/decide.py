"""decide.py FINDER_TSV OUT_DIR (haiku, 27 Dec 2026; Opus: take out of the 227 kernel the methods that nobody calls, per finder's UNCALLED-227, kind A).
For each of the 46 class-A rows, the look once more (27 December, the whole repository outside lmx-dev/old, steps and dev, with the names and their
pieces) decides KEEP or REMOVE:
  - KEEP, written by the writer: a name that lmx-dev/kernel-3/kernel/graph_tool.lm2 can emit as a call (its strings build the names from the
    pieces `GraphPut\\put_`, `type_`, `target_`, `storage_`, `offset_name\\pointer`, `address_name\\foreign`, `put_type_` + the spelled type + `_name\\`,
    and `put_type_` + the digits of a real + `_name\\`). The reasons carry the emitter's branch and the lines of graph_tool.lm2 at 7098bae00.
  - KEEP, called by a test program: Records\\owner_index_to_ref_ref is called by tests/primitive_graph/primitive_graph.lm2:69.
  - REMOVE: named nowhere, no piece of it is built by any string of the kernel, the tools, the tests or a table; only its definition mentions it.
Writes kept.tsv (46 rows, the decision and the reason) and removed.tsv (the methods apply.py takes out). Usage: python3 -I -B decide.py FINDER_TSV OUT_DIR"""
import csv
import os
import sys

finder, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)

# the emitter branches of graph_tool.lm2 at 7098bae00 (the lines are of that file)
GRAPH_TOOL = "lmx-dev/kernel-3/kernel/graph_tool.lm2"
REASON_POINTER = ("written by %s: the pointer emitter (lines 1046-1084) writes GraphPut\\put_ + type_ + target_ + storage_ + offset_name\\pointer, "
                  "or address_name\\foreign (index 35 without type_)" % GRAPH_TOOL)
REASON_SCALAR = ("written by %s: the scalar emitter (lines 994-1004) writes GraphPut\\put_type_ + the spelled type of the command + _name\\; "
                 "GraphTool\\command\\spelled (lines 244-300) gives all 23 types" % GRAPH_TOOL)
REASON_FLOAT = ("written by %s: the floating emitter (lines 957-962) writes GraphPut\\put_type_ + the digits of a real of 4, 8 or 16 bytes + _name\\ "
                "(real4, real8, real16 are its children)" % GRAPH_TOOL)
POINTER = {"put_type_address_name", "put_address_name", "put_target_offset_name", "put_target_storage_offset_name",
           "put_type_target_offset_name", "put_type_target_storage_offset_name"}
FLOAT = {"put_type_b0_b1_b2_b3_name", "put_type_b0_b1_b2_b3_b4_b5_b6_b7_name", "put_type_b0_b1_b2_b3_b4_b5_b6_b7_b8_b9_b10_b11_b12_b13_b14_b15_name"}

rows = []
with open(finder, encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if row["class"] == "A":
            rows.append(row)

kept, removed = [], []
for row in rows:
    file_path = row["file"]
    group_method = row["group_and_method"]
    name = group_method.split("\\")[-1]
    header = int(row["header_line"])
    if file_path.endswith("graph_put.lm2"):
        if name in POINTER:
            reason = REASON_POINTER
        elif name in FLOAT:
            reason = REASON_FLOAT
        elif name.startswith("put_type_") and name.endswith("_name"):
            reason = REASON_SCALAR
        else:
            reason = "UNDECIDED: graph_put name without an emitter"
            raise SystemExit("no emitter for %s" % name)
        kept.append((name, group_method, file_path, header, "KEEP", reason))
    elif name == "owner_index_to_ref_ref":
        kept.append((name, group_method, file_path, header, "KEEP",
                     "called by tests/primitive_graph/primitive_graph.lm2:69 (Records\\owner_index_to_ref_ref\\address); a program calls it"))
    else:
        removed.append((name, group_method, file_path, header, int(row["lines"]),
                        "named nowhere in the kernel, the tools, the tests or the tables; no string builds it from its pieces (checked 27 Dec)"))

with open(os.path.join(out_dir, "kept.tsv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("name\tgroup_and_method\tfile\theader_line\tdecision\treason\n")
    for item in kept:
        f.write("\t".join(str(x) for x in item) + "\n")
with open(os.path.join(out_dir, "removed.tsv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("name\tgroup_and_method\tfile\theader_line\tfinder_lines\treason\n")
    for item in removed:
        f.write("\t".join(str(x) for x in item) + "\n")
print("rows A: %d; KEEP: %d; REMOVE: %d" % (len(rows), len(kept), len(removed)))
print("removed lines by finder's count: %d" % sum(item[4] for item in removed))
for item in removed:
    print("  REMOVE %s (%s, header %d, finder lines %d)" % (item[1], item[2], item[3], item[4]))
