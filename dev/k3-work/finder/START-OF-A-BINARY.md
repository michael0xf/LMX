# Старт бинарника: как граф попадает в память

Запрос fable_pc. Только чтение; без оценок. Фразы дословно, с файлом и строкой.

**Ответ на вопрос одной строкой:** да, одно слово автора выбирает форму: 20.12 — «надо написать тулзу которая _принимает готовый LMX граф_ … и создает LMX код который уже строит точную копию исходного графа» (`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:40`). Это LMX-код, строящий граф, а не таблицы DATA с одним методом поверх них. Прямого отказа от таблиц, однако, нет; и «команды-операторы по одной на ячейку» автор тоже не запрещал (в его словах 20.12 — «печатают Си команды для создания такого графа»).

## A. Слова автора

Индексы: `dev/k3-work/finder/AUTHOR-WORDS.md:13` (toLmx ↔ fromLmx), `:90`, `:194`, `:277`, `:282`.

**16.12, `LMX_blog/2026-12-16-graph-is-data-not-code.md`** (весь текст):
- Строка 9: «обратите врнимание что вот этой хренью страдать ни в коем случае нельзя. Я очень ясно описал архитектуру. Она банальна как три байта. Кто придумал этот бред это настоящий вредитель НЕ ПОВТОРЯЙТЕ НИЧЕГО ПОДОБНОГО» — речь о прежней цепочке, которая печатала код, строивший граф «узел за узлом» (строки 5–7, описание агентов).
- Строка 13: «теоретически это уровень сложности Turbo Pascal который собирался мгновенно 50 лет назад»
- Строка 15: «какие-то структуры {type value} и почта -- ну нифига себе сложность на час сборки»
- Цифры «3 210 строк», «99 МБ», «311 тысяч строк», «337 тысяч» — описание агентов, не слова автора. Числа «300 000» и «секунды» как слова автора в файле не встречаются; заголовок файла («перевод ядра — секунды») — текст агентов.

**20.12, `LMX_blog/2026-12-20-kernel-graph-built-by-commands.md`:**
- Строка 6: «Смотри, копию графа вы не делаете, НО ЧЕМ ЯВЛЯЕТСЯ ГРАФ L3 THREAD ? ОН ЖЕ ЛЕЖИТ В ПАМЯТИ? Следовательно при создании кроссплатформенного генерируемого Си-отпечатка ядра вы имеете полное право написать методы которые печатают Си команды для создавния такого графа в памяти без парсинга LMX.» … «Главное чтобы такой граф был единственным в соответствующем L3 Thread _и потом печатался toLmx для полной самосборки из fromLmx_, при дальнейших же запусках на новой платформе этот бинарник поднимается и строит командами себе тот самый граф _который в любой момент пишется toLmx и подменяется fromLmx_»
- Строка 12: «ну разумеется! Фактически тулза это просто аналог компилятора для данных а не только для методов.»
- Строка 16: «… ее применение естественно ограничивается кроссплатформенной базы ядра (и далее кто хочет может ее использовать, это язык который предоставляет инструменты, но вы поддерживаете все инструменты ядра)»
- Строка 22: «Применяется ограниченно, в ядре только длязапуска самого бинарника ядра -- ровно для той части ядра которая требуется как Си-отпечаток для переноса на другие платформы и последующей самодосборки. И надо отдельно указать что граф такой в памятии ничем не отличается от графа который пришел от fromLmx»
- Строка 28: «Этот отпечаток не хранится нигде и не генерируется каким-то особым инструментом!!! Это тупо тот же самый генерированный L2->L1->Си который просто перенесли между пл[атформами]»
- Строка 40: «надо написать тулзу которая _принимает готовый LMX граф_!!!который таким образом может быть взят и из исходников через fromLmx!!! и создает LMX код который уже строит точную копию исходного графа -- всё»
- Строка 34: «Я не вводил ограничение на число генерируемых Си функций из метода LMX»
- Строка 6 (окончание, `…-kernel-graph-built-by-commands.md:6`): «Смотри, копию графа вы не делаете» — пересказ агентов в начале (в строке 6 это цитата).

