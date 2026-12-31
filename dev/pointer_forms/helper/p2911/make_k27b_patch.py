# К27b patch builder v2 (helper, 5 Dec 2026, after coder's review):
# BUG 1 fixed: the win setter passes the NAME "L2_STAGE_ROOT" (os_native of the literal) and
# the VALUE (os_native of stage); os_native is called bare (same unit, like the neighbors).
# BUG 2 fixed: the diagnostics keep the node_file expression (the part the branch was read
# from, or the source) and fall back to it when the helper returns 0; a file_name local in
# lm_compiler_emit_unit's head.
# PLACEMENT fixed: no function is inserted between a comment and its function -- the setters
# go above the os_run comment blocks, the helper above the primitive_profile comment.
import io, difflib

NL = chr(10)

def load(p):
    return io.open(p, encoding='utf-8', newline='').read()

def diff(p, s, mod):
    dl = list(difflib.unified_diff(s.splitlines(keepends=True), mod.splitlines(keepends=True),
                                   fromfile='a/' + p, tofile='b/' + p, lineterm=''))
    return [l + NL if not l.endswith(NL) else l for l in dl]

out = []

# ---- file 1: the tool ----
T = r'dev/linux_bootstrap/sonnet/astra_port/tools/lmxtool_methods.lm2'
t = load(T)
edits = []

win_comment_first = '        # The process contract: exe (a path, no search) runs with argv[0 .. argc - 1] (argv[0] the name the' + NL
assert t.count(win_comment_first) == 1, ('win comment', t.count(win_comment_first))
win_setter = NL.join([
    '        # К27b (coder, 5 Dec 2026): the tool tells its children the stage root it was given.',
    '        # The frontend names units relative to it; the unit paths are built from the same',
    '        # text, so the prefix compare is form-independent. The value is harmless for every',
    '        # other child: gcc ignores L2_* variables, and a value that is not the stage never',
    '        # prefixes a unit path, so the frontend falls back to the path as given.',
    '        fn: os_env_set_stage (const: (char@: stage)) int',
    '            if: stage = 0',
    '                return: 0',
    '            return: (cast: (int) (c.SetEnvironmentVariableW(os_native("L2_STAGE_ROOT"), os_native(stage)) != 0))',
    '',
])
edits.append((win_comment_first, win_setter + win_comment_first))

posix_comment_first = '        # The process contract of the win branch, by fork and execv: the child joins a process group of its' + NL
assert t.count(posix_comment_first) == 1, ('posix comment', t.count(posix_comment_first))
posix_setter = NL.join([
    '        fn: os_env_set_stage (const: (char@: stage)) int',
    '            if: stage = 0',
    '                return: 0',
    '            return: c.setenv("L2_STAGE_ROOT", stage, 1)',
    '',
])
edits.append((posix_comment_first, posix_setter + posix_comment_first))

tm_anchor = (
    'fn: tool_main (char@@: args; int: n) int' + NL +
    '    char@: hex c.calloc(65U, 1U)' + NL +
    '    int: r 0' + NL +
    '    if: hex = 0' + NL +
    '        return: 2' + NL
)
assert t.count(tm_anchor) == 1, ('tool_main anchor', t.count(tm_anchor))
tm_new = tm_anchor + NL.join([
    '    # К27b: args[3] is the stage for every build command; a value that is not a stage',
    '    # never prefixes a unit path and changes nothing.',
    '    if: n >= 4',
    '        os_env_set_stage(args[3])',
    '    ---',
]) + NL
edits.append((tm_anchor, tm_new))

tmod = t
for old, new in edits:
    tmod = tmod.replace(old, new)
out.extend(diff(T, t, tmod))
io.open('tmp_k27b_tool.lm2', 'w', encoding='utf-8', newline='').write(tmod)

# ---- file 2: the frontend ----
F = r'dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2'
f = load(F)
fedits = []

fcomment_first = '# Project the existing source primitive table into generated data for the clean graph. Parsing, source-table' + NL
assert f.count(fcomment_first) == 1, ('frontend comment', f.count(fcomment_first))
FH = [
'# К27b (coder, 5 Dec 2026): the name of the unit WITHIN the stage. The tool sets',
'# L2_STAGE_ROOT for its children -- the stage text it was given; the unit paths are built',
'# from the same text, so a byte-wise prefix compare is form-independent on both hosts.',
'# The root names the unit: the remainder after the prefix, forward slashes, no leading',
'# "./". Unset, empty, or a path outside the root: 0 -- the callers fall back to the path as',
'# given (today\'s behavior; user programs keep their own names). The variable asks for no',
'# file and injects no fault, so it stays outside the --check-only list (:19409). No cell:',
'# getenv here is enough -- three calls per module.',
'fn: lm_compiler_unit_stage_rel (const: (char@: in_path)) char@',
'    const: (char@: root c.getenv("L2_STAGE_ROOT"))',
'    char@: out 0',
'    size_t: len_root 0U',
'    size_t: len_path 0U',
'    size_t: i 0U',
'    if: in_path = 0 || root = 0 || root[0] = 0',
'        return: (cast: (char@) (0))',
'    ---',
'    len_root := c.strlen(root)',
'    len_path := c.strlen(in_path)',
'    if: len_path <= len_root',
'        return: (cast: (char@) (0))',
'    ---',
'    if: c.memcmp((cast: (@: void) root), (cast: (@: void) in_path), len_root) != 0 || (in_path[len_root] != 47 && in_path[len_root] != 92)',
'        return: (cast: (char@) (0))',
'    ---',
'    out := (cast: (char@) c.lm_compiler_xmalloc(len_path - len_root))',
'    if: out = 0',
'        return: (cast: (char@) (0))',
'    ---',
'    i := 0U',
'    while: i < len_path - len_root - 1U',
'        out[i] := in_path[len_root + 1U + i]',
'        if: out[i] = 92',
'            out[i] := (cast: (char) 47)',
'        ---',
'        i := i + 1U',
'    ---',
'    out[len_path - len_root - 1U] := 0',
'    return: out',
'end: lm_compiler_unit_stage_rel',
'',
]
fedits.append((fcomment_first, NL.join(FH) + NL + fcomment_first))

