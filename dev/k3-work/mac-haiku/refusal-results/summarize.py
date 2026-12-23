#!/usr/bin/env python3
# dev/k3-work/mac-haiku/refusal-results/summarize.py (mac-haiku, 23 December 2026, for mac-numbers): writes results.tsv for the
# values-first decimal refusal cases (decimal-type/refused/, 55 programs) from the outputs under build/mac-haiku/refusal2/: the three
# batches and the check batch (their tool.out: each refusal is named by a line "in <Unit>\run", the words are the lines before it),
# and the single runs (single_<stem>/ and single_<stem>.say). A line "the unit as the walk left it is refused by L1Unit …" is
# attributed only to the unit whose name it gives. The seven type-word rows of the earlier file are kept as they were.
#   python3 -B dev/k3-work/mac-haiku/refusal-results/summarize.py   (from the root of the checkout)
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
OUT = ROOT / "build/mac-haiku/refusal2"
MANIFEST = HERE / "batches2" / "manifest.tsv"
RESULTS = HERE / "results.tsv"
BATCH_FOLDER = {"check": "check_batch", "batch1": "batch1", "batch2": "batch2", "batch3": "batch3"}
FIELDS = ["program", "kind", "exit", "first message", "named in batch", "single run agrees", "note"]


def exit_of(words):
    if words.startswith("a form is not written yet"):
        return "15"
    if words.startswith("the conversion table has no route") or words.startswith("the unit as the walk left it is refused by L1Unit"):
        return "11"
    return "?"


def named_refusals(path):
    """entry -> words, for the refusals the tool named in one output file. A refusal by L1Unit is two lines: the first gives the
    message, the next («at the name l_NumbersRefused<Name>…») names the unit, and so the program; «L1Unit prints …» is no refusal."""
    named = {}
    if not path.exists():
        return named
    pending = []
    l1 = None
    for line in path.read_text(encoding="utf-8", errors="replace").split("\n"):
        s = line.strip()
        if not s or s.startswith("L1Unit prints"):
            continue
        if s.startswith("the unit as the walk left it is refused by L1Unit"):
            l1 = s
            continue
        if l1 is not None and s.startswith("at the name"):
            unit = re.search(r"NumbersRefused([A-Za-z]+)", s)
            if unit:
                named["NumbersRefused" + unit.group(1) + "\\run"] = l1 + " / " + s
            l1 = None
            continue
        if s.startswith("in "):
            named[s[3:].strip()] = " / ".join(pending)
            pending = []
            continue
        pending.append(s)
    return named


def single_status(stem):
    say = OUT / f"single_{stem}.say"
    if not say.exists():
        return None, None
    line = next((l for l in say.read_text(encoding="utf-8", errors="replace").split("\n")
                 if re.match(r"^\w+: (translated|not translated)", l)), None)
    return line, named_refusals(OUT / f"single_{stem}" / "tool.out")


def main():
    old_type_words = []
    if RESULTS.exists():
        with RESULTS.open(encoding="utf-8") as handle:
            old_type_words = [row for row in csv.DictReader(handle, delimiter="\t") if row.get("kind") == "type-word"]
    batch_named = {}
    for batch, folder in BATCH_FOLDER.items():
        for entry, words in named_refusals(OUT / folder / "tool.out").items():
            batch_named[entry] = (batch, words)
    rows = []
    counts = {"named": 0, "not named": 0, "single agrees": 0, "single pending": 0}
    with MANIFEST.open(encoding="utf-8") as handle:
        for record in csv.DictReader(handle, delimiter="\t"):
            stem, entry, batch = record["program"], record["entry"], record["batch"]
            kind = "control" if stem.startswith("control_") else "refusal"
            named_in = batch_named.get(entry)
            line, single = single_status(stem)
            if named_in:
                b, words = named_in
                counts["named"] += 1
                exit_code = exit_of(words)
                first = words
                named_text = b
                note = "named by the batch; the batch as a whole is refused (expected)"
            else:
                counts["not named"] += 1
                exit_code = "0" if kind == "control" else "?"
                first = ""
                named_text = "no (translated in the batch)" if kind == "control" else "no"
                note = "controls translate in the batch; no named refusal" if kind == "control" else "no named refusal in the batch"
            if line is None:
                agrees = "not run yet"
                counts["single pending"] += 1
            elif kind == "control":
                agrees = "yes" if "translated, built, run: exit 0" in line else "no"
            else:
                single_words = single.get(entry, "") if single else ""
                refused_alone = "not translated" in line
                if named_in:
                    agrees = "yes" if refused_alone and single_words == named_in[1] else "no"
                else:
                    agrees = "yes" if refused_alone else "no"
            if agrees == "yes":
                counts["single agrees"] += 1
            if line is not None:
                note = note + "; single: " + line.split(": ", 1)[1][:80]
            rows.append({"program": stem + ".lm2", "kind": kind, "exit": exit_code, "first message": first,
                         "named in batch": named_text, "single run agrees": agrees, "note": note})
    rows.extend(old_type_words)
    with RESULTS.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {RESULTS.relative_to(ROOT)}: {len(rows)} rows ({len(old_type_words)} type-word rows kept); "
          f"named {counts['named']}, not named {counts['not named']}, single agrees {counts['single agrees']}, "
          f"single pending {counts['single pending']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
