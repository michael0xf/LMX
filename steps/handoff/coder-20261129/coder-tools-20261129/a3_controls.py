# Working tool of coder for the slice P0/MIX A3 (`py.*` by the boundaries of the outer surface `c.*`; the empty tail
# refused for both prefixes): the cases of the parser suite, written BEFORE the candidate ran.
#   - the tree of a py form is the tree of the c form with `py.` in place of `c.`: the print of the BASE producer
#     (coder-p0a205) for the c form, with the prefix replaced;
#   - a form refused as today: the diagnostic of the base, which must be the one stated here;
#   - the empty tail: the diagnostic stated here from the rule (6 at the place after the prefix); the base must
#     ACCEPT the form today, or read it apart (the measured deviation), or the tool stops;
#   - the last line of a reading in parts is the model of A2 (a2_controls.py): for a refused source, the first
#     length of the prefix at which the diagnostic is determined.
#   python -I a3_controls.py REPO BASE_GRAPH [--write]
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_controls import parts_model, line_cuts, tag_of  # noqa: E402

LF = bytes([10])

AUTHORITY = (
    "Slice P0/MIX A3 (coder, 2026-11-28; DESIGN-P0MIX.md sections 8 and 9; Sol SOL-CODER-PY-DIRECT-REVISION-20261128 and "
    "SOL-CODER-P0MIX-A3-EMPTY-TAIL-20261128; the grammar LMX_grammar.ru.md#foreign): the common P0 reads the solid "
    "spelling `py.name` by the same boundaries as the outer surface `c.name`: the head keeps every dot, its source range "
    "and the ordinary LMX group of the arguments; a space ends the token; nothing is told apart by the prefix beyond its "
    "spelling")
AUTHORITY_DERIVED = (
    ". The tree of a py form is the tree of the c form with `py.` in place of `c.`: the print of the base coder-p0a205 "
    "for the c form, with the prefix replaced")
AUTHORITY_EMPTY = (
    AUTHORITY + ". An empty tail (the end, a line break or a top boundary right after the prefix, or an index bracket) "
    "is refused by one common structural check for `c.` and for `py.` alike, at the place after the prefix: diagnostic "
    "6. The base accepts a `c.` with an empty tail today, or reads `py` and `.` apart: a measured deviation from the "
    "norm, recorded and not copied")
AUTHORITY_PARTS = (
    "; read in parts (the slice A2): a fragment that is still missing gives `need more` first, and the refusal stands "
    "when the line's end is known; the PARTS line is the model of the reading (a3_controls.py), written before the "
    "candidate ran")

