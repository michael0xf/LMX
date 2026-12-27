#!/usr/bin/env python3
# mac-haiku, 27 Dec 2026: corrected dispositions of the six Python models.
# Input: dispositions-first-pass.tsv (the first pass of the workflow, kept unchanged).
# Output: dispositions.tsv (one row per test row of each model) and summary.md.
# Rules: acceptance only when every cited row is judged "same"; a partial row makes the test
# owed (partial); program only when my program answers the LMX-visible behaviour on both roads;
# host-only only when no LMX-visible rule is cited; owed otherwise.
import csv, json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST = os.path.join(HERE, 'dispositions-first-pass.tsv')
OUT = os.path.join(HERE, 'dispositions.tsv')
SUMMARY = os.path.join(HERE, 'summary.md')

VERDICT = {
    # acceptance-check verdicts (from the rows' notes and test names; rows were not run here)
    'postfix_update': 'part', 'family_types': 'no', 'array_computed': 'part',
    'array_three_axes': 'same', 'array_pointer': 'same', 'sys_array_fixed': 'part',
    'sys_array_grow': 'part', 'array_literal': 'part', 'array_flat_six': 'part',
    'array_listed_structures': 'part', 'arrays_growth_int_m07': 'part',
    'array_links_copy': 'part', 'array_fill': 'part', 'array_block_copy': 'part',
    'array_literal_call_and': 'no', 'group_arrays': 'part', 'array_assign': 'part',
    'array_resized': 'part', 'array_declared_from_array': 'part',
    'array_two_axes_index': 'same', 'array_of_structures': 'no',
    'array_count_interpreter': 'same', 'type_of_array': 'part', 'sizeof_array': 'part',
    'array_dynamic_refused': 'part', 'array_dynamic_fits': 'part',
    # judged here from the cited Python test and the row note
    'refused_no_left': 'same', 'refused_no_right': 'part', 'linear_grouping': 'part',
    'power_fold_constants': 'part', 'group_assign': 'same', 'rule_s1990_01a': 'same',
    'rule_s2093_01a': 'part', 'sys_array_moved_storage': 'part',
}

