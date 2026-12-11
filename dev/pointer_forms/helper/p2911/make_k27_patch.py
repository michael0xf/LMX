# К27 patch builder v3 (helper, 5 Dec 2026): the unit identifier from a stage-relative path.
# Produces k27-unit-stage-name.patch against the working tree; NOTHING is applied to it.
import io, difflib

P = r'dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2'
OUT = r'dev/pointer_forms/helper/p2911/k27-unit-stage-name.patch'
NL = chr(10)
s = io.open(P, encoding='utf-8', newline='').read()
edits = []

# 1. include <unistd.h> on the existing include line
old_inc = 'include: "<stddef.h>" "<string.h>" "<stdlib.h>" "<stdio.h>"' + NL
assert s.count(old_inc) == 1, ('inc', s.count(old_inc))
edits.append((old_inc, 'include: "<stddef.h>" "<string.h>" "<stdlib.h>" "<stdio.h>" "<unistd.h>"' + NL))

# 2. the helper before lm_compiler_emit_primitive_profile
anchor = 'fn: lm_compiler_emit_primitive_profile (const: (char@: in_path); const: (char@: out_path); const: (c.LmP0Node@: root)) int'
assert s.count(anchor) == 1, ('anchor', s.count(anchor))
H = [
'# К27 (coder, 5 Dec 2026): the name of the unit WITHIN the stage -- the translation path',
'# relative to the working directory, the stage root the import resolution already uses (the',
'# pinned predef spellings resolve against it). Forward slashes, no leading "./"; a path',
'# outside the working directory stays unresolved -- the callers fall back to the path as',
'# given (user programs; their identifiers are outside the fixed point). The returned text',
'# is kept (the compiler process is short-lived): the module hash reads it at once and the',
'# two qualification diagnostics print it during the emission.',
'fn: lm_compiler_unit_stage_rel (const: (char@: in_path)) char@',
'    char@: cwd 0',
'    char@: grown 0',
'    char@: out 0',
'    size_t: capacity 64U',
'    size_t: len_path 0U',
'    size_t: len_cwd 0U',
'    size_t: i 0U',
'    if: in_path = 0',
'        return: (cast: (char@) (0))',
'    while: 1',
'        grown := (cast: (char@) c.realloc((cast: (@) cwd), capacity))',
'        if: grown = 0',
'            c.free((cast: (@) cwd))',
'            return: (cast: (char@) (0))',
'        ---',
'        cwd := grown',
'        if: c.getcwd(cwd, capacity) != 0',
'            len_cwd := c.strlen(cwd)',
'            len_path := c.strlen(in_path)',
'            if: len_cwd != 0U && len_path > len_cwd',
'                if: c.memcmp((cast: (@: void) cwd), (cast: (@: void) in_path), len_cwd) = 0 && (in_path[len_cwd] = 47 || in_path[len_cwd] = 92)',
'                    out := (cast: (char@) c.lm_compiler_xmalloc(len_path - len_cwd))',
'                    if: out != 0',
'                        i := 0U',
'                        while: i < len_path - len_cwd - 1U',
'                            out[i] := in_path[len_cwd + 1U + i]',
'                            if: out[i] = 92',
'                                out[i] := (cast: (char) 47)',
'                            ---',
'                            i := i + 1U',
'                        ---',
'                        out[len_path - len_cwd - 1U] := 0',
'                        c.free((cast: (@) cwd))',
'                        return: out',
'                    ---',
'                ---',
'            ---',
'            c.free((cast: (@) cwd))',
'            return: (cast: (char@) (0))',
'        ---',
'        if: capacity > ((cast: (size_t) c.INT_MAX) / 2U)',
'            c.free((cast: (@) cwd))',
'            return: (cast: (char@) (0))',
'        ---',
'        capacity := capacity * 2U',
'    ---',
'    return: (cast: (char@) (0))',
'end: lm_compiler_unit_stage_rel',
'',
]
edits.append((anchor, NL.join(H) + NL + NL + anchor))

# 3. translate_mode: declare unit_name
old_decl = '    c.LmP0Structure@: unit 0' + NL
assert s.count(old_decl) == 1, ('decl', s.count(old_decl))
edits.append((old_decl, old_decl + '    char@: unit_name 0' + NL))

# 4. the hash input
old_hash = NL.join([
'    module_hash_a_cell[0] := 2166136261U',
'    module_hash_b_cell[0] := 5381U',
'    while: in_path[path_i] != 0',
'        module_hash_a_cell[0] := module_hash_a_cell[0] * 16777619U + (cast: (unsigned) (cast: (uchar) in_path[path_i]))',
'        module_hash_b_cell[0] := module_hash_b_cell[0] * 65599U + (cast: (unsigned) (cast: (uchar) in_path[path_i])) + 1U',
'        path_i := path_i + 1U',
]) + NL
assert s.count(old_hash) == 1, ('hash', s.count(old_hash))
new_hash = NL.join([
'    # К22/3, К27: the identifiers come from the unit\'s name WITHIN the stage, not from the',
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
edits.append((old_hash, new_hash))

# 5. the two qualification diagnostics
old_d1 = 'c.lm_compiler_emit_cstr_chars(c.lm_compiler_node_file(src_cell[0], ebr_at_cell[0][k])) != 0'
assert s.count(old_d1) == 2, ('diag', s.count(old_d1))
new_d1 = 'c.lm_compiler_emit_cstr_chars(lm_compiler_unit_stage_rel(src_cell[0])) != 0'
edits.append((old_d1, new_d1))

mod = s
for old, new in edits:
    assert mod.count(old) == 1 or (old == old_d1 and mod.count(old) == 2), (old[:50], mod.count(old))
    mod = mod.replace(old, new)

dl = list(difflib.unified_diff(s.splitlines(keepends=True), mod.splitlines(keepends=True),
                               fromfile='a/' + P, tofile='b/' + P, lineterm=''))
dl = [l + NL if not l.endswith(NL) else l for l in dl]
io.open(OUT, 'w', encoding='utf-8', newline='').write(''.join(dl))
print('patch written:', OUT, ' hunks:', sum(1 for l in dl if l.startswith('@@')))
