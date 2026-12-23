#!/usr/bin/env python3
# dev/k3-work/mac-haiku/examples-batch/merge_outcomes.py (mac-haiku, 23 December 2026, for examples): the one outcome file of the 114
# examples of the tool gen61/2, from the two runs: outcomes.tsv of this folder (94 programs, the batch runs and their single runs) and
# the reruns of the twenty programs the batches did not give as VALUE, build/examples/rerun/logs/chunk1..4.txt (one program alone per
# line: "<name> VALUE" or "<name> REFUSED <code>: <words>"). chunk5.txt re-checks five programs of the first run: where it names one
# of them, the two must agree in outcome, code and words, or the merge stops. Writes dev/k3-work/examples/outcomes-gen61-2.tsv.
#   python3 -B dev/k3-work/mac-haiku/examples-batch/merge_outcomes.py   (from the root of the checkout)
import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
FIRST = ROOT / "dev/k3-work/mac-haiku/examples-batch/outcomes.tsv"
LOGS = ROOT / "build/examples/rerun/logs"
OUT = ROOT / "dev/k3-work/examples/outcomes-gen61-2.tsv"


def parse_line(line):
    name, _, rest = line.strip().partition(" ")
    if rest == "VALUE":
        return name, "VALUE", "0", ""
    if rest.startswith("REFUSED "):
        code, _, words = rest[len("REFUSED "):].partition(":")
        return name, "REFUSED", code.strip(), words.strip()
    raise SystemExit(f"unexpected line: {line!r}")


def main():
    rows = {}
    with FIRST.open(encoding="utf-8") as handle:
        for record in csv.DictReader(handle, delimiter="\t"):
            if record["outcome"] not in ("VALUE", "REFUSED"):
                raise SystemExit(f"unexpected outcome {record!r}")
            rows[record["name"]] = (record["outcome"], record["code or exit"], record["words"], "batch outcomes.tsv")
    chunk5 = {}
    for number in (1, 2, 3, 4, 5):
        for line in (LOGS / f"chunk{number}.txt").read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            name, outcome, code, words = parse_line(line)
            if number == 5:
                chunk5[name] = (outcome, code, words)
                continue
            if name in rows:
                raise SystemExit(f"{name} is in the batch run and in chunk{number}")
            rows[name] = (outcome, code, words, f"single run, chunk{number}")
    for name, (outcome, code, words) in chunk5.items():
        if name not in rows:
            raise SystemExit(f"chunk5 names {name}, which the first run does not have")
        first = rows[name]
        if (first[0], first[1], first[2]) != (outcome, code, words):
            raise SystemExit(f"chunk5 disagrees with the first run for {name}: {first[:3]} against {(outcome, code, words)}")
    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["name", "outcome", "code", "words", "source"])
        for name in sorted(rows):
            outcome, code, words, source = rows[name]
            writer.writerow([name, outcome, code, words, source])
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows)} programs; chunk5 agrees for {len(chunk5)}", file=sys.stdout)


if __name__ == "__main__":
    main()
