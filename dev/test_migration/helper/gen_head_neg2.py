import io
NL = chr(10)
BS = chr(92)

TOUCH = ['@: TouchArea (',
 '    return: int',
 '    touch(',
 '        Observed' + BS + 'effects := Observed' + BS + 'effects + 1',
 '        return: 7',
 '    ',
 ')']

def obs(fields):
    return ['@: Observed ('] + ['    ' + f for f in fields] + [')']

def holder(step_lines):
    return ['    @: Holder (',
            '        return: int',
            '        step('] + ['            ' + x for x in step_lines] + ['        ', '    )']

def maincase(holder_lines, body_lines):
    return ['@: main_case ('] + holder_lines + ['    main:', '        int: k 0'] + \
           ['        ' + b for b in body_lines] + ['    end: main', ')', 'main_case' + BS + 'main()']

CASES = {
 'head_arity_refused': {
   'obs': ['int: effects 0', 'int: before 0', 'int: after 0'],
   'holder': ['return: 0'],
   'body': ['Observed' + BS + 'before := 1',
            'Holder' + BS + 'step(TouchArea' + BS + 'touch())',
            'Observed' + BS + 'after := 1'],
   'note': 'у step нет формалов: приёмник отказывает (5), touch() не вычисляется (effects 0)',
 },
 'head_primitive_refused': {
   'obs': ['int: effects 0', 'int: before 0', 'int: after 0'],
   'holder': None,
   'body': ['Observed' + BS + 'before := 1',
            'Holder' + BS + 'value(TouchArea' + BS + 'touch())',
            'Observed' + BS + 'after := 1'],
   'note': 'голова-данные value не вызывается: отказ, touch() не вычисляется',
 },
 'head_result_refused': {
   'obs': ['int: effects 0', 'int: before 0', 'int: after 0'],
   'holder': ['Observed' + BS + 'effects := Observed' + BS + 'effects + value', 'return:'],
   'body': ['Observed' + BS + 'before := 1',
            'int: result Holder' + BS + 'step(TouchArea' + BS + 'touch())',
            'Observed' + BS + 'after := 1'],
   'note': 'step без результата: отказ, touch() не вычисляется',
 },
 'head_signature_refused': {
   'obs': ['int: effects 0', 'int: before 0', 'int: after 0'],
   'holder': ['return: value'],
   'body': ['Observed' + BS + 'before := 1',
            'Holder' + BS + 'missing(TouchArea' + BS + 'touch())',
            'Observed' + BS + 'after := 1'],
   'note': 'приёмник с одним формалом получает лишний: отказ 5, touch() не вычисляется',
 },
}

HEADS = {
 'head_arity_refused': ['        return: int', '        step('],
 'head_primitive_refused': ['    @: Holder (', '        int: value 4'],
 'head_result_refused': ['        return: int', '        step(', '            int: value'],
 'head_signature_refused': ['        return: int', '        missing(', '            int: value'],
}

for name, c in CASES.items():
    lines = ['# Witness: ' + name + ' -- ' + c['note'] + '.',
             '# Перевод (правило 48): touch без node (node непереносим) — счётчик в Observed. Негативный.']
    lines += obs(c['obs'])
    lines += TOUCH
    if name == 'head_primitive_refused':
        lines += ['@: main_case (',
                  '    @: Holder (',
                  '        int: value 4',
                  '    )']
    elif name == 'head_result_refused':
        lines += ['@: main_case (',
                  '    @: Holder (',
                  '        int: value',
                  '        return: int',
                  '        step(',
                  '            Observed' + BS + 'effects := Observed' + BS + 'effects + value',
                  '            return:',
                  '        )',
                  '    )']
    elif name == 'head_signature_refused':
        lines += ['@: main_case (',
                  '    @: Holder (',
                  '        int: value',
                  '        return: int',
                  '        missing(',
                  '            return: value',
                  '        )',
                  '    )']
    else:
        lines += ['@: main_case (',
                  '    @: Holder (',
                  '        return: int',
                  '        step(',
                  '            return: 0',
                  '        )',
                  '    )']
    lines += ['    main:', '        int: k 0']
    lines += ['        ' + b for b in c['body']]
    lines += ['    end: main', ')', 'main_case' + BS + 'main()']
    io.open(name + '.lm3.rule48', 'w', encoding='utf-8', newline='').write(NL.join(lines))
    print('written', name)
