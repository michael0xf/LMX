r"""opus, 2026-11-30: step L1.1 of the general leaf writer (dev/leaf_writer/opus/DESIGN-LEAF-WRITER.md draft 3; the order
of work dev/leaf_writer/opus/PLAN-L1.md; Fable's review sections 7-9): the row operations generated from the table
primitive.description, with no behaviour change.

- tools/build.lm2, the header text of LmxScalarABI: the record LmxScalarLiteral, the types LmxScalarSigned,
  LmxScalarReceive, LmxScalarText, LmxScalarAdmit; LmxScalarABI grows by align, receive, text (appended, so the
  positional initializers keep their first four fields).
- l2_frontend_emit.lm2, the profile generator: per C spelling LMX_SCALAR_ALIGN%d, lmx_scalar_receive%d and
  lmx_scalar_text%d (shared physical access: receive refuses only what the C type cannot hold); per row
  lmx_scalar_admit%d from the row's range column and the accessor lmx_primitive_profile_admit (the row's admission,
  which belongs to its description -- Fable 9).

    python -I make_l1_1.py REPO OUT_DIR
writes OUT_DIR/src/l2src/l2_frontend_emit.lm2, OUT_DIR/tools/build.lm2 and OUT_DIR/inputs.sha256; REPO is not changed.
"""
import hashlib
import io
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
FILES = {
    "emit": ("selfbuild/src/l2src/l2_frontend_emit.lm2", "src/l2src/l2_frontend_emit.lm2"),
    "build": ("selfbuild/tools/build.lm2", "tools/build.lm2"),
}
text = {k: io.open(repo / src, encoding="utf-8", newline="").read() for k, (src, rel) in FILES.items()}


def put(key, old, new):
    n = text[key].count(old)
    if n != 1:
        raise SystemExit("%s: not unique (%d): %r" % (key, n, old[:100]))
    text[key] = text[key].replace(old, new)


# ---- tools/build.lm2: the header text (inside a c.fputs string: \n is written as backslash-n) -------------------------
put("build", r"fnptr: LmxScalarIntegerMagnitude (@: void cell; @: LmxScalarMagnitude magnitude; @: int negative) void\n\nstruct: LmxScalarABI\n",
    r"fnptr: LmxScalarIntegerMagnitude (@: void cell; @: LmxScalarMagnitude magnitude; @: int negative) void\n"
    r"type: LmxScalarSigned long long\n"
    r"# A written number in a neutral record (the leaf writer, L1.1): kind 1 integral, 2 floating, 3 character; the\n"
    r"# magnitude and sign of an integral or character literal; the NUL-ended text of a floating literal without its sign\n"
    r"# and suffix, which a floating row reads with its own strto*.\n"
    r"struct: LmxScalarLiteral\n    int: kind\n    LmxScalarMagnitude: magnitude\n    int: negative\n    @: char text\nend: LmxScalarLiteral\n"
    r"fnptr: LmxScalarReceive (@: void cell; @: LmxScalarLiteral literal) int\n"
    r"fnptr: LmxScalarText (@: void cell; @: char out; size_t: cap) int\n"
    r"fnptr: LmxScalarAdmit (@: LmxScalarLiteral literal) int\n\nstruct: LmxScalarABI\n")
put("build", r"    LmxScalarIntegerMagnitude: integer_magnitude\nend: LmxScalarABI\n",
    r"    LmxScalarIntegerMagnitude: integer_magnitude\n"
    r"    # The leaf writer (L1.1): alignment, the receive of a literal into the C type, the canonical text.\n"
    r"    size_t: align\n    LmxScalarReceive: receive\n    LmxScalarText: text\nend: LmxScalarABI\n")

# ---- l2_frontend_emit.lm2 -------------------------------------------------------------------------------------------
# the C headers of the row operations: the bounds of the range cells (limits.h, stdint.h), strto* (stdlib.h),
# snprintf (stdio.h), strcat (string.h)
put("emit", r'predef: \"l2src/lmx.h.lm1\"\ninclude: \"<stdint.h>\"\n", out) < 0',
    r'predef: \"l2src/lmx.h.lm1\"\ninclude: \"<stdint.h>\"\ninclude: \"<limits.h>\"\ninclude: \"<stdlib.h>\"\ninclude: \"<stdio.h>\"\ninclude: \"<string.h>\"\n", out) < 0')
