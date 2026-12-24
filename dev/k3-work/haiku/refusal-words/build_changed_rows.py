# build_changed_rows.py (haiku, 24 December 2026): the refusal rows of the table of 3626c468f (c81693b3d kernel) with the words that say why and the place
# the tool prints (`refused:N WORDS in Name\method`), and the rows whose words do not speak of what their note is about, which stay with their number
# and go to their owners. Reads refused-635.tsv (scratch) and the decisions below; writes changed-rows-c81693b3d.tsv and rows-for-owners-c81693b3d.tsv.
import os, sys
SCRATCH = sys.argv[1]           # the folder of refused-635.tsv
OUTDIR = sys.argv[2]            # this folder
# case: (words, place or '') for the rows whose words speak of the row's note; the words are the tool's own text, substrings of what it said
KEEP = {
 'test_expression': ('a form is not written yet: test', 'CheckExpression\\run'),
 'test_unreadable': ('a form is not written yet: test', 'CheckUnreadable\\run'),
 'refused_two_values': ('a single declaration has one value', 'RefusedTwo\\run'),
 'refused_return_values': ('return: takes one value', 'RefusedReturn\\run'),
 'refused_call_scalar': ('the name is no method and no place that holds one', 'RefusedCall\\counted\\take'),
 'refused_index_scalar': ('the item indexed is a scalar', 'RefusedIndex\\run'),
 'refused_type_names_nothing': ('the TYPE of the place names nothing', 'RefusedType\\run'),
 'refused_no_right': ('the operation has no right operand', 'RefusedRight\\run'),
 'refused_no_left': ('the operation has no left operand', 'RefusedLeft\\run'),
 'absent_store': ('the place has no value to be written', 'AbsentStore\\run'),
 'absent_step': ('the place has no value to be written', 'AbsentStep\\run'),
 'refused_no_left_statement': ('the operation has no left operand', 'RefusedStatement\\run'),
 'refused_test_zero': ('the check of the build positive returned 0: the build stops', ''),
 'refused_test_no_input': ('more arguments than the method has inputs', ''),
 'arrays_growth_int_m07': ('the sys operations are not written in this slice', ''),
 'arrays_growth_pointer_m14': ('the sys operations are not written in this slice', ''),
 'arrays_growth_structure_m20': ('the sys operations are not written in this slice', ''),
 'registry_mixed': ('a registry that holds a method beside a declaration line', 'immutable\\prototype'),
 'refused_test_throws': ('the check of the build positive threw Halt: the build stops', ''),
 'refused_test_returns_two': ('the check of the build positive returned 2: the build stops', ''),
 'refused_test_returns_minus': ('the check of the build positive returned -1: the build stops', ''),
 'refused_test_second': ('the check of the build second returned 2: the build stops', ''),
 'refused_test_override': ('the check of the build positive returned 0: the build stops', ''),
 'refused_test_two_calls': ('the check of the build positive returned 0: the build stops', ''),
 'refused_pointer_long': ('the conversion table has no route from the TYPE of the initial value to the declared TYPE p', 'RefusedPointerLong\\run'),
 'refused_choose_operation': ('the TYPE of the operation is one on one platform of the product and another on another', 'RefusedChooseOperation\\run'),
 'refused_automatic_operation': ('an input of the automatic TYPE', 'RefusedAutomaticOperation\\run'),
 'decimal_sum': ('the library of this method is not among the components of the build (packages: numbers)', 'NumbersDecimalSum\\check\\run'),
 'axes_64_declared': ('an Array has more axes than a size can count', 'LimAxes64\\run'),
 'overflow_declared': ('the written extents of an Array multiply to more elements than a size can count', 'LimOverflow\\run'),
 'over_limit_declared': ('the written extents of an Array multiply to more elements than a size can count', 'LimOverLimit\\run'),
 'nested_count': ('the two Structures have different numbers of fields', 'NestedCount\\run'),
 'refused_no_common_type': ('there is no common TYPE for these two', 'RefusedNoCommonType\\take\\go'),
 'post_refused': ('answer: leads to a method that is not there', 'PostRefused\\run'),
 'post_address_refused': ('an address of this Thread is nothing in another', 'PostAddress\\turn'),
 'array_literal_call_and': ('an Array actual that is no named Array', 'ArrayLiteralCallAnd\\run'),
 'array_literal_call_loop': ('an Array actual that is no named Array', 'ArrayLiteralCallLoop\\run'),
 'group_return_not_written': ('a group returned by a call, assigned to a group', 'GroupReturnNotWritten\\run'),
 'nil_not_written': ('a form is not written yet: name nil', 'operators\\acceleration'),
 'decimal_place_refused': ('a decimal is not taken by a place of the TYPE int', 'DecimalPlaceRefused\\run'),
 'decimal_from_double_refused': ('the conversion table has no route from the TYPE of the initial value to the declared TYPE d', 'DecimalFromDoubleRefused\\run'),
 'decimal_written_refused': ('34 significant digits at most', 'DecimalWrittenRefused\\run'),
 'bare_call': ('the name is not declared Platform', 'BareCall\\run'),
 'bare_path': ('the name is not declared Exchange', 'BarePath\\run'),
 'bare_type': ('the TYPE of the place names nothing Exchange', 'BareType\\run'),
 'root_until_none': ('until closes no block', 'RootNone\\run'),
 'double_pow': ('the library of this method is not among the components of the build (packages: numbers)', 'Cell\\calc'),
 'power_exponent_refused': ('a power with an exponent that is no int', 'PowerExponentRefused\\run'),
 'array_pointer_refused': ('an Array place takes an Array value, not a pointer to one', 'ArrayPointerRefused\\run'),
 'root_place_local': ('a Structure declares no variables of its own TYPE', 'RootPlaceLocal\\run'),
 'bigint_method_local': ('a bigint is not written in the code of a method yet', 'BigintMethodLocal\\Probe\\calc'),
 'bigint_into_int': ('a bigint is not written in the code of a method yet', 'BigintIntoInt\\run'),
 'each_by_value': ('`each` over an Array of Structures held by value', 'EachByValue\\run'),
 'root_unresolved_dot': ('the name is not declared sys.noSuchTable', 'Try\\run'),
 'root_unresolved_dot_known': ('the name is not declared sys.operators', 'Try\\run'),
}
# rows whose note names a subject that the tool's words do not name: they stay with their number and go to their owners
OWNERS = {
 'refused_eq': 'the note names == as the refused operation; the tool says only that the rules of the operations refuse the expression (exit 9)',
 'refused_test_of_requirement': 'the note names a check of a requirement; the tool names a check of the build (positive) that returns 0',
 'refused_test_in_code': 'the note names a check among the statements; the tool says only that the check of the build returns 0',
 'refused_test_requirement_two': 'the note names a check of a requirement; the tool names a check of the build (positive) that returns 2',
 'refused_test_requirement_minus': 'the note names a check of a requirement; the tool names a check of the build (positive) that returns -1',
 'root_call_write': 'the note names a write to a pointer of the root; the tool names a field that is a declaration not one record (sumPtr)',
 'kw_dot': 'the note names the dot; the tool says the place is immutable (LMX_semantics :1548)',
 'kw_dot_compound': 'the note names a compound write by the dot; the tool says the place is immutable (LMX_semantics :1548)',
 'kw_bare': 'the note names the bare path (a backslash path); the tool says a form is not written yet: path_level status',
 'kw_bare_compound': 'the note names a compound write by the bare path; the tool says a form is not written yet: path_level status',
 'root_until_call': 'the note names a call that is not taken as a loop body; the tool says until closes no block (the call bump)',
 'bare_thread_path': 'the note names Thread and the bare path to the kernel group; the tool says a form is not written yet: path_level status',
 'root_block_length': 'the note names the length of a declaring block; the tool names a block of a TYPE as a value int',
 'root_place_formal': 'the note names a Structure that declares no variables of its TYPE; the tool names an input of the group with no TYPE text for its header',
 'bigint_into_pointer': 'the note names a bigint read into a pointer place of Arrays; the tool says a view is taken of a Structure or an Array',
}
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(SCRATCH, 'refused-635.tsv'), encoding='utf-8') if l.strip()]
seen = {r[0] for r in rows}
assert set(KEEP) | set(OWNERS) == seen and not (set(KEEP) & set(OWNERS)), (set(KEEP) | set(OWNERS)) ^ seen
changed, owners = [], []
for case, file_, entry, expected, note in rows:
    num = expected.split(':', 1)[1]
    if case in KEEP:
        words, place = KEEP[case]
        exp = f'refused:{num} {words}' + (f' in {place}' if place else '')
        changed.append((case, file_, entry, exp, note))
    else:
        owners.append((case, file_, entry, expected, note, OWNERS[case]))
with open(os.path.join(OUTDIR, 'changed-rows-c81693b3d.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Refusal rows with the words that say why and the place the tool prints (haiku, 24 December 2026), checked by the driver of c81693b3d on the tree of 3626c468f (55 rows).\n')
    f.write('# Format as the table: refused:N WORDS in Name\\method. The rows that stay with their number are in rows-for-owners-c81693b3d.tsv.\n')
    for r in changed:
        f.write('\t'.join(r) + '\n')
with open(os.path.join(OUTDIR, 'rows-for-owners-c81693b3d.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Refusal rows that stay with their number: the words of the tool do not speak of what the note is about (haiku, 24 December 2026).\n')
    f.write('case\tfile\tentry\texpected\tnote\twhy it stays with its number\n')
    for r in owners:
        f.write('\t'.join(r) + '\n')
print('changed rows', len(changed), '| for owners', len(owners))
