import io
NL = chr(10)
BS = chr(92)

def rec(name, lines):
    io.open(name, 'w', encoding='utf-8', newline='').write(NL.join(lines))
    print('written', name)

# 1. close_decl_target: end: Point after a named Structure Point whose target it is not -> 2; control: correct nesting closes
rec('close_decl_target.lm3.rule48', [
 '# Witness: end: Point — его цель Point не цель объявления — отказ 2.',
 '# Перевод: написание сохранено в областной форме. Негативный.',
 '@: Observed (', '    int: after 0', ')',
 '@: main_case (',
 '    @: Point (',
 '        int: x 1',
 '        end: Point',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('close_decl_target.lm3.rule48.control', [
 '# CONTROL for close_decl_target: закрывающая без имени (корректная форма) — passes.',
 '@: Observed (', '    int: after 0', ')',
 '@: main_case (',
 '    @: Point (',
 '        int: x 1',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 2. close_if_target: end: while does not close an if -> 2; control: end: if
rec('close_if_target.lm3.rule48', [
 '# Witness: end: while не закрывает if — отказ 2.',
 '# Перевод. Негативный.',
 '@: main_case (',
 '    int: x 1',
 '    main:',
 '        int: k 0',
 '        if: x = 1',
 '            x := 2',
 '        end: while',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('close_if_target.lm3.rule48.control', [
 '# CONTROL for close_if_target: end: if — passes.',
 '@: main_case (',
 '    int: x 1',
 '    main:',
 '        int: k 0',
 '        if: x = 1',
 '            x := 2',
 '        end: if',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 3. close_if_word: POSITIVE — outer end: if closes across the open inner if: hits 5
rec('close_if_word.lm3.rule48', [
 '# Witness: внешний end: if закрывает через открытый внутренний if — hits 5.',
 '# Перевод. Позитив.',
 '@: Observed (', '    int: hits 0', ')',
 '@: main_case (',
 '    int: hits 0',
 '    main:',
 '        int: k 0',
 '        if: 1',
 '            if: 1',
 '                hits := 5',
 '        end: if',
 '        Observed' + BS + 'hits := hits',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 '@: Observed (', '    int: after 0', ')',
 'main_case' + BS + 'main()'])

# 4. close_stray_code: end: Point inside sub bump — stray trailer -> 2; control: без лишнего end:
rec('close_stray_code.lm3.rule48', [
 '# Witness: лишний конец (stray trailer: кадр выше уже закрыт) — отказ 2.',
 '# Перевод. Негативный.',
 '@: Observed (', '    int: hits 0', ')',
 '@: BumpArea (',
 '    return: int',
 '    bump(',
 '        hits := hits + 1',
 '        end: Point',
 '    )',
 ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        BumpArea' + BS + 'bump()',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('close_stray_code.lm3.rule48.control', [
 '# CONTROL for close_stray_code: лишний конец убран — passes.',
 '@: Observed (', '    int: hits 0', ')',
 '@: BumpArea (',
 '    return: int',
 '    bump(',
 '        hits := hits + 1',
 '    )',
 ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        BumpArea' + BS + 'bump()',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 5. close_stray_until: until: x > 3 без открытого цикла -> 2; control: без until
rec('close_stray_until.lm3.rule48', [
 '# Witness: до: без открытого цикла — отказ 2.',
 '# Перевод. Негативный.',
 '@: main_case (',
 '    int: x 1',
 '    main:',
 '        int: k 0',
 '        x := 2',
 '        until: x > 3',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('close_stray_until.lm3.rule48.control', [
 '# CONTROL for close_stray_until: лишний to: убран — passes.',
 '@: main_case (',
 '    int: x 1',
 '    main:',
 '        int: k 0',
 '        x := 2',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 6. close_sub_two_levels: POSITIVE — end: bump closes across the open if: hits 1
rec('close_sub_two_levels.lm3.rule48', [
 '# Witness: end: bump (цель — имя sub) закрывает через открытый if — hits 1.',
 '# Перевод. Позитив.',
 '@: Observed (', '    int: hits 0', ')',
 '@: BumpArea (',
 '    return: int',
 '    bump(',
 '        if: hits = 0',
 '            hits := hits + 1',
 '    end: bump',
 ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        BumpArea' + BS + 'bump()',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 7. close_sub_word: POSITIVE — end: sub closes across the open if: hits 2
rec('close_sub_word.lm3.rule48', [
 '# Witness: конец: sub закрывает sub через открытый if — hits 2.',
 '# Перевод. Позитив.',
 '@: Observed (', '    int: hits 0', ')',
 '@: BumpArea (',
 '    return: int',
 '    bump(',
 '        if: 1',
 '            hits := 2',
 '    end: sub',
 ')',
 '@: main_case (',
 '    main:',
 '        int: k 0',
 '        BumpArea' + BS + 'bump()',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 8. close_target_inner: end: Other inside Point does not name Point -> 2; control: end: Point
rec('close_target_inner.lm3.rule48', [
 '# Witness: end: Other внутри Point не называет Point — отказ 2.',
 '# Перевод. Негативный.',
 '@: Observed (', '    int: after 0', ')',
 '@: main_case (',
 '    @: Other (',
 '        @: Point (',
 '            int: x 4',
 '        )',
 '        end: Other',
 '        int: y 2',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('close_target_inner.lm3.rule48.control', [
 '# CONTROL for close_target_inner: end: Point называет цель — passes.',
 '@: Observed (', '    int: after 0', ')',
 '@: main_case (',
 '    @: Other (',
 '        @: Point (',
 '            int: x 4',
 '        end: Point',
 '        )',
 '        int: y 2',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 9. close_target_other: no block Other; end: Other closes Point -> 2; control: end: Point
rec('close_target_other.lm3.rule48', [
 '# Witness: блока Other нет; end: Other не закрывает Point — отказ 2.',
 '# Перевод. Негативный.',
 '@: Observed (', '    int: after 0', ')',
 '@: main_case (',
 '    @: Point (',
 '        int: x 4',
 '    end: Other',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
rec('close_target_other.lm3.rule48.control', [
 '# CONTROL for close_target_other: end: Point — passes.',
 '@: Observed (', '    int: after 0', ')',
 '@: main_case (',
 '    @: Point (',
 '        int: x 4',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'after := 1',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])

# 10. close_two_levels: POSITIVE — end: Other at Other's level closes across the open Point
rec('close_two_levels.lm3.rule48', [
 '# Witness: end: Other на уровне Other закрывает Other через открытый Point — допускается.',
 '# Перевод. Позитив.',
 '@: Observed (',
 '    int: after 0',
 '    int: x 0',
 ')',
 '@: main_case (',
 '    @: Other (',
 '        @: Point (',
 '            int: x 4',
 '    end: Other',
 '    )',
 '    main:',
 '        int: k 0',
 '        Observed' + BS + 'after := 1',
 '        Observed' + BS + 'x := Other' + BS + 'Point' + BS + 'x',
 '    end: main',
 ')',
 'main_case' + BS + 'main()'])
