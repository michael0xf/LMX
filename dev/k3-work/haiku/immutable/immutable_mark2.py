# dev/k3-work/haiku/immutable/immutable_mark.py (haiku, 22 December 2026; revised the same day after the conditions of opus and sonnet)
# The mark `immutable:` of step (ii) of the walk notes (html/LMX_semantics :945-951; the block form, html/LMX_grammar :458).
# For each module of a folder of kernel files:
#   - a root group is a line at column 0 `Name:` (letters, digits, `_`, `.` and `\` in the name), except the heads os:,
#     sys.c\layout:, sys.c\tls: (they stay unwrapped); the fences (---), include: and end: lines are not groups;
#   - the block is the group line through its `end: Name` line (inclusive) or, without an end line, through the last indented
#     line before the next column-0 item (a fence, a head, a group, an include) or the end of the file; column-0 comments after the
#     last indented line stand between modules and stay outside;
#   - a line `immutable:` at column 0 stands above the group; every line of the block gets four spaces more, comments inside
#     it too; lines inside a multi-line text (a block string `===`, a raw comment `***`, a quote left open) are not touched;
#   - a blank line inside the block closes all levels (html/LMX_grammar :598): it is refused, except the blank line directly
#     before the `end: Name` line, which is dropped (opus, 22 December: nothing below it is lost);
#   - a module that already carries the mark is left alone (running it again changes nothing).
# Modes (opus): `--mode canonical <folder>` runs on the canonical kernel folder and writes only with --apply;
#               `--mode agent <folder>` runs on an agent's own folder (dev/k3-work/<name>/kernel-3/kernel) and refuses any other path.
# Without --apply nothing is written. The report lists the wrapped groups and the heads left, for comparing with another run.
import hashlib
import io
import os
import re
import sys

HEADS = ('os', 'sys.c\\layout', 'sys.c\\tls')
ROOT_NAME = re.compile(r'^([A-Za-z_][A-Za-z0-9_.\\]*):\s*$')
FENCE = re.compile(r'^\s*(={3,}|\*{3,})\s*$')
MARK = 'immutable:'


def quote_open(line):
    """True when the line leaves a quoted text open: a quote written as a character ('"') and a quote in a comment are none (opus)."""
    inside = False
    i = 0
    while i < len(line):
        ch = line[i]
        if inside:
            if ch == '\\':
                i += 2
                continue
            if ch == '"':
                inside = False
        elif ch == "'":
            end = i + 2 if line[i + 1:i + 2] != '\\' else i + 3
            if line[end:end + 1] == "'":
                i = end + 1
                continue
        elif ch == '"':
            inside = True
        elif ch == '#' and (i == 0 or line[i - 1].isspace()):
            return False
        i += 1
    return inside


def is_item(line):
    """a line at column 0 that is an item of the root (not blank, not a comment)"""
    return bool(line) and not line[0].isspace() and not line.startswith('#')


def analyse(path):
    lines = io.open(path, encoding='utf-8', errors='replace', newline='').read().split('\n')
    res = {'file': os.path.basename(path), 'status': '', 'detail': '', 'texts': [], 'new': None, 'wrapped': None, 'heads': []}
    if MARK in lines:
        res['status'] = 'already'
        res['detail'] = 'the mark is there (no change)'
        return res
    res['heads'] = [(i + 1, l.rstrip()) for i, l in enumerate(lines)
                    if ROOT_NAME.match(l) and ROOT_NAME.match(l).group(1) in HEADS]
    groups = []
    for i, l in enumerate(lines):
        m = ROOT_NAME.match(l)
        if m and m.group(1) not in HEADS:
            groups.append((i, m.group(1)))
    if not groups:
        res['status'] = 'skipped'
        res['detail'] = 'no root group'
        return res
    if len(groups) > 1:
        res['status'] = 'refused'
        res['detail'] = 'more than one root group: ' + ', '.join(g[1] for g in groups)
        return res
    start, name = groups[0]
    end = None
    term = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].rstrip() == 'end: ' + name:
            end = j
            break
        if is_item(lines[j]):
            term = j
            break
    if end is not None:
        last = end
    else:
        last = start
        for k in range(start + 1, term):
            if lines[k].strip() and lines[k][0].isspace():
                last = k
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
    blank = [j for j in range(start + 1, last + 1) if lines[j].strip() == '' and not text[j]]
    dropped = [j for j in blank if end is not None and j == end - 1]
    refused = [j + 1 for j in blank if j not in dropped]
    if refused:
        res['status'] = 'refused'
        res['detail'] = 'a blank line inside the block at line(s) %s closes all levels (html/LMX_grammar :598)' % (
            ', '.join(str(b) for b in refused[:10]))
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
    res['wrapped'] = (name, start + 1, last + 1, end is not None)
    res['status'] = 'mark'
    res['detail'] = 'group %s, lines %d-%d%s%s' % (name, start + 1, last + 1,
                                                  '' if end is not None else ' (no end line)',
                                                  ('; blank line before end: at line %d dropped' % (dropped[0] + 1)) if dropped else '')
    return res


def check_mode(mode, folder):
    p = folder.replace('\\', '/').rstrip('/')
    if mode == 'agent':
        if '/dev/k3-work/' not in p or not p.endswith('kernel-3/kernel'):
            return 'agent mode takes only dev/k3-work/<name>/kernel-3/kernel'
    elif mode == 'canonical':
        if not p.endswith('lmx-dev/kernel-3/kernel'):
            return 'canonical mode takes only lmx-dev/kernel-3/kernel'
    else:
        return 'mode is canonical or agent'
    return None


def main():
    args = sys.argv[1:]
    if len(args) < 3 or args[0] != '--mode':
        print(__doc__)
        return 2
    mode, folder = args[1], args[2]
    apply = '--apply' in args
    report = args[args.index('--report') + 1] if '--report' in args else None
    problem = check_mode(mode, folder)
    if problem:
        print('refused: ' + problem)
        return 2
    with io.open(__file__, 'rb') as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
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
    out = ['# immutable marks, mode %s: %s' % (mode, 'APPLIED' if apply else 'dry run (nothing written)'),
           '# folder: %s' % folder, '# script: %s sha256 %s' % (os.path.basename(__file__), digest), '']
    for k in ('mark', 'already', 'refused', 'skipped'):
        out.append('## %s (%d)' % (k, counts.get(k, 0)))
        for r in rows:
            if r['status'] == k:
                extra = ('; texts not touched: ' + '; '.join(r['texts'])) if r['texts'] else ''
                out.append('%s: %s%s' % (r['file'], r['detail'], extra))
        out.append('')
    out.append('## wrapped groups (file, name, lines, end line present)')
    for r in rows:
        if r['wrapped']:
            n, a, b, e = r['wrapped']
            out.append('%s %s %d-%d %s' % (r['file'], n, a, b, 'end' if e else 'no-end'))
    out.append('')
    out.append('## heads left unwrapped (file, line, head)')
    for r in rows:
        for ln, text in r['heads']:
            out.append('%s %d %s' % (r['file'], ln, text))
    out.append('')
    text_files = [r['file'] for r in rows if r['texts']]
    out.append('## files with texts over several lines (not touched inside): %d' % len(text_files))
    out += text_files
    txt = '\n'.join(out) + '\n'
    print(txt)
    if report:
        io.open(report, 'w', encoding='utf-8', newline='\n').write(txt)
    return 0


if __name__ == '__main__':
    sys.exit(main())
