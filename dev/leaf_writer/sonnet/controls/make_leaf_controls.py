"""The type list and the control programs of the general leaf writer and restorer
(FABLE-OPUS-GENERAL-LEAF-WRITER-20261130-09). Reads the primitive table and the generated profile; writes
dev/leaf_writer/sonnet/controls/{TYPES.tsv, EXPECTED.tsv, programs/*.lm2}."""
from pathlib import Path
import re

ROOT = Path("C:/Nyasha_Planet/LMX")
OUT = ROOT / "dev/leaf_writer/sonnet/controls"
TABLE = "selfbuild/src/l2src/primitive.lm2"
GENERATED = ROOT / "build2/opus-s2/stage-s2k04/src/l2src"

# One literal per row: signed rows a negative number, unsigned rows the suffix the printer gives an unsigned place,
# the long families the suffix of their C type, floating rows an exact binary fraction.
LITERAL = {
    "char": "'a'", "schar": "-3", "short": "-3", "int": "-3", "long": "-3L", "llong": "-3LL", "float": "1.5f",
    "double": "1.5", "flong": "1.5L", "signed": "-3", "uchar": "3U", "ushort": "3U", "unsigned": "3U", "uint": "3U",
    "ulong": "3UL", "ullong": "3ULL", "size_t": "3U", "Boolean": "-1", "bool": "1", "_Bool": "1", "u8": "3U",
    "uint8": "3U", "u16": "3U", "u32": "3U", "u64": "3U", "i8": "-3", "int8": "-3", "i16": "-3", "i32": "-3",
    "i64": "-3", "f32": "1.5f", "f64": "1.5",
}
# Bytes of the C type on the usual MinGW x86-64 profile: an inference, the source gives sizeof of the C type.
BYTES = {
    "char": 1, "signed char": 1, "short": 2, "int": 4, "long": 4, "long long": 8, "float": 4, "double": 8,
    "long double": 16, "signed": 4, "unsigned char": 1, "unsigned short": 2, "unsigned": 4, "unsigned int": 4,
    "unsigned long": 4, "unsigned long long": 8, "size_t": 8, "int8_t": 1, "_Bool": 1, "uint8_t": 1, "uint16_t": 2,
    "uint32_t": 4, "uint64_t": 8, "int16_t": 2, "int32_t": 4, "int64_t": 8,
}


def read(path):
    return path.read_text(encoding="utf-8").split("\n")


table = read(ROOT / TABLE)
rows = []
for number, line in enumerate(table, 1):
    cells = line.split()
    if line.startswith("             ") and len(cells) > 12 and cells[1] in ("0", "1"):
        spelled = re.search(r'\s("[^"]*"|[A-Za-z_0-9]+)\s+(keyed|forbidden)\s*$', line).group(1).strip('"')
        rows.append((number, cells[0], cells[1], spelled))
assert len(rows) == 35 and rows[0][1] == "None" and rows[-1][1] == "FILE", [r[1] for r in rows]

header = "\n".join(read(GENERATED / "lmx_primitive_profile.h.lm1"))
aliases = {int(n): t for n, t in re.findall(r"type: LmxScalarType(\d+) (.+)", header)}
body = "\n".join(read(GENERATED / "lmx_primitive_profile.lm1"))
binding = body[body.index("fn: lmx_primitive_profile_scalar (size_t: row)"):body.index("end: lmx_primitive_profile_scalar\n")]
abi = {int(a): int(b) for a, b in re.findall(r"if: row = (\d+)U\s+return: @ lmx_scalar_abi(\d+)\[0\]", binding)}
kinds = body[body.index("fn: lmx_primitive_profile_scalar_type (size_t: row)"):body.index("end: lmx_primitive_profile_scalar_type")]
code = {int(a): b for a, b in re.findall(r"if: row = (\d+)U\s+return: (\w+)", kinds)}


def program(name, what, body_text):
    head = "# %s: %s.\n# FABLE-OPUS-GENERAL-LEAF-WRITER-20261130-09; expected outcome: ../EXPECTED.tsv.\n" % (name, what)
    text = head + body_text
    assert all(len(line) <= 120 for line in text.split("\n")), name
    return text


END = 'send: exit(exit_code: a; stdout: ""; stderr: "")\nreturn\n'
programs, expected = {}, []


