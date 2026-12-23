#!/usr/bin/env python3
"""Pairs the Russian and English paragraphs of two docs/spec files, for reading (mac-haiku, 23 December 2026).

Units of a file, in order:
  - a heading (a line starting with '#') is one unit of kind 'h';
  - a table row (a line starting with '|', separator rows excluded) is one unit of kind 'row';
  - a fenced code block, from its opening fence to its closing fence, is one unit of kind 'code';
  - any other run of non-blank lines is one paragraph unit of kind 'p' (a list is one paragraph).
Anchor lines (<a id="..."></a>) are not units; their ids are compared on their own in `check`.

Sections run from one heading to the next; the heading opens its section. Headings are paired by
order. Units inside a section are paired by order. If the two sides of a section have a different
number of units, the section is a GAP: its units are shown in order side by side, and an unpaired
unit is marked, so the reader can see what one side lacks.

usage:
  python3 -B dev/k3-work/mac-haiku/pair_russian.py check {semantics|implementation}
  python3 -B dev/k3-work/mac-haiku/pair_russian.py show {semantics|implementation} FROM TO
Pair numbers start at 1. Paths are relative to the repository root.
"""
import re
import sys
from itertools import zip_longest

FILES = {
    'semantics': ('docs/spec/LMX_semantics.ru.md', 'docs/spec/LMX_semantics.en.md'),
    'implementation': ('docs/spec/kernel-implementation.ru.md', 'docs/spec/kernel-implementation.en.md'),
}
ANCHOR = re.compile(r'^<a id="([^"]+)"></a>$')
SEPARATOR_ROW = re.compile(r'^\|[\s:|-]*\|?$')


def units(path):
    """Return (units, anchors) for one file; anchors is a list of (line, id)."""
    with open(path, encoding='utf-8') as f:
        lines = f.read().split('\n')
    out, anchors = [], []
    para, code = [], []
    in_code = False

    def flush_para():
        nonlocal para
        if para:
            out.append({'kind': 'p', 'start': para[0][0], 'end': para[-1][0],
                        'text': '\n'.join(t for _, t in para)})
            para = []

    for no, raw in enumerate(lines, 1):
        st = raw.strip()
        if in_code:
            code.append((no, raw.rstrip()))
            if st.startswith('```'):
                out.append({'kind': 'code', 'start': code[0][0], 'end': no,
                            'text': '\n'.join(t for _, t in code)})
                code, in_code = [], False
            continue
        if st.startswith('```'):
            flush_para()
            in_code, code = True, [(no, raw.rstrip())]
            continue
        if st == '':
            flush_para()
            continue
        m = ANCHOR.match(st)
        if m:
            anchors.append((no, m.group(1)))
            flush_para()
            continue
        if st.startswith('#'):
            flush_para()
            out.append({'kind': 'h', 'start': no, 'end': no, 'text': raw.rstrip()})
            continue
        if st.startswith('|'):
            flush_para()
            if SEPARATOR_ROW.match(st) and '-' in st:
                continue
            out.append({'kind': 'row', 'start': no, 'end': no, 'text': raw.rstrip()})
            continue
        para.append((no, raw.rstrip()))
    flush_para()
    if in_code:  # an unclosed fence runs to the end of the file
        out.append({'kind': 'code', 'start': code[0][0], 'end': len(lines),
                    'text': '\n'.join(t for _, t in code)})
    return out, anchors


def sections(us):
    """Split units into sections; each section is (heading_unit_or_None, [units])."""
    secs, head, body = [], None, []
    for u in us:
        if u['kind'] == 'h':
            secs.append((head, body))
            head, body = u, []
        else:
            body.append(u)
    secs.append((head, body))
    return secs


def build(name):
    ru_path, en_path = FILES[name]
    ru_units, ru_anchors = units(ru_path)
    en_units, en_anchors = units(en_path)
    ru_secs, en_secs = sections(ru_units), sections(en_units)
    pairs, gaps = [], []
    if len(ru_secs) != len(en_secs):
        raise SystemExit('heading counts differ: RU %d, EN %d' % (len(ru_secs) - 1, len(en_secs) - 1))
    for k, ((rh, rb), (eh, eb)) in enumerate(zip(ru_secs, en_secs)):
        if (rh is None) != (eh is None):
            raise SystemExit('section %d: only one side opens with a heading' % k)
        if rb and len(rb) != len(eb) or (rh is None) != (eh is None):
            gaps.append(k)
        sec_pairs = []
        if rh is not None:
            sec_pairs.append((k, rh, eh, 'h'))
        if len(rb) == len(eb):
            for ru, en in zip(rb, eb):
                sec_pairs.append((k, ru, en, ru['kind'] if ru['kind'] == en['kind'] else 'KIND-MISMATCH'))
        else:
            for ru, en in zip_longest(rb, eb):
                sec_pairs.append((k, ru, en, 'GAP'))
        pairs.extend(sec_pairs)
    numbered = []
    for n, (k, ru, en, kind) in enumerate(pairs, 1):
        numbered.append({'n': n, 'section': k, 'ru': ru, 'en': en, 'kind': kind})
    return numbered, gaps, (ru_anchors, en_anchors)


def label(u):
    if u is None:
        return '-'
    if u['start'] == u['end']:
        return str(u['start'])
    return '%d-%d' % (u['start'], u['end'])


def check(name):
    numbered, gaps, (ra, ea) = build(name)
    ru_path, en_path = FILES[name]
    print('%s: RU %s, EN %s' % (name, ru_path, en_path))
    print('pairs: %d, of them GAP or KIND-MISMATCH: %d' % (
        len(numbered), sum(1 for p in numbered if p['kind'] in ('GAP', 'KIND-MISMATCH'))))
    print('sections with unequal unit counts: %d' % len(gaps))
    for k in gaps:
        secs = [p for p in numbered if p['section'] == k]
        head = next((p['ru']['text'] for p in secs if p['kind'] == 'h'), '(no heading)')
        print('  section %d: %s' % (k, head[:90]))
    ra_ids = [i for _, i in ra]
    ea_ids = [i for _, i in ea]
    print('anchors: RU %d, EN %d; only in RU: %s; only in EN: %s' % (
        len(ra_ids), len(ea_ids),
        sorted(set(ra_ids) - set(ea_ids)), sorted(set(ea_ids) - set(ra_ids))))
    dup = [i for i in set(ra_ids) if ra_ids.count(i) > 1] + [i for i in set(ea_ids) if ea_ids.count(i) > 1]
    if dup:
        print('duplicate anchor ids: %s' % sorted(set(dup)))


def show(name, first, last):
    numbered, _, _ = build(name)
    current = None
    for p in numbered:
        if p['n'] < first or p['n'] > last:
            continue
        if p['section'] != current:
            current = p['section']
            print('=== section %d' % current)
        tag = p['kind']
        print('[P%04d] %s | EN %s | RU %s' % (p['n'], tag, label(p['en']), label(p['ru'])))
        if p['en'] is not None:
            print('EN: ' + p['en']['text'].replace('\n', ' / '))
        if p['ru'] is not None:
            print('RU: ' + p['ru']['text'].replace('\n', ' / '))


def main(argv):
    if len(argv) < 3 or argv[1] not in ('check', 'show') or argv[2] not in FILES:
        print(__doc__)
        return 2
    if argv[1] == 'check':
        check(argv[2])
    else:
        if len(argv) != 5:
            print(__doc__)
            return 2
        show(argv[2], int(argv[3]), int(argv[4]))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