# the alignment define next to the size define
put("emit", r'c.fprintf(out, "\ndefine: LMX_SCALAR_SIZE%d `sizeof(LmxScalarType%d)`\n", row, row) < 0',
    r'c.fprintf(out, "\ndefine: LMX_SCALAR_SIZE%d `sizeof(LmxScalarType%d)`\ndefine: LMX_SCALAR_ALIGN%d `__alignof__(LmxScalarType%d)`\n", row, row, row, row) < 0')
# receive and text before the ABI record; the record takes them
put("emit", r'''                if: c.fprintf(out, "c.array:\n    const:\n        [1]: LmxScalarABI lmx_scalar_abi%d ((c.LMX_SCALAR_SIZE%d c.lmx_scalar_init%d c.lmx_scalar_copy%d %s))\n    end: const\nend: c.array\n", row, row, row, row, callback_text) < 0''',
    r'''                if: status = 0 && lm_compiler_emit_scalar_receive_text(out, row, current_name, lm_compiler_profile_group_integer(row, current_name)) != 0
                    status := 1
                if: c.fprintf(out, "c.array:\n    const:\n        [1]: LmxScalarABI lmx_scalar_abi%d ((c.LMX_SCALAR_SIZE%d c.lmx_scalar_init%d c.lmx_scalar_copy%d %s c.LMX_SCALAR_ALIGN%d c.lmx_scalar_receive%d c.lmx_scalar_text%d))\n    end: const\nend: c.array\n", row, row, row, row, callback_text, row, row, row) < 0''')
# the prototype of the admission accessor
put("emit", r'''    fn: lmx_primitive_profile_scalar_type (size_t: row) int\nend: prototype\n", out) < 0''',
    r'''    fn: lmx_primitive_profile_scalar_type (size_t: row) int\n    fn: lmx_primitive_profile_admit (size_t: row) LmxScalarAdmit\n    fn: lmx_primitive_profile_admit_row (size_t: row; @: LmxScalarLiteral literal) int\n    fn: lmx_primitive_profile_rows () size_t\n    fn: lmx_primitive_profile_name (size_t: row) const: @: char\n    fn: lmx_primitive_profile_cell (size_t: row) int\nend: prototype\n", out) < 0''')
# per-row admissions after the scalar type accessor
put("emit", r'''        if: status = 0 && c.fputs("    return: LMX_TYPE_NONE\nend: lmx_primitive_profile_scalar_type\n", out) < 0
            status := 1''', r'''        if: status = 0 && c.fputs("    return: LMX_TYPE_NONE\nend: lmx_primitive_profile_scalar_type\n", out) < 0
            status := 1
        if: status = 0 && lm_compiler_emit_profile_admit(out, rows, ids) != 0
            status := 1''')

