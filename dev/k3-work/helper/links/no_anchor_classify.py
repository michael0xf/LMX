# no_anchor_classify.py (helper, 26 December 2026): the review step of the no-anchor half of the links program.
# Input: the log of the program's phase B (no approvals) and the difference of phase A (the copies against the documents).
# Output (in OUT): approve-AB.txt (lines doc|k for the references to take off), report-by-file.tsv, report-B-applied-check-sentence.tsv,
# report-C-not-applied.tsv, report-bare-not-touched.tsv.
# Classes of a markdown reference to a missing journal file (the link [text](...)):
#   C  the text names a file or a date (LMX_blog, .md, YYYY-MM-DD) or is empty: not taken off;
#   B  the text is a pointer to the journal or a folder link ((empty) name): taken off, the sentence is for the reviewer to check;
#   A  any other text: taken off.
# A bare reference (not inside a markdown link) is never taken off: it is listed.
# usage: python no_anchor_classify.py LOG_B DIFF OUT
import csv, collections, pathlib, re, sys

LOG_B, DIFF, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
POINTER = re.compile(r"журнал|ответ|вопрос|запис|книг|источник|порядок|место|уточнени|решени|дословн|здесь|тут|смотри|подробн|ссылк|см\.", re.I)
FILELIKE = re.compile(r"LMX_blog|\.md|\d{4}-\d{2}-\d{2}", re.I)


def classify(row):
    if row[2] != "md":
        return "bare"
    text = row[5].strip()
    if text == "" or FILELIKE.search(text):
        return "C"
    if row[4] == "(empty)" or POINTER.search(text):
        return "B"
    return "A"


rows = list(csv.reader(open(LOG_B, encoding="utf-8"), delimiter="\t"))[1:]
approve = [f"{r[0]}|{r[3]}" for r in rows if classify(r) in ("A", "B")]
with open(OUT / "approve-AB.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(approve) + ("\n" if approve else ""))

hunks = collections.Counter()
current = None
for line in open(DIFF, encoding="utf-8"):
    if line.startswith("--- a/"):
        current = line[6:].strip()
    elif line.startswith("@@") and current:
        hunks[current] += 1

files = sorted({r[0] for r in rows} | set(hunks))
table = ["doc\tapproved_A\tapproved_B\tnot_applied_C\tbare_left\tdiff_hunks"]
totals = collections.Counter()
for f in files:
    counts = collections.Counter(classify(r) for r in rows if r[0] == f)
    table.append("\t".join([f, str(counts["A"]), str(counts["B"]), str(counts["C"]), str(counts["bare"]), str(hunks[f])]))
    totals.update(counts)
table.append("TOTAL\t%d\t%d\t%d\t%d\t%d" % (totals["A"], totals["B"], totals["C"], totals["bare"], sum(hunks.values())))
with open(OUT / "report-by-file.tsv", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(table) + "\n")


def write(name, selected, columns):
    with open(OUT / name, "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(columns) + "\n")
        for r in selected:
            f.write("\t".join(r) + "\n")


write("report-B-applied-check-sentence.tsv", [r for r in rows if classify(r) == "B"], ["doc", "line", "k", "name", "link_text", "line_text"])
write("report-C-not-applied.tsv", [r for r in rows if classify(r) == "C"], ["doc", "line", "k", "name", "link_text", "line_text"])
write("report-bare-not-touched.tsv", [r for r in rows if classify(r) == "bare"], ["doc", "line", "name", "line_text"])
print("approved:", len(approve), "totals A/B/C/bare:", totals["A"], totals["B"], totals["C"], totals["bare"], "hunks:", sum(hunks.values()))
