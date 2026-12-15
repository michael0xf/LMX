"""Probes of DATA from parent(C): the parent and the caller hold the same names with different values."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OBSERVED = ["Observed:", "    int: seen 0", "end: Observed"]


def holders(body):
    return ["Data:", "    int: k 3", "    read:", "        " + body, "    end: read", "end: Data"]


FORMS = {
    # name -> (declarations, statements, expected value of Observed\seen)
    "p01_bare_name_from_root": (OBSERVED + holders("Observed\\seen := k"), ["call(Data\\read)"], 3),
    "p02_parent_path_from_root": (OBSERVED + holders("Observed\\seen := parent()\\k"), ["call(Data\\read)"], 3),
    "p03_caller_has_same_name": (OBSERVED + holders("Observed\\seen := k")
                                 + ["fn: go () int", "    int: k 9", "    call(Data\\read)", "    return: 0", "end: go"],
                                 ["int: z go()"], 3),
    "p04_constant_body": (OBSERVED + holders("Observed\\seen := 4"), ["call(Data\\read)"], 4),
    "p05_explicit_path": (OBSERVED + holders("Observed\\seen := Data\\k"), ["call(Data\\read)"], 3),
}

graph, hosted = HERE / "parent-graph", HERE / "parent-hosted"
graph.mkdir(exist_ok=True)
hosted.mkdir(exist_ok=True)
rows = []
for name, (declarations, statements, value) in FORMS.items():
    head = ["# " + name + ": Observed\\seen is " + str(value) + " by the norm."]
    row = head + declarations + ["Main:"] + ["    " + line for line in statements]
    (graph / (name + ".lm3")).write_text("\n".join(row) + "\n", encoding="utf-8", newline="\n")
    program = head + declarations + statements + ['send: exit(exit_code: Observed\\seen + 20; stdout: ""; stderr: "")', "return"]
    (hosted / (name + ".lm2")).write_text("\n".join(program) + "\n", encoding="utf-8", newline="\n")
    rows.append("runs\t" + (name + ".lm2") + "\t" + str(value + 20) + "\tnf0")
(hosted / "rows.tsv").write_text("# parent probes\n" + "\n".join(rows) + "\n", encoding="utf-8", newline="\n")
print(len(FORMS), "parent probes")
