# check_sources.py (haiku, 24 December 2026): checks a catalogue of the origins of names (finder's NAME-AS-CHARS-SOURCES.tsv) against the table it extends
# (NAME-AS-CHARS.tsv at a commit) and against the sources at that commit. Read only.
#   python -I -B check_sources.py <catalogue.tsv> <commit> <original.tsv> [repo]
# Checks: the selected rows (file walk.lm2 or builder.lm2, asked exactly no) are the same set (file, line, method, X) and each appears once; the first seven
# columns keep their names; name_source is one of lookup, literal_or_checked, unclear; for each file:line the file exists at the commit, the line is in range,
# and source_text (when given) occurs in that line after collapsing spaces; for lookup the line names Names\arena_slot\lookup; unclear rows have a note.
import re
import subprocess
import sys
from collections import Counter

CATALOGUE, COMMIT, ORIGINAL = sys.argv[1], sys.argv[2], sys.argv[3]
REPO = sys.argv[4] if len(sys.argv) > 4 else "C:/Nyasha_Planet/LMX"
FILES = ("walk.lm2", "builder.lm2")
NEW = ("name_source", "source_file_line", "source_text", "note")
CATS = ("lookup", "literal_or_checked", "unclear")
SOURCE_DIR = "lmx-dev/kernel-3/kernel/"
cache = {}


def read_lines(path):
    with open(path, encoding="utf-8", errors="replace", newline="") as f:
        return [x.rstrip("\r\n") for x in f]


def source_lines(name):
    if name not in cache:
        out = subprocess.run(["git", "-C", REPO, "show", COMMIT + ":" + SOURCE_DIR + name], capture_output=True)
        cache[name] = None if out.returncode != 0 else out.stdout.decode("utf-8", "replace").split("\n")
    return cache[name]


def squash(s):
    return re.sub(r"\s+", " ", s).strip()


orig = read_lines(ORIGINAL)
ohead = orig[0].split("\t")
selected = {}
for row in orig[1:]:
    c = row.split("\t")
    if len(c) < 5 or c[0] not in FILES or c[4] != "no":
        continue
    key = (c[0], c[1], c[2], c[3])
    selected[key] = selected.get(key, 0) + 1
print("original selected rows: %d (distinct keys %d)" % (sum(selected.values()), len(selected)))

cat = read_lines(CATALOGUE)
head = cat[0].split("\t")
problems = []
# the seven original columns keep their place; the catalogue may shorten or annotate their names (file, line, method, X, asked, asked-by, origin)
if len(head) < 7 or head[0] != "file" or head[4] != "asked" or head[5] != "asked-by" or not head[6].startswith("X comes from"):
    problems.append("the seven original columns are not in their place: %r" % head[:7])
if not head[1].startswith("line") or head[2] != "method" or not head[3].startswith("X"):
    problems.append("columns 2-4 are not line, method, X: %r" % head[1:4])
idx = {}
for name in NEW:
    hits = [i for i, h in enumerate(head) if h == name or (name == "source_text" and h.startswith("source_text"))]
    if len(hits) != 1:
        problems.append("column %r found %d times" % (name, len(hits)))
    else:
        idx[name] = hits[0]
if problems:
    print("HEADER PROBLEMS:", *problems, sep="\n  ")

seen = Counter()
counts = Counter()
bad = []
extra = []
for n, row in enumerate(cat[1:], 2):
    if not row.strip():
        continue
    c = row.split("\t")
    if len(c) < len(head):
        bad.append("line %d: %d columns, header has %d" % (n, len(c), len(head)))
        continue
    key = (c[0], c[1], c[2], c[3])
    if c[0] in FILES and c[4] == "no":
        if key not in selected:
            extra.append("line %d: %s:%s %s X=%s is not in the original selection" % (n, *key))
        seen[key] += 1
    cs = c[idx["name_source"]] if "name_source" in idx else ""
    counts[cs] += 1
    if cs not in CATS:
        bad.append("line %d: name_source %r is not one of %s" % (n, cs, ", ".join(CATS)))
        continue
    ref = c[idx["source_file_line"]] if "source_file_line" in idx else ""
    text = c[idx["source_text"]] if "source_text" in idx else ""
    note = c[idx["note"]] if "note" in idx else ""
    if cs == "unclear":
        if not note.strip():
            bad.append("line %d: unclear without a note" % n)
        continue
    m = re.match(r"^([A-Za-z0-9_.]+\.lm2):(\d+)$", ref)
    if not m:
        bad.append("line %d: source_file_line %r is not file:line" % (n, ref))
        continue
    lines = source_lines(m.group(1))
    if lines is None:
        bad.append("line %d: %s does not exist at %s" % (n, m.group(1), COMMIT))
        continue
    num = int(m.group(2))
    if not (1 <= num <= len(lines)):
        bad.append("line %d: %s:%d is out of range (%d lines)" % (n, m.group(1), num, len(lines)))
        continue
    src = lines[num - 1]
    if cs == "lookup" and "arena_slot\\lookup" not in src and "lookup(" not in src:
        bad.append("line %d: lookup row, but %s:%d does not name a lookup: %s" % (n, m.group(1), num, squash(src)[:100]))
    if cs == "lookup":
        # the name declared or assigned on the source line is the X of the row (a plain name; a path X is not compared)
        decl = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(:=|:)", src)
        x = c[3]
        if decl and "\\" not in x and decl.group(1) != x:
            bad.append("line %d: the source line declares %r, the row says X=%r (%s:%d)" % (n, decl.group(1), x, m.group(1), num))
    if text.strip() and squash(text) not in squash(src):
        bad.append("line %d: source_text is not in %s:%d: %r" % (n, m.group(1), num, text[:80]))

# the original may repeat a key (the same file, line, method and name): the catalogue must repeat it as often
missing = [k for k in selected if seen[k] < selected[k]]
dup = [k for k in seen if seen[k] > selected.get(k, 0)]
print("catalogue rows: %d" % (len(cat) - 1))
print("categories:", dict(counts))
print("selected rows matched: %d of %d; missing: %d; over-repeated: %d; extra: %d" % (sum(min(seen[k], selected[k]) for k in selected), sum(selected.values()), len(missing), len(dup), len(extra)))
for k in missing[:10]:
    print("  missing:", k)
for k in dup[:10]:
    print("  duplicated:", k)
for x in extra[:10]:
    print("  extra:", x)
print("problems: %d" % len(bad))
for x in bad[:40]:
    print("  " + x)
