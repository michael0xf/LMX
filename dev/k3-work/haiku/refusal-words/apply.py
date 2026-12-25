# apply.py KERNEL_DIR LIST [--table ACCEPTANCE_TSV] [--tests TESTS_DIR] [--write]   (haiku, 25 December 2026; Opus's parted form for 217)
#
# The string of `note(state "K")` is parted in two (Opus's ruling, 25 December):
#   K  the key that the code compares (state\form). Unchanged at every site, every compare and every reader (walk_check reads it too).
#   S  the sentence that the walk prints: the field state\form_sentence (layout.lm2), the second argument: note(state "K" "S").
#      Where K is already a sentence, S is 0: note(state "K" 0), and the walk prints K. A rule's refusal (state_rule_to_int) keeps its words
#      as the form and prints them, as before: its sentence is 0. A variable key (state\rule) is given 0 too.
#   S of a note call: the finder's sentence of its place (located by its condition, its method and its key); else, for a bare key with one
#      sentence in the list, that sentence; else OWN (sentences written here, each with its reason). A bare key with none is a problem.
#   The field follows the form at every write of state\form: a save (kept_form, met_form, raised_form) saves the sentence with it, a restore
#      restores it, a reset to 0 or a rule sets it to 0, and the note sets it from its argument.
#   unit.lm2 prints the sentence where there is one, else the form (the key), then the space and the name. The head «a form is not written
#      yet: » goes, so the text stands once.
# The expectations that quote the printed text (acceptance rows `refused:N a form is not written yet: K`, and the `ask` arguments
# `N, "a form is not written yet: K"` in tests/refused_rows_*.lm2) take the printed text of K. Nothing else changes.
# A key that prints two texts (several places with their own sentences) is a warning: its rows and arguments are not changed by this script.
# Without --write nothing is written.
import csv
import collections
import os
import re
import sys

KIND = "site"
HEAD = "a form is not written yet: "
NOTE_LIT = re.compile(r'note\(state "((?:[^"\\]|\\.)*)"\)')
NOTE_VAR = re.compile(r'note\(state state\\rule\)')
HEADER = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*$")
HERE = os.path.dirname(os.path.abspath(__file__))

# sentences written here for bare keys that the list gives no sentence for (the kernel of 215 has these keys)
OWN = {
    "entry_graph": "The running Thread's own graph is not written yet for a signature that is no general one.",
    "sys.changeParent": "A call of sys.changeParent is not written yet: the Records library method change_parent is missing.",
    "moveField": "A call of moveField is not written yet: the Records library method move_field_to_int is missing.",
}


# particular sentences (haiku, 25 December, Opus's ruling: no two places say the same with different meaning, none says only «this operation»).
# Each entry: (key, the sentence the place had at 215, a marker of its condition found in the 12 lines above its note, the particular sentence).
# The marker is matched on the text of the walk, so the entry holds on a later base (no line numbers).
PARTICULAR = [
    ("square", "An Array written as a square block is not written in this form.", "if: length(block) = 0U",
     "An empty square block [] is not written in this form."),
    ("square", "An Array written as a square block is not written in this form.", "if: kind = 0 || status != 0",
     "The TYPE of this Array is not one the translator writes yet, so its square block is not written in this form."),
    ("square", "An Array written as a square block is not written in this form.", "if: declared = 0",
     "A named item of this square block has no plain name the translator reads (name := [...]); it is not written in this form."),
    ("square", "A square region used to construct an Array is not written in this form.",
     "Types\\arena_to_ref_lmx\\structure(arena)",
     "A square block whose item is a Structure value is written only as the reference @Name with one value; this item is not written in this form."),
    ("square", "A square region used to construct an Array is not written in this form.",
     "Printer\\field\\frame || Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena pair_cell)",
     "Each item of this square block must be a named pair name := [...]; this item is not one such pair."),
    ("square", "A square region used to construct an Array is not written in this form.",
     "Printer\\arena_place\\field(arena parts + 1U) != Printer\\field\\square",
     "The value of each named item of this square block must itself be a square block [...]; this value is not one."),
    ("square", "A square operation (indexing or an axis list) in this position is not written yet.", "length(state\\wanted) > 1U",
     "A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in this position yet."),
    ("square", "A square operation (indexing or an axis list) in this position is not written yet.", "if: base = 0",
     "The base of this index base[i] names no place here, so the index is not written yet."),
    ("square", "A square operation (indexing or an axis list) in this position is not written yet.",
     "if: extent = 0 || Records\\value\\type_of(extent)",
     "An axis list [i, j] needs the extent of each axis as a size; this extent is not one here."),
    ("array", "This Array operation is not written yet.", "Walk\\arena_type_to_int\\array(arena held\\type) != 0",
     "A suffix operator (the dereference p@ or an increment) applied to a whole Array is not written yet."),
]
# the two `square [` expectations quote the particular sentence of the TYPE place (the probe of 25 December gave the line before the change)
SQUARE_TYPE_TEXT = "A square that is not an index, here the extent [2] before a TYPE (as in xs :[2]Model), is not written in this position yet."


