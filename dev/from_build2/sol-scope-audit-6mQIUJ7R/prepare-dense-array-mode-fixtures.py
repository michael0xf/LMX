from pathlib import Path
import re
import shutil


job = Path(__file__).resolve().parent
out = job / "dense-array-mode-fixtures"
out.mkdir()
inputs = job.parent / "sol-dense-literal-haiku/inputs"
reference = job / "dense-array-interp-reference"
cases = {
    "dense_unsigned_one": ("0 1 0", ("3",)),
    "dense_unsigned_two": ("0 1 0", ("3", "4000000000")),
    "dense_size_t": ("0 1 0", ("3000000000", "5")),
    "dense_double": ("0 1 0", ("1.5", "2.25")),
    "control_int_same_shape": ("0 1 0", ("3",)),
    "control_no_values": ("1 1 7", ("9",)),
    "control_unsigned_into_int_place": ("0 1 0", ("3",)),
}
snapshot_re = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.M | re.S)
marker_re = re.compile(r"^Observed:\n(.*?)^end: Observed$", re.M | re.S)
rows = ["name\tkind\tsource\tpin\tentry"]
for name, (pin, expected) in cases.items():
    log = (reference / f"{name}.log").read_text(encoding="utf-8")
    answer = re.search(r"^graph: run answered (\d+)$", log, re.M)
    assert ("0" if answer is None else answer[1]) == pin[-1], name
    snapshot = snapshot_re.search(log)[1]
    fields = marker_re.search(snapshot)[1]
    actual = tuple(re.findall(r"^ +\w+: \w+ (-?\d+(?:\.\d+)?)U?$", fields, re.M))
    assert actual == expected, (name, actual)
    shutil.copyfile(inputs / f"{name}.lm3", out / f"{name}.lm3")
    (out / f"{name}.expected").write_text(snapshot, encoding="utf-8", newline="\n")
    rows.append(f"{name}\tgraph\ttests/graph/{name}.lm3\t{pin}\tTrial\\read")

(out / "rows.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
print(f"{len(cases)} verified observations")
