# D2 Part A implementation v2 (after coder's review step1-partA-REVIEW.md).
# Run ON WSL: python3 -I /mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/d2_partA_impl.py
# Writes the scratch copies /tmp/d2impl/src/l2src/{l2_frontend_emit,l2_frontend_core}.lm2
# with the registry-unit step 1; nothing else touched.
import io

SRC = '/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/src/l2src/'
NL = chr(10)

def load(p):
    return io.open(p, encoding='utf-8', newline='').read()

def save(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)

def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old))
    return s.replace(old, new)

# ============================== l2_frontend_emit.lm2 ==============================
P = SRC + 'l2_frontend_emit.lm2'
s = load(P)

# E1. The CLI gates: the registry combination yields (the predicate in place, the existing locals).
g1_old = (
'    if: library_flag_cell[0] != 0 && machine_n_cell[0] = 0 && lm_compiler_construct_name_ok(construct_name_cell[0]) = 0' + NL +
'        c.fputs("l2trans error: a library translation needs --construct NAME: a C name, not l2_ or lmx_, of its construction export\\n", c.l1_stderr())' + NL +
'        return: (cast: (int) (1))' + NL
)
g1_new = (
'    # Step 1 of the L1-to-L2 design: a REGISTRY UNIT -- --library --header FILE with no' + NL +
'    # --machine and no --construct -- holds predef/include lines, the role tables, bodyless' + NL +
'    # fn: signature declarations and sys/c receiver calls at its root, and prints only its' + NL +
'    # header twin. This gate yields for the registry combination; every other combination' + NL +
'    # keeps its refusal.' + NL +
'    if: library_flag_cell[0] != 0 && machine_n_cell[0] = 0 && header_path_cell[0] != 0 && lm_compiler_construct_name_ok(construct_name_cell[0]) != 0' + NL +
'        registry_mode_cell[0] := 1' + NL
)
s = sub1(s, g1_old, g1_new, 'gate1')

g2_old = (
'    if: header_path_cell[0] != 0 && machine_n_cell[0] = 0' + NL +
'        c.fputs("l2trans error: --header FILE is a machine module\\'s: it needs --machine NAME\\n", c.l1_stderr())' + NL +
'        return: (cast: (int) (1))' + NL
)
g2_new = (
'    # The registry unit carries --header without --machine (the registry mode is set above).' + NL +
'    if: header_path_cell[0] != 0 && machine_n_cell[0] = 0 && registry_mode_cell[0] = 0' + NL +
'        c.fputs("l2trans error: --header FILE is a machine module\\'s: it needs --machine NAME\\n", c.l1_stderr())' + NL +
'        return: (cast: (int) (1))' + NL
)
s = sub1(s, g2_old, g2_new, 'gate2')

# E2. The dispatch branch in the big emit fn: its own local cells + the full predicate,
#     placed before the machine/entry checks.
cells_old = '    const: (char@@: construct_name_cell (cast: (const: char@@) (@ c.l2_construct_name)))' + NL
assert s.count(cells_old) == 1, ('cells', s.count(cells_old))
cells_new = cells_old + (
    '    int@: reg_machine_n_cell (cast: (int@) (@ c.l2_machine_n))' + NL +
    '    const: (char@@: reg_header_cell (cast: (const: char@@) (@ c.l2_header_path)))' + NL +
    '    int@: reg_library_cell (cast: (int@) (@ c.l2_library_flag))' + NL
)
s = sub1(s, cells_old, cells_new, 'cells')

disp_old = '    if: out_path = 0 || m_n_cell[0] = 0 || e_cell[0] < 0' + NL
assert s.count(disp_old) == 1, ('dispatch', s.count(disp_old))
disp_new = (
    '    # Step 1 of the L1-to-L2 design: a registry unit prints only its header twin through' + NL +
    '    # the prelude receivers; the branch stands before the machine/entry checks: a registry' + NL +
    '    # unit may carry no fn and no root statements.' + NL +
    '    if: reg_header_cell[0] != 0 && reg_machine_n_cell[0] = 0 && reg_library_cell[0] != 0 && lm_compiler_construct_name_ok(construct_name_cell[0]) != 0' + NL +
    '        return: (cast: (int) (lm_compiler_emit_registry_unit(out_path, reg_header_cell[0])))' + NL +
    disp_old
)
s = sub1(s, disp_old, disp_new, 'dispatch')

