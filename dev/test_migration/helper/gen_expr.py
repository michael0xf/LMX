import io
NL = chr(10)
BS = chr(92)
EXPRS = [
 ('expr_c01', '! 0 * 5', 'унарный ! сильнее умножения: (! 0) * 5 = 5'),
 ('expr_c03', '2 + 3 * 4', 'умножение сильнее сложения: 2 + (3 * 4) = 14'),
 ('expr_c04', '10 - 6 % 4', '% сильнее вычитания: 10 - (6 % 4) = 8'),
 ('expr_c09', '1 < 2 = 1', '(1 < 2) = 1 = 1'),
 ('expr_c10', '3 > 2 = 0', '(3 > 2) = 0 = 0'),
 ('expr_c17', '1 || 0 && 0', '&& сильнее ||: 1 || (0 && 0) = 1'),
 ('expr_c18', '0 && 1 || 1', '(0 && 1) || 1 = 1'),
 ('expr_c19', '! 2 + 1', '(! 2) + 1 = 1'),
 ('expr_c20', '20 - 6 - 3', 'левая ассоциативность: (20 - 6) - 3 = 11'),
 ('expr_c21', '24 / 4 / 2', '(24 / 4) / 2 = 3'),
 ('expr_c23', '1 < 2 < 3', '(1 < 2) < 3 = 1'),
 ('expr_c24', '3 = 3 = 1', '(3 = 3) = 1 = 1'),
 ('expr_c29', '100 / 10 * 2', '(100 / 10) * 2 = 20'),
]
for name, expr, why in EXPRS:
    text = ('# Witness ' + name + ': seen := ' + expr + NL +
            '# ' + why + NL +
            '# Перевод (правило 48): локал seen в данных main, запись наблюдением; выражение сохранено как написано.' + NL +
            '@: Observed (' + NL +
            '    int: seen 0' + NL +
            ')' + NL +
            '@: main_case (' + NL +
            '    int: seen 0' + NL +
            '    main:' + NL +
            '        seen := ' + expr + NL +
            '        Observed' + BS + 'seen := seen' + NL +
            '    end: main' + NL +
            ')' + NL +
            'main_case' + BS + 'main()' + NL)
    io.open(name + '.lm3.rule48', 'w', encoding='utf-8', newline='').write(text)
    print('written', name)
