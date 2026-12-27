# apply_tests.py TESTSFOLDER: pointer_deref_field read `p[0]\x` as `p@\x`, by the habit of C; `p[0]` is entry 0 of the Structure (fable_pc, WALK-NOTES section 65). `p@\x` and `p\x` stay.
import sys
p = sys.argv[1] + '/pointer_deref_field.lm2'; t = open(p, encoding='utf-8').read()
for a, b in (('# `p\\x`, `p@\\x` and `p[0]\\x` read', '# `p\\x` and `p@\\x` read'), ('if: p@\\x != 3 || p[0]\\x != 3 || p\\x != 3', 'if: p@\\x != 3 || p\\x != 3'), ('        p[0]\\x := 7\n', '        p\\x := 7\n'), ('if: p[0]\\y != 12LL ||', 'if: p\\y != 12LL ||')):
    if t.count(a) != 1: sys.exit('%d times: %s' % (t.count(a), a))
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8').write(t)