old_decl = '    c.LmP0Structure@: unit 0' + NL
assert f.count(old_decl) == 1, ('decl', f.count(old_decl))
fedits.append((old_decl, old_decl + '    char@: unit_name 0' + NL))

old_hash = NL.join([
'    module_hash_a_cell[0] := 2166136261U',
'    module_hash_b_cell[0] := 5381U',
'    while: in_path[path_i] != 0',
'        module_hash_a_cell[0] := module_hash_a_cell[0] * 16777619U + (cast: (unsigned) (cast: (uchar) in_path[path_i]))',
'        module_hash_b_cell[0] := module_hash_b_cell[0] * 65599U + (cast: (unsigned) (cast: (uchar) in_path[path_i])) + 1U',
'        path_i := path_i + 1U',
]) + NL
assert f.count(old_hash) == 1, ('hash', f.count(old_hash))
new_hash = NL.join([
'    # К27b: the identifiers come from the unit\'s name WITHIN the stage, not from the',
'    # absolute argv path -- builds of one tree in different directories give equal products.',
'    unit_name := lm_compiler_unit_stage_rel(in_path)',
'    if: unit_name = 0',
'        unit_name := (cast: (char@) in_path)',
'    ---',
'    module_hash_a_cell[0] := 2166136261U',
'    module_hash_b_cell[0] := 5381U',
'    while: unit_name[path_i] != 0',
'        module_hash_a_cell[0] := module_hash_a_cell[0] * 16777619U + (cast: (unsigned) (cast: (uchar) unit_name[path_i]))',
'        module_hash_b_cell[0] := module_hash_b_cell[0] * 65599U + (cast: (unsigned) (cast: (uchar) unit_name[path_i])) + 1U',
'        path_i := path_i + 1U',
]) + NL
fedits.append((old_hash, new_hash))

old_decl2 = 'fn: lm_compiler_emit_unit (const: (char@: out_path)) int' + NL + '    int@: m_n_cell (cast: (int@) (@ c.l2_m_n))' + NL
assert f.count(old_decl2) == 1, ('emit_unit head', f.count(old_decl2))
fedits.append((old_decl2, 'fn: lm_compiler_emit_unit (const: (char@: out_path)) int' + NL + '    char@: file_name 0' + NL + '    int@: m_n_cell (cast: (int@) (@ c.l2_m_n))' + NL))

old_d1 = 'c.lm_compiler_emit_cstr_chars(c.lm_compiler_node_file(src_cell[0], ebr_at_cell[0][k])) != 0'
assert f.count(old_d1) == 2, ('diag', f.count(old_d1))
prelude = NL.join([
'        # К27b: the diagnostic names the part the branch was read from (or the source), as',
'        # before -- but relative to the stage root when the root prefixes it; the absolute',
'        # spelling stays the fallback when the root does not (checks, user programs).',
'        file_name := lm_compiler_unit_stage_rel(c.lm_compiler_node_file(src_cell[0], ebr_at_cell[0][k]))',
'        if: file_name = 0',
'            file_name := (cast: (char@) (c.lm_compiler_node_file(src_cell[0], ebr_at_cell[0][k])))',
'        ---',
]) + NL
first_if = '        if: c.fprintf(out_cell[0], "        l2_qual_status: lmx_qualify_tree_preflight_full('
assert f.count(first_if) == 1, ('first qual if', f.count(first_if))
fedits.append((first_if, prelude + first_if))
fedits.append((old_d1, 'c.lm_compiler_emit_cstr_chars(file_name) != 0'))

fmod = f
for old, new in fedits:
    fmod = fmod.replace(old, new)
out.extend(diff(F, f, fmod))
io.open('tmp_k27b_frontend.lm2', 'w', encoding='utf-8', newline='').write(fmod)

io.open(r'dev/pointer_forms/helper/p2911/k27b-stage-root.patch', 'w', encoding='utf-8', newline='').write(''.join(out))
print('patch written; hunks:', sum(1 for l in out if l.startswith('@@')))
