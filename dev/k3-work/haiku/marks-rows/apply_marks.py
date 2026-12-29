r"""apply_marks.py (haiku, 28 Dec 2026; opus: one script for the marks: the builder (the value of a declaration counts its cells without marks,
comments and skips; a frame with marks keeps them, and the record stands in the place of the value cells, in the made structure that already keeps
a frame with marks; a frame without marks is as today), the walk and the interpreter of written-value v4 (they ask arena_declared_value_to_ref_lmx
for the one value cell and go on as with `a := v`), the decl-value literal case, and the rows: decl_s3215 (s3215/01a, 7), decl_gives (77), the seven
marks programs and mrk_gives (77).

Usage: python3 -I -B apply_marks.py TREE
  TREE is a COPY of the join229 working tree (read only base: C:/Nyasha_Planet/worktrees/join229). Never run it on a worktree.
Every anchor is asserted to occur exactly once before anything is written; the files are written only after all of them hold.
"""
import io
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1].rstrip("/")
K = ROOT + "/lmx-dev/kernel-3/kernel/"
BUILDER = K + "builder.lm2"
DEV = os.path.normpath(os.path.join(HERE, ".."))


def once(text, old, new, where):
    n = text.count(old)
    assert n == 1, "%s: the anchor occurs %d times, must be once" % (where, n)
    return text.replace(old, new)


A_OLD = (
    "                record :@byte 0\n"
    "                if: head != 0\n"
    "                    type :@KernelLmx Builder\\arena_head_status_to_ref_lmx\\classify(arena head status 0 0 0)\n"
    "                    if: status@ != 0\n"
    "                        return: 3\n"
    "                    if: type != 0\n"
    "                        record := Builder\\arena_slots_count_type\\value(arena, (cast: (@@) frame\\storage), length(frame), type)\n"
    "                if: record = 0\n"
    "                    inner :@@ (cast: (@@) frame\\storage)\n"
)
A_NEW = (
    "                record :@byte 0\n"
    "                # the value of a declaration counts its cells without marks, comments and skips (opus, 28 December): the same method with the same count;\n"
    "                # a frame with marks keeps them, and the record stands in the place of its value cells (below)\n"
    "                marked :int 0\n"
    "                value_count :size_t 0U\n"
    "                rest_count :size_t 0U\n"
    "                if: head != 0\n"
    "                    type :@KernelLmx Builder\\arena_head_status_to_ref_lmx\\classify(arena head status 0 0 0)\n"
    "                    if: status@ != 0\n"
    "                        return: 3\n"
    "                    if: type != 0\n"
    "                        frame_cells :@@ (cast: (@@) frame\\storage)\n"
    "                        frame_kind :int 0\n"
    "                        scan_at :size_t 0U\n"
    "                        while: scan_at < length(frame)\n"
    "                            frame_kind := Printer\\arena_place\\field(arena frame_cells + scan_at)\n"
    "                            if: frame_kind = Printer\\field\\comment || frame_kind = Printer\\field\\skip || frame_kind = Printer\\field\\mark || frame_kind = Printer\\field\\disabled_mark\n"
    "                                marked := 1\n"
    "                            else:\n"
    "                                if: marked = 0\n"
    "                                    value_count := value_count + 1U\n"
    "                                else:\n"
    "                                    rest_count := rest_count + 1U\n"
    "                            scan_at := scan_at + 1U\n"
    "                        if: marked = 0\n"
    "                            record := Builder\\arena_slots_count_type\\value(arena, (cast: (@@) frame\\storage), length(frame), type)\n"
    "                        else:\n"
    "                            # the value cells come first and the marks after them (opus, 28 December): the same method on the frame's own cells with\n"
    "                            # their count; a copy of the cells is not read as the cells (probe kinds, 28 December); a value cell after a mark stays refused\n"
    "                            if: rest_count = 0U && value_count > 0U\n"
    "                                record := Builder\\arena_slots_count_type\\value(arena, (cast: (@@) frame\\storage), value_count, type)\n"
    "                if: record = 0 || marked != 0\n"
    "                    inner :@@ (cast: (@@) frame\\storage)\n"
)

B_OLD = (
    "                        if: Records\\value\\type_of((cast: (@byte) inner[at])) = Types\\arena_to_ref_lmx\\literal_spelling(arena) && Builder\\arena_structure_slot\\literal(arena frame @inner[at]) != 0\n"
)
B_NEW = (
    "                        if: record = 0 && Records\\value\\type_of((cast: (@byte) inner[at])) = Types\\arena_to_ref_lmx\\literal_spelling(arena) && Builder\\arena_structure_slot\\literal(arena frame @inner[at]) != 0\n"
)

