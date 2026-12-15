"""Build the single clean static_check.lm2 from the assembled round-2 source.

Behaviour is not changed: the functions are reordered (callees before callers, platform block last),
five functions with no call site are removed, stale comments are removed or moved to their own function,
and the bounds check in names_check is placed before memcmp.
"""
import re
import sys
from collections import Counter
from pathlib import Path

SRC = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p02/app/static_check.lm2')
DST = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p02/app/static_check.lm2')
assert str(SRC) and SRC.name == 'static_check.lm2'
assert str(DST) and DST.name == 'static_check.lm2'

ORDER = [
    # text and vectors
    'vpush_char', 'byte_at', 'str_at', 'num_text', 'msg_line', 'repr_chars',
    # byte classes
    're_word', 're_alpha', 're_letter', 'lower_byte',
    # names and sorted sets
    'name_less', 'sort_names', 'add_unique', 'uniq_sorted',
    # one source: read and mask
    'read_source', 'mask_code',
    # lines and whitespace as Python str methods
    'cp_len', 'ws_at', 'ws_before', 'ws_skip', 'cp_count', 'line_end', 'strip_span',
    'next_code_line', 'term_word', 'terminal_span',
    # line checks, delimiters, synchronized
    'lint_lines', 'stack_check', 'has_sync',
    # definitions and first path steps
    'def_find', 'def_put', 'fld_has', 'root_token_len', 'child_span', 'defs_scan', 'names_check',
    # files, links, manifest
    'name_ends', 'walk_files', 'hex_value', 'scheme_char', 'unquote_text', 'join_link',
    'check_links', 'json_text', 'file_matches_sha',
    # output
    'json_out', 'emit_hashes', 'emit_errors', 'emit_report', 'emit_summary',
    'parts_less', 'sort_paths', 'gen_stamp', 'list_sources',
    # the check and its command line
    'static_run', 'static_cli',
]
DEAD = {'py_space', 're_space', 'name_order', 'msg_file', 'owner_ok'}

text = SRC.read_text(encoding='utf-8')
lines = text.split('\n')
print('original first 8 lines:')
for l in lines[:8]:
    print('   |' + l[:110])

os_idx = next(i for i, l in enumerate(lines) if l == 'os:')
head = lines[:os_idx]
os_lines = lines[os_idx:]

units = {}
prelude = []
pending = []
i = 0
while i < len(head):
    l = head[i]
    m = re.match(r'^fn: (\w+) ', l)
    if m:
        name = m.group(1)
        j = i
        while head[j] != 'end: ' + name:
            j += 1
        assert name not in units, name
        units[name] = {'pre': pending, 'body': head[i:j + 1]}
        pending = []
        i = j + 1
        continue
    if l.startswith('#'):
        pending.append(l)
    elif l.strip() == '':
        pass
    elif not units and not pending:
        prelude.append(l)                 # include: directive at the top of the file
    else:
        raise SystemExit(f'unexpected top-level line {i + 1}: {l[:80]}')
    i += 1
assert pending == [], pending
assert prelude, 'the include: directive is expected at the top'
print('top-level functions parsed:', len(units))


def take(fname, prefix):
    pre = units[fname]['pre']
    idx = [k for k, l in enumerate(pre) if l.startswith(prefix)]
    assert len(idx) == 1, (fname, prefix, idx)
    return pre.pop(idx[0])


# comments that describe another function, or that are stale: moved or removed
units['re_word']['pre'].append(take('byte_at', '# ---- byte classes'))   # section marker of the byte-class group
take('stack_check', '# ---- Python str.lstrip')                 # strip_span / terminal_span / next_code_line (removed earlier)
take('stack_check', '# Python: terminal(s) =')
take('stack_check', '# Python next(')
take('stack_check', '# ---- line checks of the first loop')    # lint_lines marker
take('def_put', '# re.match(r"^((?:Map|P0Mix)')                  # duplicate of root_token_len's comment
take('def_put', '# re.match(r"^    (?:[^\\s:]+')                # duplicate of child_span's comment
take('walk_files', '# Second loop of the Python script')       # belongs to names_check (has its own comment)
take('join_link', '# urllib.parse.unquote for the bytes')      # belongs to unquote_text (has its own comment)
take('static_cli', '# ---- report ----')
take('static_cli', '# UTC timestamp in the format of datetime.isoformat(); the fraction is zero')
take('name_ends', '# ---- replacement definitions (round 2)')
units['has_sync']['pre'].append(take('def_find', r'# re.search(r"\bsynchronized'))
units['defs_scan']['pre'].append(take('fld_has', '# Lines of the masked code'))
units['static_run']['pre'].append(take('static_cli', '# ---- the whole check ----'))

for name in DEAD:
    assert name in units, name
    del units[name]

all_names = set(units) | set()
assert set(ORDER) == all_names, (sorted(set(ORDER) - all_names), sorted(all_names - set(ORDER)))
assert len(ORDER) == len(set(ORDER))

result = list(prelude)
if prelude:
    result.append('')
for k, name in enumerate(ORDER):
    if k:
        result.append('')
    result.extend(units[name]['pre'])
    result.extend(units[name]['body'])
result.append('')
result.extend(os_lines)
out = '\n'.join(result)

# names_check: the bounds test comes before memcmp (same test, same result)
pat = re.compile(r'&& c\.memcmp\(code \+ p, "(Map|P0Mix)", (\d)U\) = 0 && p \+ (\d)U <= n')
out, subs = pat.subn(lambda m: f'&& p + {m.group(3)}U <= n && c.memcmp(code + p, "{m.group(1)}", {m.group(2)}U) = 0', out)
assert subs == 4, subs

if not out.endswith('\n'):
    out += '\n'
DST.write_text(out, encoding='utf-8', newline='\n')

names = re.findall(r'^fn: (\w+) ', out, re.M)
print('written', DST, 'lines', out.count('\n'), 'functions', len(names),
      'duplicates', [n for n, c in Counter(names).items() if c > 1])
print('memcmp bounds swaps', subs)
