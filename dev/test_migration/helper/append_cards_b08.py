import io
NL = chr(10)
T = chr(9)
B = chr(92)
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
F0 = 'fn/sub/collector - опись, текст не готовился'
G = 'selfbuild/tests/graph/'
rows = [
(G+'callable_part_names_data.lm3','3b013ba082cf9a6a0782e5a40dbaa7e37c3a671bd93e1a6bf1902c6c81d57dfe',R,G+'callable_part_names_data.expected',F0,'B','(набросок) Observed; FArea; MainArea','length(data) как значение (правило 19 не определяет)','08',
 'Текст не готовился. return: length(data) — число формалов как возвращаемое значение (прежние 2). Правило 19 определяет проверку формалов по именам/позициям и осмотр описания, length(area) метрикой не является; значения length как у area, так и у данных запуска недостижимы. Тот же вопрос, что у c6_receiver_result (questions.md). Набросок: FArea с формалами int: a 1; int: b 2, наблюдение по правилу 19 — описание формалов.'),
(G+'caller_data_dynamic.lm3','cea782674ef790d2410c4716ec7c0fcd8a9c3f0781b9451ea3d5df17a8a70582',R,G+'caller_data_dynamic.expected',F0,'B','(набросок) Observed; MainArea; InnerArea; OuterArea','правило 18 (данные запуска)','08',
 'Текст не готовился. Point в данных вызывающего связывается динамически (M11 5b) — подстановка данных запуска, правило 18 формы не определяет; length(Point) как значение. Набросок: InnerArea/OuterArea с полями Point — после решения о данных запуска.'),
(G+'cdoor_declarations.lm2','63c06d36b2e8f67e944b4763915b7255a018690ce1d1e4faa28568774dd93e54',R,G+'cdoor_declarations.expected',F0,'B','(набросок) L2: include/predef, FArea','машина/L2-маршрут (правило 30); формал @: s c.LmxSchedule — правило 33','08',
 'Текст не готовился. Эталон — L2-дамп (include, predef, формал @: s c.LmxSchedule, ulong) — маршрут L2/машинный, не R0 (правило 30; целевая форма типизированной C-ссылки — правило 33). Набросок: L2-текст с include/predef сохраняется, fn — область после решения о маршруте.'),
(G+'checks_pointer_null_call.lm3','57b73dacf9288c4749c2cc1f3186d8453dff5d1a48c8d1de3230c8a76d86c0f8',R,G+'checks_pointer_null_call.expected',F1,'A','Observed; TwoArea; MainArea','','08',
 'Негативный сохранён. Локальная ссылка @: m TwoArea' + B + 'two (тело без скобок, правило 6), m := 0 обнуляет, вызов m() отвечает 3. RUN --exit 3 (run-332): answered 3, seen 0 = .expected (seen := 1 не выполнен). Контроль .control (run-333): без обнуления exit 0, seen 1 (k остаётся 0 в графе — запись в место активации, правило 16). Данные-обёртка main (@: m two; int: k 0) перенесена полями области перед main по правилу 3.'),
(G+'close_fn_target.lm3','f8075ea7db57280be0d2044b74e027cf2f13be7e8903fed667f80a15c1f40c47',R,G+'close_fn_target.expected',F0,'B','(набросок) FArea','форма несоответствующего закрытия при новой записи области не определена','08',
 'Текст не готовился. Тест грамматики §17: end: g не закрывает fn: f — ответ 2. Правило 14 переназначает закрытия снятых заголовков, но сам отказ несовпадающего закрытия при записи области @: (…), закрывающейся скобками, формы не имеет. Набросок: ожидание формы проверки несовпадающего закрытия в действующей записи.'),
(G+'close_stray_end.lm3','b98cecef77cdfd10a3a4979157c12201e3187e5a277e1b2a2d9f4a26e4f0b3cb',R,G+'close_stray_end.expected',F0,'B','(набросок) MainArea','форма лишнего end: при записи области не определена','08',
 'Текст не готовился. Point закрывается выводом отступа, поздний end: остаётся лишней записью — тонкость разбора прежней записи; в форме @: (…) аналога не определено. Набросок после решения.'),
(G+'closed_data_missing.lm3','4c6cca3fa19e09ef2161b15ba577bd03d5cb8f6e23fc9fe5837b5997d4ca2f82',R,G+'closed_data_missing.expected',F0,'B','(набросок) TickArea; MissingArea; Observed','корневые объявления R0 + отсутствие свободного входа','08',
 'Текст не готовился. Отказ отсутствующего свободного входа absent до инициализатора данных (int: seeded tick() не выполняется, calls 0). Корневые int: calls 0 / int: result missing() — правило 9 не определяет (questions.md п.2); node' + B + 'calls — явный путь. Набросок: MissingArea с формалом-требованием absent после решения о корневых объявлениях.'),
(G+'code_data_missing.lm3','005cb87334188e1587feee4f1d0721486022223a7702ca1793e1ef595df483ca',R,'(файла .expected нет)',F0,'B','(набросок) TickArea; MainArea','call с двумя операндами (правило 30)','08',
 'Текст не готовился. call: Empty Code — двухоперандный call (правило 30/B-список); Code объявлен в данных main (данные запуска, правило 18). Файла .expected нет. Набросок после решения о call.'),
(G+'codebody_error.lm3','afab961f28b87f071f1bf2e9a323851f1c8602071a06cbe851f0768f3b39a7fa',R,G+'codebody_error.expected',F0,'B','(набросок) Observed; FailingArea','корневые объявления + путь к данным fn + finally корня','08',
 'Текст не готовился. finally при 1/0 и missing(): порядок трассировки (1, отказ 1/0, finally второго не правит); чтение failing' + B + 'data' + B + 'trace — путь к данным fn (правило 18/23); корневые int: root_trace 0 / int: result failing() — правило 9 не определяет (questions.md п.2); корневой finally — форма не определена. Набросок после решений.'),
(G+'codebody_lexical.lm3','a06b96e0db02cb59b091e7210c502329438f97dff696a4c3007072e78b0632f1',R,G+'codebody_lexical.expected',F0,'B','(набросок) Observed; LeafArea; OuterArea; ComputedArea','fn в ветви — объявления в CODE невозможны (правило 36)','08',
 'Текст не готовился. fn: leaf объявлен внутри ветви else: — объявление тела в CODE невозможно (правило 36); прежнее лексическое затенение leaf (7 против 90) недостижимо. computed-часть (prepared) — правила 32/38. Набросок: только действующая часть (внешний leaf 90) отдельно; затенение — история снятой формы.'),
(G+'codebody_own.lm3','4f2ebbb8cc20d57eca87552a9fd530ca3a2a522aa25372efc376f559614d500a',R,G+'codebody_own.expected',F0,'B','(набросок) Observed; DelayedArea; CleanupArea; InertArea','корневые объявления + данные fn + length как значение','08',
 'Текст не готовился. if/else с ветвью-вызовом, finally с data' + B + 'late в теле cleanup (правило 18); чтения cleanup' + B + 'data' + B + 'late, length(inert' + B + 'data) — правило 18/19/23; корневые int: result delayed() и др. — правило 9 (questions.md п.2). Набросок после решений.'),
(G+'codebody_unwind.lm3','156924aab812fd43ea56a4a482e4df4ce097fb9bfece40ef66587f1c9ad0b39c',R,G+'codebody_unwind.expected',F0,'B','(набросок) Observed; OrderedArea; MainArea','корневое объявление со значением-вызовом','08',
 'Текст не готовился. Накопитель trace уже на shared' + B + 'Observed (явное место); три finally в теле ordered — форма finally действующая, но корневое int: result ordered() — правило 9 не определяет (questions.md п.2), копирование в Observed через sub main и observe(). Набросок: OrderedArea + main сразу пишет Observed' + B + 'result := OrderedArea' + B + 'ordered() — после решения о корневых объявлениях.'),
(G+'computed_body_closed_refused.lm3','d87b3d737a8778a8657c7044defc8e933d0ceb92cdfc1c2d1d3cfce4d871be44',R,G+'computed_body_closed_refused.expected',F0,'B','(набросок) Observed; TouchArea; OuterArea','computed-тело (правила 32/38)','08',
 'Текст не готовился. prepared: args/return/code + fn: local prepared — создание вызываемого вычисляемым объявлением (правила 32/38, B до приёмки сигнатур); node' + B + 'touches — явный путь. Набросок после приёмки пути сигнатур.'),
(G+'computed_body_dynamic.lm3','532078c74b81d174020c951240025884c9fabe33afc05c7ba67bdaedc5e098cb',R,G+'computed_body_dynamic.expected',F0,'B','(набросок) Observed; LeafArea; HelperArea; OuterArea','computed-тело (правила 32/38)','08',
 'Текст не готовился. fn: leaf prepared в ветви + динамическое связывание вызова через helper (790) — создание вызываемого (правила 32/38); fn в ветви — правило 36. Набросок после приёмки пути сигнатур.'),
(G+'computed_body_fallback.lm3','41ecf50e9ba53d6ae01c0ba8fe626f0f04d497c9e9edf7f64f008f42fd10ee54',R,G+'computed_body_fallback.expected',F0,'B','(набросок) Observed; LocalArea; ChangeArea; OuterArea','computed-тело + затенение уровней (правила 32/38/29)','08',
 'Текст не готовился. prepared с args: (int: value) + fn: local prepared затеняет внешний local (10550 против 150) — создание вызываемого (правила 32/38); корневой int: k 5 и node' + B + 'k — правило 9/явный путь. Набросок после приёмки пути сигнатур.'),
(G+'computed_body_groups.lm3','270cbb9e666c2664da5e4a2e2128149001951447defb3f88440fd90f743f8828',R,G+'computed_body_groups.expected',F0,'B','(набросок) Observed; ChangeArea; SinkArea; OuterArea','computed-тело с именем (правила 32/38)','08',
 'Текст не готовился. prepared: (name: local; args…; code…) + @: local () — вычисляемое объявление с явным именем (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_body_inline.lm3','333a74608debb9a59aa2ebdc270707b009c22b210bdc18aa1bfa20c8082a3b4f',R,G+'computed_body_inline.expected',F0,'B','(набросок) Observed; LeafArea; OuterArea','computed-тело (правила 32/38)','08',
 'Текст не готовился. prepared + fn: leaf prepared в ветви if по формалу enabled (quiet 90 / selected 790) — создание вызываемого (правила 32/38); fn в ветви — правило 36. Набросок после приёмки пути сигнатур.'),
(G+'computed_body_known.lm3','b36df33ce2768ddf67d6af0491d25155f7c9077a7a811fcefae9731fcdd34c6e',R,G+'computed_body_known.expected',F0,'B','(набросок) Observed; OuterArea','computed-тело (правила 32/38)','08',
 'Текст не готовился. prepared: args (int: a 2), вызов local(a := 3) — 9 — создание вызываемого с именованным фактическим (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_body_literal_refused.lm3','a1330758c17170b0e15f8c820f9853e1825de9d536298bd386b594ef3ac89d7f',R,G+'computed_body_literal_refused.expected',F0,'B','(набросок) Observed; TouchArea; PreparedArea; OuterArea','computed-тело + merge (правила 32/38/27)','08',
 'Текст не готовился. @: Prepared (name: make; …) + merge((int: q make())) — вычисляемое объявление (правила 32/38) и merge в коде (правило 27). Набросок после решений.'),
(G+'computed_body_loop.lm3','8dab49fda479d947b47c9fe3546b4945f449db5ae43b958507a208e913bc633d',R,G+'computed_body_loop.expected',F0,'B','(набросок) Observed; GateArea; OuterArea','computed-тело в while + данные fn (правила 32/38/18)','08',
 'Текст не готовился. while: gate() с fn: gate в теле цикла (23) — создание вызываемого (правила 32/38); счётчик в данных gate (data' + B + 'calls) — правило 18. Набросок после приёмки пути сигнатур.'),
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
    if len(p) > 8 and p[8] == '08':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '08')
print('batch 08 rows:', n, 'tally:', dict(c))
