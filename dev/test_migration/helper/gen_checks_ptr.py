import io
NL = chr(10)
BS = chr(92)

def rec(name, lines):
    io.open(name, 'w', encoding='utf-8', newline='').write(NL.join(lines))
    print('written', name)

HEAD = ['# Slice C2 (plan #one-graph-plan, P1): проверка живёт в src/l2src/lmx_checks.lm2.',
        '# Перевод (правило 48): A/p в DATA main_case (p — ссылка в данных области, как @: h в reference_alias).',
        '@: Observed (', '    int: seen 0', ')',
        '@: main_case (',
        '    @: A (', '        int: v 1', '    )']

def ctrl_head(extra):
    return ['# CONTROL: та же запись с допустимым значением — проходит: seen 1.',
            '@: Observed (', '    int: seen 0', ')',
            '@: main_case (',
            '    @: A (', '        int: v 1', '    )'] + extra

# 1. null_path_write: p := 0; p\v := 5 -> 4; control: p\v := 5 без обнуления
rec('checks_pointer_null_path_write.lm3.rule48', HEAD + [
 '    @: p A',
 '    main:',
 '        int: kk 0',
 '        p := 0',
 '        p' + BS + 'v := 5',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_pointer_null_path_write.lm3.rule48.control', ctrl_head([
 '    @: p A']) + [
 '    main:',
 '        int: kk 0',
 '        p' + BS + 'v := 5',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 2. null_step: p := 0; k := p\v -> 3; control: k := p\v без обнуления
rec('checks_pointer_null_step.lm3.rule48', HEAD + [
 '    @: p A',
 '    int: k 0',
 '    main:',
 '        int: kk 0',
 '        p := 0',
 '        k := p' + BS + 'v',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_pointer_null_step.lm3.rule48.control', ctrl_head([
 '    @: p A']) + [
 '    int: k 0',
 '    main:',
 '        int: kk 0',
 '        k := p' + BS + 'v',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 3. pointer_nulled: exact carrier — place original; no draft needed (н носитель)

# 4. nulled_path: Observed holds @: p 0 / @: q int; p := A; p := 0; q := @x; q := 0 -> 3;
#    control: без обнулений
rec('checks_pointer_nulled_path.lm3.rule48', [
 '# Slice C2 (пин: отказ 3) — обнуление ссылочных полей Observed, затем seen.',
 '# Перевод (правило 48). Негативный; контроль — та же запись без обнулений.',
 '@: Observed (',
 '    int: seen 0',
 '    @: p 0',
 '    @: q int',
 ')',
 '@: main_case (',
 '    @: A (', '        int: v 1', '    )',
 '    int: x 5',
 '    main:',
 '        int: kk 0',
 '        Observed' + BS + 'p := A',
 '        Observed' + BS + 'p := 0',
 '        Observed' + BS + 'q := @x',
 '        Observed' + BS + 'q := 0',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_pointer_nulled_path.lm3.rule48.control', [
 '# CONTROL for checks_pointer_nulled_path: та же запись БЕЗ обнулений (присвоение ссылок допустимо) — passes: seen 1.',
 '@: Observed (',
 '    int: seen 0',
 '    @: p 0',
 '    @: q int',
 ')',
 '@: main_case (',
 '    @: A (', '        int: v 1', '    )',
 '    int: x 5',
 '    main:',
 '        int: kk 0',
 '        Observed' + BS + 'p := A',
 '        Observed' + BS + 'q := @x',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 5. pointer_takes_number: p := 5 -> 4; control: p := A
rec('checks_pointer_takes_number.lm3.rule48', HEAD + [
 '    @: p A',
 '    main:',
 '        int: kk 0',
 '        p := 5',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_pointer_takes_number.lm3.rule48.control', ctrl_head([
 '    @: p A']) + [
 '    main:',
 '        int: kk 0',
 '        p := A',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 6. reference_int_takes_structure: q := A -> 4; control: q := @x
rec('checks_reference_int_takes_structure.lm3.rule48', ctrl_head([
 '    int: x 5']) + [
 '    @: q int @x',
 '    main:',
 '        int: kk 0',
 '        q := A',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_reference_int_takes_structure.lm3.rule48.control', ctrl_head([
 '    int: x 5']) + [
 '    @: q int @x',
 '    main:',
 '        int: kk 0',
 '        q := @x',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 7. reference_path_int_takes_structure: Observed\q := A[0] -> 4; control: q := @x
rec('checks_reference_path_int_takes_structure.lm3.rule48', [
 '# Slice C2 (пин: отказ 4) — путь A[0] в int-ссылку.',
 '# Перевод (правило 48). Негативный; контроль — @x.',
 '@: Observed (',
 '    int: seen 0',
 '    @: q int',
 ')',
 '@: main_case (',
 '    @: A (',
 '        @: B (', '            int: w 2', '        )',
 '    )',
 '    int: x 5',
 '    main:',
 '        int: kk 0',
 '        Observed' + BS + 'q := A[0]',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_reference_path_int_takes_structure.lm3.rule48.control', [
 '# CONTROL for checks_reference_path_int_takes_structure: @x в int-ссылку — passes: seen 1.',
 '@: Observed (',
 '    int: seen 0',
 '    @: q int',
 ')',
 '@: main_case (',
 '    int: x 5',
 '    main:',
 '        int: kk 0',
 '        Observed' + BS + 'q := @x',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 8. reference_path_structure_takes_int: Observed\p := A[0] -> 4?; control: p := A
#    (пин: отказ 4 — значение по пути в ссылку на Structure)
rec('checks_reference_path_structure_takes_int.lm3.rule48', [
 '# Slice C2 (пин: отказ 4) — путь-значение в ссылку на Structure.',
 '# Перевод (правило 48). Негативный; контроль — p := A.',
 '@: Observed (',
 '    int: seen 0',
 '    @: p 0',
 ')',
 '@: main_case (',
 '    @: A (', '        int: v 1', '    )',
 '    main:',
 '        int: kk 0',
 '        Observed' + BS + 'p := A[0]',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_reference_path_structure_takes_int.lm3.rule48.control', [
 '# CONTROL for checks_reference_path_structure_takes_int: p := A — passes: seen 1.',
 '@: Observed (',
 '    int: seen 0',
 '    @: p 0',
 ')',
 '@: main_case (',
 '    @: A (', '        int: v 1', '    )',
 '    main:',
 '        int: kk 0',
 '        Observed' + BS + 'p := A',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 9. reference_structure_takes_int: p := @x -> 4; control: p := A
rec('checks_reference_structure_takes_int.lm3.rule48', HEAD + [
 '    int: x 5',
 '    @: p A',
 '    main:',
 '        int: kk 0',
 '        p := @x',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('checks_reference_structure_takes_int.lm3.rule48.control', ctrl_head([
 '    @: p A']) + [
 '    main:',
 '        int: kk 0',
 '        p := A',
 '        Observed' + BS + 'seen := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
