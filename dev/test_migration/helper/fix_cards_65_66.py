import io, hashlib
NL = chr(10)
b = open('cards.tsv','rb').read().decode('utf-8')
rows = b.split(NL)
G = 'selfbuild/tests/graph/'
fixed = 0
out = []
for r in rows:
    p = r.split(chr(9))
    if len(p) != 10:
        out.append(r); continue
    if p[0] == G+'declsel_c09.lm3':
        p[1] = '69dc30bb4e017b871309b150d81099eeaae4fcd254c0adbd318db8708830c732'
        p[5] = 'B'
        p[6] = '(попытки в drafts/) Observed; FooArea; BarArea; C; MainArea'
        p[9] = ('БАЗА строится, ответ 3 (run-3081). ПОПЫТКА с сохранённой проверяемой формой call(C) (правило 48, run-3090): '
                'ответ 3 — запуск call(C) маршрутом не исполняется (вызов структурной головы в коде, якорь журнала '
                '#structure-head-call-refuses-in-code). Замена C() проходила (seen 11 = pin, run-3083), НО меняет '
                'проверяемую конструкцию — не A (-65). B с кодом 3. Файл убран из batches; тексты в drafts/ '
                '(.rule48-callC, .rule48). Испр. по -65/-66.')
        r = chr(9).join(p); fixed += 1
    elif p[0] == G+'declsel_c09_by_name.lm3':
        p[1] = '9ee82cb224f2df33c1198b23d8f8de6b276126923547b60712273671f6fe46ca'
        p[9] = p[9].replace('БАЗА: построение отвечает 5 (run-3081: прежняя сигнатура sub main (D(); C(foo(); bar()))).',
                            'БАЗА: построение отвечает 5 (run-3081: прежняя сигнатура sub main (D(); C(foo(); bar()))); хэш испр. по -66 (был хэш черновика).')
        r = chr(9).join(p); fixed += 1
    elif p[0] == G+'declsel_c09_data.lm3':
        p[1] = '1d946f070a779e60bc11492db59ce170d40a528a066db8529389f8a6a81f59be'
        p[9] = p[9].replace('БАЗА: построение отвечает 5 (run-3081).',
                            'БАЗА: построение отвечает 5 (run-3081); хэш испр. по -66 (был хэш черновика).')
        r = chr(9).join(p); fixed += 1
    elif p[0] == G+'declsel_fncall_self_measure.lm3':
        p[5] = 'B'
        p[6] = '(попытка в drafts/) Observed; SelfArea; main_case'
        p[9] = ('БАЗА ЖИВА: ответ 4 = закреплённая мера (1 1 4; run-3082 --exit 4 PASS), seen 0. ПОПЫТКА перевода '
                '(правило 48, fncall(int; SelfArea\\Self) сохранён, run-3090): выход 0, seen 7 — fncall исполняет ТЕЛО '
                '(return 7), тогда как мера: запуск самой Structure Self → отказ 4. Расхождение (мера не воспроизведена '
                'переводом). Файл убран из batches (неизменённый прежний текст — не перенос, -65). Текст в drafts/.')
        r = chr(9).join(p); fixed += 1
    elif p[0] == G+'declsel_g01.lm3':
        p[5] = 'B'
        p[6] = '(история, без переписывания) Observed; main (sub, оригинал)'
        p[7] = 'неоднозначность W/E: целая S и единственное безымянное поле подходят одному объявлению (отказ 3)'
        p[9] = ('ИСТОРИЯ по -61/-65: свидетельство — неоднозначность кандидатов объявления (W — целая S, E — поле). '
                'База жива: ответ 3 = закреплённый, seen 0, граф после = .expected ТОЧНО (run-3084) — прежний текст '
                'отвёт сам, но неизменённый прежний текст не перенос (-65); переписывание по -61 не делается. '
                'Хэш испр. не требуется (был верный).')
        r = chr(9).join(p); fixed += 1
    elif p[0] == G+'declsel_g02.lm3':
        p[5] = 'B'
        p[6] = '(история, без переписывания) Observed; main (sub, оригинал)'
        p[9] = ('ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями g при раскрытии (раскрытые поля '
                'дают неоднозначность, норма отказ). База жива: ответ 3, seen 0, граф = .expected ТОЧНО (run-3084); '
                'неизменённый прежний текст не перенос (-65); переписывание по -61 не делается.')
        r = chr(9).join(p); fixed += 1
    elif p[0] == G+'declsel_g03.lm3':
        p[5] = 'B'
        p[6] = '(история, без переписывания) Observed; main (sub, оригинал)'
        p[9] = ('ИСТОРИЯ по -61/-65: свидетельство — выбор между двумя объявлениями g (раскрытие: сигнатуры из трёх '
                'нет — S как есть, length 3). База жива: выход 0, seen 3 = .expected, граф = .expected ТОЧНО '
                '(run-3084); неизменённый прежний текст не перенос (-65); переписывание по -61 не делается.')
        r = chr(9).join(p); fixed += 1
    out.append(r)
text = NL.join(out)
if not text.endswith(NL): text += NL
io.open('cards.tsv','w',encoding='utf-8',newline='').write(text)
print('fixed', fixed)
b2 = open('cards.tsv','rb').read()
bad = [byte for byte in set(b2) if byte < 32 and byte not in (9,10,13)]
badcols = [(i+1, len(r.split(chr(9)))) for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) != 10]
emptybatch = [i+1 for i, r in enumerate(b2.decode('utf-8').split(NL)) if r and not r.startswith('#') and r != 'path' and len(r.split(chr(9))) == 10 and r.split(chr(9))[8] == '']
print('bytes:', bad if bad else 'OK', '| cols!=10:', badcols if badcols else 'NONE', '| empty batch:', emptybatch if emptybatch else 'NONE', '| ends NL:', b2.endswith(NL.encode('utf-8')))
print('cards.tsv', hashlib.sha256(b2).hexdigest())