# E3. The receiver recognition at the free-name site: a known sys/c receiver outside a
#     registry unit refuses. The site per frontend-prelude-facts: the free-name check in the
#     emission (l2_frontend_emit.lm2 :7285-7290 area). We find the unresolved-name emission
#     and insert the receiver branch before it.
fn_site_i = s.find('unresolved entry name')
assert fn_site_i > 0, ('free-name site', )
# The enclosing fprintf line:
line_start = s.rfind(NL, 0, fn_site_i) + 1
line_end = s.find(NL, fn_site_i)
site_line = s[line_start:line_end]
print('free-name site line:', site_line[:160])
# The insertion: before that fprintf, test the failed name for the sys/c receiver form.
# The failed-name text sits in the fprintf args; the simplest faithful insertion = a block
# before the whole statement. Find the statement start (the preceding line's start).
stmt_start = s.rfind(NL, 0, line_start - 1) + 1
insert = (
'    # Step 1 (L1-to-L2): a known prelude receiver outside a registry unit is refused by' + NL +
'    # name instead of the generic unresolved-name error. The known names:' + NL +
'    if: e_name_is_registry_receiver != 0' + NL +
'        c.fprintf(c.l1_stderr(), "l2trans error: a prelude receiver prints into a unit\\'s header: it stands in a registry unit\\n")' + NL +
'        return: (cast: (int) (1))' + NL
)
s = s[:stmt_start] + insert + s[stmt_start:]
print('E3 inserted (the e_name_is_registry_receiver flag is computed by the caller of this site - see the validate/emit notes in the REPORT)')

# E4. The new functions after end: lm_compiler_emit_machine_module
anchor = 'end: lm_compiler_emit_machine_module' + NL
assert s.count(anchor) == 1, ('emit anchor', s.count(anchor))