EMITTERS = r'''# ---- The leaf writer, L1.1 (dev/leaf_writer/opus/DESIGN-LEAF-WRITER.md 4.2; Fable's review 7.4, 7.5, 9) ---------------
# The receive and text of the physical access of one C spelling (shared by the rows with that spelling): an integer
# group receives the magnitude and sign of an integral or character literal and refuses a value its C type does not
# hold (1) or a floating literal (2); a floating group reads the literal's text with its own strto* (one rounding) and
# refuses an infinite or not-a-number result (1); text writes the canonical form -- an integer as a signed decimal
# without suffix, a floating value as the shortest %.*g its own strto* reads back, with .0 when it has no . e n i.
# A floating spelling other than float, double and long double has no strto* and stops the generation.
fn: lm_compiler_emit_scalar_receive_text (c.FILE@: out; int: row; const: (c.LmP0Text@: spelling); int: integer) int
    const: (char@: strto 0)
    const: (char@: printf_cast "(cast: (double) value)")
    const: (char@: printf_format "%.*g")
    int: digits 0
    if: integer != 0
        if: c.fprintf(out, "fn: lmx_scalar_receive%d (@: void cell; @: LmxScalarLiteral literal) int\n    @: LmxScalarType%d dst (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: value (cast: (LmxScalarType%d) 0)\n    LmxScalarMagnitude: back (cast: (LmxScalarMagnitude) 0)\n    int: sign 0\n    if: cell = 0 || literal = 0\n        return: 3\n    end: if\n    if: literal\\kind = 2\n        return: 2\n    end: if\n    value: (cast: (LmxScalarType%d) literal\\magnitude)\n    if: literal\\negative != 0\n        value: (cast: (LmxScalarType%d) ((cast: (LmxScalarMagnitude) 0) - literal\\magnitude))\n    end: if\n    sign: (value < (cast: (LmxScalarType%d) 0))\n    back: (cast: (LmxScalarMagnitude) value)\n    if: sign != 0\n        back: (cast: (LmxScalarMagnitude) 0) - back\n    end: if\n    if: back != literal\\magnitude\n        return: 1\n    end: if\n    if: sign != literal\\negative && literal\\magnitude != (cast: (LmxScalarMagnitude) 0)\n        return: 1\n    end: if\n    \\dst: value\n    return: 0\nend: lmx_scalar_receive%d\n", row, row, row, row, row, row, row, row, row) < 0
            return: 1
        if: c.fprintf(out, "fn: lmx_scalar_text%d (@: void cell; @: char out; size_t: cap) int\n    @: LmxScalarType%d source (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: value (cast: (LmxScalarType%d) 0)\n    LmxScalarMagnitude: absolute (cast: (LmxScalarMagnitude) 0)\n    int: written 0\n    if: cell = 0 || out = 0 || cap < 32U\n        return: 1\n    end: if\n    value: \\source\n    absolute: (cast: (LmxScalarMagnitude) value)\n    if: value < (cast: (LmxScalarType%d) 0)\n        absolute: (cast: (LmxScalarMagnitude) 0) - absolute\n        written: c.snprintf(out, cap, \"-%%llu\", absolute)\n    end: if\n    if: (value < (cast: (LmxScalarType%d) 0)) = 0\n        written: c.snprintf(out, cap, \"%%llu\", absolute)\n    end: if\n    if: written < 0 || (cast: (size_t) written) >= cap\n        return: 1\n    end: if\n    return: 0\nend: lmx_scalar_text%d\n", row, row, row, row, row, row, row, row) < 0
            return: 1
        return: 0
    if: spelling = 0
        return: 1
    if: spelling\length = 5U && c.memcmp(spelling\data, "float", 5U) = 0
        strto := "strtof"
        digits := 9
    if: spelling\length = 6U && c.memcmp(spelling\data, "double", 6U) = 0
        strto := "strtod"
        digits := 17
    if: spelling\length = 11U && c.memcmp(spelling\data, "long double", 11U) = 0
        strto := "strtold"
        digits := 21
        printf_cast := "value"
        printf_format := "%.*Lg"
    if: strto = 0
        return: 1
    if: c.fprintf(out, "fn: lmx_scalar_receive%d (@: void cell; @: LmxScalarLiteral literal) int\n    @: LmxScalarType%d dst (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: value (cast: (LmxScalarType%d) 0)\n    @: char rest 0\n    if: cell = 0 || literal = 0\n        return: 3\n    end: if\n    if: literal\\kind = 2\n        if: literal\\text = 0\n            return: 3\n        end: if\n        value: c.%s(literal\\text, (@ rest))\n        if: rest = literal\\text\n            return: 2\n        end: if\n    end: if\n    if: literal\\kind != 2\n        value: (cast: (LmxScalarType%d) literal\\magnitude)\n    end: if\n    if: literal\\negative != 0\n        value: (cast: (LmxScalarType%d) 0) - value\n    end: if\n    if: value - value != (cast: (LmxScalarType%d) 0)\n        return: 1\n    end: if\n    \\dst: value\n    return: 0\nend: lmx_scalar_receive%d\n", row, row, row, row, row, strto, row, row, row, row) < 0
        return: 1
    if: c.fprintf(out, "fn: lmx_scalar_text%d (@: void cell; @: char out; size_t: cap) int\n    @: LmxScalarType%d source (cast: (@: LmxScalarType%d) cell)\n    LmxScalarType%d: value (cast: (LmxScalarType%d) 0)\n    LmxScalarType%d: check (cast: (LmxScalarType%d) 0)\n    @: char rest 0\n    int: digits 1\n    int: written 0\n    size_t: i 0U\n    if: cell = 0 || out = 0 || cap < 64U\n        return: 1\n    end: if\n    value: \\source\n    written: c.snprintf(out, cap, \"%s\", digits, %s)\n    check: c.%s(out, (@ rest))\n    while: digits < %d && check != value\n        digits: digits + 1\n        written: c.snprintf(out, cap, \"%s\", digits, %s)\n        check: c.%s(out, (@ rest))\n    end: while\n    if: written < 0 || (cast: (size_t) written) + 3U >= cap\n        return: 1\n    end: if\n    while: out[i] != 0 && out[i] != 46 && out[i] != 101 && out[i] != 110 && out[i] != 105\n        i: i + 1U\n    end: while\n    if: out[i] = 0\n        c.strcat(out, \".0\")\n    end: if\n    return: 0\nend: lmx_scalar_text%d\n", row, row, row, row, row, row, row, printf_format, printf_cast, strto, digits, printf_format, printf_cast, strto, row) < 0
        return: 1
    return: 0
end: lm_compiler_emit_scalar_receive_text

# One bound of a range cell as an L1 expression: a decimal number with an optional leading minus, or a C macro name
# (SCHAR_MIN, UINT8_MAX, ...) written as c.NAME. 1 for any other text.
fn: lm_compiler_emit_range_bound (c.FILE@: out; const: (char@: bytes); size_t: n) int
    size_t: i 0U
    int: ch 0
    int: digits 1
    if: bytes = 0 || n = 0U
        return: 1
    if: bytes[0] = 45
        i := 1U
    if: i >= n
        return: 1
    while: i < n
        ch := (cast: (int) bytes[i])
        if: ch < 48 || ch > 57
            digits := 0
        i := i + 1U
    if: digits != 0 && bytes[0] = 45
        if: c.fputs("(0 - ", out) < 0 || c.fwrite(bytes + 1, 1U, n - 1U, out) != n - 1U || c.fputs(")", out) < 0
            return: 1
        return: 0
    if: digits != 0
        if: c.fwrite(bytes, 1U, n, out) != n
            return: 1
        return: 0
    i := 0U
    while: i < n
        ch := (cast: (int) bytes[i])
        if: (ch < 65 || ch > 90) && (ch < 48 || ch > 57) && ch != 95
            return: 1
        i := i + 1U
    if: c.fputs("c.", out) < 0 || c.fwrite(bytes, 1U, n, out) != n
        return: 1
    return: 0
end: lm_compiler_emit_range_bound

# The admission of every row with physical access, from its range cell (the row's own description; Fable 4.1, 9):
# "A..B" with an optional "(profile)" tail gives the bounds A and B of an integral or character literal; the form
# "C99-...(profile)" is the C type's own range, which receive checks, and admits every literal. The accessor
# lmx_primitive_profile_admit answers 0 for a row without physical access. A range cell of another form stops the
# generation.
fn: lm_compiler_emit_profile_admit (c.FILE@: out; int: rows; int@: ids) int
    int@: pr_t (cast: (int@) (@ c.l2_pr_t))
    int@@: widths (cast: (int@@) (@ c.l2_tb_ncol))
    int@@: first (cast: (int@@) (@ c.l2_tb_cell0))
    c.LmP0Node@@@: nodes (cast: (c.LmP0Node@@@) (@ c.l2_tbx_arg))
    c.LmP0Node@: item 0
    c.LmP0Text: range_word
    const: (char@: bytes 0)
    size_t: n 0U
    size_t: dots 0U
    size_t: tail 0U
    int: range_col c.lm_compiler_table_col(pr_t[0], "range")
    int: row 0
    int: at 0
    if: range_col < 0 || ids = 0
        return: 1
    while: row < rows
        if: ids[row] >= 0
            at := first[0][pr_t[0]] + row * widths[0][pr_t[0]] + range_col
            item := nodes[0][at]
            if: item = 0 || item\kind != c.LM_P0_NODE_ATOM || item\as = 0 || item\as\atom = 0
                return: 1
            if: c.lm_compiler_profile_payload((cast: (const: c.LmP0Text@) item\as\atom), @ range_word) = 0
                return: 1
            bytes := range_word\data
            n := range_word\length
            if: n >= 2U && (bytes[0] = 34 || bytes[0] = 96) && bytes[n - 1U] = bytes[0]
                bytes := bytes + 1
                n := n - 2U
            ---
            if: c.fprintf(out, "fn: lmx_scalar_admit%d (@: LmxScalarLiteral literal) int\n    if: literal = 0\n        return: 3\n    end: if\n", row) < 0
                return: 1
            if: n > 4U && c.memcmp(bytes, "C99-", 4U) = 0
                if: c.fputs("    return: 0\n", out) < 0
                    return: 1
                ---
            else:
                tail := n
                if: n > 9U && c.memcmp(bytes + n - 9U, "(profile)", 9U) = 0
                    tail := n - 9U
                dots := 0U
                while: dots + 1U < tail && (bytes[dots] != 46 || bytes[dots + 1U] != 46)
                    dots := dots + 1U
                if: dots = 0U || dots + 1U >= tail
                    return: 1
                if: c.fputs("    if: literal\\kind = 2\n        return: 0\n    end: if\n    if: literal\\negative != 0 && literal\\magnitude != (cast: (LmxScalarMagnitude) 0)\n        if: (cast: (LmxScalarSigned) (", out) < 0 || lm_compiler_emit_range_bound(out, bytes, dots) != 0
                    return: 1
                if: c.fputs(")) >= 0\n            return: 1\n        end: if\n        if: literal\\magnitude > (cast: (LmxScalarMagnitude) (0 - ((cast: (LmxScalarSigned) (", out) < 0 || lm_compiler_emit_range_bound(out, bytes, dots) != 0
                    return: 1
                if: c.fputs(")) + 1))) + 1\n            return: 1\n        end: if\n        return: 0\n    end: if\n    if: literal\\magnitude > (cast: (LmxScalarMagnitude) (", out) < 0 || lm_compiler_emit_range_bound(out, bytes + dots + 2U, tail - dots - 2U) != 0
                    return: 1
                if: c.fputs("))\n        return: 1\n    end: if\n    return: 0\n", out) < 0
                    return: 1
                ---
            ---
            if: c.fprintf(out, "end: lmx_scalar_admit%d\n", row) < 0
                return: 1
            ---
        ---
        row := row + 1
    if: c.fputs("fn: lmx_primitive_profile_admit (size_t: row) LmxScalarAdmit\n", out) < 0
        return: 1
    row := 0
    while: row < rows
        if: ids[row] >= 0 && c.fprintf(out, "    if: row = %dU\n        return: c.lmx_scalar_admit%d\n    end: if\n", row, row) < 0
            return: 1
        row := row + 1
    if: c.fputs("    return: 0\nend: lmx_primitive_profile_admit\nfn: lmx_primitive_profile_admit_row (size_t: row; @: LmxScalarLiteral literal) int\n", out) < 0
        return: 1
    row := 0
    while: row < rows
        if: ids[row] >= 0 && c.fprintf(out, "    if: row = %dU\n        return: lmx_scalar_admit%d(literal)\n    end: if\n", row, row) < 0
            return: 1
        row := row + 1
    if: c.fputs("    return: 4\nend: lmx_primitive_profile_admit_row\n", out) < 0
        return: 1
    # Accessors of the profile's tables for units that see only its header (a predef of the body defines them again).
    if: c.fputs("fn: lmx_primitive_profile_rows () size_t\n    return: lmx_primitive_profile_count\nend: lmx_primitive_profile_rows\nfn: lmx_primitive_profile_name (size_t: row) const: @: char\n    size_t: at 0U\n    size_t: i 0U\n    if: row >= lmx_primitive_profile_count\n        return: 0\n    end: if\n    while: i < row\n        at: at + c.strlen(lmx_primitive_profile_names + at) + 1U\n        i: i + 1U\n    end: while\n    return: lmx_primitive_profile_names + at\nend: lmx_primitive_profile_name\nfn: lmx_primitive_profile_cell (size_t: row) int\n    if: row >= lmx_primitive_profile_count\n        return: 0\n    end: if\n    return: (cast: (int) lmx_primitive_profile_cells[row])\nend: lmx_primitive_profile_cell\n", out) < 0
        return: 1
    return: 0
end: lm_compiler_emit_profile_admit

'''