def read_program(key, receiver, literal, ready):
    name = "%s_%s_read" % (key, "ready" if ready else "novalue")
    declared = "%s: x %s" % (receiver, literal) if ready else "%s: x" % receiver
    what = ("a path reads the value of a ready declaration" if ready
            else "a path read of a declaration without a value is refused")
    text = "@: S (\n    %s\n)\nint: a 41\nif: S\\x = %s\n    a := 42\n" % (declared, literal) + END
    programs[name] = program(name, "%s (%s)" % (what, receiver), text)
    if ready:
        expected.append((name, receiver, "read", "exit 42", "", "a path read gives the written literal"))
    else:
        expected.append((name, receiver, "read", "refusal", "",
                         "an uninit:T leaf has no value to read (#uninit-zero-payload)"))


FLOATING_ROWS = ("float", "double", "flong", "f32", "f64")


def canonical(receiver, literal):
    """The printed form of a ready value (Opus, the leaf-writer design, point 4.2 of draft 3): integer, count and flag
    rows in decimal with a leading minus and no suffix (char is an integer row); floating rows the shortest %.*g that
    reads back to the same value, with .0 when the text has none of . e n i, and no suffix. The pointer is outside the
    slice and keeps its written literal."""
    if receiver == "@":
        return literal
    if receiver in FLOATING_ROWS:
        value = float(literal.rstrip("fFlL"))
        text = next("%.*g" % (digits, value) for digits in range(1, 25)
                    if float("%.*g" % (digits, value)) == value)
        return text if any(mark in text for mark in ".eni") else text + ".0"
    if literal.startswith("'"):
        assert len(literal) == 3, literal
        return str(ord(literal[1]))
    return str(int(literal.rstrip("uUlL")))


def print_program(key, receiver, literal):
    name = key + "_print"
    written = ["%s: x %s" % (receiver, literal)] if literal else []
    written.append("%s: y" % receiver)
    printed = ["%s: x %s" % (receiver, canonical(receiver, literal))] if literal else []
    printed.append("%s: y" % receiver)
    text = "@: S (\n" + "".join("    %s\n" % line for line in written) + ")\nint: a 42\n" + END
    programs[name] = program(name, "the declarations are printed from type, value and name (%s)" % receiver, text)
    expected.append((name, receiver, "print", "exit 42", " | ".join(printed),
                     "a declaration is printed in the canonical form of its row (#source-codec)"))


types = ["name\ttable line\trow\tcell\tC spelling\tgenerated C type\ttype code\tbytes (inferred)\t"
         "literal of the control\tbuilder on the base\tprograms"]
for index, (number, name, cell, spelled) in enumerate(rows):
    c_type = aliases.get(abi.get(index, -1), "")
    literal = LITERAL.get(name, "")
    size = str(BYTES.get(c_type, "")) if c_type else ""
    if name == "int":
        builder = "leaf: no value or an int literal"
    elif name in ("char", "unsigned", "size_t"):
        builder = "leaf only with an integral literal; else a written record"
    elif cell == "1":
        builder = "written record"
    else:
        builder = "no place (cell 0)"
    if cell == "0":
        made = "not a leaf type (cell 0, not a place): no control"
    elif name == "FILE":
        made = "novalue_read, print (opaque: no literal)"
        read_program("FILE", "FILE", "0", False)
        print_program("FILE", "FILE", "")
    else:
        assert literal, name
        key = name.replace("_Bool", "cBool")
        if name == "Boolean":
            key = "Boolean"
        read_program(key, name, literal, True)
        read_program(key, name, literal, False)
        print_program(key, name, literal)
        made = "ready_read, novalue_read, print"
    types.append("\t".join([name, "%s:%d" % (TABLE, number), str(index), cell, spelled, c_type,
                            code.get(index, "none"), size, literal, builder, made]))

# Not rows of the table: the pointer and the C spellings the builder proves (lmx_graph.lm2, lmx_graph_primitive_receiver).
read_program("pointer", "@", "0", True)
read_program("pointer", "@", "0", False)
print_program("pointer", "@", "0")
types.append("@ (pointer)\tbook #primitive-declaration-is-the-element\t\t1\tvoid*\t\treference kinds 5 and 6\t8\t0 (null)\t"
             "leaf only for a required int reference without a candidate\tready_read, novalue_read, print")
