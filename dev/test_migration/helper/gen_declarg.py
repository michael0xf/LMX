import io, os
NL = chr(10)
B = chr(92)
d = r'C:\Nyasha_Planet\LMX\dev\test_migration\helper\batches\19\selfbuild\tests\graph'
# (file, method_name, formals, producer, body_lines, extra_lines, tail_lines)
items = [
('declarg_a03_absent_name_then_positional.lm2', 'h',
 ['    @: it', '    int: y 0'], False,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: item 5; 4)']),
('declarg_a03c_absent_computed_then_positional.lm2', 'h',
 ['    @: it Any', '    int: y 0'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: item ProducerArea' + B + 'producer(); 4)']),
('declarg_a03c_absent_computed_untyped.lm2', 'h',
 ['    @: it', '    int: y 6'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: item ProducerArea' + B + 'producer())']),
('declarg_a03c_then_named_own_position.lm2', 'h',
 ['    @: it Any', '    int: y 0'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: item ProducerArea' + B + 'producer(); y := 4)']),
('declarg_a03m_absent_literal_alone.lm2', 'h',
 ['    @: it Any', '    int: y 6'], False,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: item 5)']),
('declarg_a03m_absent_literal_then_positional.lm2', 'h',
 ['    @: it Any', '    int: y 0'], False,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: item 5; 4)']),
('declarg_a03n_literal_and_computed_forms_same_kind.lm2', 'h',
 ['    @: it Any'], True,
 ['        return: length(it)'],
 ['Observed' + B + 'seen2 := HArea' + B + 'h(int: item ProducerArea' + B + 'producer())'],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: item 5)']),
('declarg_a03r_reference_declaration_absent_name.lm2', 'h',
 ['    @: it Any', '    int: y 6'], False,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(@: item Pair)']),
('declarg_a05_outer_named_inner_name.lm2', 'h',
 ['    @: it', '    int: y 0'], False,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(it := int(item 5); y := 4)']),
('declarg_a05c_outer_named_computed.lm2', 'h',
 ['    @: it Any', '    int: y 0'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(it := int(item ProducerArea' + B + 'producer()); y := 4)']),
('declarg_a05m_outer_named_literal.lm2', 'h',
 ['    @: it Any', '    int: y 0'], False,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(it := int(item 5); y := 4)']),
('declarg_a06_named_on_own_position.lm2', 'h',
 ['    int: x 3', '    int: y 6'], False,
 ['        return: x * 10 + y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: x 5; 4)']),
('declarg_a02_a04_unread.lm2', 'g',
 ['    int: a 1', '    int: b 2'], True,
 ['        return: a'], [],
 ['Observed' + B + 'seen := HArea' + B + 'g(int: b ProducerArea' + B + 'producer())']),
]
count = 0
for fname, mname, formals, has_producer, body_lines, extra_lines, tail_lines in items:
    L = []
    A = L.append
    A('# Step 21.9 (a), declaration arguments (book #declaration-arguments); перевод правил 47/48: одна Observed, области по порядку оригинала.')
    A('@: Observed (')
    A('    int: seen 0')
    if any('seen2' in e for e in extra_lines):
        A('    int: seen2 0')
    A('    int: calls 0')
    A(')')
    if has_producer:
        A('@: ProducerArea (')
        A('    return: int')
        A('    producer(')
        A('        Observed' + B + 'calls := Observed' + B + 'calls + 1')
        A('        return: 7')
        A('    )')
        A(')')
    if 'Pair' in fname:
        A('@: Any (')
        A(')')
        A('@: Pair (')
        A('    int: v 5')
        A(')')
    A('@: HArea (')
    L.extend(formals)
    A('    return: int')
    A('    ' + mname + '(')
    L.extend(body_lines)
    A('    )')
    A(')')
    A('')
    L.extend(extra_lines)
    L.extend(tail_lines)
    io.open(os.path.join(d, fname), 'w', encoding='utf-8', newline='').write(NL.join(L) + NL)
    count += 1
print('written', count)
