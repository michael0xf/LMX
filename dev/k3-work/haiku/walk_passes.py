# dev/k3-work/haiku/walk_passes.py (haiku, 22 December 2026): the four tables of fable_pc's reading task on the walk and its
# callers, read only. It parses the LMX layout by indentation (a named line `name:` opens a group, a method or a block; the
# lines under it, indented further, are its body), then writes WALK-PASSES-20261222.md beside it.
#   python -I -B walk_passes.py
# Limits, stated in the output too: the loop classification (what it walks, what it gives, the mark B) is read from the
# loop's text (its condition, the targets of := in its body, the names it calls); the repeat chains (table 4) are matched
# by the text of the argument in the same position of the call, not by a data-flow analysis.
import io
import os
import re

KERNEL = 'C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel'
FILES = ['walk.lm2', 'walk_text.lm2', 'unit.lm2', 'unit_text.lm2', 'unit_check.lm2', 'unit_declarations.lm2', 'translator.lm2']
OUT = 'C:/Nyasha_Planet/LMX/dev/k3-work/haiku/WALK-PASSES-20261222.md'
NAMED = re.compile(r'^(\s*)([A-Za-z_][A-Za-z_0-9]*):\s*$')
CTRL = re.compile(r'^(\s*)(while|if|until|else):\s*(.*)$')
CALL = re.compile(r'((?:[A-Za-z_][A-Za-z_0-9]*\\)+[A-Za-z_][A-Za-z_0-9]*)\(')
TARGETS = [('Printer\\arena_place\\field', 'Printer\\arena_place\\field('),
           ('Names\\arena_slot\\lookup', 'Names\\arena_slot\\lookup('),
           ('Builder\\arena_place_declared_to_ref_lmx\\head', 'Builder\\arena_place_declared_to_ref_lmx\\head('),
           ('Records\\value\\type_of', 'Records\\value\\type_of('),
           ('Types\\value_to_ref_lmx\\family', 'Types\\value_to_ref_lmx\\family(')]
NAMED_METHODS = ['disabled', 'callable', 'headed', 'occurrence', 'be', 'exposed', 'aliased']
ENTRIES = ['state_entry_text_to_int', 'state_slot_indent_text_to_int', 'state_holder_text_to_int',
           'state_holder_up_text_to_int', 'state_to_int']
BODY_WORD = re.compile(r'block|body|code|data|stmt|statement')


def load(name):
    raw = io.open(os.path.join(KERNEL, name), encoding='utf-8', errors='replace').read().split('\n')
    nodes = []
    for i, line in enumerate(raw, 1):
        s = line.rstrip()
        if not s.strip() or s.lstrip().startswith('#'):
            continue
        ind = len(s) - len(s.lstrip(' '))
        m = NAMED.match(s)
        if m:
            nodes.append({'line': i, 'indent': ind, 'kind': 'named', 'name': m.group(2), 'text': s.strip()}); continue
        m = CTRL.match(s)
        if m:
            nodes.append({'line': i, 'indent': ind, 'kind': 'ctrl', 'name': m.group(2), 'cond': m.group(3).strip(), 'text': s.strip()}); continue
        nodes.append({'line': i, 'indent': ind, 'kind': 'stmt', 'name': '', 'text': s.strip()})
    stack = []
    for idx, n in enumerate(nodes):
        while stack and nodes[stack[-1]]['indent'] >= n['indent']:
            stack.pop()
        n['parent'] = stack[-1] if stack else None
        n['anc'] = ([] if n['parent'] is None else nodes[n['parent']]['anc'] + [n['parent']])
        n['index'] = idx
        stack.append(idx)
    return {'file': name, 'raw': raw, 'nodes': nodes}


def body_of(nodes, idx):
    return [m for m in nodes if idx in m['anc']]


def group_method(nodes, n):
    """the top named group, the named child of it (the method), and the deeper names (the block). A named line is its own last name."""
    path = [a for a in n['anc'] if nodes[a]['kind'] == 'named']
    if n['kind'] == 'named':
        path = path + [n['index']]
    if not path:
        return ('', '', '')
    group = nodes[path[0]]['name']
    if len(path) == 1:
        return (group, '', '')
    return (group, nodes[path[1]]['name'], '.'.join(nodes[a]['name'] for a in path[2:]))


def call_names(text):
    return [m.group(1) for m in CALL.finditer(text)]


