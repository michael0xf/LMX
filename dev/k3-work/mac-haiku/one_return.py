# one_return.py (mac-haiku, 27 December 2026): the rule of WALK-NOTES 74 (opus, 27 Dec): one result description per group.
# A declaration is a `return: T` line among the children of a group, followed by a method name at the same level.
# In a group with several declarations the first is kept; a later one of the SAME TYPE is dropped; a later one of another
# TYPE raises, so that such a group is written by hand (restructured: each signature in a group of its own).
import re

HEAD = re.compile(r'^\s*[A-Za-z_]\w*:\s*$')
RET = re.compile(r'^\s*return: (.+?)\s*$')


def _indent(s):
    return len(s) - len(s.lstrip(' '))


def _content(s):
    return s.strip() != '' and not s.lstrip().startswith('#')


def one_return(text, report=None):
    lines = text.split('\n')
    drop = set()
    for i, line in enumerate(lines):
        if not _content(line) or not HEAD.match(line):
            continue
        base = _indent(line)
        kids, child = [], None
        for j in range(i + 1, len(lines)):
            s = lines[j]
            if not _content(s):
                continue
            k = _indent(s)
            if k <= base:
                break
            if child is None:
                child = k
            if k == child:
                kids.append(j)
        decl = []
        for n, j in enumerate(kids):
            m = RET.match(lines[j])
            if m and any(HEAD.match(lines[q]) for q in kids[n + 1:n + 2]):
                decl.append((j, m.group(1)))
        if len(decl) > 1:
            first = decl[0][1]
            for j, t in decl[1:]:
                if t != first:
                    raise ValueError('line %d: a group with result descriptions of TYPE %s and %s: restructure by hand'
                                     % (j + 1, first, t))
                drop.add(j)
            if report is not None:
                report.append((lines[i].strip(), len(decl), len(decl) - 1))
    return '\n'.join(l for k, l in enumerate(lines) if k not in drop)