for receiver, literal, key in (("c.int", "-3", "c_int"), ("c.long", "-3L", "c_long")):
    read_program(key, receiver, literal, True)
    read_program(key, receiver, literal, False)
    print_program(key, receiver, literal)
    types.append("%s (family c.<C type>)\tselfbuild/src/l2src/lmx_graph.lm2 lmx_graph_primitive_receiver\t\t1\t%s\t\t\t%s\t%s\t"
                 "written record\tready_read, novalue_read, print" % (receiver, receiver[2:], BYTES[receiver[2:]], literal))

# Addition 1 (Fable's answer on the controls): values that show the width -- the largest value of every integer type,
# the smallest of every signed one the grammar writes as one literal, and one value above 32 bits for every 8-byte one.
# Ranges of the usual MinGW x86-64 profile (inferred, like the bytes). The smallest value of an 8-byte signed type is
# no one literal of C99, so it has no program.
WIDTHS = {
    "char": ("127", "-128"), "schar": ("127", "-128"), "short": ("32767", "-32768"),
    "int": ("2147483647", "-2147483648"), "long": ("2147483647L", "-2147483648L"),
    "llong": ("9223372036854775807LL", ""), "signed": ("2147483647", "-2147483648"), "uchar": ("255U", ""),
    "ushort": ("65535U", ""), "unsigned": ("4294967295U", ""), "uint": ("4294967295U", ""),
    "ulong": ("4294967295UL", ""), "ullong": ("18446744073709551615ULL", ""),
    "size_t": ("18446744073709551615U", ""), "Boolean": ("1", "-1"), "bool": ("1", "0"), "_Bool": ("1", "0"),
    "u8": ("255U", ""), "uint8": ("255U", ""), "u16": ("65535U", ""), "u32": ("4294967295U", ""),
    "u64": ("18446744073709551615U", ""), "i8": ("127", "-128"), "int8": ("127", "-128"),
    "i16": ("32767", "-32768"), "i32": ("2147483647", "-2147483648"), "i64": ("9223372036854775807", ""),
    "c.int": ("2147483647", "-2147483648"), "c.long": ("2147483647L", "-2147483648L"),
}
ABOVE_32 = {"llong": "5000000000LL", "ullong": "5000000000ULL", "size_t": "5000000000U", "u64": "5000000000U",
            "i64": "5000000000"}


def width_program(key, receiver, literal, kind):
    name = "%s_%s_read" % (key, kind)
    text = "@: S (\n    %s: x %s\n)\nint: a 41\nif: S\\x = %s\n    a := 42\n" % (receiver, literal, literal) + END
    what = {"largest": "the largest value", "smallest": "the smallest value", "above32": "a value above 32 bits"}[kind]
    programs[name] = program(name, "a path reads %s (%s)" % (what, receiver), text)
    expected.append((name, receiver, kind, "exit 42", "", "a path read gives the written literal at the full width"))


for receiver, (largest, smallest) in WIDTHS.items():
    key = receiver.replace("_Bool", "cBool").replace("c.", "c_")
    width_program(key, receiver, largest, "largest")
    if smallest:
        width_program(key, receiver, smallest, "smallest")
for receiver, literal in ABOVE_32.items():
    width_program(receiver, receiver, literal, "above32")

# Addition 2: the same writer on the write path -- T: x with a first literal, S\x := a second one, a comparison with the
# second. Recorded apart (set write_path/), like the visibility control. No program where a type has no second literal.
SECOND = {"char": "'b'", "Boolean": "1", "bool": "0", "_Bool": "0"}
FIRST = {"Boolean": "-1", "bool": "1", "_Bool": "1"}


def second_of(receiver, first):
    if receiver in SECOND:
        return SECOND[receiver]
    return first.replace("-3", "-4").replace("3", "4", 1) if "3" in first else first.replace("1.5", "2.5")


writes, written = {}, []
for receiver in [r[1] for r in rows if r[2] == "1" and r[1] != "FILE"] + ["c.int", "c.long"]:
    first = FIRST.get(receiver, LITERAL.get(receiver, {"c.int": "-3", "c.long": "-3L"}.get(receiver, "")))
    second = second_of(receiver, first)
    assert first and second and first != second, (receiver, first, second)
    key = receiver.replace("_Bool", "cBool").replace("c.", "c_")
    name = key + "_write"
    text = ("@: S (\n    %s: x %s\n)\nS\\x := %s\nint: a 41\nif: S\\x = %s\n    a := 42\n"
            % (receiver, first, second, second)) + END
    writes[name] = program(name, "a write into the clean graph stores a second literal (%s)" % receiver, text)
    written.append((name, receiver, "write", "exit 42", "", "the general writer stores the value of the second literal"))

