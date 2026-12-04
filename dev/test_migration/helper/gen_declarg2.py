import io, os
NL = chr(10)
B = chr(92)
d = r'C:\Nyasha_Planet\LMX\dev\test_migration\helper\batches\19\selfbuild\tests\graph'
# (file, method_name, formals, producer, body_lines, extra_lines, tail_lines)
items = [
('declarg_a07_named_off_position_then_unnamed.lm2', 'h',
 ['    int: x 3', '    int: y 6'], False,
 ['        return: x * 10 + y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(y := 4; 5)']),
('declarg_a07c_form_after_off_position.lm2', 'h',
 ['    @: it Any', '    int: y 0'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(y := 4; int: item ProducerArea' + B + 'producer())']),
('declarg_a08_both_named_reversed.lm2', 'h',
 ['    int: x 3', '    int: y 6'], False,
 ['        return: x * 10 + y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(y := 4; x := 5)']),
('declarg_a08c_reversed_with_form.lm2', 'h',
 ['    @: it Any', '    int: y 0'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(y := 4; it := int(item ProducerArea' + B + 'producer()))']),
('declarg_a16_ordinary_call_stays_call.lm2', 'h',
 ['    int: x 3', '    int: y 6'], True,
 ['        return: x * 10 + y'],
 ['Observed' + B + 'seen := HArea' + B + 'h(ProducerArea' + B + 'producer(); 4)'],
 []),
('declarg_a16c_producer_call_not_a_form.lm2', 'g',
 ['    int: a 1', '    int: b 2'], True,
 ['        return: a * 10 + b'],
 ['Observed' + B + 'seen := HArea' + B + 'g(b := ProducerArea' + B + 'producer())'],
 []),
('declarg_fn_arguments_keep_contract.lm2', 'g',
 ['    int: x' + B + 'producer()'], False,
 ['        return: 5'],
 ['Observed' + B + 'seen := 5'],
 []),
('declarg_int_by_outer_name.lm2', 'g',
 ['    int: a 1', '    int: b 2'], True,
 ['        return: a'],
 ['Observed' + B + 'seen := HArea' + B + 'g(b := int(b ProducerArea' + B + 'producer()))'],
 []),
('declarg_outer_name_literal_length.lm2', 'h',
 ['    @: it Any', '    int: y 0'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(it := int(it 5); y := 4)']),
('declarg_outer_name_same_inner.lm2', 'h',
 ['    @: it Any', '    int: y 0'], True,
 ['        return: y'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(it := int(it ProducerArea' + B + 'producer()); y := 4)']),
('declarg_same_name_by_position.lm2', 'h',
 ['    @: a Any', '    int: b 6'], True,
 ['        return: b'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: b ProducerArea' + B + 'producer())']),
('declarg_same_name_then_positional.lm2', 'h',
 ['    @: a Any', '    int: b 0'], True,
 ['        return: b'], [],
 ['Observed' + B + 'seen := HArea' + B + 'h(int: b ProducerArea' + B + 'producer(); 4)']),
]
count = 0
for fname, mname, formals, has_producer, body_lines, extra_lines, tail_lines in items:
    L = []
    A = L.append
    A('# Step 21.9 (a), declaration arguments (book #declaration-arguments); перевод правил 47/48: одна Observed, области по порядку оригинала.')
    A('@: Observed (')
    A('    int: seen 0')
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
