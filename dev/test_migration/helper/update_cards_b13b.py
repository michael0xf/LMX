import io
NL = chr(10)
upd = {
 'head_index_old.lm2': 'Переводимость снята прогоном базы (3): реальные причины — include/c.calloc/c.sizeof (правило 33, C-двери) и проход индекса головы только в нативном трансляторе (lm_compiler_head_expression; «walker ... has no pass», шаг 23.4 T4). Текст не готовился.',
 'head_index_typed.lm2': 'Переводимость снята прогоном базы (build answered 2 — построитель графа не имеет прохода типовой записи, шаг 23.4 T4; в шапке файла: «Native only»). Плюс include/c.calloc (правило 33). Текст не готовился.',
 'held_structure_places.lm2': 'Переводимость снята прогоном базы (3): реальная причина — call(D chosen) / call(Good chosen) / call(NumberData held_link) — запуск с данными (правило 30, B-список); допуск тела через launch. Текст не готовился.',
 'immutable_formal.lm2': 'Переводимость снята прогоном базы (3): реальная причина — b: immutable: merge(Holder) (квалификация merge — правила 27/35) и ссылочный возврат @: Holder. Текст не готовился.',
 'immutable_formal_cell.lm2': 'Переводимость снята прогоном базы (3): реальные причины — immutable: merge (правила 27/35) и «Native only: the walker does not read a reference cell of an immutable value yet» (IMMUTABLE-REFERENCE-CELL-WALKED). Текст не готовился.',
 'immutable_reached_write.lm2': 'Переводимость снята прогоном базы (3): реальная причина — reached write в immutable как неявный `interpreter` с обработчиком + immutable: merge (правила 27/35). Текст в очереди после решений.',
 'index_checked_access.lm2': 'Переводимость снята прогоном базы (3): реальная причина — форсированный маршрут проверок интерпретатора («Deliberately invalid offsets are never executed by a native L2 body»; проверки — в index_checked_access как отдельном форсированном файле). Текст не готовился.',
 'index_numeric_receive.lm2': 'В очереди переноса base-first (база 3): знаковые смещения от указателя на середину массива, счётчик преобразователя. База 3 — интерпретатор не исполняет прежний текст.',
 'index_numeric_unavailable.lm2': 'В очереди переноса base-first (база 3): знаковые смещения без преобразователя (срез 299). База 3 — интерпретатор не исполняет прежний текст.',
}
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '13':
        name = p[0].split('/')[-1]
        if name in upd:
            p[9] = upd[name]
            r = chr(9).join(p)
            changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
import hashlib
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