put("emit", "# Generate exact scalar access contracts from the SAME selected source rows.\n",
    EMITTERS + "# Generate exact scalar access contracts from the SAME selected source rows.\n")

for key, (src, rel) in FILES.items():
    dst = out / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    io.open(dst, "w", encoding="utf-8", newline="").write(text[key])
# The published files the accepted S3 stage holds older (its verification needs them; pwn05 stopped without one):
# every file of the published inputs.sha256 whose stage copy differs, except the files this step changes.
stage = repo / "build2/opus-s3/stage-s3-01"
changed = {rel for (src, rel) in FILES.values()}
for row in (repo / "selfbuild/inputs.sha256").read_text(encoding="utf-8").splitlines():
    if not row.strip():
        continue
    digest, rel = row.split("  ", 1)
    if rel in changed or rel == "inputs.sha256":
        continue
    copy = stage / rel
    if copy.is_file() and hashlib.sha256(copy.read_bytes()).hexdigest() == digest:
        continue
    (out / rel).parent.mkdir(parents=True, exist_ok=True)
    (out / rel).write_bytes((repo / "selfbuild" / rel).read_bytes())
    print("published, newer than the stage:", rel)
# The kernel self-test of the row operations and its row in the suite list (the dyn/graph_* rows are the kernel set).
TEST = "tests/dyn/graph_leaf_rows.lm2"
(out / TEST).parent.mkdir(parents=True, exist_ok=True)
(out / TEST).write_bytes((Path(__file__).parent / "graph_leaf_rows.lm2").read_bytes())
suite = (repo / "selfbuild/tests/full-suite.tsv").read_bytes()
anchor = b"machine\tdyn/graph_scalar_working.lm2\t7\tnf\tgs_working_check\n"
if suite.count(anchor) != 1:
    raise SystemExit("full-suite.tsv: anchor")
