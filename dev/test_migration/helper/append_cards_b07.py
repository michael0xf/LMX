import io
NL = chr(10)
T = chr(9)
B = chr(92)
R = 'selfbuild/inputs.list + graph-full'
F1 = 'fn/sub/collector - helper, ручной перенос'
F0 = 'fn/sub/collector - опись, текст не готовился'
G = 'selfbuild/tests/graph/'
rows = [
(G+'bind_place_uninit_caller.lm3','903673aadc27cd78a5281c4b109c2ce0a5a7b878c25f464b302a965a9e522259',R,G+'bind_place_uninit_caller.expected',F1,'A','Observed; CalleeArea; CallerArea; MainArea','','07',
 'Запись голым именем x := 9 в callee без собственного x инициализирует place вызывающего (#binding-caller-place). Вызовы: callee 1, caller 1. RUN exit 0, seen 909 = .expected.'),
(G+'c6_no_effect_ambiguous.lm3','adca9ffa18ae8cbe7ec912ca020c09a26d8452c05e783d547c8f6879d4ebaeed',R,G+'c6_no_effect_ambiguous.expected',F1,'B','(пример в drafts/) Observed; TickArea; FArea; FArea; MainArea','правило 29 (выбор перегрузки снят)','07',
 'Текст в drafts/c6_no_effect_ambiguous.lm3 (не действующий, по -36). Обе пары — области с одним именем FArea, видима последняя (двухарговая, правило 29). RUN (run-327) answered 5, seen 1, r 0: аргумент tick() вычислен (seen 1), отказ после вычисления. Прежнее: отказ 3, seen 0 (неоднозначность двух допускающих пар до вычисления). Наблюдение расходится дважды: код 5 вместо 3 и порядок (аргумент успел выполниться). Механизм снят правилом 29; наблюдение порядка отмечено в questions.md.'),
(G+'c6_no_effect_no_pair.lm3','d675363139c31c68c35d723cef4448dd66fd7e71e5ea87feee7032011decf958',R,G+'c6_no_effect_no_pair.expected',F1,'B','(пример в drafts/) Observed; TickArea; FArea (@: s); FArea (@: s; @: t); MainArea','код отказа допуска (3 против прежнего 4)','07',
 'Текст и контролы в drafts/. Видима последняя пара (@: s; @: t, правило 29). RUN (run-322) answered 3, seen 0, r 0. Прежнее: отказ 4 («ни одна сигнатура не допускает»). Код расходится: допуск значения в ссылочный формал @: отвечает 3 в текущем интерпретаторе (тот же код у c6_one_decl_refused). Контроль .control (run-324): int-пара видима — exit 0, seen 1, r 3. Контроль 2 .control2 (run-325): одна пара (@: s), тот же вызов — тоже 3: любая пара отказывает, наблюдение «вызов не допущен» сохранено, код другой.'),
(G+'c6_one_decl_ok.lm3','f60cfe1643bd45023887584030ef83392fa451e961286d51b72be3f5efdfc85a',R,G+'c6_one_decl_ok.expected',F1,'A','Observed; TickArea; FArea; MainArea','','07',
 'Одна пара, перегрузок нет. Вызовы: tick 1, f 1. RUN exit 0, seen 1, r 3 = .expected (пара судится по описанию до вычисления, затем оба выполняются).'),
(G+'c6_one_decl_refused.lm3','6b68283d052eb7537f1b68f722af2f61d65e8414a9388641637b05fd5f3e4c72',R,G+'c6_one_decl_refused.expected',F1,'B','(пример в drafts/) Observed; TickArea; FArea (@: s); MainArea','код отказа допуска (3 против прежнего 4)','07',
 'Текст и контроль в drafts/. Одна пара f(@: s) — затенения нет, причина прежняя (пара судится по описанию до вычисления), но код другой: RUN (run-322) answered 3, seen 0, r 0 против прежнего отказа 4. Контроль .control (run-324): пара int: a — exit 0, seen 1, r 3. Вопрос в questions.md: код допуска в ссылочный формал.'),
(G+'c6_receiver_result.lm3','e0442811766a244e4c3760a7ea9d1e2dd0a4e55400ea418365c292b23281152f',R,G+'c6_receiver_result.expected',F0,'B','(набросок) MainArea; FArea; FArea; Observed','length записи как значение (правило 19 не определяет)','07',
 'Текст не готовился. length(Made) передаётся значением аргумента выбора пары — правило 19 определяет проверку формалов по именам/позициям, не значение length; штатной проверки количества формалов как значения нет (B-список). Формал sub main — запись Made(int: a 1; int: b 2) — требует формы формала-записи (правило 9 её не определяет для формалов). Набросок: MainArea с формалом-записью, дочерние пары f — сиблинги, вызов FArea' + B + 'f(length(...)) ждёт формы.'),
(G+'c6_sub_argument.lm3','5185b99eccf2b5ea0d39b10d9b90ec9ba4a5ce85422d9dbf0ae2414018ce4fe5',R,G+'c6_sub_argument.expected',F1,'B','(пример в drafts/) Observed; SSArea; FArea; FArea; MainArea','видимая пара u8 даёт 3 вместо прежнего 5','07',
 'Текст и контролы в drafts/. sub без поля return (правило 2 — отказ держится на отсутствии результата). Видима пара u8 (правило 29). RUN (run-323) answered 3, seen 0, r 0 против прежнего 5. Контроль 2 .control2 (run-326): та же программа с видимой int-парой — answered 5, seen 0, r 0 = .expected: прежний отказ «sub не имеет результата» воспроизведён, но под затенением u8-пары код другой. Контроль .control (run-324): int-пара видима, фактический 7 — exit 0, r 7, seen 0.'),
(G+'call_computed_line_parent_place.lm3','454cf5ac0227b07f369d2d82c336b1ae5acdba5abb7f4e38890ae6a10c2196e3',R,G+'call_computed_line_parent_place.expected',F0,'B','(набросок) Log; FiveArea; GArea; Observed','правило 18 (подстановка DATA) + двухоперандный call','07',
 'Текст не готовился. call(code := Computed) — двухоперандный call (правило 30/B-список); Computed — вычисляемое объявление тела с data' + B + 'y — подстановка DATA, правило 18 формы не определяет вхождение; чтение data' + B + 'y — прежний путь к данным. Набросок: Log сохраняет имя, FiveArea/GArea, вычисляемая часть — отдельное наблюдение после решения о call.'),
(G+'call_data_lacks.lm3','9acc45aaf771f62ab78355b40a076429082d4f5b7db69efcd3cd87fa6548b3e8',R,'(файла .expected нет)',F0,'B','(набросок) TickArea; MainArea; Observed','fncall (правило 18)','07',
 'Текст не готовился. fncall(Args Other int Body) — форма fncall в действующий корпус не добавляется (правило 18, в том числе отдельной отрицательной строкой). Файла .expected нет (золотого эталона нет). Набросок после решения о fncall.'),
(G+'call_literal_line_parent_place.lm3','f5694cb0481850d9ebbc1ebdc72b476780cdda06979e977842cccc8adea682ef',R,G+'call_literal_line_parent_place.expected',F0,'B','(набросок) Log; HArea; Observed','правило 18 + двухоперандный call','07',
 'Текст не готовился. call(code := Self) дважды (правило 30/B-список), data' + B + 'x — путь к данным запуска (правило 18), чтение h' + B + 'data' + B + 'Self' + B + 'x снаружи — правило 23/26. Набросок: Log, HArea, явные пути от доступной области после решения о call.'),
(G+'call_own_place_not_published.lm3','1ad0811c495a803096caf5a9e6f9c41cab66128fce9d345f903ee42713ced52a',R,G+'call_own_place_not_published.expected',F0,'B','(набросок) Log; FArea; Observed','правило 18 + двухоперандный call','07',
 'Текст не готовился. call(code := Point) (правило 30/B-список); собственное int: n 1 тела — место кода (правило 26: путь читает без публикации), data' + B + 'n — путь к данным родителя (правило 18). Набросок: Log, FArea, проверка непубликации явным путём от доступной области.'),
(G+'call_parent_place_missing_refused.lm3','c1b0ddbe7fb690b9bedaf17b84da705115515dbe322f14e74df4bac9d476e065',R,G+'call_parent_place_missing_refused.expected',F0,'B','(набросок) Log; KArea; Observed','правило 18 + двухоперандный call','07',
 'Текст не готовился. Негативный: data' + B + 'x к отсутствующему полю родителя — отказ 3 (правило 18 не определяет вхождение; call(code := Code) — правило 30/B-список). Набросок: Log, KArea, отказ сохраняется при явном пути к отсутствующему полю доступной области.'),
(G+'call_point_own_and_parent.lm3','ac7c122ff2e4b614bc3cbe60351b3fb08981c75f9e0257d7c678a99c2343a00e',R,G+'call_point_own_and_parent.expected',F0,'B','(набросок) Log; Outer; FArea; Observed','правило 18 + двухоперандный call','07',
 'Текст не готовился. call(code := Point) (правило 30/B-список); голое n против data' + B + 'n в одном теле (правило 18). Набросок: Log, Outer, FArea; наблюдения own/source/parent/outer явными путями после решения о call.'),
(G+'callable_data_call.lm3','d30899586e82abbd222655cd3b838bdec00599ed75b2d4e780e8cf43a7d2678d',R,G+'callable_data_call.expected',F0,'B','(набросок) Observed; FArea; PointArea','call со словом (правило 30) + правило 18','07',
 'Текст не готовился. call: Point дважды — двухоперандный call (правило 30/B-список); Point структуры данных callable — правило 18. Набросок: FArea с областью данных Point — после решения о call.'),
(G+'callable_data_code_atom.lm3','5a53576b629325950182248983709693859eeb057ea522a1638105d9f202ef58',R,G+'callable_data_code_atom.expected',F0,'B','(набросок) Observed; FArea','длина по пути к данным (правило 18)','07',
 'Текст не готовился. length(f' + B + 'code) и length(f' + B + 'data' + B + 'Alias' + B + 'code) — прежние пути к данным fn и к её коду как значения (правило 18/19; правило 19 не определяет length как значение). Набросок после решения о путях к коду.'),
(G+'callable_data_path_write.lm3','0dc63cf2ef3a449dc3db95f41d9916fb32494265a715b0e25ab6da1eb04c6a81',R,G+'callable_data_path_write.expected',F0,'B','(набросок) Observed; FArea','data := (правило 18)','07',
 'Текст не готовился. f' + B + 'data' + B + 'Point' + B + 'x := 8 — форма data := в действующий корпус не добавляется (правило 18). Набросок: запись по явному пути от доступной области после решения о данных запуска.'),
(G+'callable_data_shadow.lm3','114a52e8c0892da55afeb4459ca347fa897128b555c44a83e5bd5c40ac126d9d',R,G+'callable_data_shadow.expected',F0,'B','(набросок) Observed; MainArea; FArea','правило 18 + данные sub main','07',
 'Текст не готовился. Point в данных sub main против Point в данных fn (затенение уровней запуска) — подстановка DATA (правило 18); data' + B + 'seen и main' + B + 'data' + B + 'seen — пути к данным. Набросок после решения о данных запуска sub.'),
(G+'callable_data_structure.lm3','4ca280332f7ba1565fb2be681a50dd4bdd6eaf7a25809dc18e4f36fb08a24c2e',R,G+'callable_data_structure.expected',F0,'B','(набросок) Observed; FArea','структура данных callable (правило 18)','07',
 'Текст не готовился. Point(int: x 4) в данных fn, чтение Point' + B + 'x из кода — реестр данных запуска (правило 18). Набросок: FArea с полем-структурой Point после решения о данных запуска.'),
(G+'callable_data_write.lm3','8a3d1cb30fe2e118fc9a7057bb1acaa30f2455038f31aaea20744d0fee02e26d',R,G+'callable_data_write.expected',F0,'B','(набросок) Observed; FArea','правило 18 + путь к данным','07',
 'Текст не готовился. Point' + B + 'x := Point' + B + 'x + 1 в коде fn — запись в структуру данных запуска (правило 18); чтение f' + B + 'data' + B + 'Point' + B + 'x снаружи — правило 23/26. Набросок после решения о данных запуска.'),
(G+'callable_if_write.lm3','9cf515272d14fc95f992a5a87a2d04ade3edfc51f87b016de4ce747364e2cf5b',R,G+'callable_if_write.expected',F1,'A','Observed; FArea; MainArea','','07',
 'Тела управления не callable (автор 2026-11-11): запись v := 5 из тела if меняет переменную метода. if: сохранён как написано. Вызовы: f 1. RUN exit 0, seen 5 = .expected.'),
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
    if len(p) > 8 and p[8] == '07':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '07')
print('batch 07 rows:', n, 'tally:', dict(c))
