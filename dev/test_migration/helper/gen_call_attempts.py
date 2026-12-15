import io
NL = chr(10)
BS = chr(92)

# Attempts: areas as written (root @: where the original has them), old bits (end:/Main:/node\) -> area/main_case forms,
# the call(...) spellings preserved verbatim. The structural-call launch forms are expected to refuse (established
# boundaries), one attempt each per the row discipline.

def rec(name, text):
    io.open(name, 'w', encoding='utf-8', newline='').write(text)
    print('written', name)

# args_positional: Counter/Sum/Args at root; call(Args Sum\add) in main_case
rec('call_args_positional.lm3.rule48', NL.join([
 '# Witness: call(Args Sum\\add) по позиции: поля Args (7, 3) идут во входы a и b; Counter\\steps 73.',
 '# Перевод (правило 48): области как написаны; запуск двухместной формы call(Args Sum\\add) сохранён — попытка.',
 '@: Counter (', '    int: steps 0', ')',
 '@: Sum (',
 '    int: a 1',
 '    int: b 2',
 '    return: int',
 '    add(',
 '        Counter' + BS + 'steps := Counter' + BS + 'steps + a * 10 + b',
 '    )',
 ')',
 '@: Args (', '    int: a 7', '    int: b 3', ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        call(Args Sum' + BS + 'add)',
 '    end: main',
 ')',
 'main_case' + BS + 'main()',
 'int: steps Counter' + BS + 'steps']))

# args_named: same, named form
rec('call_args_named.lm3.rule48', NL.join([
 '# Witness: call(args := Args; code := Sum\\add) — именованная форма того же запуска (Counter\\steps 73).',
 '# Перевод (правило 48): попытка с сохранённой формой.',
 '@: Counter (', '    int: steps 0', ')',
 '@: Sum (',
 '    int: a 1',
 '    int: b 2',
 '    return: int',
 '    add(',
 '        Counter' + BS + 'steps := Counter' + BS + 'steps + a * 10 + b',
 '    )',
 ')',
 '@: Args (', '    int: a 7', '    int: b 3', ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        call(args := Args; code := Sum' + BS + 'add)',
 '    end: main',
 ')',
 'main_case' + BS + 'main()',
 'int: steps Counter' + BS + 'steps']))

# args_value: result reading r := call(Args2 Sum2\add)
rec('call_args_value.lm3.rule48', NL.join([
 '# Witness: r := call(Args2 Sum2\\add) — запуск с чтением результата (r 73).',
 '# Перевод (правило 48): попытка с сохранённой формой.',
 '@: Sum2 (',
 '    int: a 1',
 '    int: b 2',
 '    return: int',
 '    add(',
 '        return: a * 10 + b',
 '    )',
 ')',
 '@: Args2 (', '    int: a 7', '    int: b 3', ')',
 '@: Observed (', '    int: r 0', ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'r := call(Args2 Sum2' + BS + 'add)',
 '    end: main',
 ')',
 'main_case' + BS + 'main()']))

# args_from_call / code_from_call: computed operands via Pick
PICK = ['@: Log (', '    int: made 0', '    int: seen 0', '    int: after 0', ')',
        '@: Host (', '    int: a 1', '    return: int', '    add(', '        Log' + BS + 'seen := a', '        return: a', '    )', ')',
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
        ')']
rec('call_args_from_call.lm3.rule48', NL.join([
 '# Witness: код читается первым (как написано), затем запуск Host\\add над Host с полями Args: made 1, seen 7, after 1.',
 '# Перевод (правило 48): попытка с сохранённой формой call(code := …; args := …).',
 '@: Observed (', '    int: made 0', '    int: seen 0', '    int: after 0', ')'] + PICK + [
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        call(code := Host' + BS + 'add; args := Pick' + BS + 'PickArgs())',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()']))
rec('call_code_from_call.lm3.rule48', NL.join([
 '# Witness: фактические читаются первыми (как написано); запуск Host\\add над Host с полями Args: made 1, seen 7, after 1.',
 '# Перевод (правило 48): попытка с сохранённой формой call(args := …; code := …).',
 '@: Observed (', '    int: made 0', '    int: seen 0', '    int: after 0', ')'] + PICK + [
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        call(args := Pick' + BS + 'Args; code := Pick' + BS + 'PickCode())',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()']))

# chosen_target_held
rec('call_chosen_target_held.lm3.rule48', NL.join([
 '# Witness: цель выбирается до аргументов; args := D\\Flip() заменяет ref на C2, вызов исполняет C1 (first 7, second 0).',
 '# Перевод (правило 48): попытка с сохранённой формой.',
 '@: Log (', '    int: first 0', '    int: second 0', ')',
 '@: Host (',
 '    int: a 1',
 '    @: ref 0',
 '    C1(', '        Log' + BS + 'first := a', '    )',
 '    C2(', '        Log' + BS + 'second := a', '    )',
 ')',
 '@: D (',
 '    @: Args (', '        int: a 7', '    )',
 '    return: @',
 '    Flip(',
 '        Host' + BS + 'ref := Host' + BS + 'C2',
 '        return: node' + BS + 'Args',
 '    )',
 ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        Host' + BS + 'ref := Host' + BS + 'C1',
 '        call(code := Host' + BS + 'ref; args := D' + BS + 'Flip())',
 '        Observed' + BS + 'first := Log' + BS + 'first',
 '        Observed' + BS + 'second := Log' + BS + 'second',
 '    end: main',
 ')',
 '@: Observed (', '    int: first 0', '    int: second 0', ')',
 'main_case' + BS + 'main()']))

# data_whole: launch Self / Data Code over data with literal/computed fields
rec('call_data_whole.lm3.rule48', NL.join([
 '# Witness: литеральные объявления читаются на месте; вычисленные исполняются на своей строке; запуск Self и Data Code.',
 '# Перевод (правило 48): Self/Code/Data в DATA main_case; запуски call(Self), call(Data; Code) сохранены — попытка.',
 '@: Observed (',
 '    int: literal_above 0',
 '    int: supplied_above 0',
 '    int: self_x 0',
 '    int: data_x 0',
 ')',
 '@: main_case (',
 '    @: Self (',
 '        y := x + 1',
 '        int: x 5',
 '        int: y',
 '    )',
 '    @: Code (',
 '        y := x + 1',
 '        int: x',
 '        int: y',
 '    )',
 '    @: Data (',
 '        int: x 5',
 '        int: y 0',
 '    )',
 '    main:',
 '        int: k 0',
 '        call(Self)',
 '        call(Data; Code)',
 '        Observed' + BS + 'literal_above := Self' + BS + 'y',
 '        Observed' + BS + 'supplied_above := Data' + BS + 'y',
 '        Observed' + BS + 'self_x := Self' + BS + 'x',
 '        Observed' + BS + 'data_x := Data' + BS + 'x',
 '    end: main',
 ')',
 'main_case' + BS + 'main()']))
