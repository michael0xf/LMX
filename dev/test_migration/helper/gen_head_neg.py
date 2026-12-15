import io
NL = chr(10)
BS = chr(92)

# Common: effects counter in Observed; touch without node (node unportable in area form).
TOUCH = ('@: TouchArea (' + NL +
'    return: int' + NL +
'    touch(' + NL +
'        Observed' + BS + 'effects := Observed' + BS + 'effects + 1' + NL +
'        return: 7' + NL +
'    )' + NL +
')' + NL)

def maincase(inner, body):
    return ('@: main_case (' + NL + inner +
            '    main:' + NL + '        int: k 0' + NL + body +
            '    end: main' + NL + ')' + NL + 'main_case' + BS + 'main()' + NL)

w = {}

# head_arity_refused: Holder\step(touch()) -- step has no formals; touch() must not run: refusal 5, effects 0.
inner = ('@: Holder (' + NL +
'    return: int' + NL +
'    step(' + NL +
'        return: 0' + NL +
'    )' + NL +
')' + NL)
body = ('        Observed' + BS + 'before := 1' + NL +
        '        Holder' + BS + 'step(TouchArea' + BS + 'touch())' + NL +
        '        Observed' + BS + 'after := 1' + NL)
w['head_arity_refused.lm3.rule48'] = ('# Witness: Holder\\step(touch()) -- у step нет формалов: приёмник отказывает (5), touch() не вычисляется (effects 0).' + NL +
 '# Перевод (правило 48): touch без node (node непереносим) — счётчик в Observed; порядок сохранил. Негативный.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: before 0' + NL + '    int: after 0' + NL + ')' + NL +
 TOUCH + inner + maincase(inner, body))
w['head_arity_refused.lm3.rule48.control'] = ('# CONTROL for head_arity_refused: step принимает формал; тот же вызов проходит: effects 1.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: got 0' + NL + ')' + NL +
 '@: Holder (' + NL +
 '    int: v' + NL +
 '    return: int' + NL +
 '    step(' + NL +
 '        v := Observed' + BS + 'effects + 1' + NL +
 '        Observed' + BS + 'effects := v' + NL +
 '        return: v' + NL +
 '    )' + NL +
 ')' + NL +
 TOUCH +
 '@: main_case (' + NL +
 '    main:' + NL + '        int: k 0' + NL +
 '        Observed' + BS + 'got := Holder' + BS + 'step(TouchArea' + BS + 'touch())' + NL +
 '    end: main' + NL + ')' + NL + 'main_case' + BS + 'main()' + NL)

# head_primitive_refused: Holder\value(touch()) -- value is a DATA field, not callable: refusal, touch() not run.
inner = ('@: Holder (' + NL +
 '    int: value 4' + NL +
 ')' + NL)
body = ('        Observed' + BS + 'before := 1' + NL +
        '        Holder' + BS + 'value(TouchArea' + BS + 'touch())' + NL +
        '        Observed' + BS + 'after := 1' + NL)
w['head_primitive_refused.lm3.rule48'] = ('# Witness: Holder\\value(touch()) -- голова-данные не вызывается: отказ, touch() не вычисляется.' + NL +
 '# Перевод (правило 48). Негативный.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: before 0' + NL + '    int: after 0' + NL + ')' + NL +
 TOUCH + inner + maincase(inner, body))
w['head_primitive_refused.lm3.rule48.control'] = ('# CONTROL for head_primitive_refused: значение читается без вызова; запись через путь проходит.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: out 0' + NL + ')' + NL +
 '@: Holder (' + NL + '    int: value 4' + NL + ')' + NL +
 '@: main_case (' + NL +
 '    main:' + NL + '        int: k 0' + NL +
 '        Holder' + BS + 'value := TouchArea' + BS + 'touch()' + NL +
 '        Observed' + BS + 'out := Holder' + BS + 'value' + NL +
 '    end: main' + NL + ')' + NL + 'main_case' + BS + 'main()' + NL)

# head_result_refused: int: result Holder\step(touch()) -- sub без результата не даёт значения: отказ.
inner = ('@: Holder (' + NL +
 '    int: value' + NL +
 '    return: int' + NL +
 '    step(' + NL +
 '        Observed' + BS + 'effects := Observed' + BS + 'effects + value' + NL +
 '        return:' + NL +
 '    )' + NL +
 ')' + NL)
body = ('        Observed' + BS + 'before := 1' + NL +
        '        int: result Holder' + BS + 'step(TouchArea' + BS + 'touch())' + NL +
        '        Observed' + BS + 'after := 1' + NL)
w['head_result_refused.lm3.rule48'] = ('# Witness: int: result Holder\\step(touch()) -- step без результата: отказ, touch() не вычисляется.' + NL +
 '# Перевод (правило 48). Негативный.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: before 0' + NL + '    int: after 0' + NL + ')' + NL +
 TOUCH + inner + maincase(inner, body))
w['head_result_refused.lm3.rule48.control'] = ('# CONTROL for head_result_refused: step возвращает значение; тот же вызов проходит.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: result 0' + NL + ')' + NL +
 '@: Holder (' + NL +
 '    int: value' + NL +
 '    return: int' + NL +
 '    step(' + NL +
 '        Observed' + BS + 'effects := Observed' + BS + 'effects + value' + NL +
 '        return: value' + NL +
 '    )' + NL +
 ')' + NL +
 TOUCH +
 '@: main_case (' + NL +
 '    main:' + NL + '        int: k 0' + NL +
 '        Observed' + BS + 'result := Holder' + BS + 'step(TouchArea' + BS + 'touch())' + NL +
 '    end: main' + NL + ')' + NL + 'main_case' + BS + 'main()' + NL)

# head_signature_refused: Holder\missing(touch()) -- missing без кода/тела: отказ.
inner = ('@: Holder (' + NL +
 '    int: value' + NL +
 '    return: int' + NL +
 '    missing(' + NL +
 '        return: value' + NL +
 '    )' + NL +
 ')' + NL)
body = ('        Observed' + BS + 'before := 1' + NL +
        '        Holder' + BS + 'missing(TouchArea' + BS + 'touch())' + NL +
        '        Observed' + BS + 'after := 1' + NL)
w['head_signature_refused.lm3.rule48'] = ('# Witness: Holder\\missing(touch()) -- приёмник с одним формалом получает лишний: отказ 5, touch() не вычисляется.' + NL +
 '# Перевод (правило 48). Негативный.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: before 0' + NL + '    int: after 0' + NL + ')' + NL +
 TOUCH + inner + maincase(inner, body))
w['head_signature_refused.lm3.rule48.control'] = ('# CONTROL for head_signature_refused: missing получает своё значение; тот же вызов с одним фактическим проходит.' + NL +
 '@: Observed (' + NL + '    int: effects 0' + NL + '    int: out 0' + NL + ')' + NL +
 '@: Holder (' + NL +
 '    int: value' + NL +
 '    return: int' + NL +
 '    missing(' + NL +
 '        return: value' + NL +
 '    )' + NL +
 ')' + NL +
 '@: main_case (' + NL +
 '    main:' + NL + '        int: k 0' + NL +
 '        Observed' + BS + 'out := Holder' + BS + 'missing(3)' + NL +
 '    end: main' + NL + ')' + NL + 'main_case' + BS + 'main()' + NL)

for name, text in w.items():
    io.open(name, 'w', encoding='utf-8', newline='').write(text)
    print('written', name)
