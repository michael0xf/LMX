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
R253 = "partial: value 50 on both roads from f4_07 (10 * (2 + 3), EXPRESSION_ALGORITHM.md:125; the same tree as the test). The fuse assertion (tensor.fuse == 50, line 270) is owed: fuse is not written on 226 (FUSION.ru.md:5 and TENSOR_EXPRESSIONS.md 7.40 make it a standard receiver). The tree shape (line 266) has no LMX form and stays host-only."
R278 = "owed (form: the named depth argument given twice). Duplicate supply is an error (L1_spec_en.md:200); the general rules refuse checks before the arguments are evaluated (html/LMX_semantics.en.md:1226; CORE.md:675), and a duplicate check never evaluates the depth expression. The named depth form is not written on 226. If the author reads 1226 as limited to unknown names, this becomes host-only."
R53 = "form: the test pins ABSENT for the omitted side at the transport layer (prepareInvocation; ABSENT at line 56, right at 57, depth at 58; the test is lines 53-58). The spec gives the value nil for an omitted side in operator notation (html/LMX_semantics.en.md:3747) and in an admitted registered form (html/LMX_semantics.en.md:648); the omitted side is unsupplied for required, and an explicit nil is supplied (html/LMX_semantics.en.md:3745; 648 says both in one sentence). Ruling of opus (27 Dec): the test stays form, because operator notation of a registered operation is not written in the kernel. The ordinary-call cases are programs f1_nil_a (refusal), f1_nil_b (record) and f1_nil_c (0), both roads."
R267 = "form: the same ruling as test 53 (opus, 27 Dec): the value nil for an omitted side is in html/LMX_semantics.en.md:3747 and 648, the supplied mark is in 3745, and operator notation of a registered operation is not written in the kernel, so the host check of the omitted side stays a form row. The ordinary-call part is covered by f1_nil_a, f1_nil_b and f1_nil_c (M1 folder)."
R111 = "split: the order assert (line 125, calls == ['source', 'start', 'step']) is host-only, because the contract defines no order (TERNARY_AND_SLICES.en.md:61: the order between start, stop and step is not defined). Lines 123-124 check the evaluated slice [0, 1, 2, 3] after the bound effects; the read of the length happens inside evaluated_slice (docs/spec/tools/ternary_slices_reference.py:99), and the slice index forms are not written on 226 (throws list), so that part is owed."
OVR[('M4', 253)] = dict(cat='owed', programs='f4_07', reason=R253)
OVR[('M2', 278)] = dict(cat='owed', programs='', reason=R278)
OVR[('M1', 53)] = dict(cat='owed', programs='f1_nil_a,f1_nil_b,f1_nil_c', reason=R53)
OVR[('M2', 267)] = dict(cat='owed', programs='f1_nil_a,f1_nil_b,f1_nil_c', reason=R267)
OVR[('M3', 111)] = dict(cat='owed', programs='', reason=R111)
OVR[('M5', 355)] = dict(cat='acceptance', acc='type_of_array', reason='same for the identity of the type: two []int of lengths 2 and 3 share one description (type_of_array.lm2, the row expected 0); the shapes (lines 358) are instance facts, not in this row')
OVR[('M5', 469)] = dict(cat='program', programs='f5_t469a,f5_t469b', reason='superseded (opus, 27 Dec) by ARRAY_STORAGE.en.md:679-686: the nested groups are admitted, the stream is 1 2 3 4, length 4 and v[1][0] is 3 on both roads (f5_t469a, f5_t469b). The refusal beside it, [[1 2 3]] into [][2]int (f5_t469c), is refused by the translator in form words (the extent [2] before a TYPE is not written in this position yet, as f5_05) and by the interpreter in words (the Array does not take that shape: a contract refusal); both count as ok under the refusal rule')

