import io
NL = chr(10)
BS = chr(92)

def rec(name, lines):
    io.open(name, 'w', encoding='utf-8', newline='').write(NL.join(lines))
    print('written', name)

# 1. checks_data_read: reference read k := \q -> 5 (graph exact base)
rec('checks_data_read.lm3.rule48', [
 '# Slice C1 (plan #one-graph-plan, P1): проверка живёт в src/l2src/lmx_checks.lm2 (пин: seen 5).',
 '# Перевод (правило 48): ссылка q и приёмник k в DATA main_case.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    int: x 5',
 '    @: q int @x',
 '    int: k 0',
 '    main:',
 '        int: kk 0',
 '        k := ' + BS + 'q',
 '        Observed' + BS + 'seen := k',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 2. checks_data_pointer_nulled: q := 0 allowed; seen 1 (graph exact base)
rec('checks_data_pointer_nulled.lm3.rule48', [
 '# Slice C2 (пин: seen 1) — обнуление ссылки допустимо.',
 '# Перевод (правило 48).',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    int: x 5',
 '    @: q int @x',
 '    main:',
 '        int: kk 0',
 '        q := 0',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 3. checks_index_write_any_address: A[0] := @x; seen 1 (graph exact base)
rec('checks_index_write_any_address.lm3.rule48', [
 '# Slice C1 (пин: seen 1) — физическая запись в слот по индексу принимает адрес (без проверок содержимого).',
 '# Перевод (правило 48): A — область.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    @: A (', '        int: v 1', '    )',
 '    int: x 5',
 '    main:',
 '        int: kk 0',
 '        A[0] := @x',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 4. checks_data_pointer_null_read: read through nulled -> 2; control: read before nulling
NEG4 = [
 '# Slice C2 (пин: отказ 2) — чтение через обнулённую ссылку.',
 '# Перевод (правило 48). Негативный; контроль — чтение до обнуления.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    int: x 5',
 '    @: q int @x',
 '    int: k 0',
 '    main:',
 '        int: kk 0',
 '        q := 0',
 '        k := ' + BS + 'q',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()']
rec('checks_data_pointer_null_read.lm3.rule48', NEG4)
rec('checks_data_pointer_null_read.lm3.rule48.control', [
 '# CONTROL for checks_data_pointer_null_read: чтение до обнуления — тот же текст проходит: seen 5.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    int: x 5',
 '    @: q int @x',
 '    int: k 0',
 '    main:',
 '        int: kk 0',
 '        k := ' + BS + 'q',
 '        q := 0',
 '        Observed' + BS + 'seen := k',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 5. checks_data_read_not_reference: \pc on char reference -> 2; control: direct read pc
rec('checks_data_read_not_reference.lm3.rule48', [
 '# Slice C1 (пин: отказ 2) — чтение ' + BS + 'pc у ссылки на char.',
 '# Перевод (правило 48). Негативный; контроль — прямое чтение без ' + BS + '.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    char: c 5',
 '    @: pc char @c',
 '    int: k 0',
 '    main:',
 '        int: kk 0',
 '        k := ' + BS + 'pc',
 '        Observed' + BS + 'seen := k',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_data_read_not_reference.lm3.rule48.control', [
 '# CONTROL for checks_data_read_not_reference: прямое чтение pc (без ' + BS + ') — проходит: seen 5.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    char: c 5',
 '    @: pc char @c',
 '    int: k 0',
 '    main:',
 '        int: kk 0',
 '        k := pc',
 '        Observed' + BS + 'seen := k',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 6. checks_index_read_negative: typeof(S[0-1]) -> 7; control: S[0]
rec('checks_index_read_negative.lm3.rule48', [
 '# Slice C1 (пин: отказ 7) — отрицательный индекс.',
 '# Перевод (правило 48): S — область. Негативный; контроль — S[0].',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    @: S (', '        int: a 1', '        int: b 2', '    )',
 '    int: t 0',
 '    main:',
 '        int: kk 0',
 '        t := typeof(S[0 - 1])',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_index_read_negative.lm3.rule48.control', [
 '# CONTROL for checks_index_read_negative: индекс S[0] в границах — проходит: seen 1.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    @: S (', '        int: a 1', '        int: b 2', '    )',
 '    int: t 0',
 '    main:',
 '        int: kk 0',
 '        t := typeof(S[0])',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 7. checks_index_read_past: typeof(S[2]) -> 7; control: S[1]
rec('checks_index_read_past.lm3.rule48', [
 '# Slice C1 (пин: отказ 7) — индекс за концом.',
 '# Перевод (правило 48). Негативный; контроль — S[1].',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    @: S (', '        int: a 1', '        int: b 2', '    )',
 '    int: t 0',
 '    main:',
 '        int: kk 0',
 '        t := typeof(S[2])',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_index_read_past.lm3.rule48.control', [
 '# CONTROL for checks_index_read_past: индекс S[1] в границах — проходит: seen 1.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    @: S (', '        int: a 1', '        int: b 2', '    )',
 '    int: t 0',
 '    main:',
 '        int: kk 0',
 '        t := typeof(S[1])',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 8. checks_index_write_past: S[2] := S -> 7; control: S[1] := S
rec('checks_index_write_past.lm3.rule48', [
 '# Slice C1 (пин: отказ 7) — запись за концом.',
 '# Перевод (правило 48). Негативный; контроль — S[1] := S.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    @: S (', '        int: a 1', '        int: b 2', '    )',
 '    main:',
 '        int: kk 0',
 '        S[2] := S',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_index_write_past.lm3.rule48.control', [
 '# CONTROL for checks_index_write_past: запись S[1] := S в границах — проходит: seen 1.',
 '@: Observed (', '    int: seen 0', ')',
 '@: main_case (',
 '    @: S (', '        int: a 1', '        int: b 2', '    )',
 '    main:',
 '        int: kk 0',
 '        S[1] := S',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