**21.12, `LMX_blog/2026-12-21-imprint-carries-the-minimal-part.md`** (строки 3–9): «По вопросу какая часть -- _минимально необходимая для развертывания на новой платформе_, мое интуитивное мнение что это та же самая част которая необходима для старта бинарника» (подтверждено; это дословно в строке 5–7). Ссылка на 20.12 в строке 10 — «ровно для той части ядра которая требуется как Си-отпечаток …».

**23.12, `LMX_blog/2026-12-23-one-clean-graph-no-start-part.md`** (весь текст, строки 5–31):
- Строка 8: «на какие методы о глядт и куда собирает????? Есть только чистый граф!!!!!!!!!!!!»
- Строка 12: «ЧТО ТАКОЕ СТАРТОВАЯ ЧАСТЬ????!!!!!  Есть только чистый граф в памяти!!!!!!!!!1 НИКАКИХ ТЕНЕВЫХ И СТАРТОВЫХ ЧАСТЕЙ!!!!!!!!!!!!!!!!!»
- Строка 18: «КАКОЕ ТУЛЗА ИМЕЕТ ОТНОШЕНИЕ К РАНТАЙМУ И ПОЛЗОВАТЕЛЬСКОМУ КОДУ??????????????????????????????????????»
- Строка 24: «Если речь про тулзу которая генерирует компилируемый LMX который генерирует граф в памяти из исходного LMX _для старта приложения_ то вы должны аккуратно использоват эту тулзу и сделать ее в общем виде -- чтобы он просто повторяла граф. И не использовать эту тулзу в остальных общих случаях»
- Строка 30: «В памяти должна почявит копия тогографа которй был поставлен в тулзу -- откуда там могут быть какие-то пропуски???»

**18.12, `LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md`:**
- Строка 11: «ЗАЧЕМ ВАМ ТАБЛИЦА ИМЕН В RUNTIME NATIVE????? ЧТО ВЫ БУДЕТЕ С НЕЙ ДЕЛАТЬ ЕСЛИ ОНА БУДЕТ У КАЖДОГО THREAD СВОЯ? ТАБЛИЦА ИМЕН ИСПОЛЬЗУЕТСЯ ТОЛЬКО В fromLmx toLmx, А ЭТО ДЕЛАЮТ СИСТЕМНЫЕ УТИЛИТЫ КОТОРЫЕ САМИ В СВОИХ L3 THREAD (парсер, построитель графа, транслятор…) …»
- «name для откомпилированного актора не нужно и даже противопоказано» — такой фразы в файле не найдено. Ближайшее — строка 17: «заведите одну единственную таблицу address->name в своем Thread и ВСЕ!»

**20.12, `LMX_blog/2026-12-20-base-and-superstructure.md:6`**: «разумеется, статическая копия графа это и есть сам LMX который нао чем-то из ядра развернуть; форматирование при fromLmx toLmx не сохраняется по дефолту» (подтверждено; `статическая копия` — здесь именно слова автора).

**Про «до первого чтения»** — `2026-12-20-base-and-superstructure.md:3`: «вопрос о том, в каком виде хранится граф программы до первого чтения» — это пересказ агента перед цитатой; прямой фразы автора «графа до первого чтения быть не может» в файле не найдено.

**Время старта, парсер, «однопроходн», «быстро», «секунд»**: в `LMX_blog/` слов автора о времени старта нет. «Однопроходн» — `2026-12-16-elementary-structures-one-pass-reader.md:14` и `2026-12-16-one-pass-rulings.md` (касается видимости имён, не времени). «Секунд» как слово автора — только в 16.12 (см. выше, без цифр 300 000).

## B. Книга

