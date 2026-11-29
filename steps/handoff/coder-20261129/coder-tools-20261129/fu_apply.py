# Working tool of coder: the follow-up of the slice P0/MIX A2 goes from its reviewed dry copy into the tree. The four
# modules changed by the follow-up are taken from the three-way merge made over the published tree (fu_merge.sh: ours =
# the tree, base = the tree before A3, theirs = the dry copy); the tree must still be the `ours` of that merge, or
# nothing is written. The scanner module is not changed by the follow-up (it keeps the A3 text). The two READMEs get
# the words `waits` and `deep`. The cases (fu_controls.py) and the manifest (inputs_rehash.py) are separate steps.
#   python -I fu_apply.py REPO
import hashlib
import io
import os
import sys

repo = sys.argv[1]
P = repo + "/build2/coder-grammar-20261127/p0mix-a2/followup/merge/"
FILES = ("p0_parser.lm2", "l2_graph_tool.lm2", "build.lm2", "suite.lm2")
PLACES = {"p0_parser.lm2": "selfbuild/src/l2src/p0_parser.lm2",
          "l2_graph_tool.lm2": "selfbuild/src/l2src/l2_graph_tool.lm2",
          "build.lm2": "selfbuild/tools/build.lm2",
          "suite.lm2": "selfbuild/tools/suite.lm2"}


def refuse(message):
    raise SystemExit("FU-APPLY-REFUSED: " + message)


def bytes_of(path):
    if not os.path.exists(path):
        refuse("missing " + path)
    with open(path, "rb") as handle:
        return handle.read()


for name in FILES:
    tree = repo + "/" + PLACES[name]
    if bytes_of(tree) != bytes_of(P + name + ".ours"):
        refuse("the tree is not the `ours` of the merge any more: " + PLACES[name])
    merged = bytes_of(P + name)
    if b"<<<<<<<" in merged or b">>>>>>>" in merged:
        refuse("the merge holds conflict markers: " + name)
    if b"\r" in merged:
        refuse("the merge holds CR: " + name)

merged_parser = bytes_of(P + "p0_parser.lm2").decode("utf-8")
for needle in ("fn: lm_p0_surface_tail_refused", "fn: lm_p0_prefix_scan_step", "fn: lm_p0_layout_scan_prefix",
               "fn: lm_p0_break_provisional", "fn: lm_p0_stream_wait_place"):
    if needle not in merged_parser:
        refuse("the merged parser does not hold " + needle)
merged_build = bytes_of(P + "build.lm2").decode("utf-8")
for needle in ("lm_p0_stream_wait_place", '"p0_scan", scan_names, 8, 1', "prefix_from"):
    if needle not in merged_build:
        refuse("the merged build does not hold " + needle)
merged_tool = bytes_of(P + "l2_graph_tool.lm2").decode("utf-8")
for needle in ("lm_graph_p0_parts_deep", "lm_graph_p0_parts_wait_line", '"waits"', '"deep"'):
    if needle not in merged_tool:
        refuse("the merged tool does not hold " + needle)
merged_suite = bytes_of(P + "suite.lm2").decode("utf-8")
for needle in ("parser_split_words", "part_words", "part_count"):
    if needle not in merged_suite:
        refuse("the merged suite does not hold " + needle)

for name in FILES:
    with open(repo + "/" + PLACES[name], "wb") as handle:
        handle.write(bytes_of(P + name))
    print("written %s  %s" % (hashlib.sha256(bytes_of(P + name)).hexdigest()[:16], PLACES[name]))
print("FU-APPLIED: four modules of the tree; the scanner keeps its text; next: fu_readme.py, fu_controls.py --write, inputs_rehash.py")
