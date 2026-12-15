import io, hashlib, os
OUT = r'C:\Nyasha_Planet\LMX\dev\test_migration\helper'
B1 = os.path.join(OUT, 'batches' + chr(92) + '01' + chr(92) + 'selfbuild' + chr(92) + 'tests' + chr(92) + 'graph')
def sha(pp): return hashlib.sha256(io.open(pp, 'rb').read()).hexdigest()
h1 = sha(os.path.join(B1, 'bridge_calls_structure.lm3'))
h2 = sha(os.path.join(B1, 'bridge_fn_dispatch.lm3'))
print('new hashes:', h1, h2)
p = os.path.join(OUT, 'cards.tsv')
lines = io.open(p, encoding='utf-8', newline='').read().split(chr(10))
upd = [
 (1, 'A', 'BridgeCall', '',
   'Правило 5: имя области отличается от тела (BridgeCall/Bridge); свой const: (правило 9); текст ' + h1 + '; ожидание поддержки const: над Structure.'),
 (2, 'A', 'Dispatch (дети base, Bridge)', '',
   'Правило 5: одинаковые входы и результат — дети одной области; короткий base() внутри Bridge сохранён (лексическое разрешение, правило 6); текст ' + h2 + '.'),
 (4, 'B', '', 'B0-отозван; правило 21', '',
   'Правило 21: node в перенесённых телах = область; исходные пути @: shared node[0] (строки 16, 21, 26, 30) и shared\\Observed/... (19, 24, 28, 31-34) вели к корню файла; в области путь к корню не определяется. Тело read возвращает int — Library требует return: int в DATA. Текст-черновик batches/01 сохранён (22d38199), непригоден из-за node.'),
 (7, 'B', '', 'Правило 18', '',
   'Причина возврата в B: правило 18 не определяет однозначно действующую часть (наблюдение порядка против истории для форм data :=/fncall); решается после ответа Codex, запрошен.'),
 (8, 'B', '', 'Правило 18', '',
   'Причина: как call_named — состав действующей части не определён до ответа Codex.'),
 (9, 'B', '', 'Правило 18', '',
   'Причина: как call_named; пины 7/2/72 требуют вхождения под прежней DATA (решает Codex).'),
 (14, 'B', '', 'Правило 18', '',
   'Причина: как call_named.'),
]
for i, cls, areas, q, note in upd:
    parts = lines[i].split(chr(9))
    parts[5] = cls
    if areas:
        parts[6] = areas
    if q:
        parts[7] = q
    parts[9] = note
    lines[i] = chr(9).join(parts)
io.open(p, 'w', encoding='utf-8', newline='').write(chr(10).join(lines))
print('cards v4 ok')