FORMS = (
    b"a: c.abs(-7)\n"
    b"b: c.math.factorial(6)\n"
    b"d: c.score(21)\n"
    b"e: c.open(path)\n"
    b"f: c.os.path.join(1 2)\n"
    b"g: c.a.b(1)\n"
    b"i: c.buf[i](1)\n"
    b"j: c.abs\n"
    b"c.abs: x 1\n"
    b"k: c.abs[1 2]\n"
    b"l: f(c.abs(1))\n"
    b"m: a c.abs(-7) b\n"
    b"n: (c.abs(1); c.abs(2))\n"
    b"o: c.abs(1) # a comment\n"
    b"c.FILE@: p\n"
    b"q: c.\\f(1)\n"
    b"r: c..\n"
    b"s: c..(1)\n"
    b"u: c.py.f(1)\n"
)
SOURCES = {
    "foreign_c_forms": (FORMS, None),
    # The same lines with the other prefix: one mechanism, nothing told apart by the spelling.
    "foreign_py_forms": (FORMS.replace(b"c.", b"py."), None),
    # The other prefix inside the target: `py.c.f` is a head with every dot, as `c.py.f` is.
    "foreign_mixed_c": (b"h: c.c.f(1)\nu: c.py.f(1)\n", None),
    "foreign_mixed_py": (b"h: py.c.f(1)\nu: py.py.f(1)\n", None),
    # The forms without a pair: the exact name is an LMX identifier; `py` alone is an ordinary head.
    "foreign_alone": (b"x: `py.abs`(-7)\nz: py(1)\n", None),
    # Refused as today: a dot that is no form of the grammar, outside every surface head.
    "foreign_ab": (b"x: a.b(1)\n", "6@1:5"),
    "foreign_ab": (b"x: a.b(1)\n", "6@1:5"),
    "foreign_not_prefix": (b"x: pyx.abs(1)\n", "6@1:7"),
    # The empty tail: the diagnostic is stated from the rule (the place after the prefix). The last two are the pair of
    # the control with a space after the prefix and a dot form behind it: the empty tail is met first.
    "foreign_empty_space_dot_c": (b"x: c. .abs(-7)\ny: 2\n", "6@1:6"),
    "foreign_empty_space_dot_py": (b"x: py. .abs(-7)\ny: 2\n", "6@1:7"),
    "foreign_empty_eof_c": (b"x: c.\n", "6@1:6"),
    "foreign_empty_eof_py": (b"x: py.\n", "6@1:7"),
    "foreign_empty_paren_c": (b"x: c.(1)\n", "6@1:6"),
    "foreign_empty_paren_py": (b"x: py.(1)\n", "6@1:7"),
    "foreign_empty_space_c": (b"x: c. (1)\n", "6@1:6"),
    "foreign_empty_space_py": (b"x: py. (1)\n", "6@1:7"),
    "foreign_empty_group_c": (b"x: (c.; a)\n", "6@1:7"),
    "foreign_empty_group_py": (b"x: (py.; a)\n", "6@1:8"),
    "foreign_empty_head_c": (b"c.: x 1\nz: 2\n", "6@1:3"),
    "foreign_empty_head_py": (b"py.: x 1\nz: 2\n", "6@1:4"),
    "foreign_empty_index_c": (b"x: c.[1]\n", "6@1:6"),
    "foreign_empty_index_py": (b"x: py.[1]\n", "6@1:7"),
}
# A file whose print is the print of another file with the prefix replaced: (the other file, what, by what).
DERIVED = {
    "foreign_py_forms": ("foreign_c_forms", b"c.", b"py."),
    "foreign_mixed_py": ("foreign_mixed_c", b'"c.', b'"py.'),
}


def run(graph, path, *words):
    import subprocess
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, *words], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = [line for line in done.stdout.split(b"\n") if not line.startswith(b"l2_eternal_driver:")]
    while out and out[-1] == b"":
        out.pop()
    return done.returncode, b"\n".join(out) + b"\n", done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")


def diagnostic_of(err):
    words = err.strip().split("\n")[-1].split(" ")
    return words[3] + "@" + words[5].rstrip(":"), " ".join(words[6:])


def at(data, marker, shift):
    if data.count(marker) != 1:
        raise SystemExit("the marker %r is found %d times" % (marker, data.count(marker)))
    return data.index(marker) + shift


