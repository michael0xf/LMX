# dev/k3-work/haiku/immutable/immutable_mark.py (haiku, 22 December 2026): the mark `immutable:` of step (ii) of the walk notes
# (html/LMX_semantics :945-951; the block form, html/LMX_grammar :458). For each module of a kernel folder:
#   a line `immutable:` at level 0 before the root group, and from the root group to its `end: <Name>` line (or to the last
#   line of the module, when it has no end line) every line four spaces deeper, comments inside it too. What stands before
#   the group (include:, heads of comments, blank lines) stays as it is.
# Conditions (opus): 1) running it again on a converted file changes nothing; 2) it works on any folder that holds kernel
# files (each agent's own dev/k3-work/<name>/kernel-3/kernel); 3) a line inside a text that goes over several lines is not
# touched (the texts are reported by file and line); a blank line inside a module closes all levels (html/LMX_grammar :598),
# so such a module is refused and named; 4) the files with other root heads are listed and left alone.
#
#   python -I -B immutable_mark.py <kernel folder> [--apply] [--report <file>]
# Without --apply nothing is written: the report says what would change. The check of a change is the graph of each file
# read before and after: they differ by the one node `immutable` only (to be run on the day, not here).
import io
import os
import re
import sys

ROOT = re.compile(r'^([A-Z][A-Za-z0-9_]*):\s*$')        # a module's root group: a CamelCase head, alone on its line
OTHER_HEADS = ('prototype:', 'include:', 'end:')           # not a root group
FENCE = re.compile(r'^\s*(={3,}|\*{3,})\s*$')            # a block string (=) or a raw comment (*) fence on its own line
MARK = 'immutable:'


def quote_open(line):
    """True when the line leaves a quoted text open (an odd number of unescaped quotes)."""
    n = 0
    esc = False
    for ch in line:
        if esc:
            esc = False
            continue
        if ch == '\\':
            esc = True
        elif ch == '"':
            n += 1
    return n % 2 == 1


def analyse(path):
    raw = io.open(path, encoding='utf-8', errors='replace', newline='').read()
    lines = raw.split('\n')
    res = {'file': os.path.basename(path), 'status': '', 'detail': '', 'changed': None, 'texts': [], 'lines': lines}
    if MARK in lines:  # the mark is there: the root group is already four spaces deeper; nothing is changed again
        res['status'] = 'already'
        res['detail'] = 'the mark is there (no change)'
        res['changed'] = False
        return res
    roots = []
    for i, l in enumerate(lines):
        m = ROOT.match(l)
        if m:
            roots.append((i, m.group(1)))
        elif re.match(r'^[a-z_][A-Za-z_0-9]*:', l) and not l.startswith(OTHER_HEADS) and not l[:1].isspace():
            roots.append((i, l.split(':')[0] + '(lowercase)'))
    if not roots:
        res['status'] = 'skipped'
        res['detail'] = 'no root group (no CamelCase head at level 0)'
        return res
    if len(roots) > 1 or roots[0][1].endswith('(lowercase)'):
        res['status'] = 'skipped'
        res['detail'] = 'other root head(s): ' + ', '.join(r[1] for r in roots)
        return res
    start, name = roots[0]
    if lines[start - 1:start] and lines[start - 1].strip() == MARK:
        res['status'] = 'already'
        res['detail'] = 'the mark is there (no change)'
        res['changed'] = False
        return res
    end = None
    for j in range(start + 1, len(lines)):
        if lines[j] == 'end: ' + name or lines[j].rstrip() == 'end: ' + name:
            end = j
            break
    last = end if end is not None else max(k for k, l in enumerate(lines) if l.strip())
    # the texts that go over several lines: fences (= block string, * raw comment) and quotes left open
    text = [False] * len(lines)
    k = start + 1
    while k <= last:
        if FENCE.match(lines[k]):
            token = lines[k].strip()[0]
            close = k + 1
            while close <= last and not (FENCE.match(lines[close]) and lines[close].strip()[0] == token):
                close += 1
            for t in range(k, min(close, last) + 1):
                text[t] = True
            res['texts'].append('fence %s lines %d-%d' % (token, k + 1, min(close, last) + 1))
            k = close + 1
            continue
        if quote_open(lines[k]):
            close = k + 1
            while close <= last and not quote_open(lines[close]):
                close += 1
            for t in range(k, min(close, last) + 1):
                text[t] = True
            res['texts'].append('quote lines %d-%d' % (k + 1, min(close, last) + 1))
            k = close + 1
            continue
        k += 1
    blank_idx = [j for j in range(start + 1, last) if lines[j].strip() == '' and not text[j]]
    # a blank line standing directly before the `end:` of its module is dropped (opus, 22 December): nothing below it is lost
    dropped = [j for j in blank_idx if end is not None and j == end - 1]
    blanks = [j + 1 for j in blank_idx if j not in dropped]
    if blanks:
        res['status'] = 'refused'
        res['detail'] = 'a blank line inside the module at line(s) %s closes all levels (html/LMX_grammar :598)' % ', '.join(str(b) for b in blanks[:10])
        return res
    out = lines[:start] + [MARK]
    for j in range(start, last + 1):
        if j in dropped:
            continue
        l = lines[j]
        if text[j] or l.strip() == '':
            out.append(l)
        else:
            out.append('    ' + l)
    out += lines[last + 1:]
    res['new'] = out
    res['status'] = 'mark'
    res['detail'] = 'group %s, lines %d-%d%s%s' % (name, start + 1, last + 1, '' if end is not None else ' (no end line: to the last line)',
                                                  ('; blank line before end: at line %d dropped' % (dropped[0] + 1)) if dropped else '')
    res['changed'] = True
    return res


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    folder = args[0]
    apply = '--apply' in args
    report = None
    if '--report' in args:
        report = args[args.index('--report') + 1]
    files = sorted(f for f in os.listdir(folder) if f.endswith('.lm2'))
    rows = []
    for f in files:
        r = analyse(os.path.join(folder, f))
        rows.append(r)
        if apply and r['status'] == 'mark':
            io.open(os.path.join(folder, f), 'w', encoding='utf-8', newline='').write('\n'.join(r['new']))
    counts = {}
    for r in rows:
        counts[r['status']] = counts.get(r['status'], 0) + 1
    lines = ['# immutable marks: %s, %s' % ('APPLIED' if apply else 'dry run (nothing written)', folder), '']
    for k in ('mark', 'already', 'refused', 'skipped'):
        lines.append('## %s (%d)' % (k, counts.get(k, 0)))
        for r in rows:
            if r['status'] == k:
                extra = ('; texts not touched: ' + '; '.join(r['texts'])) if r['texts'] else ''
                lines.append('%s: %s%s' % (r['file'], r['detail'], extra))
        lines.append('')
    text_files = [r['file'] for r in rows if r['texts']]
    lines.append('## files with texts over several lines (not touched inside): %d' % len(text_files))
    lines += text_files
    txt = '\n'.join(lines) + '\n'
    print(txt)
    if report:
        io.open(report, 'w', encoding='utf-8', newline='\n').write(txt)
    return 0


if __name__ == '__main__':
    sys.exit(main())
