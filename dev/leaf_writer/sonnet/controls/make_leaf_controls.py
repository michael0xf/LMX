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


def print_program(key, receiver, literal):
    name = key + "_print"
    lines = ["%s: x %s" % (receiver, literal)] if literal else []
    lines.append("%s: y" % receiver)
    text = "@: S (\n" + "".join("    %s\n" % line for line in lines) + ")\nint: a 42\n" + END
    programs[name] = program(name, "the declarations are printed as written (%s)" % receiver, text)
    expected.append((name, receiver, "print", "exit 42", " | ".join(lines),
                     "the clean graph prints each declaration as written"))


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
        made = "none: cell flag 0, not a place; no norm of a declaration found"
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
print("types", len(types) - 1, "programs", len(programs), "expected", len(expected))