suite = suite.replace(anchor, anchor + b"machine\tdyn/graph_leaf_rows.lm2\t7\tnf\tglr_check\n")
(out / "tests/full-suite.tsv").write_bytes(suite)
FILES["suite"] = ("selfbuild/tests/full-suite.tsv", "tests/full-suite.tsv")
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
at = [i for i, row in enumerate(lines) if row.endswith(b"  tests/dyn/graph_scalar_working.lm2")]
if len(at) != 1:
    raise SystemExit("inputs.sha256: the anchor of the new test")
lines.insert(at[0] + 1, hashlib.sha256((out / TEST).read_bytes()).hexdigest().encode() + b"  " + TEST.encode())
for key, (src, rel) in FILES.items():
    done = 0
    for i, row in enumerate(lines):
        if row.endswith(b"  " + rel.encode()):
            lines[i] = hashlib.sha256((out / rel).read_bytes()).hexdigest().encode() + b"  " + rel.encode()
            done += 1
    if done != 1:
        raise SystemExit("inputs.sha256: %s %d rows" % (rel, done))
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for key, (src, rel) in FILES.items():
    print(hashlib.sha256((out / rel).read_bytes()).hexdigest()[:16], rel)
print(hashlib.sha256((out / "inputs.sha256").read_bytes()).hexdigest()[:16], "inputs.sha256")