def call_args(text, name):
    """the text inside the parentheses of each call of `name` (its last segment), with the nested parentheses balanced."""
    out = []
    for m in re.finditer(r'\\%s\(' % re.escape(name), text):
        i = m.end()
        depth, j = 1, i
        while j < len(text) and depth > 0:
            if text[j] == '(':
                depth += 1
            elif text[j] == ')':
                depth -= 1
            j += 1
        if depth == 0:
            out.append(text[i:j - 1])
    return out


def split_args(argtext):
    args, depth, cur = [], 0, ''
    for ch in argtext:
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth -= 1
        if ch == ',' and depth == 0:
            args.append(cur.strip()); cur = ''
        else:
            cur += ch
    if cur.strip():
        args.append(cur.strip())
    return args


def main():
    loaded = {f: load(f) for f in FILES}
    # -------- table 1: the loops
    t1 = []
    for f in FILES:
        nodes = loaded[f]['nodes']
        for idx, n in enumerate(nodes):
            if n['kind'] != 'ctrl' or n['name'] != 'while':
                continue
            group, method, block = group_method(nodes, n)
            body = [m for m in body_of(nodes, idx) if m['kind'] in ('stmt', 'ctrl')]
            cond = n['cond']
            if '<' in cond:
                walks = 'an index over the items up to %s' % cond.split('<')[-1].strip()
            elif '!= 0' in cond or '!=0' in cond or 'NULL' in cond:
                walks = 'a chain of pointers: one step per link while the pointer is set'
            else:
                walks = 'the condition as written'
            gives = []
            for m in body:
                if ' := ' in m['text']:
                    tgt = m['text'].split(' := ')[0].strip()
                    if tgt not in gives:
                        gives.append(tgt)
            gives_txt = ', '.join(gives[:3]) if gives else 'no assignment in the loop'
            callees = []
            for m in body:
                for c in call_names(m['text']):
                    if c not in callees:
                        callees.append(c)
            mark = 'B' if BODY_WORD.search((cond + ' ' + ' '.join(gives)).lower()) else ''
            where = '%s\\%s' % (group, method) + (' (%s)' % block if block else '')
            t1.append({'file': f, 'line': n['line'], 'where': where, 'cond': cond, 'walks': walks, 'gives': gives_txt,
                       'callees': ', '.join(callees[:5]) or '-', 'mark': mark, 'group': group, 'method': method})
    cache = {}

    def callers(group, method):
        if not method:
            return 'none'
        if (group, method) in cache:
            return cache[(group, method)]
        pat = re.compile(r'%s\\\\%s(?:\(|\\\\)' % (re.escape(group), re.escape(method)))
        locs = []
        for f in FILES:
            for i, l in enumerate(loaded[f]['raw'], 1):
                if pat.search(l) and not NAMED.match(l):
                    locs.append('%s:%d' % (f, i))
        res = ('%d calls: %s' % (len(locs), ', '.join(locs[:6]) + (' ...' if len(locs) > 6 else ''))) if locs else 'none in the 7 files'
        cache[(group, method)] = res
        return res
    for r in t1:
        r['callers'] = callers(r['group'], r['method'])
    t1.sort(key=lambda r: (r['mark'] != 'B', r['file'], r['line']))
    limit = 300
    shown = t1[:limit]
    left_out = len(t1) - len(shown)
    # -------- the methods of the walk: group Walk, in walk.lm2 and walk_text.lm2
    method_index = {}
    for f in ['walk.lm2', 'walk_text.lm2']:
        nodes = loaded[f]['nodes']
        for idx, n in enumerate(nodes):
            if n['kind'] != 'named':
                continue
            g, m, b = group_method(nodes, n)
            if g == 'Walk' and m == n['name'] and b == '':
                method_index.setdefault(m, (f, idx))

    def loops_of(name):
        f, idx = method_index[name]
        nodes = loaded[f]['nodes']
        res = []
        for m in body_of(nodes, idx):
            if m['kind'] == 'ctrl' and m['name'] == 'while':
                res.append('%s:%d %s' % (f, m['line'], 'B' if BODY_WORD.search(m['cond'].lower()) else '-'))
        return res
    # -------- table 2: the passes of the entries of the walk (the calls in the body of each entry, in order)
    t2 = []
    for e in ENTRIES:
        if e not in method_index:
            t2.append({'entry': e, 'pass': '-', 'line': '-', 'call': 'not a method of the walk', 'loops': '-'})
            continue
        f, idx = method_index[e]
        nodes = loaded[f]['nodes']
        k = 0
        for m in body_of(nodes, idx):
            for c in call_names(m['text']):
                parts = c.split('\\')
                if parts[0] != 'Walk' or len(parts) < 2:
                    continue
                k += 1
                callee = parts[1]
                loops = loops_of(callee) if callee in method_index else ['not a method of the walk']
                t2.append({'entry': e, 'pass': str(k), 'line': '%s:%d' % (f, m['line']), 'call': c,
                           'loops': ', '.join(loops[:8]) or '-'})
    # -------- table 3: the five calls per method of the walk (walk.lm2), the seven named methods
    counts = []
    nodes = loaded['walk.lm2']['nodes']
    for idx, n in enumerate(nodes):
        if n['kind'] != 'named':
            continue
        g, m, b = group_method(nodes, n)
        if not m or b:
            continue
        body = body_of(nodes, idx)
        row = {'method': '%s\\%s' % (g, m), 'line': n['line']}
        total = 0
        for label, needle in TARGETS:
            c = sum(x['text'].count(needle) for x in body)
            row[label] = c
            total += c
        row['sum'] = total
        if total > 0:
            counts.append(row)
    counts.sort(key=lambda r: -r['sum'])
    named = []
    for nm in NAMED_METHODS:
        found = [(f, n) for f in ['walk.lm2', 'walk_text.lm2'] for n in loaded[f]['nodes'] if n['kind'] == 'named' and n['name'] == nm]
        if not found:
            named.append({'name': nm, 'group': 'not defined as a named line', 'line': 0, 'first12': []})
            continue
        for f, n in found[:2]:
            g, m, b = group_method(loaded[f]['nodes'], n)
            raw = loaded[f]['raw']
            named.append({'name': nm, 'group': '%s\\%s (%s)' % (g, m, f), 'line': n['line'], 'first12': raw[n['line'] - 1:n['line'] + 11]})
    # -------- table 4: the repeats: a method asks a cell (field or lookup on a variable), then passes the same variable
    # to a callee of the walk that asks its formal in the same position again
    def formals_of(name):
        f, idx = method_index[name]
        nodes = loaded[f]['nodes']
        out = []
        for m in body_of(nodes, idx):
            if m['kind'] == 'stmt' and m['text'].startswith('return:') and m['indent'] == nodes[idx]['indent'] + 4:
                break
            mm = re.match(r'^([A-Za-z_][A-Za-z_0-9]*)\s*:\S', m['text'])
            if mm and m['indent'] == nodes[idx]['indent'] + 4:
                out.append(mm.group(1))
        return out
    # every named line of the two walk files (methods and blocks alike), the first of each name: the callee of a repeat
    any_index = {}
    for f in ['walk.lm2', 'walk_text.lm2']:
        for idx2, n2 in enumerate(loaded[f]['nodes']):
            if n2['kind'] == 'named':
                any_index.setdefault(n2['name'], (f, idx2))

    def formals_pair(f, idx):
        nodes = loaded[f]['nodes']
        out = []
        for m in body_of(nodes, idx):
            if m['kind'] == 'stmt' and m['text'].startswith('return:') and m['indent'] == nodes[idx]['indent'] + 4:
                break
            mm = re.match(r'^([A-Za-z_][A-Za-z_0-9]*)\s*:\S', m['text'])
            if mm and m['indent'] == nodes[idx]['indent'] + 4:
                out.append(mm.group(1))
        return out
    t4 = []
    for f in ['walk.lm2', 'walk_text.lm2']:
        nodes = loaded[f]['nodes']
        for idx, n in enumerate(nodes):
            if n['kind'] not in ('stmt', 'ctrl'):
                continue
            here = group_method(nodes, n)[1]
            for mm in re.finditer(r'\\(field|lookup)\(\s*([^,()]+?)\s*\)', n['text']):
                var = mm.group(2).strip()
                for g2, m2 in list(any_index.items()):
                    if g2 == here:
                        continue
                    f2, cidx = m2
                    cnodes = loaded[f2]['nodes']
                    fm = formals_pair(f2, cidx)
                    cbody = body_of(cnodes, cidx)
                    for x in nodes:
                        if x['line'] <= n['line'] or x['kind'] not in ('stmt', 'ctrl') or x['index'] < idx:
                            continue
                        for inner in call_args(x['text'], g2):
                            if ',' not in inner:
                                continue  # only the calls whose actuals are separated by commas: their positions are known
                            vn = ' '.join(var.split())
                            actuals = [' '.join(a.split()) for a in split_args(inner)]
                            if vn not in actuals:
                                continue
                            pos = actuals.index(vn)
                            if pos >= len(fm):
                                continue
                            again = [y for y in cbody if re.search(r'\\(field|lookup)\(\s*%s\b' % re.escape(fm[pos]), y['text'])]
                            if again:
                                t4.append({'caller': '%s, line %d' % (here, n['line']), 'callee': '%s, the question at line %d (%s)' % (g2, again[0]['line'], f2),
                                           'line_call': x['line'], 'var': var, 'position': pos + 1})
    t4 = t4[:30]
    # -------- the markdown
    lines = []
    lines.append("# The walk passes: the reading of fable_pc's task (haiku, 22 December 2026)")
    lines.append('')
    lines.append('Read only. Made by `dev/k3-work/haiku/walk_passes.py` from `lmx-dev/kernel-3/kernel` at main d01827c1a (the seven files of the task). Limits: the loop classification is read from the text of each loop (its condition, the targets of `:=` in its body, the names it calls); the mark B is set when the condition or the targets name a block, body, code, data or statement; the repeats of table 4 are matched by the text of the variable in the same position of a call, not by data flow.')
    lines.append('')
    lines.append('## Table 1: the loops (B first; %d of %d rows shown%s)' % (len(shown), len(t1), '' if not left_out else '; %d left out (the last ones in file order, after the B rows)' % left_out))
    lines.append('')
    lines.append('| file:line | group\\method (block) | while condition | walks | gives | B | calls in the body | callers |')
    lines.append('|---|---|---|---|---|---|---|---|')
    for r in shown:
        lines.append('| %s:%d | %s | `%s` | %s | %s | %s | %s | %s |' % (r['file'], r['line'], r['where'], r['cond'].replace('|', '\\|'), r['walks'], r['gives'].replace('|', '\\|'), r['mark'] or '-', r['callees'].replace('|', '\\|'), r['callers']))
    lines.append('')
    lines.append('## Table 2: the passes of the entries of the walk (one row per call of the entry body, in order; the loops of the callee, B where its condition names a body)')
    lines.append('')
    lines.append('| entry | pass | where | call | loops of the callee (file:line, B) |')
    lines.append('|---|---|---|---|---|')
    for r in t2:
        lines.append('| %s | %s | %s | %s | %s |' % (r['entry'], r['pass'], r['line'], r['call'], r['loops']))
    lines.append('')
    lines.append('## Table 3: the five calls, per method of walk.lm2 (only the methods with a count above zero, by the sum)')
    lines.append('')
    lines.append('| method | line | Printer\\arena_place\\field | Names\\arena_slot\\lookup | Builder\\...\\head | Records\\value\\type_of | Types\\...\\family | sum |')
    lines.append('|---|---|---|---|---|---|---|---|')
    for r in counts:
        lines.append('| %s | %d | %d | %d | %d | %d | %d | %d |' % (r['method'], r['line'], r['Printer\\arena_place\\field'], r['Names\\arena_slot\\lookup'], r['Builder\\arena_place_declared_to_ref_lmx\\head'], r['Records\\value\\type_of'], r['Types\\value_to_ref_lmx\\family'], r['sum']))
    lines.append('')
    lines.append('### The seven named methods: their group, line and the first twelve lines as written')
    lines.append('')
    for r in named:
        lines.append('**%s** (%s, line %d)' % (r['name'], r['group'], r['line']))
        lines.append('')
        lines.append('```')
        lines.extend(r['first12'])
        lines.append('```')
        lines.append('')
    lines.append('## Table 4: the repeats (a method asks a cell, then passes the same variable to a callee of the walk that asks its formal in the same position again)')
    lines.append('')
    lines.append('| caller (its question) | call that passes the variable | callee (its question) | variable | position |')
    lines.append('|---|---|---|---|---|')
    for r in t4:
        lines.append('| %s | line %d | %s | `%s` | %d |' % (r['caller'], r['line_call'], r['callee'], r['var'], r['position']))
    lines.append('')
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print('table1 rows', len(t1), 'shown', len(shown), '| table2 rows', len(t2), '| table3 rows', len(counts), '| table4 rows', len(t4))


if __name__ == '__main__':
    main()