OVR = {
    ('M2', 69): dict(cat='program', programs='f2_01', reason='f2_01 gives 88 on both roads; postfix_update (row 106) covers the postfix step only; the host event log and identity lines are not LMX-visible'),
    ('M2', 72): dict(cat='program', programs='f2_02', reason='f2_02 gives 78 on both roads; postfix_update covers the postfix step only; the host event log and identity lines are not LMX-visible'),
    ('M2', 75): dict(cat='program', programs='f2_03', reason='f2_03 gives 66 on both roads; postfix_update covers the prefix decrement only; the host event log and identity lines are not LMX-visible'),
    ('M2', 78): dict(cat='program', programs='f2_04', reason='f2_04 gives 76 on both roads; postfix_update covers the postfix decrement only; the host event log and identity lines are not LMX-visible'),
    ('M2', 97): dict(cat='owed', reason='partial: f2_08 gives 5 on both roads (the absent default only); the explicit-zero contrast needs a depth form, pending by fable_pc'),
    ('M2', 167): dict(cat='owed', reason='partial: f2_05 covers one of the four operand names that the loop checks (lines 168-174)'),
    ('M2', 175): dict(cat='program', programs='f2_12', reason='f2_12 gives 1112 on both roads: the compound place is resolved once; the host call list (line 185) is not LMX-visible'),
    ('M2', 220): dict(cat='owed', reason='an error at intake of the current actual stops the later effects (OPERATION_FORMS.md:255); not written as a program'),
    ('M2', 227): dict(cat='owed', reason='a failed step propagates its real failure without a partial success (LMX_semantics.en.md:1407-1408); no program with a failing step'),
    ('M2', 238): dict(cat='owed', reason='a failed admission propagates its real failure (LMX_semantics.en.md:1407-1408; html/LMX_semantics.en.md:2479); no program'),
    ('M2', 267): dict(cat='owed', reason='the omitted side receives nil and an explicit nil supplies it (OPERATION_FORMS.md:253); the test pins ABSENT on the host'),
    ('M2', 313): dict(cat='owed', programs='f2_15', reason='f2_15 is refused on the interpreter in words ("a write to what is no place of an activation is not interpreted yet"), so it is not a program'),
    ('M3', 100): dict(cat='owed', programs='f3_08a,f3_08b,f3_08c', reason='partial: f3_08a-c give 10, 20, 30 on both roads (value part); the failure part (lines 107-109) is LMX-visible (html/LMX_semantics.en.md:1795) and not written as a program'),
    ('M4', 76): dict(cat='owed', reason='partial: the prefix half is covered by a program; the suffix check plan(5, "++") at line 78 is not'),
    ('M4', 84): dict(cat='acceptance', acc='refused_no_left', reason='same: an operation without its left operand is refused (row note); the test asks for the refusal, not a prefix reading'),
    ('M4', 88): dict(cat='owed', reason='partial: refused_no_right covers the missing right operand; ("neg",) and ("++", 1) at line 89 are not covered'),
    ('M4', 213): dict(cat='program', programs='f4_01,f4_03', reason='f4_01 gives 7 (1 + 2 * 3) and f4_03 gives 512 (2 ** 3 ** 2) on both roads: priority and right association; power_fold_constants does not show association'),
    ('M4', 217): dict(cat='program', programs='f4_05', reason='recorded only: f4_05 gives 0 on both roads with no contract value; the test asserts shapes only (lines 218-219)'),
    ('M4', 221): dict(cat='owed', reason='partial: linear_grouping shows another case; linear(1 + 2 * 3) = 9 (EXPRESSION_ALGORITHM.md:93) is not a program yet'),
    ('M4', 375): dict(cat='owed', reason='LMX-visible: only the selected occurrence is requested, and the unselected call never runs (html/LMX_semantics.en.md:1793-1796)'),
    ('M4', 423): dict(cat='owed', reason='LMX-visible: the grouper passes one whole left and one whole right group (html/LMX_semantics.en.md:2486; the JSON case at line 494)'),
    ('M4', 470): dict(cat='owed', reason='LMX-visible: assignment checks count, shape and admission before the first store (html/LMX_semantics.en.md:2486); the classification is a judgment'),
    ('M4', 165): dict(cat='owed', reason='LMX-visible: the required rule for a side that the code requires (OPERATION_FORMS.md:191)'),
    ('M4', 431): dict(cat='owed', programs='f4_14', reason='f4_14 is refused on the interpreter in words ("a write to what is no place of an activation is not interpreted yet"), so it is not a program'),
    ('M4', 457): dict(cat='acceptance', acc='group_assign', reason='same for the result (a=2, b=3, c=1 after every read, then the writes); the event log is host-only'),
    ('M5', 267): dict(cat='owed', programs='f5_05', reason='f5_05 is refused in words on the translator road (an extent before TYPE is not written, line 6)'),
    ('M5', 421): dict(cat='owed', programs='f5_05', reason='f5_05 is refused in words on the translator road (an extent before TYPE is not written, line 6)'),
    ('M5', 458): dict(cat='owed', programs='f5_05', reason='f5_05 is refused in words on the translator road (an extent before TYPE is not written, line 6)'),
    ('M5', 22): dict(cat='owed', programs='f5_01', reason='partial: f5_01 declares only the fixed v :[3]int; the dynamic (None,) declaration (lines 25-31) is not covered'),
    ('M5', 32): dict(cat='owed', programs='f5_02', reason='partial: the zero-fill check reads the model sentinel UNWRITTEN_ELEMENT (line 36), not an LMX value'),
    ('M5', 370): dict(cat='owed', programs='f5_09', reason='partial: f5_09 uses the rows form; the flat G((1..6)) with axes (None, 3) (line 371) is not covered'),
    ('M5', 355): dict(cat='owed', reason='partial: type_of_array shows the two descriptions; the equality of two []int types (line 355) is not shown'),
    ('M5', 394): dict(cat='owed', reason='partial: arrays_growth_int_m07 covers the length; the storage identity without a move, capacity 6 (line 401) and the ShapeDiagnostic (line 402) are not shown'),
    ('M5', 214): dict(cat='owed', reason='partial: array_two_axes_index covers the identity m[0][3] = m[1][0]; the scalar_offset ShapeDiagnostic (line 219) is outside the row'),
    ('M5', 405): dict(cat='owed', reason='partial: rule_s2093_01a covers (0, None) and (2, 0); (None, 3) giving (0, 3) (lines 411-412) is not covered'),
    ('M5', 71): dict(cat='acceptance', acc='rule_s1990_01a', reason='same: copy into the existing storage, preserving descriptor, parent, TypeRef, length and storage pointer (rule_s1990_01a)'),
    ('M5', 469): dict(cat='host-only', reason='the rank-two refusal of the model call with three group levels (axes (None, 2)); not the rank-one clause of f5_07; the LMX rank-two refusal is not written yet (open)'),
    ('M6', 314): dict(cat='host-only', reason='borderline: the only contract text is the error-list clause (ARRAY_EXPRESSIONS.ru.md:265), which states no LMX form'),
    ('M6', 37): dict(cat='owed', programs='', reason='owed: the form .(1)[*] is pending by fable_pc; MANIFEST maps f6_04 here, but f6_04 is the .(1)* form of line 45'),
}

