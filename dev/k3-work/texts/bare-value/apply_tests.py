# apply_tests.py TESTSFOLDER: two tests of the table said that uchar has no route. Every integer TYPE has its rank now (opus, 26 December), so the expected answers change.
import sys
def edit(name, a, b):
    p = sys.argv[1] + '/' + name; t = open(p, encoding='utf-8').read()
    if t.count(a) != 1: sys.exit('%s: %d times: %s' % (name, t.count(a), a[:80]))
    open(p, 'w', encoding='utf-8').write(t.replace(a, b))
edit('conversion_rule.lm2', '''        # a TYPE with no rank in the rule (uchar) is no arithmetic TYPE of the rule: the rule gives none, and no row is written for it
        if: ConversionTable\\arithmetic_kind\\of(arena int_type uchar_type) != -1
''', '''        # every integer TYPE has its rank: int and uchar differ in the sign, both ways
        if: ConversionTable\\arithmetic_kind\\of(arena int_type uchar_type) != 3 || ConversionTable\\arithmetic_kind\\of(arena uchar_type int_type) != 3
''')
edit('conversion_table.lm2', '''        if: ConversionTable\\admits\\allowed(arena int_type uchar_type) != 0 || ConversionTable\\admits\\allowed(arena uchar_type int_type) != 0
''', '''        if: ConversionTable\\admits\\allowed(arena int_type uchar_type) != 1 || ConversionTable\\admits\\allowed(arena uchar_type int_type) != 1
''')