# M5 design pass, adjudicated 27 Dec (workflow waooew5e0: classification, then adversarial refutation, of the 227 rows)
OVR[('M5', 104)] = dict(cat='owed', programs='f5_t104', reason='finding: the program is written (expected 17 by html/LMX_semantics.en.md:1983 and :1987; docs/spec/CORE.md:11 says a pointer-valued RHS retains its TYPE). Both roads fail: the translator emits C that does not build (incompatible integer to pointer conversion assigning to int *, so the call result is taken as int); the interpreter refuses with the words the conversion table has no route from the TYPE of the value to the TYPE of the result. Both disagree with the declared return type: a defect, not a contract refusal and not a form limit')
OVR[('M5', 508)] = dict(cat='owed', programs='f5_t508', reason='finding: the program is written (expected 21 by docs/spec/ARRAY_STORAGE.ru.md:445 and :451). Translator gives 20 (finding-silent: after the store into slot 0 the name still reads the old record); interpreter crashes with exit -10 (finding-crash, reproduced on 27 Dec). Both roads fail; owed until the kernel answers')
OVR[('M5', 166)] = dict(cat='owed', programs='f5_t166', reason='form: the translator refuses with the words of the form note an operation whose operands only a conversion joins (lmx-dev/kernel-3/kernel/walk.lm2:32103, a form the walk does not write yet); the interpreter gives 5 (expected 5). One road only, so not a program')
OVR[('M5', 475)] = dict(cat='owed', programs='f5_t475', reason='form: the translator refuses with the same form note (lmx-dev/kernel-3/kernel/walk.lm2:32103); the interpreter gives 9 (expected 9). One road only, so not a program')
OVR[('M5', 188)] = dict(cat='owed', programs='f5_t188', reason='form: both roads refuse in form words: the translator with the same form note (walk.lm2:32103); the interpreter with an assignment between Arrays of different TYPEs is not interpreted yet (interpreter.lm2:3997-3998, an element TYPE lookup that returns 0)')
OVR[('M5', 313)] = dict(cat='owed', programs='f5_t313', reason='form: both roads refuse in form words (translator: an extent before a TYPE is not written in this position yet; interpreter: an index of this form is not interpreted yet); the contract requires 21 (docs/spec/ARRAY_STORAGE.ru.md:674-675 and :691-692)')
OVR[('M5', 488)] = dict(cat='owed', programs='f5_t488', reason='form: both roads refuse in form words (translator: no route from lmx to the []@ conversion, which docs/spec/ARRAY_STORAGE.ru.md:439-440 says the table admits; interpreter: a value that is no Array where an Array is wanted is not interpreted yet)')
OVR[('M5', 221)] = dict(cat='owed', programs='f5_t221a,f5_t221b,f5_t221c', reason='interpreter only by design (the compiled road does not check the index). f5_t221a and f5_t221b: the interpreter fails the index out of range as the implicit failure, a contract refusal (html/LMX_semantics.en.md:2187 and :3579; docs/spec/ARRAY_STORAGE.ru.md:493). f5_t221c: form (an index of this form is not interpreted yet), not a contract refusal')
OVR[('M5', 435)] = dict(cat='owed', programs='f5_t435', reason='interpreter only by design (the compiled road may write past the row); the interpreter refuses in form words (a list of lists as the value of an Array is not interpreted yet), so it does not confirm the contract refusal of contradictory explicit rows (docs/spec/ARRAY_STORAGE.ru.md:689 and :717)')
# coverage of the clean programs, 27 Dec (workflow wh3e0wn7i: cover and adversarial refutation; the host test assertions listed one by one)
OVR[('M5', 180)] = dict(cat='program', programs='f5_t180', reason='program: f5_t180 gives 9 on both roads; its lines 14-15 cover the three assertions of the host test (lines 180-186)')
OVR[('M5', 22)] = dict(cat='owed', programs='f5_01,f5_t022', reason='owed (program): f5_01 and f5_t022 give the LMX-visible facts on both roads (length 0, distinct instance, not fixed). Missing: sys.capacity(v) >= length(v) on a bare dynamic declaration (docs/spec/ARRAY_STORAGE.ru.md:227; html/LMX_semantics.en.md:2169); the exact 0 of line 30 is the host default')
OVR[('M5', 32)] = dict(cat='owed', programs='f5_02,f5_t032', reason='owed (program): f5_t032 gives 1010 on the interpreter and 242 modulo 256 on the translator. Missing: fixedness (line 34), the exact shape (2,3) with length 6 (line 35), the refusals of a fixed resize, reserve and capacity (lines 39-41; docs/spec/ARRAY_STORAGE.ru.md:224, :234-237). Author question: the unwritten-slot read (line 36) waits for the contradiction between html/LMX_semantics.en.md:133 and :365')
OVR[('M5', 43)] = dict(cat='owed', programs='f5_t043', reason='owed (program): f5_t043 gives 0 on both roads (line 45). Missing: fixedness (line 46), shape (2,0,3) (line 47), the capacity refusal of a fixed array (line 48); the resize refusal of a fixed array (lmx-dev/kernel-3/kernel/sys.lm2:265) is a program to write')
OVR[('M5', 115)] = dict(cat='owed', programs='f5_t115', reason='owed (program): f5_t115 gives 81 on both roads (lines 128-129). Missing: the typed-zero group (lines 130-137: a failed candidate, no change, typed zero to null, the pointed-to cell unchanged); html/LMX_semantics.en.md:1994 settles the zero as null, so this is a program')
OVR[('M5', 139)] = dict(cat='owed', programs='f5_t139', reason='owed (program): f5_t139 gives 64 on both roads. Missing: the exact address value (line 142: p := 16384 returns 16384 in full), the negative address (lines 143-144; a refusal once the author confirms it), the typed pointer into a void place and its readback (lines 147-148)')
OVR[('M5', 150)] = dict(cat='owed', programs='f5_t150', reason='owed (program): f5_t150 gives 7 on both roads (lines 158-159). Missing: the identity check (line 160: inner := @y then outer@@ gives 9; html/LMX_semantics.en.md:1987), the depth-two refusal (lines 161-162) and the no-change after it (lines 163-164)')
OVR[('M5', 214)] = dict(cat='owed', programs='f5_t214', reason='owed (interpreter): f5_t214 gives 3 on both roads (line 217: m[0][3] is flat index 3). Missing: the refusal of the out-of-range element (lines 218-219: m[2][0] is flat index 6 of 6), a refusal by the implicit failure (html/LMX_semantics.en.md:2187; docs/spec/ARRAY_STORAGE.ru.md:493); interpreter only, the compiled road does not check the index')
OVR[('M5', 249)] = dict(cat='owed', programs='f5_t249', reason='owed (interpreter): f5_t249 gives 66 on both roads (the values half of line 255). Missing: the shape (lines 253-254) and the origin labels (lines 256-257); one refusal program reading a[1][0] on [][]int is the only LMX-observable face of lines 253-254, interpreter only')
OVR[('M5', 259)] = dict(cat='owed', programs='f5_t259', reason='owed (interpreter): f5_t259 gives 943 on the interpreter and 175 modulo 256 on the translator (the values half of line 265 is covered). Missing: the shape (lines 263-265) and the row boundary; a refusal of a two-coordinate read on [][]int, interpreter only')
OVR[('M5', 370)] = dict(cat='owed', programs='f5_09,f5_t370', reason='owed (program): f5_t370 gives 66 on both roads, but line 372 (the shape) is overclaimed: the flat length does not fix the shape. Missing: a program that assigns m to a second [][3]int built from the rows form and reads an element back (line 375); a read of the derived first extent')
OVR[('M5', 384)] = dict(cat='owed', programs='f5_t384', reason='owed (program): f5_t384 gives 34 on both roads. Missing: the capacity queries (line 389 value 8, line 392), the query of a after sys.reserve (line 390); programs: sys.capacity(b) = 8 and sys.capacity(a) = 2 on the f5_t384 shape')
OVR[('M5', 394)] = dict(cat='owed', programs='f5_t394', reason='owed (program): f5_t394 gives 4 on both roads (the length of line 401). Missing: the storage identity without a move and capacity 6 (lines 399-401), the shape (2,2) of the (None, 2) array, the refusal of line 402; programs: capacity after sys.reserve(a, 6) and sys.resize(a, 4) (docs/spec/ARRAY_STORAGE.ru.md:233), the two-dimensional resize (:236)')
OVR[('M5', 405)] = dict(cat='owed', programs='f5_t405', reason='owed (program): f5_t405 gives 0 on both roads (the length of z), coverage none. Missing: the exact-shape assignment (line 410: docs/spec/ARRAY_STORAGE.ru.md:342-343) and the width rule (line 412: :790), both refusal programs whose refusal reason must be checked; line 407 needs a dynamic check')
OVR[('M5', 441)] = dict(cat='owed', programs='f5_t441', reason='owed (program): f5_t441 gives 12 on both roads (one read, m[3][2]). Missing: the full list of 12 values in order (line 445) and the refusal of a [][5]int (lines 446-447): both programs to write')
OVR[('M5', 449)] = dict(cat='owed', programs='f5_t449', reason='owed (program): f5_t449 gives 423 on both roads (three of the 48 values). Missing: the shape (4,2,2) (line 455) and the other values (line 456): programs that read the shape and all values')
OVR[('M5', 522)] = dict(cat='owed', programs='f5_t522', reason='owed (program): f5_t522 gives 13 on both roads. Missing: one read of dst[1] (line 531) and the store into the copy that must leave the source slot unchanged (lines 535-536): a program replacing dst[0] with @y and reading dst[0] and src[0]')
OVR[('M5', 538)] = dict(cat='owed', programs='f5_t538', reason='owed (program): f5_t538 gives 358 on the interpreter and 102 modulo 256 on the translator (the element values are covered). Missing: the identity of the lmx link array (lines 546-547: a program writing through one link and reading through the other, docs/spec/ARRAY_STORAGE.ru.md:437-438); the type and rank lines (541, 548) are host-only')
OVR[('M3', 100)] = dict(cat='owed', programs='f3_08a,f3_08b,f3_08c,f3_t100', reason='owed (program): f3_t100 gives 7 on both roads and f3_08a-c give 10, 20, 30. Missing: the other arm making no calls and the selected arm running exactly once (host line 106): a counter program in the shape of f3_08c. The host constant 3 is not a contract value')
# M5 rows 104 and 508 after the rewritten programs (27 Dec, rows-227-27dec-rewritten.tsv)
OVR[('M5', 104)] = dict(cat='program', programs='f5_t104', reason='program: f5_t104 (take in a group of its own, one return per group) gives 17 on both roads: calls = 1 (host line 112, the right side obtained once) and p@ = 7 (the address of target). The host identity of line 113 (pointer.value is target) is host-only; its LMX-visible face is p@ = 7')
OVR[('M5', 508)] = dict(cat='owed', programs='f5_t508,f5_t508b', reason='owed (program; a fault remains): the expectation 21 of the host test is the old model (WALK-NOTES section 73). The kernel rows say nothing is promised of a read after an edit on the compiled road (field_slot_replaced: 4 before the edit) and that the interpreter finds the field no more (interpreter_field_slot). f5_t508 with import: @layout gives 20 on the translator and a signal -10 on the interpreter (reproduced on 27 Dec); f5_t508b without the import line gives 20 and the words a path that names no one value is not interpreted yet')
# M5 cover run (27 Dec 2026): the 56 programs of the design workflow wer2192eh, refuted, run on both roads of kernel 227 (rows-227-27dec-cover.tsv)
OVR[('M5', 32)] = dict(cat='program', programs='f5_c032a,f5_c032b,f5_c032c,f5_c032d', reason="program: f5_c032a gives 67 on both roads (length 6, shape (2,3): the write at [1][0] is read at [0][3]); the fixed refusals of capacity (host 39), reserve (host 40) and resize (host 41) are refused on both roads by the contract words; the fixedness of host 34 shows in the refused resize")
OVR[('M5', 43)] = dict(cat='program', programs='f5_c043a,f5_c043b,f5_c043c,f5_c043d', reason="program: the fixed zero-extent array refuses resize (f5_c043a) and capacity (f5_c043b) on both roads; the equal-shape assignment gives 1 on both (f5_c043c); a source of another shape is refused on both roads (f5_c043d; the words differ: the translator names the shape, the interpreter reports the unhandled failure)")
OVR[('M5', 384)] = dict(cat='program', programs='f5_c384a', reason="program: f5_c384a gives 11 on both roads (the capacities of host lines 390 and 393: 8 and 2)")
OVR[('M5', 394)] = dict(cat='program', programs='f5_c394a,f5_c394b,f5_c394c,f5_c394d', reason="program: f5_c394a gives 44 on both roads (length 4, shape (2,2), host 402-404); the refused resize of host 403 is refused on both roads (f5_c394b); the capacity 6 after reserve and capacity >= length (f5_c394c, f5_c394d) give 1 on both roads")
OVR[('M5', 405)] = dict(cat='program', programs='f5_c405a,f5_c405b,f5_c405c,f5_c405d,f5_c405e', reason="program: f5_c405a and f5_c405b give 7 on both roads (the open second axis is not invented; the exact (2,0) operand is accepted); the refusals of host 411 (f5_c405c, f5_c405d) and of host 413 (f5_c405e, resize) are refused on both roads")
OVR[('M5', 115)] = dict(cat='owed', programs='f5_c115a,f5_c115b', reason="DEFECT (silent, 27 Dec): f5_c115a: a numeric address of a double admitted by the typed pointer @int is refused by the contract (html/LMX_semantics_guide.en.md:1093, :1095; ARRAY_STORAGE.ru.md:478), but the interpreter assigns it and answers 0; f5_c115b (null on the accepted path, 11 on both roads) agrees")
OVR[('M5', 139)] = dict(cat='owed', programs='f5_c139a,f5_c139b,f5_c139c', reason="DEFECT (27 Dec): f5_c139b: assign_obtained(-8) on a bare @ is admitted (ARRAY_STORAGE.ru.md:476) and the program answers 7 on the interpreter; the translator writes the integer into a void pointer without a cast and its C does not build (clang -Wint-conversion); f5_c139a (2) and f5_c139c (5) agree on both roads")
OVR[('M5', 150)] = dict(cat='owed', programs='f5_c150a,f5_c150b', reason="f5_c150a gives 9 on both roads; f5_c150b (a depth-two pointer of another TYPE, host 161-162, ProfileError) is refused by the interpreter in the contract words; the compiled road is not run for it (SKIP): owed for that road")
OVR[('M5', 214)] = dict(cat='owed', programs='f5_c214a', reason="f5_c214a: scalar_offset(source, (2, 0)) refused by the implicit failure of flat index 6 outside 0..5 (html/LMX_semantics.en.md:2187, :3579); the interpreter refuses; the compiled road is not run for it (SKIP): owed for that road")
OVR[('M5', 249)] = dict(cat='owed', programs='', reason="owed: the refusal of the open inner extent (a[1][0] on [][]int, host 254-256) is the kernel's words 'is not interpreted yet' (interpreter.lm2:5233), a limit, not the contract diagnostic; f5_c249a and f5_c249b were dropped by the refutation for that")
OVR[('M5', 259)] = dict(cat='owed', programs='', reason="owed: the contract diagnoses the missing geometry of [][]int at the consuming operation (docs/spec/ARRAY_STORAGE.en.md:723-725); the kernel refuses the same case only in the words 'is not interpreted yet' (a limit): f5_c259a and f5_c259b were dropped on the 27 Dec run for that reason")
OVR[('M5', 370)] = dict(cat='owed', programs='f5_c370a,f5_c370b', reason="f5_c370b gives 6 on both roads (host 376 as its LMX consequence); f5_c370a (first extent exactly 2, host 373; row 2 refused by the implicit failure) is refused by the interpreter only; the compiled road is not run for it (SKIP): owed for that road")
OVR[('M5', 441)] = dict(cat='owed', programs='f5_c441a,f5_c441b,f5_c441c,f5_c441d,f5_c441e,f5_c441f', reason="f5_c441a to d (121, 158, 231, 12) and f5_c441f (the axes refusal, host 447-448) agree on both roads; f5_c441e (no fifth row: m[4][0] past the end, host 445) is refused by the interpreter only (implicit failure); the compiled road is not run for it: owed")
OVR[('M5', 449)] = dict(cat='owed', programs='f5_c449a,f5_c449b,f5_c449c,f5_c449d,f5_c449e,f5_c449f,f5_c449g,f5_c449h,f5_c449i,f5_c449j,f5_c449k,f5_c449l,f5_c449m,f5_c449n,f5_c449o,f5_c449p,f5_c449q,f5_c449r', reason="f5_c449a to l (rows of graphs a, b and c: 112 each) and f5_c449m to o (element count 16) agree on both roads; f5_c449p to r (first extent 4: a[4] past the end, host 456) are refused by the interpreter only (implicit failure): owed for the compiled road")
OVR[('M5', 522)] = dict(cat='owed', programs='f5_c522a', reason="f5_c522a gives 9 on both roads (slot 1 of the copy is the same record, host 535). owed: the copy into slot 0 (host 539-540, a pointer right side written into a direct []@ element, dst[0] := @y) is written in no working program; f5_c522b was dropped by the refutation for that")
OVR[('M5', 538)] = dict(cat='owed', programs='f5_c538b', reason="f5_c538b gives 3 on both roads (the element count of the dense array, host 544; the values are f5_t538). owed: the links of host 550-551 (an []lmx array with an lmx initializer, indexing links) are written in no working program; f5_c538a was dropped for that")
OVR[('M5', 22)] = dict(cat='program', programs='f5_01,f5_t022,f5_c022a,f5_c022b', reason="program: f5_t022 (length 0, then a resize to 3 accepted, so the array is not fixed: host 28-29) gives 30 (its pass code) on both roads; f5_c022a (capacity >= length) gives 1 on both; f5_c022b (capacity = length, which is 0 with length 0: host 30) gives 1 on both; f5_01 (write 5, read 5) gives 5 on both")
OVR[('M5', 150)] = dict(cat='program', programs='f5_c150a,f5_c150b', reason="program: f5_c150a gives 9 on both roads; f5_c150b (a depth-two pointer of another TYPE, host 161-162, ProfileError) is refused by the interpreter in the contract words; the compiled road makes no automatic satisfies call (html/LMX_semantics.en.md:1517, section 9.1.4, Compiled L2 row), so there is no check there to owe (opus, 27 Dec)")
OVR[('M5', 214)] = dict(cat='owed', programs='f5_c214a', reason="owed for the compiled road: f5_c214a (scalar_offset(source, (2, 0)), flat index 6 outside 0..5) is refused by the interpreter as the implicit failure (html/LMX_semantics.en.md:2187, :3579). the book disagrees with itself on the index: html/LMX_semantics.en.md:3572 (section 16.1) says native L2 has no automatically added L3 checks and the index is an L3 wrapper check; :1517 (section 9.1.4) lists an array index among the checks native L2 makes while running. Opus to rule which governs; until then these rows stay owed for the compiled road")
OVR[('M5', 370)] = dict(cat='owed', programs='f5_c370a,f5_c370b', reason="f5_c370b gives 6 on both roads (host 376 as its LMX consequence); owed for the compiled road: f5_c370a (first extent exactly 2, host 373; row 2 refused by the implicit failure) is refused by the interpreter only. the book disagrees with itself on the index: html/LMX_semantics.en.md:3572 (section 16.1) says native L2 has no automatically added L3 checks and the index is an L3 wrapper check; :1517 (section 9.1.4) lists an array index among the checks native L2 makes while running. Opus to rule which governs; until then these rows stay owed for the compiled road")
OVR[('M5', 441)] = dict(cat='owed', programs='f5_c441a,f5_c441b,f5_c441c,f5_c441d,f5_c441e,f5_c441f', reason="f5_c441a to d (121, 158, 231, 12) and f5_c441f (the axes refusal, host 447-448) agree on both roads; owed for the compiled road: f5_c441e (no fifth row, m[4][0] past the end, host 445) is refused by the interpreter only. the book disagrees with itself on the index: html/LMX_semantics.en.md:3572 (section 16.1) says native L2 has no automatically added L3 checks and the index is an L3 wrapper check; :1517 (section 9.1.4) lists an array index among the checks native L2 makes while running. Opus to rule which governs; until then these rows stay owed for the compiled road")
OVR[('M5', 449)] = dict(cat='owed', programs='f5_c449a,f5_c449b,f5_c449c,f5_c449d,f5_c449e,f5_c449f,f5_c449g,f5_c449h,f5_c449i,f5_c449j,f5_c449k,f5_c449l,f5_c449m,f5_c449n,f5_c449o,f5_c449p,f5_c449q,f5_c449r', reason="f5_c449a to l (112 each) and f5_c449m to o (16) agree on both roads; owed for the compiled road: f5_c449p to r (first extent 4, a[4] past the end, host 456) are refused by the interpreter only. the book disagrees with itself on the index: html/LMX_semantics.en.md:3572 (section 16.1) says native L2 has no automatically added L3 checks and the index is an L3 wrapper check; :1517 (section 9.1.4) lists an array index among the checks native L2 makes while running. Opus to rule which governs; until then these rows stay owed for the compiled road")
OVR[('M5', 115)] = dict(cat='owed', programs='f5_c115a,f5_c115b', reason="DEFECT (silent, 27 Dec), owed on the interpreter: f5_c115a, a size_t that is the address of a double assigned to :@int, is refused by the contract (html/LMX_semantics_guide.en.md:1093, :1095; ARRAY_STORAGE.ru.md:478), but the interpreter assigns it and answers 0. The compiled road's 0 is as 9.1.4 allows (no automatic satisfies call there). f5_c115b (null on the accepted path, 11 on both roads) agrees")
OVR[('M5', 214)] = dict(cat='program', programs='f5_c214a', reason="program: f5_c214a (scalar_offset(source, (2, 0)), flat index 6 outside 0..5) is refused by the interpreter's implicit failure; native L2 omits automatic index checks, so the compiled road owes none: html/LMX_semantics.en.md:2187 ('L3 and interpreted L2 check the final index once against 0 <= k < length(array)'; 'Native L2 omits automatic checks'); the interpreter refuses by its implicit failure (opus, 27 Dec: the book does not contradict itself)")
OVR[('M5', 370)] = dict(cat='program', programs='f5_c370a,f5_c370b', reason="program: f5_c370b gives 6 on both roads (host 376 as its LMX consequence); f5_c370a (first extent exactly 2, host 373; row 2 refused by the implicit failure) is refused by the interpreter; native L2 omits automatic index checks, so the compiled road owes none: html/LMX_semantics.en.md:2187 ('L3 and interpreted L2 check the final index once against 0 <= k < length(array)'; 'Native L2 omits automatic checks'); the interpreter refuses by its implicit failure (opus, 27 Dec: the book does not contradict itself)")
OVR[('M5', 441)] = dict(cat='program', programs='f5_c441a,f5_c441b,f5_c441c,f5_c441d,f5_c441e,f5_c441f', reason="program: f5_c441a to d (121, 158, 231, 12) and f5_c441f agree on both roads; f5_c441e (no fifth row, m[4][0] past the end, host 445) is refused by the interpreter's implicit failure; native L2 omits automatic index checks, so the compiled road owes none: html/LMX_semantics.en.md:2187 ('L3 and interpreted L2 check the final index once against 0 <= k < length(array)'; 'Native L2 omits automatic checks'); the interpreter refuses by its implicit failure (opus, 27 Dec: the book does not contradict itself)")
OVR[('M5', 449)] = dict(cat='program', programs='f5_c449a,f5_c449b,f5_c449c,f5_c449d,f5_c449e,f5_c449f,f5_c449g,f5_c449h,f5_c449i,f5_c449j,f5_c449k,f5_c449l,f5_c449m,f5_c449n,f5_c449o,f5_c449p,f5_c449q,f5_c449r', reason="program: f5_c449a to o agree on both roads (112 and 16); f5_c449p to r (a[4] past the end, host 456) are refused by the interpreter's implicit failure; native L2 omits automatic index checks, so the compiled road owes none: html/LMX_semantics.en.md:2187 ('L3 and interpreted L2 check the final index once against 0 <= k < length(array)'; 'Native L2 omits automatic checks'); the interpreter refuses by its implicit failure (opus, 27 Dec: the book does not contradict itself)")
# M3 line 100 and M6 lines 234, 248 (27 Dec 2026, workflow wf_bc806ae5-ccc; run on both roads of 227)
OVR[('M3', 100)] = dict(cat='program', programs='f3_08a,f3_08b,f3_08c,f3_t100,f3_c100a,f3_c100b', reason='program: f3_c100a and f3_c100b give 130 and 110 on both roads (the counted arms: the selected arm runs once and the other arms make no calls, docs/spec/TERNARY_AND_SLICES.en.md:10); f3_08c gives 30 for the (0 0) selection (host 105, docs/spec/examples/expression_slices/README.md:19); the failure of the selected yes arm (host 109) is f3_t100 (7 on both roads); host-only: lines 101-104 (the host list, the lambda helper, the RawOccurrence wrappers), 107-108 (the SliceFailure class) and the assertRaises helper of 109; the constant 3 is not a contract value')
OVR[('M6', 248)] = dict(cat='program', programs='f6_c248a,f6_c248b', reason='program: f6_c248a (the capacity query of the fixed instance is refused on both roads, host 253; docs/spec/ARRAY_STORAGE.en.md:243) and f6_c248b (the capacity query of the dynamic instance is answered, and capacity >= length: host 255-256; docs/spec/ARRAY_STORAGE.en.md:230) agree on both roads; host-only: line 254 (a constructor capacity argument, no LMX form) and line 257 (capacity_entry, a host attribute); the exact 2 of line 256 is not contract-stated (docs/spec/ARRAY_STORAGE.en.md:228, :807-808), so the existing f6_t248 (expected 2) is a host default and is not counted as its cover')
OVR[('M6', 234)] = dict(cat='owed', programs='f6_c234a,f6_c234b,f6_c234d,f6_c234e', reason="owed (form): f6_c234b (length 4), f6_c234d (capacity refused on the fixed destination) and f6_c234e (the source stays its own instance, 15) agree on both roads; f6_c234a (the alias reads 5 6 7 8: the destination keeps its instance, 15) gives 15 on the translator, while the interpreter answers in kernel words ('a place of this TYPE is not interpreted yet': a limit, not the contract's diagnosis); owed: the parent equality of host 235-236 (no LMX equality form for references is stated), the descriptor snapshot of host 239-244 (the result type of sys.descriptor is not stated), and the storage identity of host 239 and 243 (sys.storage is written in no working program; f6_c234c dropped by the refutation)")
# M6 lines 234 and 248 after opus's decisions (27 Dec 2026): f6_t248 removed; the interpreter's alias debt goes to mac-numbers
OVR[('M6', 248)] = dict(cat='program', programs='f6_c248a,f6_c248b', reason='program: f6_c248a (the capacity query of the fixed instance is refused on both roads, host 253; docs/spec/ARRAY_STORAGE.en.md:243) and f6_c248b (the capacity query of the dynamic instance is answered, and capacity >= length: host 255-256; docs/spec/ARRAY_STORAGE.en.md:230) agree on both roads; host-only: line 254 (a constructor capacity argument, no LMX form) and line 257 (capacity_entry, a host attribute); the exact value 2 of line 256 is not stated by the contract (docs/spec/ARRAY_STORAGE.en.md:228, :807-808), so no program asserts it; f6_t248 (expectation 2) is removed (opus, 27 Dec)')
OVR[('M6', 234)] = dict(cat='owed', programs='f6_c234a,f6_c234b,f6_c234d,f6_c234e', reason="owed (interpreter, mac-numbers): f6_c234a (the alias of a rank-two array, 15): the translator gives 15, the interpreter answers in kernel words ('a place of this TYPE is not interpreted yet'), its debt by opus (27 Dec); f6_c234b (length 4), f6_c234d (capacity refused on the fixed destination) and f6_c234e (15) agree on both roads; to examine again after the five queries of 229: sys.storage of host 239 and 243 (no working program writes it; f6_c234c dropped) and sys.descriptor of host 239-244 (its result type is not stated); the parent equality of host 235-236 (no LMX equality form for references is stated)")
# M1 lines 60 and 95 after the manifest fixes (27 Dec 2026): the manifest now carries every disposition; the f1_11 citation is corrected
OVR[('M1', 60)] = dict(cat='owed', programs='', reason='owed (form): no program; the LMX behaviour it stands for is an admission diagnostic that needs a depth form, which the kernel does not write on 226; classed owed to match test 6; its disposition row is now in the M1 manifest. If the author treats transport identity checks as host-only, this moves to host_only')
OVR[('M1', 95)] = dict(cat='owed', programs='f1_11', reason='owed (form): f1_11 expectation pending by fable_pc. Its manifest citation is corrected: 005_lazy_depth line 16 has its depth in the unselected arm only, and the depth values differ (header 1, get() returns 0, the test obtains 2 at test line 99)')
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
