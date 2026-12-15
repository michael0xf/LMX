import io
NL = chr(10)
T = chr(9)
F0 = 'fn/sub/collector - опись, текст не готовился'
D = 'selfbuild/tests/dyn/'
rows = [
(D+'types_arena_drop.lm2','a28576aa13523293e0ad60561207c236dd55a1807e14028fa92b69487a3d0032','selfbuild/inputs.list + full-suite.tsv:308 (machine, вход 7, ty_drop_check)',D+'types_arena_drop.expected',F0,'B','(набросок)_areas; Observed','machine (ty_drop_check)','18',
 'Текст не готовился. machine-режим: сброс массива арены типов. Набросок не составляется до решения о машинных самопроверках.'),
(D+'types_arena_release.lm2','bf1c67060d47b33aa7b8bc9b0246c2700fae0fba1eea42abd1a868ec6bcda3e2','selfbuild/inputs.list + full-suite.tsv:307 (machine, вход 7, ty_release_check)',D+'types_arena_release.expected',F0,'B','(набросок)_areas; Observed','machine (ty_release_check)','18',
 'Текст не готовился. machine-режим: освобождение арены типов. Набросок не составляется до решения о машинных самопроверках.'),
(D+'types_attach.lm2','f0cb85eef78cca4c0c122ded4bf1a2f01aedaa54ab08477661defe1e0a1cc974','selfbuild/inputs.list + full-suite.tsv:305 (machine, вход 7, ty_attach_check)',D+'types_attach.expected',F0,'B','(набросок)_areas; Observed','machine (ty_attach_check)','18',
 'Текст не готовился. machine-режим: присоединение арены типов. Набросок не составляется до решения о машинных самопроверках.'),
(D+'types_compositions.lm2','5ec91ea2a3d0aaefc5e856656edb244e47e5b5d8d7a75720fca117110a025cc0','selfbuild/inputs.list + full-suite.tsv:303 (machine, вход 7, ty_compositions_check)',D+'types_compositions.expected',F0,'B','(набросок)_areas; Observed','machine (ty_compositions_check)','18',
 'Текст не готовился. machine-режим: композиции типов. Набросок не составляется до решения о машинных самопроверках.'),
(D+'types_ref_prefix.lm2','f547db044f00796246a3ccbbcf60e29e858bc50337a1ba60f88748e5a2abba86','selfbuild/inputs.list + full-suite.tsv:304 (machine, вход 7, type_ref_prefix_check)',D+'types_ref_prefix.expected',F0,'B','(набросок)_areas; Observed','machine (type_ref_prefix_check)','18',
 'Текст не готовился. machine-режим: префикс ссылок типов. Набросок не составляется до решения о машинных самопроверках.'),
(D+'types_rollback.lm2','e2e5a14eb853530ca6fb42e34c94cc17da16b066404c56b9eb74f70ab08e0404','selfbuild/inputs.list + full-suite.tsv:306 (machine, вход 7, ty_rollback_check)',D+'types_rollback.expected',F0,'B','(набросок)_areas; Observed','machine (ty_rollback_check)','18',
 'Текст не готовился. machine-режим: откат арены типов. Набросок не составляется до решения о машинных самопроверках.'),
]
with io.open('cards.tsv', 'a', encoding='utf-8', newline='') as f:
    for r in rows:
        f.write(T.join(r) + NL)
print('appended', len(rows))
import collections
rows2 = [r for r in io.open('cards.tsv', encoding='utf-8').read().splitlines() if r and not r.startswith('#')]
n = 0
for r in rows2:
    p = r.split(chr(9))
    if len(p) > 8 and p[8] == '18':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '18')
print('batch 18 rows:', n, 'tally:', dict(c))