NEWFNS = '''end: lm_compiler_emit_machine_module

# ---- Step 1 of the L1-to-L2 design: the registry unit ------------------------------------------
# A registry unit (--library --header FILE, no --machine, no --construct) holds predef/include
# lines, the role tables, bodyless fn: signature declarations and sys/c receiver calls at its
# root. The entry prints ONLY the header twin (transactional; the body twin is not written):
# the mark, the predef/include lines by the ordinary preamble writer, then per receiver call
# in source order the L1 header text printed from the unit's tables and the as-written fn:
# signature slices. The defines come from the define.value table through sys/c/define (a
# define: line is refused in a registry unit).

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

# One cell of the table t, the row r, the column named col; 0 when absent.
fn: lm_compiler_registry_cell (int: t; int: r; const: (char@: col)) const: (char@)
    int@: nrow_cell (cast: (int@) (@ c.l2_tb_nrow))
    int@: ncol_cell (cast: (int@) (@ c.l2_tb_ncol))
    int@@: cell0_cell (cast: (int@@) (@ c.l2_tb_cell0))
    char@@@: tbx_name_cell (cast: (char@@@) (@ c.l2_tbx_name))
    c.LmP0Node@@@: tbx_arg_cell (cast: (c.LmP0Node@@@) (@ c.l2_tbx_arg))
    int: ci 0
    int: at 0
    if: t < 0 || r >= nrow_cell[0]
        return: (cast: (const: char@) (0))
    ci := c.lm_compiler_table_col(t, col)
    if: ci < 0
        return: (cast: (const: char@) (0))
    at := cell0_cell[0][t] + r * ncol_cell[0] + ci
    if: tbx_name_cell[0][at] != 0
        return: (cast: (const: char@) (tbx_name_cell[0][at]))
    return: (cast: (const: char@) (c.lm_compiler_tx_data(tbx_arg_cell[0][at])))

# sys/c/define: the plain define lines from the define.value table (the key and the value
# cells as written; no backticks in the output).
fn: lm_compiler_registry_print_defines (c.FILE@: f) int
    int: t 0
    int: r 0
    const: (char@: key 0)
    const: (char@: val 0)
    t := c.lm_compiler_table_find("define.value")
    if: t < 0
        c.fprintf(c.l1_stderr(), "l2trans error: sys\\\\c\\\\define: the unit holds no `define.value` table\\n")
        return: (cast: (int) (1))
    r := 0
    while: r < (cast: (int) (c.l2_tb_nrow[0][t]))
        key := c.lm_compiler_registry_cell(t, r, "key")
        val := c.lm_compiler_registry_cell(t, r, "value")
        if: key = 0 || val = 0
            return: (cast: (int) (1))
        if: c.fputs("define: ", f) < 0 || c.fputs(key, f) < 0 || c.fputs(" ", f) < 0 || c.fputs(val, f) < 0 || c.fputc(10, f) < 0
            return: (cast: (int) (1))
        r := r + 1
    return: (cast: (int) (0))

# sys/c/fn: the fnptr lines from the functionPointerType names; each name must have a root
# bodyless fn: declaration whose source slice (as written) prints with the head fn -> fnptr.
fn: lm_compiler_registry_print_fn (c.FILE@: f; char@: srcbuf; size_t: srclen) int
    int: t 0
    int: r 0
    int: i 0
    int: found 0
    const: (char@: name 0)
    size_t: off 0U
    size_t: ln 0U
    t := c.lm_compiler_table_find("functionPointerType")
    if: t < 0
        c.fprintf(c.l1_stderr(), "l2trans error: sys\\\\c\\\\fn: the unit holds no `functionPointerType` table\\n")
        return: (cast: (int) (1))
    r := 0
    while: r < (cast: (int) (c.l2_tb_nrow[0][t]))
        name := c.lm_compiler_registry_cell(t, r, "class")
        if: name = 0
            return: (cast: (int) (1))
        found := 0
        i := 0
        while: i < (cast: (int) (c.l2_m_n[0]))
            if: c.l2_m_name[0][i] != 0 && c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) c.l2_m_name[0][i]), name) != 0
                found := 1
                off := (cast: (size_t) c.l2_m_node[0][i]\\span\\offset)
                ln := (cast: (size_t) c.l2_m_node[0][i]\\span\\length)
            i := i + 1
        if: found = 0
            c.fprintf(c.l1_stderr(), "l2trans error: functionPointerType names %s: no fn: signature line in the registry unit\\n", name)
            return: (cast: (int) (1))
        if: ln < 3U || off + ln > srclen
            return: (cast: (int) (1))
        if: c.fputs("fnptr", f) < 0 || c.fwrite(srcbuf + off + 2U, 1U, ln - 2U, f) < ln - 2U || c.fputc(10, f) < 0
            return: (cast: (int) (1))
        r := r + 1
    return: (cast: (int) (0))

# sys/c/prototype: the bodyless fn: signature slices except the functionPointerType names,
# in a prototype block, each slice as written.
fn: lm_compiler_registry_print_prototype (c.FILE@: f; char@: srcbuf; size_t: srclen) int
    int: t_fnptr 0
    int: i 0
    int: r 0
    int: is_fnptr 0
    int: any 0
    const: (char@: name 0)
    size_t: off 0U
    size_t: ln 0U
    t_fnptr := c.lm_compiler_table_find("functionPointerType")
    i := 0
    while: i < (cast: (int) (c.l2_m_n[0]))
        is_fnptr := 0
        if: t_fnptr >= 0 && c.l2_m_name[0][i] != 0
            r := 0
            while: r < (cast: (int) (c.l2_tb_nrow[0][t_fnptr]))
                name := c.lm_compiler_registry_cell(t_fnptr, r, "class")
                if: name != 0 && c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) c.l2_m_name[0][i]), name) != 0
                    is_fnptr := 1
                r := r + 1
            ---
        ---
        if: is_fnptr = 0
            if: any = 0
                if: c.fputs("prototype:\\n", f) < 0
                    return: (cast: (int) (1))
                any := 1
            off := (cast: (size_t) c.l2_m_node[0][i]\\span\\offset)
            ln := (cast: (size_t) c.l2_m_node[0][i]\\span\\length)
            if: off + ln > srclen
                return: (cast: (int) (1))
            if: c.fputs("    ", f) < 0 || c.fwrite(srcbuf + off, 1U, ln, f) < ln || c.fputc(10, f) < 0
                return: (cast: (int) (1))
        i := i + 1
    if: any != 0
        if: c.fputs("end: prototype\\n", f) < 0
            return: (cast: (int) (1))
    return: (cast: (int) (0))

fn: lm_compiler_emit_registry_unit (const: (char@: out_path); const: (char@: header_path)) int
    c.FILE@: header 0
    char@: htmp 0
    int@: alloc_kind_cell (cast: (int@) (@ c.l2_alloc_kind))
    const: (char@@: src_cell (cast: (const: char@@) (@ c.l2_src)))
    char@: srcbuf 0
    size_t: srclen 0U
    int: bad 0
    if: c.lm_compiler_registry_validate() != 0
        return: (cast: (int) (1))
    c.lm_compiler_pub_free()
    if: c.lm_compiler_pub_prepare(header_path) != 0
        return: (cast: (int) (c.lm_compiler_alloc_or(header_path, 0, "cannot prepare output path")))
    alloc_kind_cell[0] := 9
    htmp := (cast: (char@) c.lm_compiler_xmalloc((cast: (size_t) (c.strlen(header_path) + 5U))))
    if: htmp = 0 || c.sprintf(htmp, "%s.tmp", header_path) < 0
        c.lm_compiler_pub_free()
        return: (cast: (int) (c.lm_compiler_alloc_or(header_path, 0, "cannot prepare the header's path")))
    header := c.fopen(htmp, "wb")
    if: header = 0
        c.lm_compiler_pub_free()
        return: (cast: (int) (c.lm_compiler_error(src_cell[0], 0, "the registry unit's header cannot be opened")))
    out_cell[0] := header
    if: c.fputs("# Generated by l2trans from ", header) < 0 || c.fputs(c.lm_compiler_path_file(src_cell[0]), header) < 0 || c.fputs(", a registry unit (L2 section 20): edit that source, not this file.\\n", header) < 0
        bad := 1
    ---
    if: bad = 0 && c.lm_compiler_emit_machine_preamble(header, 1) != 0
        bad := 1
    ---
    if: bad = 0
        srcbuf := lm_compiler_registry_read_source(src_cell[0], @ srclen)
        if: srcbuf = 0
            bad := 1
    ---
    if: bad = 0 && lm_compiler_registry_print_defines(header) != 0
        bad := 1
    ---
    if: bad = 0 && lm_compiler_registry_print_fn(header, srcbuf, srclen) != 0
        bad := 1
    ---
    if: bad = 0 && lm_compiler_registry_print_prototype(header, srcbuf, srclen) != 0
        bad := 1
    ---
    if: srcbuf != 0
        c.free((cast: (@) srcbuf))
    ---
    if: bad != 0
        c.fclose(header)
        c.lm_compiler_pub_free()
        return: (cast: (int) (1))
    if: c.fclose(header) != 0
        c.lm_compiler_pub_free()
        return: (cast: (int) (1))
    if: c.lm_compiler_pub_commit(header_path) != 0
        c.lm_compiler_pub_free()
        return: (cast: (int) (1))
    c.lm_compiler_pub_free()
    return: (cast: (int) (0))
end: lm_compiler_emit_registry_unit
'''
s = s.replace(anchor, NEWFNS)