def literal_after(lines, i):
    for k in range(i + 1, min(i + 13, len(lines))):
        n = NOTE_LIT.search(lines[k])
        if n:
            return k, n
    return None


def unescaped_quotes(s):
    return len(re.findall(r'(?<!\\)"', s))


def main():
    kernel_dir, list_path = sys.argv[1], sys.argv[2]
    write = "--write" in sys.argv
    table_path = sys.argv[sys.argv.index("--table") + 1] if "--table" in sys.argv else None
    tests_dir = sys.argv[sys.argv.index("--tests") + 1] if "--tests" in sys.argv else None
    paths = {n: os.path.join(kernel_dir, n + ".lm2") for n in ("walk", "unit", "layout")}
    texts = {}
    for n, p in paths.items():
        with open(p, encoding="utf-8", newline="") as handle:
            texts[n] = handle.read()
    with open(list_path, encoding="utf-8", newline="") as handle:
        sites = [r for r in csv.DictReader(handle, delimiter="\t") if r["kind"] == KIND]
    walk0 = texts["walk"].split("\n")
    unit0 = texts["unit"].split("\n")
    layout0 = texts["layout"].split("\n")
    walk = list(walk0)
    unit = list(unit0)
    problems, warnings = [], []

    known = set()
    for line in walk0:
        m = HEADER.match(line)
        if m:
            known.add(m.group(2))

    def enclosing(i):
        names = set()
        indent = len(walk[i]) - len(walk[i].lstrip())
        for k in range(i - 1, -1, -1):
            m = HEADER.match(walk[k])
            if m and len(m.group(1)) < indent:
                names.add(m.group(2))
                indent = len(m.group(1))
                if indent == 0:
                    break
        return names

    # 1. the list's places: a note line (by its key) takes the sentence of its row
    groups = collections.defaultdict(list)
    for r in sites:
        groups[(r["word"], r["condition_decisive"].strip(), r["method_of_note"])].append(r)
    sentences_of = collections.defaultdict(set)
    for r in sites:
        sentences_of[r["word"]].add(r["proposed_sentence"].strip())
    located = {}    # note line index -> the sentence of its row
    status = {}     # id(row) -> (status, detail)

    def assign(r, ks, sentence):
        for k in ks:
            if k in located and located[k] != sentence:
                status[id(r)] = ("conflict", "line %d already takes another sentence" % (k + 1))
                return
        for k in ks:
            located[k] = sentence
        status[id(r)] = ("placed", "line %d" % (ks[0] + 1) + ("" if len(ks) == 1 else " and %d more" % (len(ks) - 1)))

    for (word, cond, method), members in groups.items():
        path = {p.strip() for p in method.split(">") if p.strip()} & known
        hits = [i for i, line in enumerate(walk0) if cond and cond in line]
        if len(hits) > 1:
            narrowed = [i for i in hits if path <= enclosing(i)]
            if narrowed:
                hits = narrowed
            else:
                warnings.append("%s line %s: no place of the condition lies under %s; the condition's places are kept" % (word, members[0]["line"], " > ".join(sorted(path))))
        if len(hits) > 1:
            exact = [i for i in hits if walk0[i].strip() == cond]
            if exact:
                hits = exact
        cands = {}
        for h in hits:
            lit = literal_after(walk0, h)
            if lit and lit[1].group(1) == word:
                k = lit[0]
                if k not in cands or h > cands[k]:
                    cands[k] = h
        uniq = sorted(cands)
        members.sort(key=lambda r: int(r["line"]))
        for r in members:
            s = r["proposed_sentence"].strip()
            if '"' in s or "\\" in s:
                status[id(r)] = ("held-escape", s[:120])
                continue
            if len(members) == 1 and len(uniq) == 1:
                assign(r, uniq, s)
            elif len(members) == 1 and len(uniq) > 1 and len(sentences_of[word]) == 1:
                assign(r, uniq, s)
            elif len(members) > 1 and len(uniq) == len(members):
                assign(r, [uniq[members.index(r)]], s)
            elif not uniq:
                status[id(r)] = ("missing", word + " line " + r["line"] + ": the place of this condition carries another key")
            else:
                status[id(r)] = ("ambiguous", word + " line " + r["line"] + ": %d places" % len(uniq))

    # 2. the note lines: the second argument, and the printed text of each key
    printed = collections.defaultdict(set)
    notes = []      # (line index, key, second argument, printed text, origin)
    for i, line in enumerate(walk0):
        m = NOTE_LIT.search(line)
        if m:
            key = m.group(1)
            if i in located:
                s, origin = located[i], "list"
            elif " " in key:
                s, origin = None, "sentence key"
            elif len(sentences_of[key]) == 1 and next(iter(sentences_of[key])):
                s, origin = next(iter(sentences_of[key])), "list (key)"
            elif key in OWN:
                s, origin = OWN[key], "own"
            else:
                problems.append("line %d key %s: no sentence" % (i + 1, key))
                continue
            if s is not None:
                # the particular sentence of this place: the marker closest above the note (up to 12 lines) decides
                for k in range(i - 1, max(-1, i - 13), -1):
                    hit = [p for p in PARTICULAR if p[0] == key and p[1] == s and p[2] in walk0[k]]
                    if hit:
                        s, origin = hit[0][3], origin + " particular"
                        break
            if s is None:
                arg, text = "0", key
            else:
                arg, text = '"' + s + '"', s
            notes.append((i, key, arg, text, origin))
            printed[key].add(text)
            walk[i] = line[:m.start()] + 'note(state "%s" %s)' % (key, arg) + line[m.end():]
        elif NOTE_VAR.search(line):
            m = NOTE_VAR.search(line)
            walk[i] = line[:m.start()] + "note(state state\\rule 0)" + line[m.end():]
            notes.append((i, "state\\rule", "0", "", "variable"))

    # 3. the insertions, by line index: the note definition, and every write and save of the form
    inserts = collections.defaultdict(list)
    heads = [i for i, l in enumerate(walk0) if l == "        state_form_to_int:"]
    body_index = None
    if len(heads) != 1:
        problems.append("state_form_to_int header found %d times" % len(heads))
    else:
        h = heads[0]
        pi = [i for i in range(h, h + 8) if re.match(r"^\s+form :@char$", walk0[i])]
        bi = [i for i in range(h, h + 20) if re.match(r"^\s+state\\form := form$", walk0[i])]
        if len(pi) != 1 or len(bi) != 1:
            problems.append("note definition lines: param %d body %d" % (len(pi), len(bi)))
        else:
            indent_p = re.match(r"^(\s+)", walk0[pi[0]]).group(1)
            indent_b = re.match(r"^(\s+)", walk0[bi[0]]).group(1)
            inserts[pi[0]].append(indent_p + "sentence :@char")
            inserts[bi[0]].append(indent_b + "state\\form_sentence := sentence")
            body_index = bi[0]
    book = 0
    for i, line in enumerate(walk0):
        if i == body_index:
            continue
        m = re.match(r"^(\s*)state\\form := (\S+)$", line)
        if m:
            x = m.group(2)
            if x in ("kept_form", "met_form", "raised_form"):
                inserts[i].append("%sstate\\form_sentence := %s_sentence" % (m.group(1), x))
                book += 1
            elif x in ("0", "words"):
                inserts[i].append("%sstate\\form_sentence := 0" % m.group(1))
                book += 1
            else:
                problems.append("walk line %d: a write of the form from %s" % (i + 1, x))
        m = re.match(r"^(\s*)(kept_form|met_form|raised_form) :@char state\\form$", line)
        if m:
            inserts[i].append("%s%s_sentence :@char state\\form_sentence" % (m.group(1), m.group(2)))
            book += 1
    out = []
    for i, line in enumerate(walk):
        out.append(line)
        out.extend(inserts.get(i, []))
    walk = out

    # 4. unit: the resets of the form, and the print (the sentence where there is one, else the form)
    uout, ubook = [], 0
    for line in unit:
        uout.append(line)
        m = re.match(r"^(\s*)state\\form := 0$", line)
        if m:
            uout.append("%sstate\\form_sentence := 0" % m.group(1))
            ubook += 1
    unit = uout
    block = [
        "                if: state\\ruled = 0",
        '                    LowerOut\\text_word_to_int\\add(rule "a form is not written yet: ")',
        "                LowerOut\\text_word_to_int\\add(rule state\\form)",
    ]
    new_block = [
        "                if: state\\form_sentence = 0",
        "                    LowerOut\\text_word_to_int\\add(rule state\\form)",
        "                if: state\\form_sentence != 0",
        "                    LowerOut\\text_word_to_int\\add(rule state\\form_sentence)",
    ]
    found = [i for i in range(len(unit) - 2) if unit[i:i + 3] == block]
    if len(found) != 1:
        problems.append("unit print block found %d times" % len(found))
    else:
        unit = unit[:found[0]] + new_block + unit[found[0] + 3:]

    # 5. layout: the field next to form
    layout, lcount = [], 0
    for line in layout0:
        layout.append(line)
        if line == "            form :@char":
            layout.append("            # the sentence that the walk prints for the form (the second argument of note); form stays the key that the code compares")
            layout.append("            form_sentence :@char")
            lcount += 1
    if lcount != 1:
        problems.append("layout form field found %d times" % lcount)

    # 6. the printed text of each key: rows of the table, and the ask arguments of the refused-rows tests
    keys_text = {}
    for key, texts_set in printed.items():
        if len(texts_set) == 1:
            keys_text[key] = next(iter(texts_set))
        else:
            warnings.append("key %s prints %d texts (its rows are not changed here)" % (key, len(texts_set)))
    rows_changed = []
    table_lines = None
    if table_path:
        with open(table_path, encoding="utf-8", newline="") as handle:
            table_lines = handle.read().split("\n")
        for idx, t in enumerate(table_lines):
            for key, new in keys_text.items():
                pat = re.compile(r"(refused:\d+ )" + re.escape(HEAD + key) + r"(?=[ \t]|$)")
                if pat.search(t):
                    rows_changed.append((t.split("\t")[0], HEAD + key, new))
                    t = pat.sub(lambda m, n=new: m.group(1) + n, t)
            # a row whose key is a rule word (no note key, e.g. the form `test` of a test Frame): the head goes and the form is printed
            # as it is; a row whose key prints two texts keeps its head and is reported
            head_pat = re.compile(r"(refused:\d+ )" + re.escape(HEAD))
            if head_pat.search(t):
                multi = [k for k in printed if len(printed[k]) > 1 and HEAD + k in t]
                if multi:
                    warnings.append("table row %s keeps the head: key %s prints %d texts" % (t.split("\t")[0], multi[0], len(printed[multi[0]])))
                else:
                    rows_changed.append((t.split("\t")[0], HEAD + "(rule word)", "(the head goes; the form is printed)"))
                    t = head_pat.sub(lambda m: m.group(1), t, count=1)
            table_lines[idx] = t
    asks_changed = collections.Counter()
    test_files = {}
    if tests_dir:
        for name in sorted(os.listdir(tests_dir)):
            if re.match(r"^refused_rows_[a-z]\.lm2$", name):
                p = os.path.join(tests_dir, name)
                with open(p, encoding="utf-8", newline="") as handle:
                    text = handle.read()
                new_text = text
                for key, new in keys_text.items():
                    pat = re.compile(r'(\d+, ")' + re.escape(HEAD + key) + r'(?=[ "])')
                    n = len(pat.findall(new_text))
                    if n:
                        new_text = pat.sub(lambda m, nn=new: m.group(1) + nn, new_text)
                        asks_changed[name] += n
                # the two `square [` lines (refused_rows_b:54 and c:70, the same program `xs :[2]Model [0 0]`): the printed line that the 217 tool gives for it
                # (25 December, 15:3x, checked by the tool alone: "A square operation (indexing or an axis list) in this position is not written yet. [").
                # That line is the sentence of the TYPE place (walk: a square field that is not an index); the place is not one of the array-block sentences.
                square_old = '"' + HEAD + 'square ["'
                square_new = '"' + SQUARE_TYPE_TEXT + ' ["'
                if square_old in new_text:
                    asks_changed[name] += new_text.count(square_old)
                    new_text = new_text.replace(square_old, square_new)
                test_files[p] = (text, new_text)

    # the heads that stay: any test line or table row still carrying the head is reported (its expectation is not changed here)
    for p, (old, new) in test_files.items():
        left = len(re.findall(re.escape(HEAD), new))
        if left:
            warnings.append("%s: %d ask lines keep the head (not changed here)" % (os.path.basename(p), left))
    if table_lines is not None:
        left = sum(1 for t in table_lines if re.search(r"refused:\d+ " + re.escape(HEAD), t))
        if left:
            warnings.append("table: %d rows keep the head" % left)

    # 7. the report and the checks
    origins = collections.Counter(n[4] for n in notes)
    placed = sum(1 for r in sites if status.get(id(r), ("", ""))[0] == "placed")
    print("sites %d: %s" % (len(sites), " ".join("%s=%d" % (s, n) for s, n in sorted(collections.Counter(v[0] for v in status.values()).items()))))
    print("note calls: %d (listed sentences placed for %d sites); origins: %s" % (len(notes), placed, dict(origins)))
    print("bookkeeping lines in walk: %d; unit resets: %d" % (book, ubook))
    print("rows changed: %d; ask arguments changed: %d" % (len(rows_changed), sum(asks_changed.values())))
    print("walk %d -> %d lines; unit %d -> %d; layout %d -> %d" % (len(walk0), len(walk), len(unit0), len(unit), len(layout0), len(layout)))
    for w in warnings:
        print("WARNING:", w)
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print("   ", p)
    ok = not problems and found and len(found) == 1 and lcount == 1
    print("checks", "OK" if ok else "FAILED")
    with open(os.path.join(HERE, "REPORT-217-notes.tsv"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("line\tkey\tsecond_argument\torigin\tprinted\n")
        for i, key, arg, text, origin in notes:
            handle.write("%d\t%s\t%s\t%s\t%s\n" % (i + 1, key, arg.replace("\t", " "), origin, text.replace("\t", " ")))
    with open(os.path.join(HERE, "README-217.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# 217: the parted sentences (apply v4)\n\n")
        handle.write("Origins: " + ", ".join("%s %d" % (k, v) for k, v in sorted(origins.items())) + ".\n\n")
        handle.write("## Rows changed\n\n")
        for name, old, new in rows_changed:
            handle.write("- %s: `%s` -> `%s`\n" % (name, old, new))
        handle.write("\n## Ask arguments changed\n\n")
        for name, c in sorted(asks_changed.items()):
            handle.write("- %s: %d\n" % (name, c))
        handle.write("\n## Warnings\n\n")
        for w in warnings:
            handle.write("- " + w + "\n")
        handle.write("\n## Problems\n\n")
        for p in problems:
            handle.write("- " + p + "\n")
    print("reports written to", HERE)

    # 8. write
    if write:
        if not ok:
            print("NOT WRITTEN: checks failed")
            return
        with open(paths["walk"], "w", encoding="utf-8", newline="") as handle:
            handle.write("\n".join(walk))
        with open(paths["unit"], "w", encoding="utf-8", newline="") as handle:
            handle.write("\n".join(unit))
        with open(paths["layout"], "w", encoding="utf-8", newline="") as handle:
            handle.write("\n".join(layout))
        print("written walk, unit, layout")
        if table_path and table_lines is not None:
            with open(table_path, "w", encoding="utf-8", newline="") as handle:
                handle.write("\n".join(table_lines))
            print("written", table_path)
        for p, (old, new) in test_files.items():
            if old != new:
                with open(p, "w", encoding="utf-8", newline="") as handle:
                    handle.write(new)
                print("written", p)
    else:
        print("dry run: nothing written")


if __name__ == "__main__":
    main()
