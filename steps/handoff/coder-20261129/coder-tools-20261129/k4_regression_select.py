"""Select the K4 regression rows from actual old acceptance lists and write the row list.

    python k4_regression_select.py OUT.tsv

Sources: the newest full acceptance list (accept-23-6/acc-list-full.tsv, lmxtool graph-check command lines), the
addressed lists of the 21.7 line (K1a 8, K3 16, typed297 24 + graph01 9, compat 4). Every fixture is classified by
content, by the routes a K4 change can touch:
    call      an explicit receiver `call(` or `fncall(` written in the program (the kernel reads it: lmx_graph_eval_record)
    local     a call whose head is a reference place of a callable's data (`@: h f1` then `h(...)`): not proven at
              translation, the evaluator reads it when the code runs
    app       any other application in an emitted body (fn: or sub: body)
    root      no fn:/sub: at all: only the interpreter's entry runs
Columns: name, class, source, pin (exit runs answer), entry (empty = the root entry, as in the old acceptance rows).
"""
import io
import os
import re

TZ = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
FIXTURES = "C:/Nyasha_Planet/LMX/selfbuild/tests/graph"
DECL = re.compile(r"^\s+@:\s+([a-z_][a-z0-9_]*)\s+\S", re.M)


def classify(name):
    path = "%s/%s.lm3" % (FIXTURES, name)
    if not os.path.isfile(path):
        return "MISSING"
    text = io.open(path, encoding="utf-8", errors="replace").read()
    if re.search(r"\b(call|fncall)\s*\(", text):
        return "call"
    if not re.search(r"^\s*(fn|sub):\s", text, re.M):
        return "root"
    for declared in set(DECL.findall(text)):
        if re.search(r"(?<![A-Za-z0-9_\\])" + re.escape(declared) + r"\s*\(", text):
            return "local"
    return "app"


def package_rows(path):
    """name, pin, entry of a coder package rows.tsv (row, pin, exit, runs, answer, entry, ...)."""
    out = []
    for line in io.open(path, encoding="utf-8").read().splitlines()[1:]:
        if line.strip():
            cells = line.split("\t")
            out.append((cells[0], cells[1], cells[5]))
    return out


def old_rows(path):
    out = []
    for line in io.open(path, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("graph-check\t"):
            parts = line.split("\t")
            out.append((os.path.basename(parts[8])[:-4], " ".join(parts[10:13]), ""))
    return out


def main():
    found = {}
    order = []

    def add(rows, source):
        for name, pin, entry in rows:
            if name in found:
                continue
            found[name] = (pin, entry, source)
            order.append(name)

    add(package_rows(TZ + "/w21-7-structural-result-coder/rows.tsv"), "K3 (265)")
    add(package_rows(TZ + "/w21-7-return-at-producer-coder/rows.tsv"), "return-at (296)")
    add(package_rows(TZ + "/w21-7-typed-terminal-coder/rows.tsv"), "typed297")
    k1a = []
    for line in io.open(TZ + "/w21-7-structural-result-accept-20261124/root01/baseline-structural-call8.tsv", encoding="utf-8").read().splitlines():
        cells = [cell.strip() for cell in line.split("\t")]
        if len(cells) >= 5 and cells[0] not in ("case",) and cells[2].isdigit():
            k1a.append((cells[0], " ".join(cells[2:5]), cells[1]))
    add(k1a, "K1a (structural-call8)")
    add([(name, "0 1 0", "") for name in ("head_methods", "expr_c01", "bind_place_chain_reference_pass", "checks_pointer_nulled_path")], "compat (W4 return-at)")
    add([(name, "0 1 0", "") for name in ("bind_place_computed_once", "checks_data_read_not_reference", "literal_typed_spellings")], "typed297-graph01")
    old = old_rows(TZ + "/accept-23-6/acc-list-full.tsv")
    add([row for row in old if classify(row[0]) in ("call", "local")], "accept-23-6 full (477)")
    add([row for row in old if classify(row[0]) == "app"][:12], "accept-23-6 full (477), image sample")
    with io.open(TZ + "/w21-7-k4-graph-caller-coder/" + "regression.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("name\tclass\tsource\tpin\tentry\n")
        for name in order:
            pin, entry, source = found[name]
            handle.write("%s\t%s\t%s\t%s\t%s\n" % (name, classify(name), source, pin, entry))
    counts = {}
    for name in order:
        key = (found[name][2].split(" (")[0].split(",")[0], classify(name))
        counts[key] = counts.get(key, 0) + 1
    print("rows %d" % len(order))
    for key in sorted(counts):
        print("   %-16s %-6s %d" % (key[0], key[1], counts[key]))
    print("old acceptance rows %d, missing fixtures %d" % (len(old), sum(1 for name in order if classify(name) == "MISSING")))


if __name__ == "__main__":
    main()
