# mac-numbers: the four modules of main's libraries/numbers into one libraries/number/number.lm2, `number:` with the members decimal, bigint, power, real; run from the root of the checkout
import re, sys
src = 'lmx-dev/libraries/numbers/'
out = ['include: "<stddef.h>"', '',
       '# The numbers C does not have, one package `number`: `number.decimal` (IEEE decimal128 by decNumber), `number.bigint` (integers of any length by LibBF), `number.power` (`**`) and',
       '# `number.real` (binary128 by LibBF). Inside this file the members name one another by `\\`, being in one Structure; a program that includes nothing writes the dot (LMX_grammar 6.1)', 'number:']
names = {'Decimal': 'decimal', 'BigInt': 'bigint', 'Power': 'power', 'Real': 'real'}
for old, new in names.items():
    # bigint with the check of a value never given (step2): 208 published its programs without this file, so it is taken from my folder while main's lacks it
    path = src + new + '.lm2'
    if new == 'bigint' and 'never given a value' not in open(path, encoding='utf-8').read():
        path = 'dev/k3-work/mac-numbers/step2/libraries/numbers/bigint.lm2'
    # an argument `real=<file>`: that module from a slice not yet on main
    for arg in sys.argv[2:]:
        if arg.startswith(new + '='):
            path = arg.split('=', 1)[1]
    text = open(path, encoding='utf-8').read()
    head, sep, body = text.partition('\n' + old + ':\n')
    assert sep, old
    for l in head.split('\n'):
        if l.startswith('#'):
            out.append('    ' + l)
        else:
            assert l.strip() in ('', 'include: "<stddef.h>"'), (old, l)
    out.append('    %s:' % new)
    for l in body.rstrip('\n').split('\n'):
        out.append('    ' + l if l.strip() else '')
whole = '\n'.join(out) + '\n'
for old, new in names.items():
    whole = re.sub(r'(?<![\w\\])' + old + r'\\', 'number\\\\' + new + '\\\\', whole)
    whole = whole.replace('`%s`' % old, '`number.%s`' % new)
open(sys.argv[1] if len(sys.argv) > 1 else 'dev/k3-work/mac-numbers/number/libraries/number/number.lm2', 'w', encoding='utf-8').write(whole)