`html/introduction.en.md:25` — «In LMX it supports **persistence**: the current state can be saved and later restored. Converting that state to a record for storage is called **serialization**; LMX can write it back into source files.»
`html/introduction.en.md:27` — «Porting LMX to a new platform uses a compact, automatically generated C99 snapshot of the core: it is compiled on the target system and then prepares the remaining environment itself.»

`html/LMX_semantics.en.md`:
- `:2833` (15.3.3) «Saving the current graph with `sys.toLmx`»; `:2835` — «`sys.toLmx(@S)` receives a reference to the named Structure S and writes its current clean graph. For an L3 Thread it also saves that Thread arena's tables, including call tables and native descriptors.»
- `:2839` — «Names are written so that `sys.fromLmx` restores their exact bytes.» и «The graph holds interned name bytes; an earlier spelling can be recovered only from retained source text.»
- `:2846–2848` (15.3.4) — «`sys.fromLmx(text)` constructs a pure graph from LMX text. Ordinary source files, in-memory Message text and `toLmx` output use the same grammar rules.»
- `:2850` — «The result is an ordinary value: it can immediately be inspected, composed, edited and interpreted. Edits apply directly to the existing graph.»
- `:2243` — «A system method can obtain a name from a known value address through the common value-address-to-name table.» Продолжение — «Compilation adds the grap[h …]» (строка обрезана при выводе).
- `:260` — «The value-address-to-name table stores graph field names.»
- `:3411` (startup) — «At startup, the root becomes an L3 Thread under the existing supervising object, the parent stub, and runs from its beginning as CODE.»
- `:3776` (таблица) — «`sys.toLmx`, `sys.fromLmx` | Serialize current graph state and parse LMX.»
- Таблица имён для скомпилированной программы в книге — не найдена. Проверено `address → name` и `name table` по LMX_semantics.en.md.

## C. Код

- `lmx-dev/kernel-3/kernel/graph_tool.lm2` (2466 строк). Заголовок (строки 3–8): «The tool of the author (20 December 2026): it takes a graph that stands in an arena and writes the source of one class, the code that builds an exact copy of the graph where that code runs, without a parsing; kernel/graph_put.lm2 names the commands that code calls.» Далее: команды идут в порядке обхода графа; каждый объект нумеруется по порядку создания; тип не копируется, код интернирует его заново; класс делится на методы по границе, заданной вызывающим.
- Точка входа — метод `GraphTool\arena_structure_name_bound_out_refused` (`graph_tool.lm2:1804–1828`): принимает `arena`, `structure` (корень графа), `name`, `bound`, `out`, `refused`; пишет исходник класса с именем `name` в `out`; возвращает `0` при записи, ненулевой код отказа иначе.
- Внутренний метод `state` (`graph_tool.lm2:1715`): цикл `fill`, в котором команды `GraphPut\put_number\enter` пишутся в тело.
- Acceptance: одна строка с этим инструментом — `tools/lmx_dev/acceptance_cases.tsv:268`: `graph_copy_bytes	graph_copy_make.lm2	GraphCopyMake\run	two:graph_copy_run.lm2:GraphCopyRun\run:0	a graph built from its text and built by the tool's commands print the same bytes by toLmx`. Вызов — `lmx-dev/kernel-3/tests/graph_copy_make.lm2:21` (`GraphTool\arena_structure_name_bound_out_refused\write(...)`).
- `tools/lmx_dev/acceptance_cases.tsv:66` — `graph_tool_types	graph_tool_types.lm2	GraphToolTypes\check` (тест типов, не вызывает `arena_structure_name_bound_out_refused` напрямую; не проверено подробно).
- `lmx-dev/kernel-3/tests/graph_tool.lm2` существует; его строки в acceptance не найдены (поиск по `graph_tool.lm2` дал только `graph_tool_types`).

## Одна строка

Да, частично: автор описал инструмент как «тулзу, которая принимает готовый LMX граф и создаёт LMX код, который строит точную копию» (`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:40`), то есть выход — LMX-код, строящий граф, а не таблицы DATA; прямого отказа от таблиц или от команд по одной на ячейку я не нашёл.
