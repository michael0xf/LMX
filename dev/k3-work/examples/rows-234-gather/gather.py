#!/usr/bin/env python3
# The rows of the agents' folders that the table of 234 does not hold yet (opus, 30 December). Writes CANDIDATES.tsv (the form of the table), programs/, and
# LEFT-OUT.tsv (name, table, why). Nothing is run here; an expectation is taken only from the row, never from a run. Run from the root of the checkout:
#   python3 -I dev/k3-work/examples/rows-234-gather/gather.py
import collections, pathlib, re, shutil, subprocess

K = pathlib.Path("dev/k3-work")
OUT = K / "examples/rows-234-gather"
TABLE = pathlib.Path("tools/lmx_dev/acceptance_cases.tsv")
MIGRATE = pathlib.Path("lmx-dev/review/astra/mail/base233/migrate.pl")
SOURCES = [
    "texts/letters-234/ACCEPTANCE-ROWS.tsv",      # first: its letters have the new driver
    "mac-numbers/rows233/ACCEPTANCE-ROWS.tsv",
    "mac-numbers/rows234/ACCEPTANCE-ROWS.tsv",
    "mac-haiku/immutable-cases/ACCEPTANCE-ROWS.tsv",
    "mac-haiku/const-rows/ROWS.tsv",
    "mac-haiku/array-dot/ROWS.tsv",
    "mac-haiku/named-row/ROWS.tsv",
    "mac-haiku/sources-count/ROWS.tsv",
    "mac-haiku/ch13-rows/ACCEPTANCE-ROWS.tsv",
    "mac-haiku/instances-u3/ACCEPTANCE-ROWS.tsv",
    "haiku/rows-234/ROWS-F1-PASS.tsv",
    "haiku/book-rows/round2/ROWS-round2-20261229.tsv",
    "haiku/collect-every-turn/ROWS-2.tsv",
    "haiku/collect-every-turn/ROWS-4.tsv",
]
# what a note must name as its ground: a book, a contract with its place, or a count by hand (an arithmetic written out)
GROUND = re.compile(r"LMX_|ARRAY_STORAGE|ARRAY_EXPRESSIONS|EXPRESSION_|#[a-z][a-z-]+|\bbook\b|html/|docs/spec|§|\bsemantics\b|\bgrammar\b|\bhand\b|by counting|по книге|\b\d+\.\d+(\.\d+)?\b|:\d{3,}|\d\s*[*+=]\s*\d", re.I)
MACOPUS = re.compile(r"^(field_path_|group_input_|im_|const_receiver$)")


def rows_of(table):
    for line in (K / table).read_text(errors="replace").split("\n"):
        p = line.rstrip("\r").split("\t")
        if len(p) >= 4 and p[0] and not p[0].startswith("#"):
            yield p[0], p[1], p[2], p[3], (p[4] if len(p) > 4 else "")


def program(table, file):
    folder = (K / table).parent
    base = pathlib.Path(file).name
    for c in [folder / file, folder / "tests" / file, folder / "programs" / base, folder / "tests" / base, folder / base, folder / "kernel-3/programs" / base,
              folder / "kernel-3/tests" / base]:
        if c.is_file():
            return c
    found = sorted(x for x in folder.rglob(base) if x.is_file())
    if found:
        return found[0]
    if "collect-every-turn" in table:
        for d in ("programs-4", "programs-2"):
            if (folder / d / base).is_file():
                return folder / d / base
    return None


held = {l.split("\t")[0] for l in TABLE.read_text(errors="replace").split("\n") if l and not l.startswith("#")}
doubled = set()
for line in (K / "mac-finder/DOUBLES-234.tsv").read_text().split("\n"):
    p = line.split("\t")
    if len(p) >= 4 and p[0] == "B":
        doubled.add(p[1].split()[0])

