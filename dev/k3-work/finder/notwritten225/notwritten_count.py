# notwritten_count.py (finder, 26-27 December 2026): the count of refusals 15 of the kernel's text
# («not written yet», «is not interpreted yet») over a table of run results. Prepared for NOT-WRITTEN-225;
# it runs nothing: it reads a table that a run has produced and writes the count.
#
# Input: a TSV with a header line and the columns
#   program   the book program (e.g. s0056/01d) or the library method (e.g. number.decimal\add) or a case name
#   side      translator | interpreter
#   outcome   note | same | different | refused | pass | fail | not-run | hang | crash   (only note and refused are counted)
#   sentence  the refusal sentence as printed (the text after «REFUSED … exit 15:» or the interpreter's note)
# Rows of other outcomes are read and counted in the summary only.
#
# Normalisation of the sentence (one form per sentence, so the same refusal is one row):
#   - cut at the first ' in ' followed by a method name at the end, and at ' (also:' (the other names of the same note);
#   - cut the place (file:line) and anything after ' at the name ' ;
#   - keep the first 160 characters; the form id is the sentence normalised, not the original text.
# A refusal is kept only if its sentence contains «not written yet» or «is not interpreted yet» (the kernel's own
# refusal words for a form it does not write); other refusals are counted in the summary under «other 15».
#
# Output: TSV with the rows sorted by programs count (most met first), the programs list (names, .lm2 dropped),
# and a column for the holder of the place (empty until the author/opus names it).
#
# Usage: C:/Python314/python.exe -I -B notwritten_count.py RESULTS.tsv OUT.tsv
import csv
import re
import sys

KERNEL_WORDS = ("not written yet", "is not interpreted yet")


def normalise(sentence):
    s = sentence.strip()
    s = re.split(r" \(also:", s, maxsplit=1)[0]
    s = re.split(r" at the name ", s, maxsplit=1)[0]
    # a method name appended to the sentence after « in » (e.g. «… not written yet. black in Probe\run»)
    m = re.search(r"\.\s+[A-Za-z_][\w\\]*\s+in\s+[A-Za-z_][\w\\]*\s*$", s)
    if m:
        s = s[: m.start()] + "."
    s = re.sub(r"\s+", " ", s).strip()
    return s[:160]


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    src, out = argv[1], argv[2]
    rows = []
    with open(src, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            rows.append(r)
    forms = {}
    other = 0
    summary = {"rows": len(rows), "translator": 0, "interpreter": 0, "kernel-refusal": 0}
    for r in rows:
        side = (r.get("side") or "").strip()
        if side in summary:
            summary[side] += 1
        if (r.get("outcome") or "").strip() not in ("note", "refused"):
            continue
        sent = (r.get("sentence") or "").strip()
        if not sent:
            continue
        if not any(w in sent for w in KERNEL_WORDS):
            other += 1
            continue
        summary["kernel-refusal"] += 1
        key = (side, normalise(sent))
        forms.setdefault(key, set()).add((r.get("program") or "").strip())
    items = sorted(forms.items(), key=lambda kv: (-len(kv[1]), kv[0][1]))
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write("# NOT-WRITTEN-225 (finder, prepared): counts of the kernel's refusal 15 by form; input: " + src + "\n")
        f.write("# summary: " + "; ".join(f"{k}={v}" for k, v in summary.items()) + f"; other 15 (not the kernel's words)={other}\n")
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["form_id", "side", "form", "programs", "programs_list", "holder"])
        for i, ((side, text), progs) in enumerate(items, 1):
            names = " ".join(sorted(p.replace(".lm2", "") for p in progs if p))
            w.writerow([f"N{i:03d}", side, text, len(progs), names, ""])
    print(f"forms={len(items)} rows={len(rows)} kernel_refusals={summary['kernel-refusal']} other15={other} -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
