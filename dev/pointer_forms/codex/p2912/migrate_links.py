"""Write the reviewed 29.12 whole-Structure spellings to a fresh overlay.

    python -I -B migrate_links.py REFERENCE_STAGE NEW_OUTPUT_DIRECTORY

The output has wide/tests/graph for the s5 fixture overlay and controls/programs
for the declaration controls. Coordinates and expected source bytes are pinned to STEP5-INIT.tsv.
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
            if row["action"] in {"address", "address-path", "address-assignment"}:
                changes[row["suite"], row["name"]].append(row)
    outputs = {}
    for (suite, name), rows in changes.items():
        rel = Path("tests/graph" if suite == "wide" else "programs") / (name + ".lm3")
        source = (stage if suite == "wide" else HERE.parents[1] / "sonnet/controls") / rel
        data = source.read_bytes()
        source_hash = hashlib.sha256(data).hexdigest()
        lines = data.decode("utf-8").splitlines(keepends=True)
        for row in sorted(rows, key=lambda r: (int(r["line"]), int(r["column"])), reverse=True):
            pos, at = int(row["line"]) - 1, int(row["column"]) - 1
            old = row["rhs"]
            if row["sha256"] != source_hash or lines[pos][at:at + len(old)] != old:
                raise ValueError(f"source or occurrence changed: {name} at {pos + 1}:{at + 1}")
            new = "@(" + old + ")" if row["action"] == "address-path" else "@" + old
            lines[pos] = lines[pos][:at] + new + lines[pos][at + len(old):]
        outputs[out / suite / rel] = "".join(lines).encode("utf-8")
    out.mkdir(parents=True, exist_ok=False)
    for dest, data in outputs.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    print(f"{sum(map(len, changes.values()))} reviewed edits in {len(outputs)} sources")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    migrate(Path(sys.argv[1]), Path(sys.argv[2]))
