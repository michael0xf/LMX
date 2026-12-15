# GATE-LANGUAGE-WORDS — слова языка в таблицах гейта проверки имён (CODER-HELPER-GATE-LANGUAGE-WORDS-20261204-11)

helper, 4 декабря 2026. Собрано четырьмя рабочими агентами (workflow wf_c5e7a0b2-20e) + прогоны проб на Graph кандидата coder-ptrfix01 (coder, расписка build2/controls-runs/coder-20261204-ptrfix01/sig-probes/ и пробы gw_* ниже). Только факты с файлом:строкой; кода в этом файле нет.

## 1. Таблицы ядра (Т1–Т3) и P0 (Т4)

Отчёт helper, 4 декабря 2026. Запись `Name :: DATA` в CODE: что держит чистый граф и как её классифицирует P0 сегодня. Все факты с файлом:строкой; прогоны сделаны на кандидате `coder-ptrfix01` (build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe).

== Граф-запись :: (head, файл:строка) ==

1. P0 не образует Frame для `Name :: DATA`. Прогон `graph_trans-prod.exe -- p0 FILE` на source пробы sig_decl даёт дерево: тело `run` — 4 плоских поля: atom "SelectSignature", atom "::" (один токен: C:/Nyasha_Planet/LMX/selfbuild/src/l2src/p0_scan.lm2:35–37 «The token `::` (Р143, the book #prepared-operands): one token, never `:` then `:`»; s5-копия C:/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/src/l2src/p0_scan.lm2:37), структура DATA из 3 полей и frame head="data\seen" (второе заявление). `::` — не frame-двоеточие, поэтому записи-Frame нет.

2. Чистый граф: блок-Frame `run` держит 4 ин-эджа — слово `SelectSignature` (kind 2), слово `::` (kind 2), группу DATA (kind 4, 3 описания), операторную форму `(:= (data \ seen) 42)`. Печать (lmx_graph_dump_marked, C:/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2:235): `run: SelectSignature :: ((int count) ([]char: text []) (return int)) (:= (data \ seen) 42)`. Калибровка тем же tool: обычный вызов `helper(7)` печатается одним полем `(helper 7)` — значит у `::`-записи поля действительно плоские, отдельного Frame нет.

3. Кто вернулся бы как head в application_parts (C:/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:5666–5697):
   - :5677 — только kind 4 и fn_result = 0;
   - :5680 `name := lmx_graph_name_of(g, value)`; :5681–5686 — именованная запись: head_name = имя записи (как есть, без списков), args = вся запись, return 1;
   - :5687 — анонимная ветка: count == 3 и слово ин-эджа 1 == state\w_apply (интернирован как "()", s5 lmx_graph.lm2:272); :5692–5695 — head_expr = ин-эдж 0, args = ин-эдж 2.
   Для записи `Name :: DATA` ни то, ни другое: слова `SelectSignature` и `::` — kind 2, не kind 4; группа не проходит :5687 (её ин-эдж 1 — не слово `()`). Ни `SelectSignature`, ни `::` head-ом не вернутся; единственный kind-4, покрывающий поля, — сам блок `run`, для него application_parts вернёт head_name = "run". «Голова SelectSignature» в печати — слово-поле (dump_token, kind-2 ветка: s5 lmx_graph.lm2:5360–5365), не голова Frame.

4. Наблюдаемое поведение записи в CODE сегодня (прогон `-- run FILE 1 'Case\run'`): ответ 3, `seen` остаётся 0. Механика по коду кандидата (C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2 — дерево HEAD + hunk1): block_body :9877–9886 — голое слово-поле (kind 2, не return/break/continue/redo) исполняется как значение → lmx_graph_eval_value :11683–11687 → lmx_graph_operand_read :3138, и :3168–3169 `if: value = 0 → return: 3` (имя не найдено). Расщепление подтверждает: голое `SelectSignature` → 3; голое `::` → 3; одна группа DATA без слов → 0 (seen 42; группа пропускается как written group, :9903–9908). Гипотеза C.3 из C:/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/probes/signature/README.md подтверждена по исходу (3), но отказ даёт не preflight-гейт (preflight_add пускает только kind 4), а исполнение слов-полей.

== P0 сегодня (файл:строка, цитата) ==

- Решение: C:/Nyasha_Planet/LMX/selfbuild/src/l2src/p0_parser.lm2:591–594 (комментарий): «The head of the Frame names a CALL, by its spelling (Р134; P0 resolves no names): a control word, a path (a `\` in the head), a SYMBOLIC or COMPOSED head …, or a word of the receivers of the kernel's list and the names of the primitive profile -- ONE list and ONE predicate, the module l2src/lmx_language_words.lm2's (lmx_language_call_word …); the words that declare -- fn, sub, fm -- are not in it … Only a SIMPLE word that is none of these -- a bare name or a whole exact (backquoted) name -- is a DECLARATION of a named Structure. 1 for a call, 0 for a declaration.»
- Тело: p0_parser.lm2:595–603; :600–601 — если голова не simple word → return 1 (call); :602 — иначе `return: c.lmx_language_call_word(...)`.
- Список: C:/Nyasha_Planet/LMX/selfbuild/src/l2src/lmx_language_words.lm2:15–17 `lmx_language_receiver_words`: "if else while for do until finally return break continue redo switch case catch throw throws synchronized call fncall merge table args code data const immutable independent satisfies test post external send receive adopt length typeof cast sizeof enum struct include import predef prototype end L2"; declaring-слова :10–12: "fn sub fm"; предикат :22–67 lmx_language_call_word: receiver_words (:23, :33–42) + имена профиля C + примитивы с установленной ячейкой. В s5-копии (C:/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2:16) список шире: добавлены `copy` и `nil`.
- s5-копии p0_parser НЕТ: grep lm_p0_head_is_call по C:/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/src/l2src/ даёт единственный комментарий lmx_language_words.lm2:2; в s5-дереве есть только p0_scan.lm2. S5-предикат l2_frontend_lower.lm2:6013–6052 `lm_compiler_head_is_call` — другое решение (методы :6026, держатели :6030, C-дверь :6034, пути :6041–6048), списка слов не читает.
- Frame с головой-словом НЕ из списка = объявление именованной Structure, закрываемое `return`: p0_parser.lm2:605–618 `lm_p0_return_closes_declaration`; цитата :605–607: «the Frames a `return` closes besides an fn …: the DECLARATION of a named Structure -- a sub or an fm head, or a colon Frame with a simple new name, no inline tail and a vertical body --; the terminal return is appended to its body and closes it. After a call (lm_p0_head_is_call) the `return` is a field of the enclosing body». Тело: :611–612 sub/fm → 1; :613–614 call → 0; :615–616 inline body → 0; :617 — вертикальное тело с полями. Единственный внешний читатель классификации: :620–637 `lm_p0_trailer_role_accepts_target`, :632–635 — роль RETURN → return_closes_declaration. Других вызовов lm_p0_head_is_call в p0_parser.lm2 нет (grep: определение :595, вызов :613).

== Последствия для P0 (точки чтения списка, что изменится) ==

Список определён один раз на дерево — lmx_language_words.lm2:16; в p0_parser/p0_scan/p0_text/p0_own копий нет (grep "synchronized" — единственное вхождение). Точки чтения:
1. P0 — ОДНА точка: p0_parser.lm2:602 (lmx_language_call_word читает receiver_words на lmx_language_words.lm2:23).
2. Ядро: lmx_graph_receivers_in интернирует declaring + receiver + профиль в state\receivers (selfbuild C:/Nyasha_Planet/LMX/selfbuild/src/l2src/lmx_graph.lm2:150–201; s5 lmx_graph.lm2:149–201); lmx_graph_language_receiver читает state\receivers (selfbuild lmx_graph.lm2:3671–3685; s5 :6075–6089).
3. Читатели language_receiver: selfbuild l2_graph_build.lm2:184, :1570; selfbuild lmx_graph_run.lm2:2480, :3333, :4040 (named-call гейт preflight); кандидат — helper-копия run :7719 `named_call := (head != 0 && lmx_graph_language_word(state, head) = 0 && c.lmx_graph_language_receiver(head) = 0)` с missing-name веткой :7729–7755 (issue 3 на :7742–7744); s5 l2_graph_build.lm2:196, :2271; s5 lmx_graph.lm2:5614 (печать dump_group_place).

Что изменится, если `::` добавить в receiver_words:
- P0: ни один Frame не сменит «объявление» на «вызов». Голова из двух байтов `::` уже сегодня даёт head_is_call = 1 без списка: `:` (байт 58) не word byte (p0_parser.lm2:422–425), lm_p0_split_base :539–566 на i = 0 возвращает 0 (:565–566), head_is_simple_word :583–589 → 0, head_is_call отвечает 1 на :600–601. Добавление меняет только ветку :602, которая для `::` уже не выполняется. Записи с головой-именем (`Name`) список не трогает вовсе.
- Ядро: language_receiver("::") станет 1 → в preflight-гейте (selfbuild run :4040; кандидат :7719) голова `::` перестанет считаться именем пользовательского вызова (named_call = 0), missing-name отказ для записи с головой `::` снимется; в сборщике (selfbuild l2_graph_build :184/:1570, s5 :196/:2271) `::`-запись пойдёт по ветке ресивера, а не detach-объявления; s5 lmx_graph.lm2:5614 изменит признак печати группы.
- На наблюдаемую запись `Name :: DATA` (плоские поля, head — имя блока `run`) список не влияет ни в P0, ни в kernel: голова записи — не `::`. Наблюдаемый ответ 3 дают исполняемые слова-поля (helper-копия run :9877–9886 → :11683–11687 → operand_read :3168–3169); правка только списком слов на них не действует — нужна либо форма-Frame с головой `::`, либо обход слов-полей. Это надо учитывать при «правке через один список слов языка» (steps/witnesses/pointer-regression-gate-20261204/README.md:46–48).

== Команда набора P0 ==

Носитель — интеграционный tool стадии, режим `parser-suite`; точная команда (как в живом прогоне, C:/Nyasha_Planet/LMX/steps/handoff/coder-20261129/coder-tools-20261129/a2_checks.sh:26–28):
`"$TOOL" 0 entry 0 -- parser-suite REPO GRAPH-EXE EXPECTATIONS-JSON NEW-OUT > ps.out 2>&1`
где TOOL = `<стадия>/<TAG>-tool01/lmxtool-tool.exe`, GRAPH-EXE = `<стадия>/<TAG>-graph02/graph_trans-prod.exe` (испытуемый), REPO = корень репозитория.
- Разбор аргументов: C:/Nyasha_Planet/LMX/selfbuild/tools/lmxtool_methods.lm2:1736–1740; реализация parser_suite: C:/Nyasha_Planet/LMX/selfbuild/tools/suite.lm2:1940; строка итога :1978 `PARSER-SUITE %d cases, %d failed`. Сводку читают `grep -a -E '^PARSER-SUITE' ps.out | tail -n 1`.
- Набор живёт в C:/Nyasha_Planet/LMX/tests/parser/current/: expectations.json — сейчас 532 точные записи по 475 файлам (проверено python -I; текст README.en.md от 2 Dec говорит 531/474), плюс ожидающие когорты tests/parser/current/*/pending.json и tests/catch_groups/pending.json; описание — C:/Nyasha_Planet/LMX/tests/parser/README.en.md.
- Парный контроль границ: тот же tool, режим `parser-bounds` (lmxtool_methods.lm2:1741–1745). История counts в steps/current.md (последняя: 715/0, steps/current.md:293).
- Не путать: «238 случаев» — это декларационные контроли, не PARSER-SUITE; их команда `python -I -B dev/pointer_forms/sonnet/controls/run_controls.py TOOL LABEL` (C:/Nyasha_Planet/LMX/build2/controls-runs/coder-20261204-ptrfix01/controls/RESULTS.md:4–6).

## 2. Слова-головы по действующей грамматике

ПОЛНЫЙ СПИСОК СЛОВ-ГОЛОВ ЗАПИСИ В CODE ПО ДЕЙСТВУЮЩЕЙ ГРАММАТИКЕ

Источники (пути от корня C:\Nyasha_Planet\LMX): Г = docs/spec/LMX_grammar.ru.md; С = docs/spec/LMX_semantics.ru.md; L2 = docs/spec/L2_spec_ru.md. Все номера строк — по текущим файлам (прочитаны целиком/по разделам).

ОБЩЕЕ ПРАВИЛО (зонтик для всего списка)
- Г:60 — «`if:`, `int:`, `[]:` и пользовательские головы используют одну форму».
- Г:302 — «Двоеточие допускает обычную, точную или символическую голову».
- Г:1170–1176 (EBNF) — `head ::= { prefix_form } head_base | ...`; `head_base ::= bare_identifier | exact_identifier | foreign_head | symbolic_head | square_form(HEAD) | bounded_structure`: головой может быть любой голый/точный идентификатор, чужая голова `c.`/`py.`, символический токен, квадратная форма или группа. Перечисленные ниже слова — те, у которых документы фиксируют собственный контракт.
- С:634 — «В CODE форма с головой применяет свою разрешённую голову. `S(args)`, `S: args` и её вертикальная форма исполняют `S`».

СЛОВА ПО КАТЕГОРИЯМ

(к) ключевые слова управления
- if | Г:60; С:2067 | «`if` вычисляет условие один раз и исполняет тело при истинном результате».
- else | Г:663; С:2067 | «Непосредственно следующий `else` ... исполняется только при ложном результате».
- while | С:2071; С:875 | «`while` проверяет условие перед каждой итерацией».
- until | Г:719; С:2071 | «Закрывающий `until` задаёт проверку после тела».
- for | С:2065; С:2071 | «Основной `for` содержит инициализацию, условие, шаг и тело».
- match | Г:672–680; С:2069 | «`match` выбирает подходящую ветвь по выраженным шаблонам».
- each | С:2073 | «`each` потребляет элементы контейнера либо явно выбранного итератора».
- yield | С:2073 | «Итератор выдаёт элемент посредством `yield`».
- break | С:2079 | «`break` — Выйти из цикла» (таблица переходов).
- continue | С:2077 | «`continue` — Проверить условие» (таблица переходов).
- redo | С:2078 | «`redo` — Повторить тело без проверки».
- retry | С:2086 | «при ... `redo`, `retry`, диагностическом прекращении» (вид прекращения).
- return | Г:719; С:1417 | «Терминальный `return` ... добавляет возврат ... и закрывает её Frame».
- end (трейлер `end: head`) | Г:706; Г:1109; Г:721 | «`end: head` закрывает открытую структуру с головой `head`»; EBNF `named_trailer ::= "end" ":" closing_head`; «`end:` в обычной позиции тела не является исполняемой командой».
- finally | С:2086 | «`finally` регистрирует очистку в текущей области».
- throw | С:2117 | «`throw: Name(arguments)` вычисляет явную полезную нагрузку и покидает текущую активацию».
- catch | Г:62; С:2119 | «`catch` объединяет DATA и один или несколько именованных обработчиков».
- branch | С:2067 | «Профильный `branch` с именованными ветвями может существовать отдельно».
- default | С:2069 | «`default` является определённым профилем шаблоном» (шаблон match, не универсальный эффект).
- guard | С:2108 | «модульный `guard` не является оператором обработки отказов» — упомянут, ресивером отказов не служит.

(п) ресиверы-модификаторы
- const | С:1072, 1076; С:619 | «`const` защищает привязку кадра или namespace при выполнении».
- immutable | С:1078 | «`immutable` защищает само значение через все его псевдонимы».
- independent | С:1094 | «`independent` при построении значения устанавливает у корня ... `parent = 0`».
- dynamic | Г:327; С:1761 | «`dynamic:` — обычное принимающее объявление P0, а не особая ветвь парсера»; «Метод `dynamic`: разрешение получателя с типом или без него».
- required | С:1932 | «`required` проверяет инициализацию, а не истинность значения».
- test | С:468 | «Имя `test` зарезервировано» (связывает место с проверяющей Structure).

(о) операторные токены, допускающие головную позицию
- `@:`, `@@:`, `@@@:` | Г:889; С:782 | «Головы `@:`, `@@:`, `@@@:` ... один параметризованный механизм обычного метода»; «`@:` принимает объявляемое имя первым полем».
- `[]:` | Г:464; Г:708 | «`[]:` остаётся символической головой объявления».
- `()` | Г:427; Г:466 | «`(): value` имеет отдельную голову `()`, как `[]:`».
- `::` | Г:62; Г:852 | «`::` — один токен ... объявляет левое имя и принимает одно правое DATA-описание»; при этом Г:717: «сам не открывает colon-Frame и не вводит особой цели `end:`» — операнд выражения, не colon-голова.
- точные имена операторов `` `+` `` | Г:850 | «Метод вызывается по опубликованному точному ключу, например `` `+`(a, b) ``».
- путь/индекс в голове `type[n]: args`, `[5]type: args` | Г:895 | «`type[5]: args` вызывает выбранную по индексу цель ... `[5]type: args` начинает типизированное объявление».
- чужие головы `c.*`, `py.*` | Г:921–925; Г:1178 | EBNF: `foreign_head ::= ("c." | "py.") compact_foreign_tail`.
- группа как голова `(Model):` | Г:66; Г:893 | «общая грамматика голов допускает записанную ограниченную группу ... как голову перед `:`».
- отказ на операцию в TYPE-голове | Г:1542 | «`[*1:0]int: a` даёт синтаксический отказ на операции в TYPE» — квадратные операции головой объявления не бывают.

(с) системные ресиверы
- import | Г:46; С:2618 | «`import` принимает один или несколько источников и всегда потребляет их как стандартные аргументы CODE».
- copy | Г:46; С:2492 | «`copy` принимает один структурный источник».
- merge | Г:46; С:2492 | «`merge` не менее двух» источников.
- call | Г:325; С:1210–1213 | таблица форм `call(@C)`, `call(@A @C)`, `C()`, `C(args)`.
- satisfies | Г:1463; С:444 | «Текущее написание метода допуска — `satisfies`»; `satisfies(aVar, bVar, Consumer)`.
- linear | Г:883; С:929 | «`linear` — обычный метод над общим написанным графом выражения».
- fuse | Г:1567 | «`fuse(expression)` — обычный RAW-метод».
- post | С:2792 | «`post` — обычный метод описания обмена через существующий Message-транспорт».
- endturn (sys\endturn) | С:187; С:2095 | «`sys\endturn()` — системный выход к штатной границе текущего такта».
- группа `sys\` | С:187 | «sys\check, sys\checkL3, sys\translate, sys\compile, ..., sys\assert, sys\indexof, sys\changeParent, sys\name, sys\priority, sys\eval» — «Имена её членов не становятся глобальными зарезервированными словами».
- installPython, openPython | Г:923 | «Установка и открытие — обычные методы LMX `installPython` и `openPython`».
- flush | С:2051 | «Удаляются ... запланированный метод `flush()`» — снят, в текущей норме ресивера нет.

(т) головы TYPE/объявления
- `int:` и прочие примитивы (`char`, `size_t`, ...) | Г:60; Г:929; С:694 | «Типовые головы `int`, `char`, `size_t` и другие не требуют `c.`»; «Двухполевое `int: x 5` объявляет место».
- `@T:` (`@Model: p`, `@int: left`) | Г:308; С:696 | «Требование к типу ... целиком стоит перед двоеточием: `@Model: p` и `@int: left`».
- `@:` (void-указатель) | Г:891; С:782 | «В `@: ptr @myModel` голова `@` объявляет void-указатель».
- `[]T:` (`[]Model: arr`, `[]int: values`, с именем и без) | Г:308; С:696 | «`[]Model: arr` и `[]int: values` — объявления типизированных массивов».
- размерные `[n]T:`, `[extent]T`, `[][3]int`, `[2][5]int` | Г:464; Г:897; Г:1733–1737 | «`[extent]T` — ось с явно заданным размером».
- счётчики `[](N)T`, `@(N)T` | Г:1670–1673 | «`[](N)T` задаёт то же полное требование, что N последовательных префиксов `[]`».
- `nil: T` | С:694 | «Отсутствие значения записывается как значение этого отдельного типа: `nil: T`».
- `return:` в DATA (описание результата) | С:1417 | «Результат вызова описывает поле `return` данных ... `return: int`».
- `throws:` (описание отказов) | С:2108 | см. девятый кандидат ниже.

Снятые слова, не являющиеся головами (для проверки таблиц): С:1308 — «Сняты ... особый смысл имени `data` ...; встроенные `fncall` и `sub`; исполняемая форма `fn`».

ДЕВЯТЬ КАНДИДАТОВ

1. `::` — операнд выражения, объявляющий именованную сигнатуру; не colon-голова и не цель `end:`. Г:62 «`name :: data` использует обычный операнд выражения `::` для объявления сигнатуры»; Г:852 «`::` — один токен, распознаваемый раньше `:`»; Г:717 «Операнд выражения в `SignatureName :: DataTemplate` сам не открывает colon-Frame и не вводит особой цели `end:`»; С:1313 «Объявление именованной сигнатуры: `name :: data`»; С:619 «`::` объявляет сигнатуру».

2. `dynamic` — метод-модификатор: принимающее объявление и разрешение получателя с типом или без. Г:327 «`dynamic:` — обычное принимающее объявление P0, а не особая ветвь парсера»; С:1761 «Метод `dynamic`: разрешение получателя с типом или без него»; С:619 «`const` и `dynamic` применяют модификаторы».

3. `L1` — генерируемая промежуточная стадия перед C99; написанное слово `L1` профиль не выбирает, разрешается как обычное имя. С:74 «L1 — генерируемая промежуточная стадия перед C99 ... Написания `L1` и `L3` сами по себе профиль не выбирают и остаются обычными именами»; Г:931 «Слова `L1` и `L3` профиль не выбирают и разрешаются как обычные имена».

4. `L3` — уровень языка с действующим профилем `.lm3`; написанное слово `L3` профиль не выбирает, обычное имя. С:74 «Действующие исходные профили — `.lm2` для L2 и `.lm3` для L3 ... Написания `L1` и `L3` сами по себе профиль не выбирают»; Г:931 «Слова `L1` и `L3` профиль не выбирают и разрешаются как обычные имена».

5. `node` — зарезервированная лексическая операция (контекст выбранной цели), не синоним DATA-получателя. Г:131 «Смысл зарезервированного контекста принадлежит голому имени `node`»; Г:899 «Зарезервированное `node` лексическое и остаётся неизменным во вложенных телах»; С:1308 «`node` остаётся зарезервированной операцией»; С:1265 «`node` остаётся лексическим контекстом выбранной цели»; С:1303 «`node` по-прежнему начинается выше выбранного метода».

6. `index` — в грамматике ключевого слова-головы нет: `index` — (а) имя грамматического контекста индексного суффикса (Г:1272–1296 `index_access_suffix`, `square_body(INDEX)`, `index_body`); (б) имя-заполнитель в пути `struct\[index]field` (Г:899 «`struct\[index]field` значение выражения `index` типа `size_t` выбирает одноимённое поле по номеру»; С:344, С:813); (в) обычный прямой метод последовательностей: С:2475 «Новые прямые методы — `range`, `slice`, ..., `index`, `count`, ...», контракт С:3452 «`index` — Maybe первого индекса int, none при отсутствии».

7. `apply` — обычное имя метода (исполняемый дочерний элемент, универсальный API вызова), не зарезервированное слово. С:3142 «исполняемый дочерний элемент `apply`; её можно вызвать как `PlusOne\apply(1)`»; С:3292 «`apply` и универсальный API коллекций и контейнеров передают результат указателем»; С:3389 «`apply` — произвольный вектор записей фактических аргументов; запись результата».

8. `throws` — голова объявления: перечисляет имена восстанавливаемых выходов выражения; публикуется по пути `target\throws`. С:2108 «`throws` перечисляет имена возможных восстанавливаемых выходов выражения, а не типы исключений»; С:2111 «`throws: copy(@SharedFailures)` ... обычная композиция потока полей»; С:2115 «Выбранная операция публикует ... описание восстановимых отказов по пути `target\throws`».

9. `os` — в Г (docs/spec/LMX_grammar.ru.md) и С (docs/spec/LMX_semantics.ru.md) слово `os` НЕ упоминается ни разу (проверено поиском по границе слова, 0 совпадений в обоих файлах). Его роль определена в L2:1063 «`os` выбирает ветвь целевой платформы», L2:1069 «Существующий ресивер `os` выбирает ветвь для целевой платформы до семантической обработки её содержимого; новый оператор не нужен», L2:1058 «`include` и `os` выбирают явно заданные зависимости и платформенную ветвь». Дополнительное каталожное упоминание: docs/spec/OPERATION_FORMS.md:197 («`L1/L2/L3`, `include`, `predef`, `os`, `cast`, `c.sizeof`, `c.name`, `synchronized` — конкретные DATA/TYPE/NAME/BODY-роли и границы профилей»).

Примечание о полноте: перечислены все слова, которым грамматика/семантика приписывают собственный контракт в позиции головы. Кроме них головой может стать любой идентификатор по общему правилу Г:1170–1176 (пользовательские методы, точные имена, пути) — их множество не фиксировано и в служебные таблицы как отдельные слова не сводится.

## 3. Форма Name :: DATA в графе и классификация P0; последствия для P0; команда набора

Гейт: dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:7719 — `named_call := (cast: (int) (head != 0 && lmx_graph_language_word(state, head) = 0 && c.lmx_graph_language_receiver(head) = 0))`; вторая его проверка (тело) на той же ветке: :7729 — `... && c.lmx_graph_declaration_receiver(head) = 0 && ...`.

======================================================================
Т1 ЯЗЫК-СЛОВА lmx_graph_language_word (слово = значение, файл:строка)
======================================================================
Определение: dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:14439–14451 (`fn: lmx_graph_language_word (c.LmxGraphState@: state; char@: word) int`, комментарий :14388 «A word of the language: the state's words, none of which names a place»). Возвращает 1 при совпадении указателя с одним из канонических intern-адресов state\w_*; перечислены по строкам тела:
- :14442 (13 слов): state\w_int = "int" (присваивание lmx_graph.lm2:219), w_plus = "+" (:220), w_minus = "-" (:221), w_star = "*" (:222), w_slash = "/" (:223), w_percent = "%" (:224), w_at = "@" (:225), w_deref = "\\" в исходнике = один байт "\" (:226), w_fn = "fn" (:227), w_sub = "sub" (:228), w_assign = ":=" (:229), w_return = "return" (:230), w_call = "call" (:231)
- :14444 (14 слов): w_eq = "=" (:235), w_ne = "!=" (:236), w_lt = "<" (:237), w_le = "<=" (:238), w_gt = ">" (:239), w_ge = ">=" (:240), w_and = "&&" (:241), w_or = "||" (:242), w_not = "!" (:243), w_if = "if" (:244), w_else = "else" (:245), w_while = "while" (:246), w_for = "for" (:247), w_break = "break" (:248)
- :14446 (10 слов): w_continue = "continue" (:249), w_redo = "redo" (:250), w_until = "until" (:251), w_finally = "finally" (:252), w_merge = "merge" (:253), w_copy = "copy" (:254), w_include = "include" (:256), w_predef = "predef" (:257), w_fm = "fm" (:264), w_typeof = "typeof" (:266)
- :14448 (5 слов): w_apply = "()" (:272), w_index = "[]" (:271), w_length = "length" (:273), w_fncall = "fncall" (:278), w_node = "node" (:292)
Итого 42 слова; иначе return: 0 (:14450). Присваивания — lmx_graph_intern_in в создании state: dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:219–296.
Intern-ся, но В ЭТУ таблицу не входят (факт присваиваний там же): w_data = "data" (:234), w_args = "args" (:261), w_code = "code" (:262), w_name = "name" (:263), w_send = "send" (:282), w_l2 = "L2" (:287), w_nil = "nil" (:296).
Примечание по строкам задания: диапазон helper\s5 lmx_graph_run.lm2:14484–14496 — это ветка DECLARATION-записи внутри fn lmx_graph_literal_field (определение :14457), сама функция lmx_graph_language_word определена в :14439–14451; lmx_graph_literal_field сравнивает головы с state\w_int (:14498) и state\w_at (:14507).

======================================================================
Т2 receivers/declaring (дословные строки, файл:строка)
======================================================================
Читчик: dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6075–6089 `fn: lmx_graph_language_receiver (char@: word) int`; комментарий :6071–6074. Тело: cells := c.lmx_primitive_profile_cells (:6079); first := state\receivers_count - c.lmx_primitive_profile_count (:6082); условие совпадения: state\receivers[i] = word && (i < first || cells[i - first] != 0) → 1 (:6083–6086); иначе 0 (:6088).

Источник списка — lmx_graph_receivers_in, dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:149–201: declaring := c.lmx_language_declaring_words() (:150), words := c.lmx_language_receiver_words() (:151), c_names/primitive_names/primitive_count (:152–154); intern по порядку: declaring + receiver words (:167, через lmx_graph_words_intern :131–147), затем по одному слоту на каждую строку профиля с НЕпустым c_names (:170–182), затем по слоту на каждую строку primitive_names безусловно (:183–197); state\receivers := list (:198), state\receivers_count := count (:199); вызов при создании state — :309.

Дословные строки (копия dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2):
- :11 (fn lmx_language_declaring_words, :10–12): return: "fn sub fm"
- :16 (fn lmx_language_receiver_words, :15–17): return: "if else while for do until finally return break continue redo switch case catch throw throws synchronized call fncall merge copy table args code data const immutable independent satisfies test post external send receive adopt length typeof cast sizeof enum struct include import predef prototype end nil L2"  — 48 слов, включая copy и nil.
Цитата кодера совпадает с :16 дословно.

Расхождение копий (факт): вторая отслеживаемая копия selfbuild/src/l2src/lmx_language_words.lm2 — :11 дословно та же ("fn sub fm"), но :16 на HEAD: return: "if else while for do until finally return break continue redo switch case catch throw throws synchronized call fncall merge table args code data const immutable independent satisfies test post external send receive adopt length typeof cast sizeof enum struct include import predef prototype end L2" — 46 слов, БЕЗ "copy" и "nil"; в остальном строки совпадают слово в слово.

Первый-механизм (primitive profile):
- Авторская таблица: selfbuild/src/l2src/primitive.lm2 — `name: \`primitive.description\`` (:14), колонки с `(categoryFlag: cell)` (:15), 35 строк (:17–51): None cell 0 (:17), void cell 0 (:18); cell 1 у 33 строк: char (:19), schar (:20), short (:21), int (:22), long (:23), llong (:24), float (:25), double (:26), flong (:27), signed (:28), uchar (:29), ushort (:30), unsigned (:31), uint (:32), ulong (:33), ullong (:34), size_t (:35), Boolean (:36), bool (:37), _Bool (:38), u8 (:39), uint8 (:40), u16 (:41), u32 (:42), u64 (:43), i8 (:44), int8 (:45), i16 (:46), i32 (:47), i64 (:48), f32 (:49), f64 (:50), FILE (:51).
- Сгенерированная таблица: build2/opus-lw/stage-pf07o/src/l2src/lmx_primitive_profile.lm1:1–5 (stage принятого s5-билда pf07o от 2 Dec): lmx_primitive_profile_count 35U (:2); names — 35 имён, ровно строки таблицы (:3); cells — "\000\000" + 33 × "\001" (:4), т.е. 0 у None и void, 1 у остальных; c_names — 35 записей, 25 непустых (c.char, c.short, c.int, c.long, c.float, c.double, c.signed, c.unsigned, c.size_t, c.int8_t×3, c._Bool×2, c.uint8_t×2, c.uint16_t, c.uint32_t, c.uint64_t, c.int16_t, c.int32_t, c.int64_t, c.float, c.double, c.FILE) (:5). Идентичная копия: build2/check-coverage-build/src/l2src/lmx_primitive_profile.lm1:1–5.
- Генератор: dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2 — flags[row] := payload_eq(text, "1") из колонки cell (:1733), emit строк names/cells/c_names (:1759, :1765); поиск исходной таблицы — dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2:1194 `lm_compiler_table_find("primitive.description")`.
- Какие receivers считаются ресиверами-объявлениями примитивов: в lmx_graph_language_receiver строки i >= first (суффикс из 35 имён профиля) — только при cells[i-first] != 0 (:6084), т.е. все 33 имени с cell=1; None и void (cell=0) — нет. Строки i < first (3 declaring + 48 receiver-слов + 25 C-имён; 3+48+25+35 = 111 слотов, first = 76 — арифметика по :167–199 и цитированным строкам) дают 1 безусловно.

======================================================================
Т3 lmx_graph_declaration_receiver (классы)
======================================================================
Определение: dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:3952–3969; комментарий :3950–3951 («Local families of declaring contracts, not receiver opcodes: primitive/C type, reference, qualification, Array»).
- 3 — модификаторы-список слов (:3956–3957): head = lmx_graph_intern("const",5) || "immutable"(9) || "independent"(11) || "private"(7) || "required"(8) → 3. (Пять слов: const, immutable, independent, private, required.)
- 2 — голый @ (:3958–3961): head[0] = 64; цикл while head[i] = 64 накапливает i; return (head[i] = 0) * 2 — т.е. только строка целиком из символов "@" ("@", "@@", …) даёт 2; "@int" сюда не попадает и идёт дальше.
- 4 — голые [] (:3962–3965): head[0] = 91; цикл по парам байтов 91,93 ("[]"); return (i != 0 && head[i] = 0) * 4 — одна или несколько пар "[]" и ничего после.
- 1 — c. (:3966–3967): head[0] = 99 && head[1] = 46 && head[2] != 0.
- иначе — return: lmx_graph_primitive_receiver(head) (:3968).

lmx_graph_primitive_receiver: dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:1153–1177 (комментарий :1151–1152 «A primitive declaring receiver of the active source profile… The generated cell flags distinguish None/void from places; no machine-backend whitelist or runtime table parser is involved»). Тело: cells := c.lmx_primitive_profile_cells (:1155), count := c.lmx_primitive_profile_count (:1156); guards state/word/count > receivers_count → 0 (:1159–1160); first := receivers_count - count (:1161); совпадение с именем профиля в суффиксе → return (cells[i] != 0) (:1162–1165) — т.е. None/void дают 0; иначе если word[0] != 99 || word[1] != 46 (не "c.") → 0 (:1169–1170); иначе скан строк 0..first-1, совпадение → 1 (:1171–1175; комментарий :1167–1168 «Only C type spellings projected from the source table are proved types»); конец — 0 (:1176).

======================================================================
Т4 P0 head_is_call
======================================================================
selfbuild/src/l2src/p0_parser.lm2:595–603 `fn: lm_p0_head_is_call (const: (c.LmP0Node@: target)) int`; комментарий решения :591–594 (Р134; Р152 п. 4).
- не Frame → 0 (:597–598);
- head_size := длина головы (:599);
- lm_p0_head_is_simple_word(head) = 0 → 1, вызов (:600–601): путь, символическая/составная голова (`@`, `@@`, `[]`, `()`, `@[]`, `int[]`, `Model@` — наличие `@`, `[`, `]`, `(`, `)`; голова с типовым суффиксом — declaring receiver по Р152 п. 4) — всё это вызов;
- иначе (простое слово) → c.lmx_language_call_word(байты головы, head_size) (:602): 1 — вызов, 0 — ОБЪЯВЛЕНИЕ именованной Structure (комментарий :594: «Only a SIMPLE word that is none of these — a bare name or a whole exact (backquoted) name — is a DECLARATION of a named Structure»).
Простое слово: lm_p0_head_is_simple_word, selfbuild/src/l2src/p0_parser.lm2:583–589 — lm_p0_head_split даёт count = 0 (без суффиксов) и kind = 1 или 3 (голое имя либо точное в обратных кавычках).
Используемый список — lmx_language_call_word, dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2:22–67 (копия selfbuild/src/l2src/lmx_language_words.lm2:22–67); три скана: (1) слова lmx_language_receiver_words (:33–42) → 1; (2) c_names профиля — любое непустое C-имя → 1 (:43–53); (3) имена профиля только при cells[row] != 0 (:54–65); иначе 0 (:66). Слова-объявляющие fn, sub, fm в список не входят (комментарий :19–21, шапка :1–2: «P0 (lm_p0_head_is_call) asks lmx_language_call_word; the kernel (lmx_graph_receivers_in) interns lmx_language_declaring_words, lmx_language_receiver_words and the primitive profile»).
S5-копии: в dev/pointer_forms/sonnet/s5/src/l2src/ файла p0_parser.lm2 нет; p0_scan.lm2 не содержит head_is_call/head_is_simple_word (grep пуст); единственное упоминание lm_p0_head_is_call в s5-копиях — комментарий lmx_language_words.lm2:2. В dev/pointer_forms/helper/s5/src/l2src/ только lmx_graph_run.lm2 и lmx_graph_copy_owned.lm2.

## 4. Прогоны проб (фактические ответы кандидата)

ПРОГОН ПРОБ GATE-WORDS на графе кандидата coder-ptrfix01 (C:/Nyasha_Planet/LMX/build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe), команда «"$G" 0 entry 0 -- run <файл> 1 'Case\run'» из каталога проб, 4 декабря 2026.

Таблица результатов:

| файл | голова | фактический ответ (строка из stdout) |
| --- | --- | --- |
| gw_sig_decl.lm3 | sig (`SelectSignature :: (int: count; []char: text; return: int)`) | graph: run answered 3 |
| gw_dynamic.lm3 | dynamic | graph: run answered 3 |
| gw_L1.lm3 | L1 | graph: run answered 3 |
| gw_L3.lm3 | L3 | graph: run answered 3 |
| gw_node.lm3 | node | graph: build answered 2 |
| gw_index.lm3 | index | graph: run answered 3 |
| gw_apply.lm3 | apply | graph: run answered 3 |
| gw_throws.lm3 | throws | graph: run answered 3 |
| gw_os.lm3 | os | graph: run answered 3 |

Наблюдения (факты, без подбора ожиданий):
1. Parse errors нет ни в одном файле; инструмент запускается и сам выходит с кодом 0.
2. gw_node — единственная проба, не дошедшая до run: полный stdout+stderr — четыре строки («FAIL [exit] the launch's exit code is the expected one: R0's exit letter, or its success»; «l2_eternal_driver: exit 2, expected 0»; «l2_eternal_driver: 1 failed of 42»; «graph: build answered 2»), блока графа и текстового диагноза нет.
3. Остальные восемь строят граф и отвечают на run буквой 3; сопроводительные строки у всех одинаковые: «GRAPH-AFTER-END», «FAIL [exit] …», «l2_eternal_driver: exit 3, expected 0», «l2_eternal_driver: 1 failed of 42», «graph: run answered 3».
4. gw_dynamic — основная форма: граф хранит запись как написано, `run: (dynamic probe 7) (:= (data \ seen) 42)`; замена на probe2 не понадобилась, ответ дан на саму запись dynamic:.
5. У проб L1/L3/node/index/apply/throws/os граф-after печатает головы как написанные (`L1: probe 7`, `L3: probe 7`, `index: probe 7`, `apply: probe 7`, `throws: probe`, `os: probe 7`) — пробы проверяют именно запись с головой-словом.
6. gw_sig_decl.lm3 — точная копия probes/signature/sig_decl.lm3; ответ совпал с конвенцией README той пробы (3 = гейт preflight поймал голову; 0/успех ожидался бы при прохождении).

Файлы созданы только здесь: C:\Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/probes/gate-words/ (gw_sig_decl.lm3, gw_dynamic.lm3, gw_L1.lm3, gw_L3.lm3, gw_node.lm3, gw_index.lm3, gw_apply.lm3, gw_throws.lm3, gw_os.lm3). Больше ничего не менял.



## 5. Synthesis: the list proposal (the base of the fix-gate-words patch)

One point of truth: the receiver line of lmx_language_words.lm2 (the sonnet s5 copy :16): the kernel reads it (lmx_graph_receivers_in, graph:149-201, interned into state\receivers for lmx_graph_language_receiver graph:6075-6089) and P0 reads it (lmx_language_call_word, lmx_language_words.lm2:22-67 -- the same module, the same list). Adding there is the ONE list and ONE predicate (decision K3).

Words to add to receiver (justifications):
- `::` -- grammar:852 (one token, declares the left name and takes one right DATA description); semantics:619 (it declares the signature), :623 (it studies the frame-variable requirements without running the initializers), :632 (keeps its own contract -- a system receiver, not a user name). Probe gw_sig_decl: run-3 (the gate caught the head).
- `dynamic` -- semantics:645 (the modifiers dynamic, required, const, immutable and independent apply their contracts), :631 (dynamic keeps its own contract) -- a modifier receiver; the author: a modifier receiver in the data role consumes the arguments always and is never counted a call. Probe gw_dynamic: run-3. NOTE: lmx_graph_declaration_receiver (graph:3956) lists const/immutable/independent/private/required -- dynamic is ABSENT there; that is a second point, your decision (not in the patch: nothing more).

Words NOT added (facts):
- `throws` -- already in the receiver list (:16, throw throws synchronized); its run-3 is born outside the named_call gate (named_call = 0 for it) -- layer UNKNOWN, needs its own pass.
- `node` -- already in language_word (T1, w_node = "node", graph:292); its build-2 is another layer.
- `L1`, `L3`, `index`, `apply`, `os` -- absent from the three tables and not named as CODE heads in the current grammar (search scope: the whole grammar + semantics #data-code-roles/#call-receivers) -- norm not found; the probes fixed run-3, the decision is yours.

P0 consequences of the addition: the list is read by lmx_language_call_word (lmx_language_words.lm2:22-67, the same module) -- heads EQUAL to the words `::` or `dynamic` (simple words, lm_p0_head_is_simple_word) become calls instead of a declaration of a named Structure (p0_parser.lm2:591-603). The records `Name` `::` DATA do not change: their head is the bare Name, the operator stands inside the record (the probes: the graph keeps the record as written, head = SelectSignature). Only records whose head EQUALS the word change their classification. The check: parser-suite on the corpus of 700 files / 532 cases (the command in section 3) + the byte comparison p0_same.py.

THE PATCH: dev/pointer_forms/helper/p2911/fix-gate-words/gate-words.patch -- one file (the sonnet s5 lmx_language_words.lm2 :16), the words `::` and `dynamic` at the start of the receiver line; git apply --check on HEAD 2d87cbde7 -- clean; l2_check of the module rc 0; check_dedent 0. The expected result on the candidate after the build: the three signature probes -- ok (seen 42 / 7 / 42); gw_dynamic -- ok; gw_L1/L3/index/apply/os/throws -- unchanged (their layer is not the gate).
