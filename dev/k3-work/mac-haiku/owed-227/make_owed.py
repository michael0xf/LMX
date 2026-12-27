#!/usr/bin/env python3
# make_owed.py (mac-haiku, 27 December 2026): the owed forms of mac-opus's list (finder's OWED-BY-TEXT-227.tsv), 13 promised forms.
# It reads the drafts and the independent checks of the workflow wf_0e366888-e1d (its journal is the argument), applies the decisions
# below, adds the three value-bearing lmx programs that mac-opus asked for, and writes MANIFEST.tsv (one row per program), EXPECTED.tsv
# and twins/ (the program without its end: line), the inputs of dev/k3-work/mac-haiku/store-by-name-227/run_store.py. Run from the
# repository root:
#   python3 -B dev/k3-work/mac-haiku/owed-227/make_owed.py JOURNAL
# Where the drafter and the checker agree, the value is final. Where they differ, a decision below names the book line that settles it,
# or records the program (the book is silent: the run then gives the raw answer only), or follows mac-opus's reading (27 December 2026).
import json
import pathlib
import sys

M = pathlib.Path('dev/k3-work/mac-haiku/owed-227')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

OVERRIDES = {
    'F_yield_loop_c3': ('record', 'drafter 6, checker 3: until takes the preceding Structure, yield: n, as its body (10.1, line 1766), so n += 1 is outside it; what a repeated call does to the suspended body is not settled by the book'),
    'H_path_read_c3': ('4', 'the name after a leading backslash is searched outward, up to the root; both roads on d3 with k227o give 4 (mac-opus, 27 December 2026)'),
    'I_group_assign_c3': ('93', 'the group assignment matches positionally and each left place receives its value (14.2, line 2486): items[0] receives other[1] whole, so items[0] field a is 9; n gets 3; 9 * 10 + 3 = 93 (checker)'),
    'J_occurrence_c3': ('record', 'the book says an unresolved word is not a reference (7.1, lines 909-912), but not what its use does'),
    'L_method_unknown_c2': ('record', 'the book does not say what a DATA name without a TYPE does (5.5); the program returns 7 whatever arg is'),
    'M_link_c1': ('refusal', 'a link to a block of declarations only has no value: x + 1 is refused in words, as the bare Box + 1 is (mac-opus, 27 December 2026)'),
    'M_link_c2': ('refusal', 'section 67: an operator over x answers as over the bare Box, and !Box is refused, so !x is refused in words (mac-opus, 27 December 2026); the interpreter answers 0 for it now, a change examples makes'),
    'M_link_c3': ('refusal', 'section 67: an operator over x answers as over the bare Box, and Box ? 1 : 2 is refused, so x ? 1 : 2 is refused in words (mac-opus, 27 December 2026); the interpreter answers 1 for it now, a change examples makes'),
}

# mac-opus (27 December 2026): with a target that has a value, S: 2 + 3, the three forms answer alike; S as an operand is 5 (6.2.1, line 667)
EXTRA = [
    ('M_link_s1', 'a bare Structure with a value as an operand: S + 1',
     'S: 2 + 3\nProbe:\n    return: int\n    run:\n        return: S + 1\nend: Probe\n', '6',
     'S: 2 + 3 is 5 as an operand (6.2.1, line 667), so S + 1 is 6; mac-opus: the three forms answer alike'),
    ('M_link_s2', 'a lmx link to S: x + 1 with x :lmx @S',
     'S: 2 + 3\nProbe:\n    return: int\n    run:\n        x :lmx @S\n        sum :int x + 1\n        return: sum\nend: Probe\n', '6',
     'an operator follows its template (11.1, line 1956); the same value as S + 1'),
    ('M_link_s3', 'a lmx link to S: x@ + 1, the dereference of the typed pointer',
     'S: 2 + 3\nProbe:\n    return: int\n    run:\n        x :lmx @S\n        sum :int x@ + 1\n        return: sum\nend: Probe\n', '6',
     'the dereference x@ gives S, which is 5 as an operand (11.1, line 1956; 6.2.1, line 667): 6, as S + 1'),
]


def clean(text):
    return str(text or '').replace('\t', ' ').replace('\n', ' ').strip()


def main():
    journal = pathlib.Path(sys.argv[1])
    rows = [json.loads(line) for line in journal.read_text(encoding='utf-8').splitlines() if line.strip()]
    drafts, checks = {}, {}
    for r in rows:
        if r.get('type') != 'result':
            continue
        res = r.get('result') or {}
        for f in res.get('forms', []):
            for it in f.get('items', []):
                drafts[it['program']] = (f['key'], it)
        for it in res.get('items', []):
            checks[it['program']] = it

    header = ['program', 'form', 'role', 'book_section', 'expected', 'draft_expected', 'check_derived', 'decision', 'rule']
    manifest = ['\t'.join(header)]
    expected = ['program\texpected']
    counts = {}
    for name in sorted(drafts):
        form, it = drafts[name]
        draft = clean(it.get('expected'))
        check = clean(checks.get(name, {}).get('derived'))
        if name in OVERRIDES:
            final, why = OVERRIDES[name]
            decision = 'override: ' + why
        elif check == draft:
            final, decision = draft, 'agree'
        else:
            raise SystemExit('unresolved disagreement: ' + name)
        counts[decision.split(':')[0]] = counts.get(decision.split(':')[0], 0) + 1
        manifest.append('\t'.join([name, form, clean(it.get('role')), clean(it.get('book_section')), final, draft, check,
                                   clean(decision), clean(it.get('rule'))]))
        expected.append(f'{name}\t{final}')
        text = (P / f'{name}.lm2').read_text(encoding='utf-8')
        twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')

    for name, note, text, final, why in EXTRA:
        body = f'# M_link; extra; {note}; book 11.1, line 1956 and 6.2.1, line 667\n' + text
        (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
        twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
        (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
        manifest.append('\t'.join([name, 'M_link', 'extra', 'book 11.1, line 1956; 6.2.1, line 667', final, '-', '-',
                                   'extra: ' + why, note]))
        expected.append(f'{name}\t{final}')
        counts['extra'] = counts.get('extra', 0) + 1

    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(drafts) + len(EXTRA), '| decisions:', counts)


if __name__ == '__main__':
    main()
