import re
from collections import Counter
from pathlib import Path

REPLACED = ['strip_span', 'term_word', 'terminal_span', 'next_code_line', 'lint_lines', 'has_sync',
            'root_token_len', 'child_span', 'defs_scan', 'names_check', 'name_ends', 'unquote_text',
            'check_links', 'emit_hashes', 'emit_errors', 'emit_report', 'emit_summary', 'gen_stamp',
            'list_sources', 'static_run']


def remove_defs(text, names):
    lines = text.split('\n')
    out = []
    i = 0
    while i < len(lines):
        m = re.match(r'^fn: (\w+) ', lines[i])
        if m and m.group(1) in names:
            j = i
            while not lines[j].startswith('end: ' + m.group(1)):
                j += 1
            i = j + 1
            continue
        out.append(lines[i])
        i += 1
    return '\n'.join(out)


core2 = remove_defs((Path(__file__).resolve().parent / 'sc_core.lm2').read_text(encoding='utf-8'), REPLACED)
tail2 = remove_defs((Path(__file__).resolve().parent / 'sc_tail.lm2').read_text(encoding='utf-8'), REPLACED)
v2 = (Path(__file__).resolve().parent / 'sc_v2.lm2').read_text(encoding='utf-8')
v3 = (Path(__file__).resolve().parent / 'sc_v3.lm2').read_text(encoding='utf-8')
os_block = (Path(__file__).resolve().parent / 'os_block_static.lm2').read_text(encoding='utf-8')
win_anchor = '        fn: main (int: ansi_count; char@@: ansi_args) int\n'
def_anchor = '        fn: main (int: argc; char@@: argv) int\n'
if 'fn: os_filetime' not in os_block:
    assert os_block.count(win_anchor) == 1 and os_block.count(def_anchor) == 1
    os_block = (os_block
                .replace(win_anchor, (Path(__file__).resolve().parent / 'os_filetime_win.txt').read_text(encoding='utf-8') + win_anchor)
                .replace(def_anchor, (Path(__file__).resolve().parent / 'os_filetime_def.txt').read_text(encoding='utf-8') + def_anchor))
full = core2 + '\n' + tail2 + '\n' + v2 + '\n' + v3 + '\n' + os_block
Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p02/app/static_check.lm2').write_text(full, encoding='utf-8', newline='\n')
names = re.findall(r'^fn: (\w+) ', full, re.M)
print('functions', len(names), 'duplicates', [n for n, c in Counter(names).items() if c > 1])