# host-only tests whose cited contract states an LMX rule: owed, not host-only
HOST_TO_OWED = {
    ('M5', 43): 'ARRAY_STORAGE.ru.md:224, :645-647', ('M5', 104): 'ARRAY_STORAGE.ru.md:690',
    ('M5', 115): 'html/LMX_semantics.en.md:1987', ('M5', 139): 'html/LMX_semantics.en.md:1987',
    ('M5', 150): 'html/LMX_semantics.en.md:1987', ('M5', 180): 'html/LMX_semantics.en.md:1987',
    ('M5', 166): 'ARRAY_STORAGE.ru.md:436-439', ('M5', 188): 'ARRAY_STORAGE.ru.md:436-439',
    ('M5', 249): 'ARRAY_STORAGE.ru.md:589-596', ('M5', 259): 'ARRAY_STORAGE.ru.md:592-600',
    ('M5', 313): 'ARRAY_STORAGE.ru.md:674-675, :691-692', ('M5', 327): 'ARRAY_STORAGE.ru.md:651-656',
    ('M5', 384): 'ARRAY_STORAGE.ru.md:230-231', ('M5', 435): 'ARRAY_STORAGE.ru.md:688-689',
    ('M5', 441): 'ARRAY_STORAGE.ru.md:104-106', ('M5', 449): 'ARRAY_STORAGE.ru.md:624-625, :681-689',
    ('M5', 475): 'ARRAY_STORAGE.ru.md:804-805', ('M5', 488): 'ARRAY_STORAGE.ru.md:439-440',
    ('M5', 508): 'ARRAY_STORAGE.ru.md:436-439', ('M5', 522): 'ARRAY_STORAGE.ru.md:806-807',
    ('M5', 538): 'ARRAY_STORAGE.ru.md:429-432',
}
for key, cite in HOST_TO_OWED.items():
    OVR[key] = dict(cat='owed', reason='LMX-visible rule cited (' + cite + '); no program or row covers it')

# second pass: mac-finder's four asserts (Workflow wuf4x5nvk) and opus's rule on the order of the slice bounds
R469 = "host-only, pending the author: the test asserts ShapeDiagnostic for ints(nested, axes=(None, 2)) on three group levels at rank two (lines 470-472; rank 2 is the default of the helper ints, line 17). ARRAY_STORAGE.en.md:682-686 reads both ways (a flat remainder at any depth; explicit boundaries are checked) and no sentence states the refusal. The model refuses at array_storage_reference.py:280-281, a rule the spec does not state. Author ruling needed: does a group inside the last axis break an explicit boundary?"
R253 = "partial: value 50 on both roads from f4_07 (10 * (2 + 3), EXPRESSION_ALGORITHM.md:125; the same tree as the test). The fuse assertion (tensor.fuse == 50, line 270) is owed: fuse is not written on 226 (FUSION.ru.md:5 and TENSOR_EXPRESSIONS.md 7.40 make it a standard receiver). The tree shape (line 266) has no LMX form and stays host-only."
R278 = "owed (form: the named depth argument given twice). Duplicate supply is an error (L1_spec_en.md:200); the general rules refuse checks before the arguments are evaluated (html/LMX_semantics.en.md:1226; CORE.md:675), and a duplicate check never evaluates the depth expression. The named depth form is not written on 226. If the author reads 1226 as limited to unknown names, this becomes host-only."
R53 = "owed (form: depth forms, pending by fable_pc). The test pins ABSENT for the omitted side at the transport layer (prepareInvocation; ABSENT at line 56, right at 57, depth at 58). OPERATION_FORMS.md:253 gives the omitted side nil; the reference docstring says the adapter passes None (operation_call_reference.py:85). Author ruling needed: nil or ABSENT."
R267 = "owed (blocked: the author's ruling on nil or ABSENT for the omitted side: OPERATION_FORMS.md:253 says nil, and invoke_method counts any non-ABSENT value as supplied, operation_call_reference.py:92). The test checks host CallFrame values."
R111 = "split: the order assert (line 125, calls == ['source', 'start', 'step']) is host-only, because the contract defines no order (TERNARY_AND_SLICES.en.md:61). The length read after the bound effects (lines 123-124) is owed: the slice index forms are not written on 226 (throws list)."
OVR[('M5', 469)] = dict(cat='host-only', reason=R469)
OVR[('M4', 253)] = dict(cat='owed', programs='f4_07', reason=R253)
OVR[('M2', 278)] = dict(cat='owed', programs='', reason=R278)
OVR[('M1', 53)] = dict(cat='owed', programs='f1_nil_a,f1_nil_b,f1_nil_c', reason=R53)
OVR[('M2', 267)] = dict(cat='owed', reason=R267)
OVR[('M3', 111)] = dict(cat='owed', programs='', reason=R111)
OVR[('M5', 355)] = dict(cat='acceptance', acc='type_of_array', reason='same for the identity of the type: two []int of lengths 2 and 3 share one description (type_of_array.lm2, the row expected 0); the shapes (lines 358) are instance facts, not in this row')
OVR[('M5', 469)] = dict(cat='program', programs='f5_t469a,f5_t469b', reason='superseded (opus, 27 Dec) by ARRAY_STORAGE.en.md:679-683: the nested groups are admitted, the stream is 1 2 3 4, length 4 and v[1][0] is 3 on both roads (f5_t469a, f5_t469b). The refusal beside it, [[1 2 3]] into [][2]int (f5_t469c), is refused by the interpreter with the shape diagnostic; the translator refuses it with the unequal-row words of the form (see M5 267)')