# A value of another description is received through the conversion table primitive.convert
# (selfbuild/src/l2src/convert.lm2), the converter selected by the pair of rows (#conversion-context; Fable's correction
# of 30 November): a row present and not forbidden converts, checking range; no row, no conversion. Rows whose fields
# are all equal are one description (Fable 12.2: u8 and uint8, bool and _Bool, float and f32; not Boolean and i8, nor
# i8 and u8): the value is received with no conversion. Twins: a value of the place's own row is copied.
for place, held, source, value, name, outcome, rule in (
        ("Boolean", "0", "i8", "1", "Boolean_from_i8_write", "exit 42",
         "convert.lm2:89 i8 -> Boolean (flag): the value is converted"),
        ("Boolean", "0", "i8", "5", "Boolean_from_i8_out_write", "refusal",
         "5 is outside -1..1: the converter throws range, the implicit throw convert"),
        ("Boolean", "0", "Boolean", "1", "Boolean_from_Boolean_write", "exit 42",
         "twin: a value of the same row is copied"),
        ("bool", "0", "_Bool", "1", "bool_from_cBool_write", "exit 42",
         "bool and _Bool are one description by fields: no conversion (Fable 12.2)"),
        ("bool", "0", "bool", "1", "bool_from_bool_write", "exit 42", "twin: a value of the same row is copied"),
        ("u8", "0", "uint8", "1", "u8_from_uint8_write", "exit 42",
         "u8 and uint8 are one description by fields: no conversion (Fable 12.2)"),
        ("float", "1.5", "f32", "2.5", "float_from_f32_write", "exit 42",
         "float and f32 are one description by fields: no conversion (Fable 12.2)"),
        ("i8", "0", "u8", "1", "i8_from_u8_write", "refusal",
         "fields differ (signed) and no row u8 -> i8: the implicit throw convert")):
    text = "@: S (\n    %s: b %s\n)\n%s: v %s\nS\\b := v\nint: a 42\n" % (place, held, source, value) + END
    writes[name] = program(name, "a %s place receives the value %s of %s" % (place, value, source), text)
    written.append((name, place, "write", outcome, "", rule))

# Frame reads (Opus, 30 November; Fable's review of draft 2, 7.6): the path read received by a declaration of the same
# type, no comparison, so the rows prove the restorer without the evaluator. A declaration receiving a record without a
# value is admitted and declares its place without a value. required checks explicit call arguments, not presence.
# Recorded apart (frame_read/); ordinary path-read controls above check missing values.
frames, framed = {}, []
for receiver, key in ([(r[1], r[1].replace("_Bool", "cBool")) for r in rows if r[2] == "1"]
                      + [("@", "pointer"), ("c.int", "c_int"), ("c.long", "c_long")]):
    first = LITERAL.get(receiver, {"@": "0", "c.int": "-3", "c.long": "-3L"}.get(receiver, ""))
    cases = [("ready", True, True)] if first else []
    cases += [("novalue", False, True), ("novalue_admitted", False, False)]
    for kind, ready, checked in cases:
        name = "%s_%s_frame" % (key, kind)
        declared = "%s: x %s" % (receiver, first) if ready else "%s: x" % receiver
        if ready:
            what = "a declaration receives the value read by a path"
            outcome, rule = "exit 42", "the restorer reads the leaf into the frame place"
        elif checked:
            what = "a declaration preserves a record without a value"
            outcome, rule = "exit 42", "the declaration admits absence; a later value consumer checks it (#uninit-zero-payload)"
        else:
            what = "a declaration admits a record without a value"
            outcome, rule = "exit 42", "the declaration is admitted, v has no value (Fable 7.6; #adapter-behavior)"
        check = ""
        text = "@: S (\n    %s\n)\n%s: v S\\x\n%sint: a 42\n" % (declared, receiver, check) + END
        frames[name] = program(name, "%s (%s)" % (what, receiver), text)
        framed.append((name, receiver, "frame", outcome, "", rule))

