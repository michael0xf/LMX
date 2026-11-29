import io, re, sys

SRC = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\register_expression_slices_examples.lm2'
PART = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\part\register_examples_common.lm2'

text = io.open(SRC, encoding='utf-8', newline='').read()
lines = text.split('\n')

def block(name):
    fn_i = None
    for i, l in enumerate(lines):
        if l is not None and l.startswith('fn: ' + name + ' '):
            fn_i = i
            break
    assert fn_i is not None, name
    end_i = None
    for j in range(fn_i + 1, len(lines)):
        if lines[j] == 'end: ' + name:
            end_i = j
            break
    assert end_i is not None, name
    # also capture the comment lines immediately above fn
    start = fn_i
    k = fn_i - 1
    while k >= 0 and lines[k].startswith('#'):
        start = k
        k -= 1
    return start, end_i, lines[start:end_i + 1]

def take(name):
    s, e, body = block(name)
    # mark lines as consumed
    for i in range(s, e + 1):
        lines[i] = None
    return body

order = [
    'rs_b', 'rs_utf8_valid', 'rs_read_text', 'rs_last_rune', 'rs_rstrip_ws',
    'rs_normalized', 'rs_count_lf', 'rs_buf_put', 'rs_buf_str',
    'rs_csv_field', 'rs_csv_row', 'rs_mkdir_of', 'rs_prog_name',
    'rs_find_begin', 'rs_compare_or_write', 'rs_pre_is', 'rs_pre_match',
    'rs_help_print', 'rs_cli',
]
blocks = {}
for n in order:
    blocks[n] = take(n)

# --- transform rs_find_begin: marker parameter ---
fb = blocks['rs_find_begin']
fb2 = []
for l in fb:
    l = l.replace('fn: rs_find_begin (char@: text; size_t: n) size_t',
                  'fn: rs_find_begin (char@: text; size_t: n; char@: marker) size_t')
    l = l.replace('c.strlen("<!-- generated-source-blocks:start -->")', 'c.strlen(marker)')
    l = l.replace('c.memcmp(text + i, "<!-- generated-source-blocks:start -->", mark_len)',
                  'c.memcmp(text + i, marker, mark_len)')
    l = l.replace('# The first index of the begin marker, or (size_t) -1 when it is absent.',
                  '# The first index of the marker, or (size_t) -1 when it is absent.')
    fb2.append(l)
blocks['rs_find_begin'] = fb2

# --- transform rs_compare_or_write: prog parameter ---
cw = blocks['rs_compare_or_write']
cw2 = []
for l in cw:
    l = l.replace('fn: rs_compare_or_write (char@: path; char@: content; size_t: content_len; int: check_flag; char@@: changed; size_t@: changed_n; char@: rel) int',
                  'fn: rs_compare_or_write (char@: path; char@: content; size_t: content_len; int: check_flag; char@@: changed; size_t@: changed_n; char@: rel; char@: prog) int')
    if l == '    char@: prog rs_prog_name()':
        continue
    cw2.append(l)
blocks['rs_compare_or_write'] = cw2

# --- transform rs_help_print: description parameter ---
hp = blocks['rs_help_print']
hp2 = []
for l in hp:
    l = l.replace('fn: rs_help_print (char@: prog) int',
                  'fn: rs_help_print (char@: prog; char@: description) int')
    hp2.append(l)
blocks['rs_help_print'] = hp2

# --- transform rs_cli into rs_args_parse ---
cl = blocks['rs_cli']
assert cl[0].startswith('fn: rs_cli'), cl[0]
out = ['fn: rs_args_parse (int: argc; char@@: argv; char@: prog; char@: description; int@: check_flag; int@: exit_code) int']
skip_head = True
for l in cl[1:]:
    if skip_head:
        # drop everything up to and including the extras calloc guard variables
        if l.startswith('    int: i 1'):
            skip_head = False
            out.append(l)
            continue
        continue
    if l == 'end: rs_cli':
        out.append('end: rs_args_parse')
        continue
    t = l
    t = t.replace('if: extras = 0 || tools_dir = 0 || prog = 0',
                  'if: extras = 0 || prog = 0')
    t = t.replace('check_flag := 1', 'check_flag[0] := 1')
    m = re.match(r'^(\s+)return: rs_help_print\(prog\)$', t)
    if m:
        ind = m.group(1)
        out.append(ind + 'rs_help_print(prog, description)')
        out.append(ind + 'exit_code[0] := 0')
        out.append(ind + 'return: 1')
        continue
    m = re.match(r'^(\s+)return: 2$', t)
    if m:
        ind = m.group(1)
        out.append(ind + 'exit_code[0] := 2')
        out.append(ind + 'return: 1')
        continue
    t = t.replace('int: rc rs_run(tools_dir, check_flag)', 'return: 0')
    if t.strip() == 'return: rc':
        continue
    out.append(t)
