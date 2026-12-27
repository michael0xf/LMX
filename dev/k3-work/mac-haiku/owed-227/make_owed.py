#!/usr/bin/env python3
# make_owed.py (mac-haiku, 27 December 2026): the owed forms of mac-opus's list (finder's OWED-BY-TEXT-227.tsv), 13 promised forms.
# It reads the drafts and the independent checks of the workflow wf_0e366888-e1d (its journal is the argument), applies the decisions
# below, and writes MANIFEST.tsv (one row per program), EXPECTED.tsv and twins/ (the program without its end: line), the inputs of
# dev/k3-work/mac-haiku/store-by-name-227/run_store.py. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/owed-227/make_owed.py JOURNAL
# Where the drafter and the checker agree, the value is final. Where they differ, a decision below names the book line that settles it
# or records the program (the book is silent, and the run then gives the raw answer only).
import json
import pathlib
import sys

M = pathlib.Path('dev/k3-work/mac-haiku/owed-227')
P, TW = M / 'programs', M / 'twins'
TW.mkdir(parents=True, exist_ok=True)

OVERRIDES = {
    'F_yield_loop_c3': ('record', 'drafter 6, checker 3: until takes the preceding Structure, yield: n, as its body (10.1, line 1766), so n += 1 is outside it; what a repeated call does to the suspended body is not settled by the book'),
    'H_path_read_c3': ('record', 'the book gives only the lexical scope above the running method (13.2, line 2344); the table at lines 1001-1006 is about a path that names a Structure, not about a leading backslash; what a leading backslash finds above the method is not settled, so record'),
    'I_group_assign_c3': ('93', 'the group assignment matches positionally and each left place receives its value (14.2, line 2486): items[0] receives other[1] whole, so items[0] field a is 9; n gets 3; 9 * 10 + 3 = 93 (checker)'),
    'J_occurrence_c3': ('record', 'the book says an unresolved word is not a reference (7.1, lines 909-912), but not what its use does'),
    'L_method_unknown_c2': ('record', 'the book does not say what a DATA name without a TYPE does (5.5); the program returns 7 whatever arg is'),
    'M_link_c1': ('record', 'the lmx row (11.1, line 1956) covers a link and an expression returning lmx, and the same chapter says a variable of type lmx is a typed pointer, not a link; the book gives no result for plus on it, so record'),
    'M_link_c2': ('0', 'any reading gives the same answer: the operand is nonzero, a nonzero address or a nonzero value, and the logical not of a nonzero value is 0 (6.1, the prefix row at line 555)'),
    'M_link_c3': ('1', 'any reading gives the same answer: the tested operand is nonzero, a nonzero address or a nonzero value, so the conditional (6.1, line 563) selects its first branch, 1'),
}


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

    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(drafts), '| decisions:', counts)


if __name__ == '__main__':
    main()