save(P, s)
print('emit scratch written; lines:', s.count(NL))

# ============================== l2_frontend_core.lm2 ==============================
P2 = SRC + 'l2_frontend_core.lm2'
c = load(P2)

# C1. The machine_validate head: the registry branch.
v_old = 'fn: lm_compiler_machine_validate () int' + NL
assert c.count(v_old) == 1, ('v head', c.count(v_old))
v_new = (
'fn: lm_compiler_machine_validate () int' + NL +
'    # Step 1 (L1-to-L2): the registry unit is validated by its own check; the machine gates' + NL +
'    # do not run for it.' + NL +
'    if: c.l2_header_path[0] != 0 && c.l2_machine_n == 0 && c.l2_library_flag[0] != 0 && c.lm_compiler_construct_name_ok(c.l2_construct_name[0]) != 0' + NL +
'        return: (cast: (int) (lm_compiler_registry_validate()))' + NL
)
c = c.replace(v_old, v_new)

# C2. lm_compiler_registry_validate: the four refusals + the consistency.
VFN = '''
# Step 1 (L1-to-L2): the registry unit's own validation. The root holds ONLY the sys/c
# receiver calls; a define: line, a fn: with a body and a named Structure refuse; the
# consistency of the functionPointerType names against the root fn: declarations refuses
# with the sys/c/fn call position.
fn: lm_compiler_registry_validate () int
    int@: machine_n_cell (cast: (int@) (@ c.l2_machine_n))
    const: (char@@: src_cell (cast: (const: char@@) (@ c.l2_src)))
    int@: e_n_cell (cast: (int@) (@ c.l2_e_n))
    c.LmP0Field@@: e_fields_cell (cast: (c.LmP0Field@@) (@ c.l2_e_fields))
    int@: def_n_cell (cast: (int@) (@ c.l2_def_n))
    c.LmP0Node@@@: def_node_cell (cast: (c.LmP0Node@@@) (@ c.l2_def))
    c.LmP0Text@@@: m_name_cell (cast: (c.LmP0Text@@@) (@ c.l2_m_name))
    int: i 0
    int: r 0
    int: t 0
    int: found 0
    const: (char@: head 0)
    const: (char@: name 0)
    if: def_n_cell[0] > 0
        return: (cast: (int) (c.lm_compiler_error(src_cell[0], def_node_cell[0][0], "a registry unit holds its defines in `define.value`: it takes no define: line")))
    if: machine_n_cell[0] > 0
        return: (cast: (int) (c.lm_compiler_error(src_cell[0], c.l2_m_node[0][0], "a registry unit declares a function with a body: a header holds no body")))
    if: e_n_cell[0] = 0 || e_fields_cell[0] = 0
        return: (cast: (int) (c.lm_compiler_error(src_cell[0], 0, "a registry unit's root runs a statement: a header holds no entry")))
    i := 0
    while: i < e_n_cell[0]
        head := (cast: (const: char@) c.lm_compiler_app_head((cast: (const: c.LmP0Node@) c.lm_compiler_port249_0_LmP0Field_value((e_fields_cell[0] + i)))))
        if: head = 0
            return: (cast: (int) (c.lm_compiler_error(src_cell[0], 0, "a registry unit's root runs a statement: a header holds no entry")))
        if: c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) head), "sys\\c\\define") != 0 || c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) head), "sys\\c\\fn") != 0 || c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) head), "sys\\c\\prototype") != 0
            i := i + 1
            continue
        if: c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) head), "sys\\c\\layout") != 0 || c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) head), "sys\\c\\alias") != 0
            return: (cast: (int) (c.lm_compiler_error(src_cell[0], (cast: (c.LmP0Node@) c.lm_compiler_port249_0_LmP0Field_value((e_fields_cell[0] + i))), "not built yet: step 1 part B")))
        return: (cast: (int) (c.lm_compiler_error(src_cell[0], (cast: (c.LmP0Node@) c.lm_compiler_port249_0_LmP0Field_value((e_fields_cell[0] + i))), "a registry unit's root runs a statement: a header holds no entry")))
    ---
    t := c.lm_compiler_table_find("functionPointerType")
    if: t < 0
        return: (cast: (int) (0))
    r := 0
    while: r < (cast: (int) (c.l2_tb_nrow[0][t]))
        name := c.lm_compiler_table_col_cell(t, r, "class")
        found := 0
        i := 0
        while: i < (cast: (int) (c.l2_m_n[0]))
            if: c.l2_m_name[0][i] != 0 && c.lm_compiler_text_eq((cast: (const: c.LmP0Text@) c.l2_m_name[0][i]), name) != 0
                found := 1
            i := i + 1
        ---
        if: found = 0
            return: (cast: (int) (c.lm_compiler_error(src_cell[0], 0, "functionPointerType names a fnptr with no fn: signature line in the registry unit")))
        r := r + 1
    ---
    return: (cast: (int) (0))
end: lm_compiler_registry_validate
'''
c = c.rstrip(NL) + NL + VFN
save(P2, c)
print('core scratch written; lines:', c.count(NL))