# grounds found by finder for tables whose notes name none (dev/k3-work/finder/GROUNDS-234.tsv, rule R1)
FOUND = {"mac-haiku/instances-u3/ACCEPTANCE-ROWS.tsv": "html/LMX_semantics.en.md:2077: an element of a Structure TYPE is a new instance, made as merge makes it"}
NOTES = {}                                          # name -> the grounded note of the direct road, which its letter shares
for table in SOURCES:
    if (K / table).is_file():
        for name, file, entry, expected, note in rows_of(table):
            if GROUND.search(note) and entry != "-":
                NOTES.setdefault(name, " ".join(note.split()))
picked, left = {}, []
for table in SOURCES:
    if not (K / table).is_file():
        left.append(("-", table, "no such table"))
        continue
    for name, file, entry, expected, note in rows_of(table):
        if name in held:
            continue
        if MACOPUS.match(name):
            left.append((name, table, "mac-opus hands it in"))
            continue
        if name in picked:
            continue
        if name in doubled:
            left.append((name, table, "the same program as another row (mac-finder, group B)"))
            continue
        if table in FOUND and not GROUND.search(note):
            note = (FOUND[table] + "; " + note).rstrip("; ")
        # a letter runs the same program: its expectation rests on the rule its direct twin names
        if not GROUND.search(note) and entry == "-":
            for twin in (re.sub(r"_letter$", "", name), re.sub(r"_letter$", "_run", name), re.sub(r"_l$", "_t", name), re.sub(r"_l$", "", name)):
                if twin != name and twin in NOTES:
                    note = NOTES[twin] + "; the interpreter, by a letter"
                    break
        if len(re.sub(r"[#\s]", "", note)) < 15:
            left.append((name, table, "no ground for the expectation in the note"))
            continue
        if not GROUND.search(note):
            left.append((name, table, "the note names no place of a book and no count by hand: " + " ".join(note.split())[:80]))
            continue
        src = program(table, file)
        if src is None:
            left.append((name, table, "the program is not found: " + file))
            continue
        text = src.read_text(errors="replace")
        if "sys.endturn" in text and "AcceptanceDriver" not in text:
            if entry not in ("-", ""):
                left.append((name, table, "a letter with the old entry `%s`: to be carried over after 234" % entry))
                continue
            moved = subprocess.run(["perl", str(MIGRATE)], input=text, capture_output=True, text=True)
            if moved.returncode != 0 or "AcceptanceDriver" not in moved.stdout:
                left.append((name, table, "migrate.pl does not carry it over"))
                continue
            text = moved.stdout
        picked[name] = (table, entry, expected, " ".join(note.split()).lstrip("# "), text)

# thirty rows that ask one rule in other clothes: three that differ are enough (per table, per road and per the beginning of the note)
kept, counts = {}, collections.Counter()
for name, (table, entry, expected, note, text) in picked.items():
    rule = (table, entry == "-", re.sub(r"[0-9]+", "#", note)[:70], expected if str(expected).startswith("refused") or expected == "126" else "value")
    counts[rule] += 1
    if counts[rule] > 3:
        left.append((name, table, "the fourth and later row of one rule (three are taken)"))
        continue
    kept[name] = picked[name]

(OUT / "programs").mkdir(parents=True, exist_ok=True)
for old in (OUT / "programs").glob("*.lm2"):
    old.unlink()
lines = []
for name, (table, entry, expected, note, text) in kept.items():
    (OUT / "programs" / (name + ".lm2")).write_text(text)
    lines.append("\t".join([name, "../programs/" + name + ".lm2", entry or "-", expected, note]))
(OUT / "CANDIDATES.tsv").write_text("\n".join(lines) + "\n")
(OUT / "LEFT-OUT.tsv").write_text("".join("\t".join(x) + "\n" for x in left))
print(len(lines), "candidates;", len(left), "left out")
print(collections.Counter(v[0].split("/")[0] + "/" + v[0].split("/")[1] for v in kept.values()).most_common())
print(collections.Counter(x[2][:45] for x in left).most_common(8))