C_OLD = (
    "                    at := 0U\n"
    "                    while: at < length(frame)\n"
    "                        fields[at + 2U] := inner[at]\n"
    "                        if: Records\\value\\type_of((cast: (@byte) inner[at])) = Types\\arena_to_ref_lmx\\structure(arena)\n"
    "                            sys.changeParent((cast: (@KernelLmx) inner[at]) made)\n"
    "                        at := at + 1U\n"
    "                    slots[index - 1U] := made\n"
)
C_NEW = (
    "                    at := 0U\n"
    "                    made_fill :size_t 2U\n"
    "                    placed :int 0\n"
    "                    while: at < length(frame)\n"
    "                        kind_of :int Printer\\arena_place\\field(arena inner + at)\n"
    "                        if: record != 0 && kind_of != Printer\\field\\comment && kind_of != Printer\\field\\skip && kind_of != Printer\\field\\mark && kind_of != Printer\\field\\disabled_mark\n"
    "                            # a value cell of a marked declaration (opus, 28 December): the record stands in the place of the first one, the others are gone\n"
    "                            if: placed = 0\n"
    "                                fields[made_fill] := record\n"
    "                                made_fill := made_fill + 1U\n"
    "                                placed := 1\n"
    "                                if: Records\\value\\type_of((cast: (@byte) record)) = Types\\arena_to_ref_lmx\\structure(arena)\n"
    "                                    sys.changeParent((cast: (@KernelLmx) record) made)\n"
    "                        else:\n"
    "                            fields[made_fill] := inner[at]\n"
    "                            made_fill := made_fill + 1U\n"
    "                            if: Records\\value\\type_of((cast: (@byte) inner[at])) = Types\\arena_to_ref_lmx\\structure(arena)\n"
    "                                sys.changeParent((cast: (@KernelLmx) inner[at]) made)\n"
    "                        at := at + 1U\n"
    "                    if: record != 0\n"
    "                        made\\length := made_fill\n"
    "                    slots[index - 1U] := made\n"
)


def build_builder(text):
    text = once(text, A_OLD, A_NEW, "builder: the count without marks and the record in a marked frame")
    text = once(text, B_OLD, B_NEW, "builder: the literal refusal only where no record stands")
    text = once(text, C_OLD, C_NEW, "builder: the made structure keeps the marks, the record in the place of the value cells")
    return text


def run_script(name, *args):
    r = subprocess.run([sys.executable, "-I", "-B", os.path.join(DEV, "decl-value" if name.startswith("apply_decl") else "written-value", name)] + list(args))
    if r.returncode != 0:
        raise SystemExit("%s failed with %d" % (name, r.returncode))


def copy_rows():
    tests = K.replace("kernel/", "") + "tests/"
    os.makedirs(tests, exist_ok=True)
    srcs = [
        (os.path.join(DEV, "decl-value", "decl_s3215.lm2"), tests + "decl_s3215.lm2"),
        (os.path.join(DEV, "decl-value", "decl_gives.lm2"), tests + "decl_gives.lm2"),
        (os.path.join(DEV, "marks-rows", "mrk_gives.lm2"), tests + "mrk_gives.lm2"),
    ]
    for n in ["mrk_double", "mrk_char", "mrk_text", "mrk_hex", "mrk_neg", "mrk_store", "mrk_at"]:
        srcs.append((os.path.join(DEV, "marks-rows", n + ".lm2"), tests + n + ".lm2"))
    for s, d in srcs:
        io.open(d, "w", encoding="utf-8", newline="").write(io.open(s, encoding="utf-8", newline="").read())
    table = ROOT + "/tools/lmx_dev/acceptance_cases.tsv"
    t = io.open(table, encoding="utf-8", newline="").read()
    if not t.endswith("\n"):
        t += "\n"
    rows = ""
    for line in io.open(os.path.join(DEV, "decl-value", "decl_rows.tsv"), encoding="utf-8").read().splitlines():
        if line.strip():
            name, expected, entry = line.split("\t")[:3]
            rows += "%s\t%s.lm2\t%s\t%s\tdeclaration value, 28 Dec\n" % (name, name, entry, expected)
    rows += io.open(os.path.join(DEV, "marks-rows", "mrk_rows.tsv"), encoding="utf-8").read()
    rows += "mrk_gives\tmrk_gives.lm2\tMrkRows\\run\t77\tthe same seven by gives\n"
    for line in rows.splitlines():
        if not line.strip():
            continue
        parts = line.split("\t")
        name, fname, entry, expected = parts[0], parts[1], parts[2], parts[3]
        note = parts[4] if len(parts) > 4 else "marks, 28 December"
        t += "%s\t%s\t%s\t%s\t%s\n" % (name, fname, entry, expected, note)
    io.open(table, "w", encoding="utf-8", newline="").write(t)


def main():
    run_script("apply_decl_value.py", ROOT)
    builder = io.open(BUILDER, encoding="utf-8", newline="").read()
    new_builder = build_builder(builder)
    run_script("apply_written_value.py", ROOT)
    io.open(BUILDER, "w", encoding="utf-8", newline="").write(new_builder)
    copy_rows()
    print("apply_marks: builder (count without marks, marked frame keeps its marks with the record in place), walk and interpreter v4, rows in tests and the table")


main()
