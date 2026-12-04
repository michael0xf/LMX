import io
NL = chr(10)
BS = chr(92)

def rec(name, lines):
    io.open(name, 'w', encoding='utf-8', newline='').write(NL.join(lines))
    print('written', name)

# self_repeat: two int: x (rule 29 shadow), x := x + 1, call(Self): x_out 7
rec('call_self_repeat.lm3.rule48', [
 '# Witness: два объявления x (5, 6) — правило 29 затеняет; x := x + 1; call(Self) (x_out 7).',
 '# Перевод (правило 48): Self в DATA main_case; запуски сохранены.',
 '@: Observed (', '    int: x_out 0', ')',
 '@: main_case (',
 '    @: Self (',
 '        int: x 5',
 '        int: x 6',
 '        x := x + 1',
 '    )',
 '    main:',
 '        int: k 0',
 '        call(Self)',
 '        Observed' + BS + 'x_out := Self' + BS + 'x',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# returns_value: Body returns a value -> the launch is refused 5 where it returns; control: no return
COMMON_RV = [
 '@: Observed (', '    int: before 0', '    int: after 0', ')',
 '@: main_case (',
 '    @: Vars (', '        int: x 1', '    )']
rec('call_returns_value.lm3.rule48', COMMON_RV + [
 '    @: Body (',
 '        return: int',
 '        Body(',
 '            return: x + 1',
 '        )',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'before := 1',
 '        call(Vars; Body)',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('call_returns_value.lm3.rule48.control', COMMON_RV + [
 '    @: Body (',
 '        return: int',
 '        Body(',
 '            x := x + 1',
 '        )',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'before := 1',
 '        call(Vars; Body)',
 '        Observed' + BS + 'after := 1',
 '        Observed' + BS + 'x_out := Vars' + BS + 'x',
 '    end: main',
 ')',
 '@: Observed (', '    int: before 0', '    int: after 0', '    int: x_out 0', ')',
 'main_case' + BS + 'main()'])

# var_not_selected: call(Code) one-arg runs over itself; x from CodeData is not a field of Code -> 3; control: call(CodeData Code)
COMMON_VN = [
 '@: Observed (', '    int: before 0', '    int: after 0', ')',
 '@: main_case (',
 '    @: CodeData (', '        int: x 1', '    )']
rec('call_var_not_selected.lm3.rule48', COMMON_VN + [
 '    @: Code (',
 '        return: int',
 '        Code(',
 '            x := x + 1',
 '        )',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'before := 1',
 '        call(Code)',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('call_var_not_selected.lm3.rule48.control', COMMON_VN + [
 '    @: Code (',
 '        return: int',
 '        Code(',
 '            x := x + 1',
 '        )',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'before := 1',
 '        call(CodeData; Code)',
 '        Observed' + BS + 'after := 1',
 '        Observed' + BS + 'x_out := CodeData' + BS + 'x',
 '    end: main',
 ')',
 '@: Observed (', '    int: before 0', '    int: after 0', '    int: x_out 0', ')',
 'main_case' + BS + 'main()'])

# in_fn: the same two calls inside a function (made 2, seen 7, after 1)
rec('call_in_fn.lm3.rule48', [
 '# Witness: те же два вызова в теле функции: made 2, seen 7, after 1.',
 '# Перевод (правило 48): вызовы внутри fn области; вызов main из main_case.',
 '@: Log (', '    int: made 0', '    int: seen 0', '    int: after 0', ')',
 '@: Host (',
 '    int: a 1',
 '    return: int',
 '    add(',
 '        Log' + BS + 'seen := a',
 '        return: a',
 '    )',
 ')',
 '@: Pick (',
 '    return: @',
 '    @: Args (', '        int: a 7', '    )',
 '    return: int',
 '    PickCode(',
 '        Log' + BS + 'made := Log' + BS + 'made + 1',
 '        return: Host' + BS + 'add',
 '    )',
 '    return: @',
 '    PickArgs(',
 '        Log' + BS + 'made := Log' + BS + 'made + 1',
 '        return: node' + BS + 'Args',
 '    )',
 ')',
 '@: MainArea (',
 '    return: int',
 '    main(',
 '        call(args := Pick' + BS + 'Args; code := Pick' + BS + 'PickCode())',
 '        call(code := Host' + BS + 'add; args := Pick' + BS + 'PickArgs())',
 '        return: 1',
 '    )',
 ')',
 '@: Observed (', '    int: made 0', '    int: seen 0', '    int: after 0', ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        MainArea' + BS + 'main()',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# old_named / old_triple: refused forms (pin 5: before 1, after 0, steps 0); attempts keep spellings
COMMON_ON = [
 '@: Counter (', '    int: steps 0', ')',
 '@: Sum (',
 '    int: a 1', '    int: b 2',
 '    return: int',
 '    add(',
 '        Counter' + BS + 'steps := Counter' + BS + 'steps + a * 10 + b',
 '    )',
 ')']
rec('call_old_named_form_refused.lm3.rule48', COMMON_ON + [
 '@: D (', '    int: z 1', ')',
 '@: Observed (', '    int: before 0', '    int: after 0', ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'before := 1',
 '        call(data := D; code := Sum' + BS + 'add)',
 '        Observed' + BS + 'after := 2',
 '    end: main',
 ')',
 'main_case' + BS + 'main()',
 'int: steps Counter' + BS + 'steps'])
rec('call_old_triple_form_refused.lm3.rule48', COMMON_ON + [
 '@: Args (', '    int: a 7', '    int: b 3', ')',
 '@: D (', '    int: z 1', ')',
 '@: Observed (', '    int: before 0', '    int: after 0', ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'before := 1',
 '        call(Args; Sum' + BS + 'add; D)',
 '        Observed' + BS + 'after := 2',
 '    end: main',
 ')',
 'main_case' + BS + 'main()',
 'int: steps Counter' + BS + 'steps'])
