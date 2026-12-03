"""Write the reviewed 29.12 whole-Structure spellings to a fresh overlay.

    python -I -B migrate_links.py REFERENCE_STAGE NEW_OUTPUT_DIRECTORY

The output has wide/tests/graph for the s5 fixture overlay and controls/programs
for the declaration controls. STEP5-INIT.tsv pins the edited source bytes and coordinates.
STEP5-GOLDENS.tsv pins the reviewed full-line changes to graph oracles. An empty replacement removes its line.
"""
import csv
import hashlib
import sys
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent


def migrate(stage, out):
    changes = defaultdict(list)
    with (HERE / "STEP5-INIT.tsv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["action"] in {"address", "address-path", "address-assignment", "typed-model-formal"}:
                changes[row["suite"], row["name"]].append(row)
    outputs = {}
    for (suite, name), rows in changes.items():
        root = stage if suite == "wide" else HERE.parents[1] / "sonnet/controls"
        folder = root / ("tests/graph" if suite == "wide" else "programs")
        source = folder / (name + ".lm3")
        if suite == "wide" and not source.is_file():
            source = source.with_suffix(".lm2")
        rel = source.relative_to(root)
        data = source.read_bytes()
        source_hash = hashlib.sha256(data).hexdigest()
        lines = data.decode("utf-8").splitlines(keepends=True)
        for row in sorted(rows, key=lambda r: (int(r["line"]), int(r["column"])), reverse=True):
            pos, at = int(row["line"]) - 1, int(row["column"]) - 1
            old = row["rhs"]
            if row["action"] == "typed-model-formal":
                prefix = "@: " + row["place"] + " "
                new = "@" + old + ": " + row["place"]
                at -= len(prefix)
                old = prefix + old
            else:
                new = "@(" + old + ")" if row["action"] == "address-path" else "@" + old
            if at < 0 or row["sha256"] != source_hash or lines[pos][at:at + len(old)] != old:
                raise ValueError(f"source or occurrence changed: {name} at {pos + 1}:{at + 1}")
            lines[pos] = lines[pos][:at] + new + lines[pos][at + len(old):]
        outputs[out / suite / rel] = "".join(lines).encode("utf-8")
    goldens = defaultdict(list)
    with (HERE / "STEP5-GOLDENS.tsv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            goldens[row["name"]].append(row)
    for name, edits in goldens.items():
        relative = Path("tests/graph") / (name + ".expected")
        data = (stage / relative).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        lines = data.splitlines(keepends=True)
        for row in edits:
            old = row["old_line"].encode("utf-8")
            matches = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == old]
            occurrences = int(row.get("occurrences") or 1)
            if row["sha256"] != digest or occurrences < 1 or len(matches) != occurrences:
                raise ValueError(f"oracle or expected line changed: {name}")
            for i in reversed(matches):
                if row["new_line"]:
                    lines[i] = row["new_line"].encode("utf-8") + lines[i][len(old):]
                else:
                    del lines[i]
        outputs[out / "wide" / relative] = b"".join(lines)
    out.mkdir(parents=True, exist_ok=False)
    for dest, data in outputs.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    print(f"{sum(map(len, changes.values()))} reviewed edits in {len(changes)} sources, {len(goldens)} reviewed graph oracles")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    migrate(Path(sys.argv[1]), Path(sys.argv[2]))
