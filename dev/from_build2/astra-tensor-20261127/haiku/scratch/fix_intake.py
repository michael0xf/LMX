# Exact-match corrections of intake.md (haiku, stage A). Writes only the intake file.
import sys

P = 'C:/Nyasha_Planet/LMX/build2/astra-tensor-20261127/haiku/intake.md'
s = open(P, 'rb').read().decode('utf-8')


def once(old, new, label):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit('FAIL %s: found %d' % (label, n))
    s = s.replace(old, new)


once('| changed, 342 | 341 совпадают с `before`; **1 отсутствует** | 335 совпадают с `after` (как в снимке 12:58); **12 отличаются** (таблица в разделе 5); 1 отсутствует |',
     '| changed, 342 | 341 совпадают с `before`; **1 отсутствует** | 330 совпадают с `after`; **11 отличаются** (таблица в разделе 5); 1 отсутствует (ТЗ v0.4) |',
     'changed row')
once('| added, 25 | все отсутствуют в базе (коллизий нет) | 23 совпадают с `after`; 2 отсутствуют (см. раздел 4) |',
     '| added, 25 | все отсутствуют в базе (коллизий нет) | 22 совпадают с `after`; **1 отличается** (`TENSOR_UPDATE`, раздел 5); 2 отсутствуют (раздел 4) |',
     'added row')
once('| `docs/spec/` | 346 (325 changed, 21 added) + 2 удаления | 15 файлов с CRLF на диске |',
     '| `docs/spec/` | 346 (325 changed, 21 added) + 2 удаления | |',
     'spec row')
once('Ссылки в `TENSOR_UPDATE` и `ARRAY_EXPRESSION_INTEGRATION` теперь ведут на новый путь.',
     'Ссылка в `TENSOR_UPDATE` (стр. 67) теперь ведёт на новый путь.',
     'plan link sentence')
once('инструмент не создаёт файл, если `before` существует в манифесте.',
     'инструмент не создаёт файл, для которого манифест задаёт непустой `before`.',
     'tool sentence')

open(P, 'wb').write(s.encode('utf-8'))
print('corrected')