KINDS = json.load(open(os.path.join(HERE, 'owed-kinds.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'owed-kinds.json')) else {}
MODELS = ['M1', 'M2', 'M3', 'M4', 'M5', 'M6']
rows = []
with open(FIRST, encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        m = re.search(r'M(\d)', r['model']).group(0)
        rows.append(dict(model=m, file=r['file'], line=int(r['line']), test=r['test'],
                         cat=r['category'], programs=[p for p in r['programs'].split(',') if p],
                         acc=[a for a in r['acceptance'].split(',') if a],
                         contract=r['contract'], reason=r['reason'], first=r['category']))
unknown = []
for r in rows:
    key = (r['model'], r['line'])
    if key in OVR:
        o = OVR[key]
        r['cat'] = o['cat']
        if 'programs' in o:
            r['programs'] = [p for p in o['programs'].split(',') if p]
        if 'acc' in o:
            r['acc'] = [o['acc']]
        r['reason'] = o['reason']
        continue
    if r['cat'] == 'acceptance':
        verdicts = {a: VERDICT.get(a, 'UNKNOWN') for a in r['acc']}
        if 'UNKNOWN' in verdicts.values():
            unknown.append((r['model'], r['line'], r['test'], verdicts))
        if all(v == 'same' for v in verdicts.values()):
            continue
        r['cat'] = 'owed'
        r['reason'] = ('partial acceptance only (' + ', '.join(f'{a}: {v}' for a, v in verdicts.items())
                       + '); the rest of the test is not covered: ' + r['reason'])
    if r['cat'] == 'owed' and not r['reason'].startswith('partial') and r['cat'] == 'owed':
        pass

with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['model', 'file', 'line', 'test', 'category', 'programs', 'acceptance', 'contract', 'reason', 'first_pass', 'owed_kind', 'owed_note'])
    for r in rows:
        k = KINDS.get(f"{r['model']}:{r['line']}", {}) if r['cat'] == 'owed' else {}
        w.writerow([r['model'], r['file'], r['line'], r['test'], r['cat'], ','.join(r['programs']),
                    ','.join(r['acc']), r['contract'], r['reason'], r['first'], k.get('kind', ''), k.get('note', '')])

summary = []
summary.append('| Model | Tests in all | Acceptance row (name) | Program (ids) | Host only | Owed (of which partial) |')
summary.append('|---|---:|---|---|---:|---:|')
for m in MODELS:
    rs = [r for r in rows if r['model'] == m]
    acc = sorted({a for r in rs if r['cat'] == 'acceptance' for a in r['acc']})
    prog = sorted({p for r in rs if r['cat'] == 'program' for p in r['programs']})
    host = [r for r in rs if r['cat'] == 'host-only']
    owed = [r for r in rs if r['cat'] == 'owed']
    part = [r for r in owed if r['reason'].startswith('partial')]
    summary.append(f"| {m} | {len(rs)} | {len([r for r in rs if r['cat']=='acceptance'])}: {', '.join(acc) or '-'} | "
                   f"{len([r for r in rs if r['cat']=='program'])}: {', '.join(prog) or '-'} | {len(host)} | "
                   f"{len(owed)} ({len(part)}) |")
summary.append('')
summary.append('| Model | owed: program | owed: form | owed: interpreter | owed: draft or pending |')
summary.append('|---|---:|---:|---:|---:|')
for m in MODELS:
    ks = [KINDS.get(f"{r['model']}:{r['line']}", {}).get('kind', '') for r in rows if r['model'] == m and r['cat'] == 'owed']
    p, fo, it = ks.count('program'), ks.count('form'), ks.count('interpreter')
    summary.append(f'| {m} | {p} | {fo} | {it} | {len(ks) - p - fo - it} |')
with open(SUMMARY, 'w', encoding='utf-8') as f:
    f.write('\n'.join(summary) + '\n')
print('\n'.join(summary))
changed = [(r['model'], r['line'], r['first'], r['cat']) for r in rows if r['first'] != r['cat']]
print('changed rows:', len(changed))
for c in changed: print('  ', c)
print('unknown acceptance names:', unknown)
print('rows:', len(rows))