GRAMMAR = "docs/spec/LMX_grammar.ru.md"
INTEGRAL = ("decimal, octal, hexadecimal; suffixes u/U, l/L, ll/LL and their pairs (%s:90-102)" % GRAMMAR)
FLOATING = ("decimal and hexadecimal floating, exponent, suffixes f/F, l/L (%s:90, 105-117)" % GRAMMAR)
SPELLINGS = {
    "char": "character constant with C99 escapes, wide L'...' (%s:151-153); an integer constant" % GRAMMAR,
    "Boolean": "no literal of its own in the grammar; an integer in -1..1", "bool":
    "no boolean literal in the grammar; the integer 0 or 1", "_Bool": "no boolean literal in the grammar; 0 or 1",
    "FILE": "no literal spelling (opaque)", "None": "no literal spelling", "void": "no literal spelling",
    "@": "0 is the null address (docs/spec/L2_spec_ru.md:1033); an address expression is no literal",
}


def spellings(name):
    if name in SPELLINGS:
        return SPELLINGS[name]
    if name in ("float", "double", "flong", "f32", "f64"):
        return FLOATING
    return INTEGRAL


out_types = [types[0] + "\tliteral spellings by the grammar"]
for line in types[1:]:
    first = line.split("\t")[0].split(" ")[0]
    out_types.append(line + "\t" + spellings(first))
types = out_types
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "programs").mkdir(exist_ok=True)
for name, text in programs.items():
    (OUT / "programs" / (name + ".lm2")).write_text(text, encoding="utf-8", newline="\n")
(OUT / "TYPES.tsv").write_text("\n".join(types) + "\n", encoding="utf-8", newline="\n")
(OUT / "EXPECTED.tsv").write_text("program\treceiver\tcheck\texpected\texpected printed lines\trule\n"
                                  + "".join("\t".join(row) + "\n" for row in expected), encoding="utf-8", newline="\n")
# A c.X head is one description with the table rows of the spelling X whose bounds are the full bounds of the C type
# (Fable's review, sections 15 and 16): c.uint8_t is u8 and uint8, c.int8_t is i8 and int8 and not Boolean. The value
# of a c.X declaration is written into a place of a language row; an accepted write is read back. No c.unsigned row yet.
for place, source, value, name, outcome, rule in (
        ("u8", "c.uint8_t", "1", "u8_from_c_uint8_write", "exit 42",
         "c.uint8_t and u8 are one description by fields: no conversion (Fable 15, 16)"),
        ("i8", "c.int8_t", "1", "i8_from_c_int8_write", "exit 42",
         "c.int8_t and i8 are one description by fields: no conversion (Fable 15, 16)"),
        ("Boolean", "c.int8_t", "1", "Boolean_from_c_int8_write", "exit 42",
         "c.int8_t is i8, not Boolean: converted by the row i8 -> Boolean (Fable 15.4)"),
        ("Boolean", "c.int8_t", "5", "Boolean_from_c_int8_out_write", "refusal",
         "5 is outside -1..1: the converter throws range, the implicit throw convert")):
    target = "S\\v" if place != "Boolean" else "S\\b"
    held = target[2:]
    read = "if: %s = %s\n    a := 42\n" % (target, value) if outcome == "exit 42" else "a := 42\n"
    text = ("@: S (\n    %s: %s 0\n)\n%s: y %s\n%s := y\nint: a 41\n%s" % (place, held, source, value, target, read)
            + END)
    writes[name] = program(name, "a %s place receives the value %s of %s" % (place, value, source), text)
    written.append((name, place, "write", outcome, "", rule))

apart = OUT / "write_path"
(apart / "programs").mkdir(parents=True, exist_ok=True)
for name, text in writes.items():
    (apart / "programs" / (name + ".lm2")).write_text(text, encoding="utf-8", newline="\n")
(apart / "EXPECTED.tsv").write_text("program\treceiver\tcheck\texpected\texpected printed lines\trule\n"
                                    + "".join("\t".join(row) + "\n" for row in written), encoding="utf-8",
                                    newline="\n")
apart = OUT / "frame_read"
(apart / "programs").mkdir(parents=True, exist_ok=True)
for name, text in frames.items():
    (apart / "programs" / (name + ".lm2")).write_text(text, encoding="utf-8", newline="\n")
(apart / "EXPECTED.tsv").write_text("program\treceiver\tcheck\texpected\texpected printed lines\trule\n"
                                    + "".join("\t".join(row) + "\n" for row in framed), encoding="utf-8",
                                    newline="\n")
print("types", len(types) - 1, "programs", len(programs), "expected", len(expected), "write path", len(writes),
      "frame read", len(frames))
