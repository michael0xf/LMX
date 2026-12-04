import io
NL = chr(10)
upd = {
 ('06','body_fields.lm3'): ('A', '',
  'Пересмотрен по правилу 44 (поправка -37): корневые объявления со значениями-вызовами переведены как написано. Значения корневых мест — места кадра, в граф не публикуются (правила 16/26), поэтому шесть проверяемых значений пишутся явно в Observed из корня; счётчик tick — явный путь TickArea\\calls (правило 16); значение value local — явная запись Observed\\stored (правило 23); ранний x := 7 в early сохранён как написано — связывание по вызывающему (корневой кадр). RUN (run-369) exit 0: before_declaration 7, first 16, second 17, calls 2, stored 2, outside 7 — все = прежнему .expected. Вызовы: tick 2, early 1, local 2.'),
 ('07','c6_no_effect_ambiguous.lm3'): ('A', '',
  'Пересмотрен по правилу 45 (поправка -37) как действующий тест с новым ожиданием (не из прежнего эталона): видима последняя пара (int; int, правило 29); вход без required на выборе допускается, фактический tick() вычисляется один раз, чтение отсутствующего b в теле отказывает. RUN (run-366) --exit 5: answered 5, seen 1, r 0 — новое ожидание. Контроль .control (run-367): действительно недопустимое отображение (три фактических при двух формалах) — answered 5, seen 0 (нулевые эффекты tick). Вызовы: tick 1, f 1.'),
 ('08','closed_data_missing.lm3'): ('A', '',
  'Пересмотрен по правилу 44 (поправка -37): корневые объявления переведены; отсутствующий свободный вход absent отказывает до инициализатора данных. Счётчик наблюдается через Observed\\calls (правило 25, место сменено — прежний корневой calls с записью node\\calls из тела недостижим). RUN (run-364): answered 3, Observed\\calls 0 = .expected calls 0 — tick не запущен, инициализатор не выполнен, тело не введено. Вызовы: tick 0, missing 1.'),
 ('08','codebody_unwind.lm3'): ('A', '',
  'Пересмотрен по правилу 44 (поправка -37): корневой результат пишется в Observed прямо из корня (релеи main/observe сняты — они были обходом прежнего контракта публикации; отмечено). Три finally в теле ordered сохранены. RUN (run-365) exit 0: Observed result 9, trace 21 = .expected (порядок finally воспроизведён). Вызовы: ordered 1.'),
 ('08','codebody_error.lm3'): ('B', 'правило 18/23 (путь к данным fn) + форма корневого finally',
  'Причина «корневые объявления R0» снята правилом 44 (поправка -37). Остаются: чтение failing\\data\\trace после отказа 1/0 (путь к данным fn — правило 18/23), форма корневого finally и поведение missing() во втором finally. Набросок: наблюдение trace — явной записью в Observed (как в codebody_unwind), но субъект «чтение пути к данным завершившегося тела» меняется — ждёт решения.'),
 ('08','codebody_own.lm3'): ('B', 'правило 19 (length как значение) + правило 18/23 (пути data)',
  'Причина «корневые объявления R0» снята правилом 44 (поправка -37). Остаются: length(inert\\data) как значение (правило 19 не определяет), finally с data\\late и чтения cleanup\\data\\late (правило 18/23). Набросок: DelayedArea/CleanupArea/InertArea + Observed после решений.'),
}
rows = io.open('cards.tsv', encoding='utf-8', newline='').read().split(NL)
out = []
changed = 0
for r in rows:
    p = r.split(chr(9))
    if len(p) > 9:
        key = (p[8], p[0].split('/')[-1])
        if key in upd:
            cls, q, note = upd[key]
            p[5] = cls
            p[7] = q
            p[9] = note
            r = chr(9).join(p)
            changed += 1
    out.append(r)
io.open('cards.tsv', 'w', encoding='utf-8', newline='').write(NL.join(out))
print('updated', changed)
import collections, hashlib
for b in ('06','07','08'):
    c = collections.Counter(r.split(chr(9))[5] for r in out if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == b)
    print('batch', b, dict(c))
print('cards.tsv', hashlib.sha256(io.open('cards.tsv','rb').read()).hexdigest())
