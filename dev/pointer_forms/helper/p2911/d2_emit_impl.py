# D2 step 1 implementation, part 1: l2_frontend_emit.lm2 (the scratch copy).
import io

P = '/tmp/d2impl/src/l2src/l2_frontend_emit.lm2'
NL = chr(10)

s = io.open(P, encoding='utf-8', newline='').read()

# E1: the two local cells after the construct_name_cell line
old = '    const: (char@@: construct_name_cell (cast: (const: char@@) (@ c.l2_construct_name)))' + NL
assert s.count(old) == 1, ('E1 anchor', s.count(old))
new = old + (
    '    int@: reg_machine_n_cell (cast: (int@) (@ c.l2_machine_n))' + NL +
    '    const: (char@@: reg_header_cell (cast: (const: char@@) (@ c.l2_header_path)))' + NL
)
s = s.replace(old, new)

# E2: the registry branch before the machine/entry checks
old2 = '    if: out_path = 0 || m_n_cell[0] = 0 || e_cell[0] < 0' + NL
assert s.count(old2) == 1, ('E2 anchor', s.count(old2))
new2 = (
    '    # Step 1 of the L1-to-L2 design: a registry unit -- --library --header FILE with no' + NL +
    '    # --machine and no --construct -- prints only its header twin through the prelude' + NL +
    '    # receivers; the body twin is not written. The branch stands before the machine/entry' + NL +
    '    # checks: a registry unit may carry no fn and no root statements.' + NL +
    '    if: reg_header_cell[0] != 0 && reg_machine_n_cell[0] = 0 && library_mode_cell[0] != 0 && c.strlen(construct_name_cell[0]) = 0' + NL +
    '        return: (cast: (int) (lm_compiler_emit_registry_unit(out_path, reg_header_cell[0])))' + NL +
    old2
)
s = s.replace(old2, new2)

# E3: the new functions after end: lm_compiler_emit_machine_module
anchor3 = 'end: lm_compiler_emit_machine_module' + NL
assert s.count(anchor3) == 1, ('E3 anchor', s.count(anchor3))

NEW = r'''
# ---- Step 1 of the L1-to-L2 design: the registry unit -------------------------------------------
# A registry unit (--library --header FILE, no --machine, no --construct) holds predef/include
# lines, the role tables, bodyless fn: signature declarations and sys/c receiver calls at its
# root. lm_compiler_emit_registry_unit prints ONLY the header twin: the mark, the predef/include
# lines by the ordinary preamble writer, then per receiver call in source order the L1 header
# text printed from the unit's tables and the as-written fn: signature slices.

# The source file bytes, or 0. The caller frees the buffer and reads the length from len.
fn: lm_compiler_registry_read_source (const: (char@: path); size_t@: len) char@
    c.FILE@: f 0
    char@: buf 0
    long: n 0
    len[0] := 0U
    f := c.fopen(path, "rb")
    if: f = 0
        return: (cast: (char@) (0))
    c.fseek(f, 0, c.SEEK_END)
    n := c.ftell(f)
    c.fseek(f, 0, c.SEEK_SET)
    if: n < 0
        c.fclose(f)
        return: (cast: (char@) (0))
    buf := (cast: (char@) c.lm_compiler_xmalloc((cast: (size_t) n) + 1U))
    if: buf = 0
        c.fclose(f)
        return: (cast: (char@) (0))
    n := (cast: (long) c.fread(buf, 1U, (cast: (size_t) n), f))
    c.fclose(f)
    if: n <= 0
        c.free((cast: (@) buf))
        return: (cast: (char@) (0))
    buf[n] := (cast: (char) 0)
    len[0] := (cast: (size_t) n)
    return: buf

# One table row cell as text: the table t, the row r, the column named col; 0 when the column
# or the row does not exist. The text cells carry the value as written (the raw-quote atom
# keeps the backticks off -- lm_compiler_tx_set holds the decoded bytes; see the define.value
# tables of the abi units: the key and the value are plain cells).
fn: lm_compiler_registry_cell (int: t; int: r; const: (char@: col)) const: (char@)
    int: ci 0
    int: at 0
    int@: nrow_cell (cast: (int@) (@ c.l2_tb_nrow))
    int@: ncol_cell (cast: (int@) (@ c.l2_tb_ncol))
    int@@: cell0_cell (cast: (int@@) (@ c.l2_tb_cell0))
    char@@@: tbx_name_cell (cast: (char@@@) (@ c.l2_tbx_name))
    c.LmP0Node@@@: tbx_arg_cell (cast: (c.LmP0Node@@@) (@ c.l2_tbx_arg))
    if: t < 0 || r >= nrow_cell[0]
        return: (cast: (const: char@) (0))
    ci := c.lm_compiler_table_col(t, col)
    if: ci < 0
        return: (cast: (const: char@) (0))
    at := cell0_cell[0][t] + r * ncol_cell[0] + ci
    if: tbx_name_cell[0][at] != 0
        return: (cast: (const: char@) (tbx_name_cell[0][at]))
    return: (cast: (const: char@) (c.lm_compiler_tx_data(tbx_arg_cell[0][at])))

fn: lm_compiler_registry_print_field (c.FILE@: f; const: (char@: cls); const: (char@: name); int: t_depth; int: t_const; int: t_arr; int@: bad) int
    # The field line in the twin's spelling: the depth stars before the colon, the const prefix,
    # the array head []: with the count after the name, the depth-1-in-array @(T).
    ...

# The layout receiver: struct blocks from layout.backend and the per-class field tables.
fn: lm_compiler_registry_print_layout (c.FILE@: f; int@: bad) int
    ...

# The fn receiver: fnptr lines from functionPointerType and the as-written fn: slices.
fn: lm_compiler_registry_print_fn (c.FILE@: f; char@: srcbuf; size_t: srclen; int@: bad) int
    ...

# The prototype receiver: the non-fnptr signature slices in a prototype block.
fn: lm_compiler_registry_print_prototype (c.FILE@: f; char@: srcbuf; size_t: srclen; int@: bad) int
    ...

# The alias receiver: type lines from alias.backend/alias.target.
fn: lm_compiler_registry_print_alias (c.FILE@: f; int@: bad) int
    ...

# The define receiver: plain define lines from the define.value table.
fn: lm_compiler_registry_print_defines (c.FILE@: f; int@: bad) int
    ...

fn: lm_compiler_emit_registry_unit (const: (char@: out_path); const: (char@: header_path)) int
    ...
'''

print('part-1 script drafted (the helpers need bodies - writing the full version next)')