def main():
    repo, graph = sys.argv[1:3]
    write = "--write" in sys.argv[3:]
    folder = os.path.join(repo, "tests", "parser", "current")
    scratch = os.path.join(repo, "build2", "coder-grammar-20261127", "p0mix-a3", "scratch")
    if not os.path.isdir(scratch):
        os.makedirs(scratch)
    expectations_path = os.path.join(folder, "expectations.json")
    with io.open(expectations_path, encoding="utf-8") as handle:
        data_json = json.load(handle)
    known = {os.path.basename(entry["path"]) for entry in data_json}
    prints = {}      # rel path -> bytes
    entries = []
    problems = []
    whole = {}

    # ---- every source read whole by the base -------------------------------------------------------------------------
    for name in sorted(SOURCES):
        data, stated = SOURCES[name]
        if b"\r" in data:
            raise SystemExit(name + ": a CR in the source")
        path = os.path.join(scratch, name + ".lmx")
        with io.open(path, "wb") as handle:
            handle.write(data)
        code, out, err = run(graph, path)
        whole[name] = (code, out, err)
        found = diagnostic_of(err) if "P0 parse error" in err else None
        print("== %s | base exit %d | %s" % (name, code, (found[0] + " " + found[1]) if found else "accepted, %d lines of the tree" % out.count(b"\n")))
        rel_source = "tests/parser/current/" + name + ".lmx"
        if name in DERIVED:
            continue
        if stated is None:
            if code != 0:
                problems.append("%s: the base refuses a form that must be accepted: %s" % (name, found))
                continue
            rel_out = "tests/parser/current/%s.out" % name
            prints[rel_out] = out
            entries.append({"path": rel_source, "exit": 0, "authority": AUTHORITY, "stdout_file": rel_out})
        elif not name.startswith("foreign_empty_"):
            if code != 1 or found is None or found[0] != stated:
                problems.append("%s: the base does not answer %s: exit %d, %s" % (name, stated, code, found))
                continue
            entries.append({"path": rel_source, "exit": 1, "authority": AUTHORITY, "diagnostic": stated})
        else:
            # The measured deviation: today the base accepts `c.` with an empty tail, or reads `py` and `.` apart.
            if found is not None and found[0] == stated:
                problems.append("%s: the base already answers the refusal the slice is to add: %s" % (name, found[0]))
            entries.append({"path": rel_source, "exit": 1, "authority": AUTHORITY_EMPTY, "diagnostic": stated})

    # ---- the py forms: the print of the c forms with the other prefix -----------------------------------------------
    for name in sorted(DERIVED):
        other, what, by = DERIVED[name]
        code, out, err = whole[other]
        if code != 0:
            problems.append("%s: the base refuses %s, so the print cannot be derived" % (name, other))
            continue
        derived = out.replace(what, by)
        if derived == out or what in derived:
            problems.append("%s: the print of %s holds nothing to replace" % (name, other))
            continue
        rel_out = "tests/parser/current/%s.out" % name
        prints[rel_out] = derived
        entries.append({"path": "tests/parser/current/%s.lmx" % name, "exit": 0, "authority": AUTHORITY + AUTHORITY_DERIVED,
                        "stdout_file": rel_out})
        if whole[name][0] == 0 and whole[name][1] == derived:
            problems.append("%s: the base already reads the forms as the slice demands" % name)

    # ---- the readings in parts ---------------------------------------------------------------------------------------
    py = SOURCES["foreign_py_forms"][0]
    designed = sorted(set([
        at(py, b"a: py.abs", 4), at(py, b"a: py.abs", 5), at(py, b"a: py.abs", 6),      # p|y, y|., .|a
        at(py, b"f: py.os", 4), at(py, b"f: py.os", 5), at(py, b"f: py.os", 6),          # p|y, y|., .|o
        at(py, b"f: py.os", 8), at(py, b"f: py.os", 9),                                 # s|., .|p
        at(py, b"py.FILE@", 1), at(py, b"py.FILE@", 3),                                 # p|y, .|F
        at(py, b"q: py.", 4), at(py, b"q: py.", 5), at(py, b"q: py.", 6),               # p|y, y|., .|backslash
        at(py, b"r: py..", 5), at(py, b"r: py..", 6), at(py, b"r: py..", 7),             # y|., .|., .|LF
        at(py, b"k: py.abs[", 6), at(py, b"k: py.abs[", 9),                             # .|a, s|[
        at(py, b"m: a py.abs(-7) b", 6), at(py, b"m: a py.abs(-7) b", 8),               # p|y, .|a
        at(py, b"py.abs(2))", 0), at(py, b"py.abs(2))", 3),                             # (|p, .|a
    ]))
    mx = SOURCES["foreign_mixed_py"][0]
    mixed = sorted(set(
        [at(mx, b"h: py.c.f", k) for k in (4, 5, 6, 8, 9)] +        # p|y, y|., .|c, c|., .|f
        [at(mx, b"u: py.py.f", k) for k in (4, 5, 6, 8)]))          # p|y, y|., .|p, .|f
    parts_cases = [
        ("foreign_py_forms", "lines", None, False),
        ("foreign_py_forms", "each:offsets", designed, False),
        ("foreign_py_forms", "bytes", None, False),
        ("foreign_c_forms", "bytes", None, False),
        ("foreign_mixed_py", "each:offsets", mixed, False),
        ("foreign_alone", "bytes", None, False),
        ("foreign_empty_eof_py", "bytes", None, True),
        ("foreign_empty_eof_py", "chunk", None, True),
        ("foreign_empty_paren_py", "each:offsets", [1, 2, 3, 4, 5, 6, 7], True),
        ("foreign_empty_head_py", "lines", None, True),
        ("foreign_empty_index_c", "each:offsets", [4, 5, 6], True),
        ("foreign_empty_group_py", "each:offsets", [4, 5, 6, 7], True),
        ("foreign_empty_space_dot_py", "lines", None, True),
    ]
    for name, how, offsets, refused in parts_cases:
        data = SOURCES[name][0]
        each = 1 if how.startswith("each:") else 0
        plain = how[5:] if each else how
        cuts = offsets if plain == "offsets" else (line_cuts(data) if plain == "lines" else list(range(1, len(data))))
        if plain == "chunk":
            cuts = []
        if cuts != sorted(set(cuts)) or any(not 0 < cut < len(data) for cut in cuts):
            problems.append("%s %s: the cuts are not growing inside the file" % (name, how))
            continue
        shown = how if plain != "offsets" else ("each:" if each else "") + "offsets:" + ",".join(str(value) for value in cuts)
        # A refusal is determined when the line's end is known: the line break of the source ends it.
        detection = data.index(LF) + 1 if refused else None
        parts, need_more, readings, equal, moves = parts_model(data, cuts, each, detection)
        tail = "PARTS parts %d need-more %d readings %d equal %d moves %d\n" % (parts, need_more, readings, equal, moves)
        rel_source = "tests/parser/current/" + name + ".lmx"
        if refused:
            entry = {"path": rel_source, "parts": shown, "exit": 0,
                     "authority": (AUTHORITY_EMPTY if name.startswith("foreign_empty_") else AUTHORITY) + AUTHORITY_PARTS,
                     "diagnostic": SOURCES[name][1], "stdout_exact": tail}
        else:
            rel_out = "tests/parser/current/%s.%s.out" % (name, tag_of(plain, each))
            body = prints.get("tests/parser/current/%s.out" % name)
            if body is None:
                problems.append("%s: no whole print to read in parts" % name)
                continue
            prints[rel_out] = body + tail.encode("ascii")
            entry = {"path": rel_source, "parts": shown, "exit": 0, "authority": AUTHORITY + AUTHORITY_PARTS, "stdout_file": rel_out}
        entries.append(entry)
        print("   parts %-22s %-52s %s" % (name, shown[:52], tail.strip()))

    # ---- a case written by an earlier run must be the case of now; then write ----------------------------------------
    fresh = []
    for entry in entries:
        already = [item for item in data_json if item.get("path") == entry["path"] and item.get("parts") == entry.get("parts")]
        if already:
            if already[0] != entry:
                problems.append("THE WRITTEN ENTRY DIFFERS: %s %s" % (entry["path"], entry.get("parts")))
            continue
        if "stdout_file" in entry and os.path.exists(os.path.join(repo, entry["stdout_file"])):
            with io.open(os.path.join(repo, entry["stdout_file"]), "rb") as handle:
                if handle.read() != prints[entry["stdout_file"]]:
                    problems.append("EXISTS and DIFFERS: " + entry["stdout_file"])
                    continue
        fresh.append(entry)
    for rel_out in sorted(prints):
        if not any(item.get("stdout_file") == rel_out for item in data_json) and os.path.exists(os.path.join(repo, rel_out)):
            problems.append("a print exists without its case: " + rel_out)
    for name in sorted(SOURCES):
        target = os.path.join(folder, name + ".lmx")
        if os.path.exists(target):
            if name + ".lmx" not in known:
                problems.append("a source of the name exists and is not in the expectations: " + name)
            with io.open(target, "rb") as handle:
                if handle.read() != SOURCES[name][0]:
                    problems.append("a source of the name exists with other bytes: " + name)
    print("entries %d | prints %d | problems %d" % (len(fresh), len(prints), len(problems)))
    for line in problems:
        print("   " + line)
    if not write or problems:
        print("nothing written")
        return 1
    for rel_out, body in sorted(prints.items()):
        if not any(item.get("stdout_file") == rel_out for item in data_json):
            with io.open(os.path.join(repo, rel_out), "wb") as handle:
                handle.write(body)
    for name in sorted(SOURCES):
        target = os.path.join(folder, name + ".lmx")
        if not os.path.exists(target):
            with io.open(target, "wb") as handle:
                handle.write(SOURCES[name][0])
    data_json.extend(fresh)
    with io.open(expectations_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(data_json, indent=2, ensure_ascii=False) + "\n")
    print("written: %d sources, %d prints, %d entries (expectations %d)" % (len(SOURCES), len(prints), len(fresh), len(data_json)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
