import io
NL = chr(10)
B = chr(92)
upd = {
 'walk_private_header.lm2': ('A', '',
  'ПОПЫТКА (указание -45): перевод в batches/17. Снятая обёртка private у формала удалена (правила 13/20, поправка -35) — формал int: x; наблюдаемое прежнее сохраняется: read читает лексический x своей Library. RUN (run-1206) --exit 7 PASS: 2510 = прежнему золотому (private-атрибут не меняет результат в мире областей).'),
 'walk_public_header_control.lm2': ('B', 'правило 17/29 (динамическая видимость заголовка вызывающего)',
  'ПОПЫТКА: перевод в drafts/. БАЗА: 3; черновик (run-1209) дошёл до 83 — got = 2510: read видит ЛЕКСИЧЕСКИЙ x = 10 своей Library; прежнее 2525 (динамический x вызывающего) недостижимо. Пара к walk_private_header (A, 2510): закрытый случай совпадает с лексическим чтением, открытый требует динамической видимости.'),
 'var_own_repeat_receive.lm2': ('B', '',
  'ПОПЫТКА: перевод в drafts/. БАЗА: 3 = черновик 3 (run-1207) — интерпретатор не исполняет прежний текст; перевод не расходится. Повторная типизированная приёмка (char: z после int: z) с преобразователем-счётчиком ждёт решения.'),
 'unary_data_selection.lm2': ('B', 'правило 30 (call: held / call(S held) — унарный запуск)',
  'ПОПЫТКА: перевод в drafts/. БАЗА: 3; черновик (run-1208): 5 — расхождение. Причина: call: held / call(absent NoData) / call(S held) — унарный запуск с данными (правило 30, B-список).'),
 'var_ordinary_child.lm2': ('B', 'правило 30 (call(D held)) + перезапись data := E\\var',
  'ПОПЫТКА: перевод в drafts/. БАЗА: 3; черновик (run-1203): 5 — расхождение. Причина: запуск с данными и перезапись ссылки data (маршрут правила 30 не решён).'),
 'whole_unsupplied_formal.lm2': ('B', 'правило 32 (whole-вызов: Structure-фактический)',
  'ПОПЫТКА: перевод в drafts/. БАЗА: 3; черновик (run-1203/1204): exit 0 — ни золотой 7, ни отменённый отказ 9 (секция с catch: call не дала ни ветки). Причина: whole-вызов pick(Only) — маршрут правила 32.'),
 'write_through_address.lm2': ('B', '',
  'ПОПЫТКА: перевод в drafts/. БАЗА: 3 = черновик 3 (run-1203) — интерпретатор не исполняет прежний текст; перевод не расходится. Запись сквозь @ + чтение свободного имени на уровень вверх — см. until_outer_local_control (A): на один уровень работает, здесь та же стена базы.'),
 'whole_field_refused.lm2': ('B', 'правило 32 (whole-вызов + satisfies по полям)',
  'ПОПЫТКА: перевод в drafts/. БАЗА: 3; черновик (run-1203): 4 — расхождение. Причина: whole-вызов g(BArgs) с проверкой полей по satisfies — маршрут правила 32.'),
}
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9 and p[8] == '17':
        name = p[0].split('/')[-1]
        if name in upd:
            cls, q, note = upd[name]
            p[5] = cls
            p[7] = q
            p[9] = note
            r = chr(9).join(p)
            changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
import collections, hashlib
c = collections.Counter(r.split(chr(9))[5] or 'НЕ ПРОБОВАНО' for r in out if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '17')
print('batch 17:', dict(c))
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