blocks['rs_cli'] = out

# --- assemble the part file ---
header = [
    '# Shared infrastructure for the register_* example tools: strict UTF-8',
    '# reading with universal newlines, cohort normalization, the doc_examples',
    '# CSV writer, splitlines counting, isspace rstrip, the growing buffer,',
    '# compare-or-write, the begin-marker search and the argparse machine for',
    '# the single --check option (usage and errors name the given program).',
    '# No os: block, no main, no group texts; diagnostics are fixed by the',
    '# item 9 acceptance matrix.',
    '',
]
part_lines = list(header)
for n in order:
    part_lines.extend(blocks[n])
    part_lines.append('')
while part_lines and part_lines[-1] == '':
    part_lines.pop()
part_lines.append('')
io.open(PART, 'w', encoding='utf-8', newline='').write('\n'.join(part_lines))

# --- assemble item 9 v2 ---
rest = [l for l in lines if l is not None]
# fix rs_run call sites
rest2 = []
for l in rest:
    l = l.replace('begin_at := rs_find_begin(readme_raw, readme_len)',
                  'begin_at := rs_find_begin(readme_raw, readme_len, "<!-- generated-source-blocks:start -->")')
    l = l.replace('rs_compare_or_write(out_path2, codes[i], code_lens[i], check_flag, changed, @ changed_n, rel)',
                  'rs_compare_or_write(out_path2, codes[i], code_lens[i], check_flag, changed, @ changed_n, rel, prog)')
    l = l.replace('rs_compare_or_write(readme_path, rm_data, rm_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/README.md")',
                  'rs_compare_or_write(readme_path, rm_data, rm_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/README.md", prog)')
    l = l.replace('rs_compare_or_write(ix_path, ix_data, ix_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/index.tsv")',
                  'rs_compare_or_write(ix_path, ix_data, ix_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/index.tsv", prog)')
    l = l.replace('rs_compare_or_write(pl_path, pl_data, pl_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/places.tsv")',
                  'rs_compare_or_write(pl_path, pl_data, pl_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/places.tsv", prog)')
    l = l.replace('rs_compare_or_write(crm_path, crm, c.strlen(crm), check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/README.md")',
                  'rs_compare_or_write(crm_path, crm, c.strlen(crm), check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/README.md", prog)')
    l = l.replace('rs_compare_or_write(vj_path, js_data, js_len, check_flag, changed, @ changed_n, "spec/validation/expression_slices_examples_20261127.json")',
                  'rs_compare_or_write(vj_path, js_data, js_len, check_flag, changed, @ changed_n, "spec/validation/expression_slices_examples_20261127.json", prog)')
    rest2.append(l)

text2 = '\n'.join(rest2)
# insert the thin rs_cli wrapper just before the os: block
os_i = text2.index('\nos:\n')
wrapper = '''fn: rs_cli (int: argc; char@@: argv) int
    char@: full os_self()
    size_t: full_bytes 0U
    if: full = 0 && argc > 0
        if: os_path_resolve_nonstrict(argv[0], c.strlen(argv[0]), @ full, @ full_bytes) != 0
            full := 0
        ---
    ---
    if: full = 0
        c.fprintf(c.stderr, "Cannot resolve the executable path.\\n")
        return: 1
    ---
    char@: tools_dir os_path_dirname(full)
    char@: prog rs_prog_name()
    int: check_flag 0
    int: exit_code 0
    if: tools_dir = 0 || prog = 0
        return: 1
    ---
    if: rs_args_parse(argc, argv, prog, "Register the new examples in doc_examples format; never run an LMX parser.\\nThis is a standalone additive cohort because the supplied docs archive does\\nnot contain the project's root doc_examples directory. Its stable IDs and TSV\\ncolumns can be merged into that directory without inheriting historic PASS.", @ check_flag, @ exit_code) != 0
        return: exit_code
    ---
    return: rs_run(tools_dir, check_flag)
end: rs_cli'''
text2 = text2[:os_i] + '\n' + wrapper + text2[os_i:]
io.open(SRC, 'w', encoding='utf-8', newline='').write(text2)
print('part lines', len(part_lines), 'item9 lines', len(text2.split('\n')))
