#!/usr/bin/env python3
"""compare_refusals.py (helper, 23 December 2026; Opus's order: the 121 refused rows are compared with the coder's acceptance results of
the tool (j156), number and words both, instead of running them again as ordinary rows).

Inputs:
  run/graph-c34/refusals_<letter>.out  the printed details of the nine programs (sys.translate, per row): the case line `<case> <N>`, then
                                       `  errors <count>`, `  first number <fault>`, `  words 0` (then the words on the next line) or
                                       `  no words 0`, or `  no graph 0` / `  no translation 0` / `  l1 not zero 0`;
  run/graph-c34/j156/<case>/tool.out   the tool's own answer to the row (j156's acceptance): the words, then `tool: exit K`;
  run/graph-c34/j156/<case>/result.tsv the acceptance verdict (PASS or not).
Output: run/graph-c34/refusals-compare.txt: per row MATCH or the reasons; the counts; the rows that sys.translate cannot stand for.
Nothing is adjusted: the expectation is the table's N (refused:N) and the tool's words.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.normpath(os.path.join(HERE, '..', 'run', 'graph-c34'))
CASE = re.compile(r'^(\S+) (\d+)\s*$')


def blocks_of(path):
    out, cur = [], None
    lines = open(path, encoding='utf-8', errors='replace').read().replace('\r', '').split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('  ') and cur is not None:
            s = line.strip()
            cur['lines'].append(s)
            if s == 'words 0' and i + 1 < len(lines):
                cur['words'] = lines[i + 1].strip()
                i += 1
        elif not line.startswith(' ') and CASE.match(line):
            m = CASE.match(line)
            cur = {'case': m.group(1), 'n': int(m.group(2)), 'lines': [], 'words': None}
            out.append(cur)
        i += 1
    return out


def sys_outcome(b):
    L = b['lines']
    for l in L:
        if l.startswith('no graph'):
            return None, 'sys.translate cannot stand: no graph (the source is not read as LMX)'
        if l.startswith('no translation'):
            return None, 'sys.translate cannot stand: no translation'
        if l.startswith('l1 not zero'):
            return None, 'sys.translate cannot stand: the L1 unit has an error of its own'
    count = first = None
    for l in L:
        m = re.match(r'^errors (\d+)$', l)
        if m:
            count = int(m.group(1))
        m = re.match(r'^first number (-?\d+)$', l)
        if m:
            first = int(m.group(1))
    if count is None:
        return None, 'sys.translate: nothing printed for the row'
    if count == 0:
        return None, 'sys.translate: 0 errors (the source translates)'
    if 'no words 0' in L:
        return first, 'sys.translate: the first error has no words (number %s)' % first
    return first, None


def tool_of(case):
    p = os.path.join(G, 'j156', case, 'tool.out')
    if not os.path.exists(p):
        return None, None, 'no tool.out for the case'
    lines = [l.strip() for l in open(p, encoding='utf-8', errors='replace').read().replace('\r', '').split('\n')]
    exit_code = None
    for l in lines:
        m = re.match(r'^tool: exit (\d+)', l)
        if m:
            exit_code = int(m.group(1))
    # the tool's own progress lines (`tool: text: ...`, `tool: exit K`) are not words; the words of the refusal are the other lines
    plain = [l for l in lines if l and not l.startswith('tool:') and not l.startswith('L1Unit prints')]
    words = plain[0] if plain else None
    tool_lines = [l for l in lines if l and not l.startswith('tool: text:') and not l.startswith('tool: exit')]
    verdict = ''
    rp = os.path.join(G, 'j156', case, 'result.tsv')
    if os.path.exists(rp):
        verdict = open(rp, encoding='utf-8', errors='replace').read().split('\t')[-1].strip()
    tool_note = ' / '.join(tool_lines)[:220]
    return exit_code, words, verdict + ' | tool: ' + tool_note


def main():
    rows = []
    for path in sorted(glob.glob(os.path.join(G, 'refusals_*.out'))):
        for b in blocks_of(path):
            rows.append(b)
    seen = set(b['case'] for b in rows)
    match, diff, cannot = [], [], []
    for b in rows:
        n = b['n']
        first, reason = sys_outcome(b)
        tool_exit, tool_words, verdict = tool_of(b['case'])
        reasons = []
        if reason:
            reasons.append(reason)
        if first is not None and first != n:
            reasons.append('number: sys.translate %d, table %d' % (first, n))
        if b['words'] is not None and tool_words is not None and b['words'] != tool_words:
            reasons.append('words differ: sys "%s" / tool "%s"' % (b['words'][:90], tool_words[:90]))
        if tool_exit is not None and tool_exit != n:
            reasons.append('the tool itself answers %d, table %d (verdict %s)' % (tool_exit, n, verdict))
        if 'sys.translate cannot stand' in ' '.join(reasons):
            cannot.append((b['case'], n, reasons))
        if reasons:
            diff.append((b['case'], n, reasons))
        else:
            match.append(b['case'])
    lines = []
    lines.append('rows printed by sys.translate: %d; matching the table and the tool, number and words: %d; not matching: %d'
                 % (len(rows), len(match), len(diff)))
    missing = []
    try:
        todo = os.path.join(G, '..', 'work', 'refused_todo.tsv')
        for l in open(todo, encoding='utf-8').read().splitlines()[1:]:
            if l.split('\t')[0] not in seen:
                missing.append(l.split('\t')[0])
    except OSError:
        pass
    lines.append('rows with no printed line (the program did not reach them): %d %s' % (len(missing), missing[:12]))
    lines.append('rows sys.translate cannot stand for: %d' % len(cannot))
    for case, n, rs in cannot:
        lines.append('  CANNOT %s N=%d: %s' % (case, n, '; '.join(rs)))
    lines.append('not matching:')
    for case, n, rs in diff:
        lines.append('  %s N=%d: %s' % (case, n, '; '.join(rs)))
    text = '\n'.join(lines) + '\n'
    with open(os.path.join(G, 'refusals-compare.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(text)


if __name__ == '__main__':
    main()
