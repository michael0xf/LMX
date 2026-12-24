# Слова автора и книги о акторах ядра (для share 4 THE-START; по запросу opus, копия fable_pc)

Только цитаты, без оценки. Три вопроса из конца `dev/k3-actors/fable/THE-START-20261224.md`: (1) кто создаёт актор ядра (читатель, транслятор, интерпретатор) и кто его родитель; (2) один ли на процесс; (3) как актор в глубине дерева находит нужный. Пометка «автор» — в файле отмечено как слова автора (`Автор, дословно`, `>`-цитата автора, `Автор:`); «не помечено» — текст агента или без пометки. Все строки — `LMX_blog/*.md`, `LMX_blog/q/*.md`, `html/LMX_semantics.en.md`, `html/introduction.en.md`; main 24 декабря 2026.

## A. Журнал: слова автора

| # | файл:строка | дата | слова (дословно, начало) | пометка |
| --- | --- | --- | --- | --- |
| A1 | `LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:11` | 18.12 | «ЗАЧЕМ ВАМ ТАБЛИЦА ИМЕН В RUNTIME NATIVE????? … ТАБЛИЦА ИМЕН ИСПОЛЬЗУЕТСЯ ТОЛЬКО В fromLmx toLmx, А ЭТО ДЕЛАЮТ СИСТЕМНЫЕ УТИЛИТЫ КОТОРЫЕ САМИ В СВОИХ L3 THREAD (парсер, построитель графа, транслятор -- ЭТО ТАКИЕ ЖЕ L3 THREAD модули стандартные, вот они и хранят все имена всех арен address->name, если арена что-то очистила или перекомпилируется -- соответствующая служба об этом узнает из самой арены.» | автор (ответ автора на вопрос Opus, в `text`-блоке) |
| A2 | `…names-only-in-tool-threads-native-default.md:17` | 18.12 | «заведите одну единственную таблицу address->name в своем Thread и ВСЕ! Можно independent immutable какие-то части -- делайте, нельзя --не делайте пока, отдавайте через message эти имена» | автор (`text`-блок, «Следом, в том же разговоре») |
| A3 | `…names-only-in-tool-threads-native-default.md:21` | 18.12 | «Вы же тестировали почту и L3 Thread -- так делайте все по акторам. НЕ СУЙТЕ В КАЖДЫЙ АКТОР ВСЕ ЯДРО!!!!!! ЯДРО САМО ПОДЕЛЕНО НА АКТОРЫ!!!!» | автор (`text`-блок) |
| A4 | `LMX_blog/2026-12-06-no-locks-in-arenas.md:29` | 06.12 | «"Все статически известные типы и имена программы создаёт загрузчик до запуска потоков." НЕТ! L3 Thread абсолютно независим!!!! Загрузчик ничего не знает о них!» | автор (ответ в `>`-цитате, «Автор, дословно») |
| A5 | `…no-locks-in-arenas.md:35` | 06.12 | «"в пределах одного L3 Thread, и Thread заводит его сам, в своём потоке." Куда он его заводит? Как он его заводит? Какой тип вообще? Есть системные типы и модификаторы -- их знает арена транслятора» | автор (`>`-цитата; вопрос автора к агенту) |
| A6 | `…no-locks-in-arenas.md:33` | 06.12 | «Таблица name _лежит в арене интерпретатора или транслятора _ -- только они занимаются ком[пиляцией]…» | автор (`>`) |
| A7 | `…no-locks-in-arenas.md:11` | 06.12 | «поэтому слово затвора во всех аренах одно. Значит, затвор один на процесс.". -- это что значит? Общий lock?» / «Какой другой поток? У нас межу аренами читаются только неизменяемые independent: immutable» | автор (вопросы и ответ автора в `>`) |
| A8 | `LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:50` | 20.12 | «Такой граф … Он единственный в своём L3 Thread: `sys.toLmx` печатает его в любой момент, `sys.fromLmx` может его заменить; полная самосборка идёт из этого текста.» | не помечено (текст агента, итог) |
| A9 | `LMX_blog/2026-12-20-kernel-graph-built-by-commands.md:6` | 20.12 | «Смотри, копию графа вы не делаете, НО ЧЕМ ЯВЛЯЕТСЯ ГРАФ L3 THREAD ? ОН ЖЕ ЛЕЖИТ В ПАМЯТИ?» | автор (`>`-цитата; вопрос автора) |
| A10 | `LMX_blog/2026-12-20-graph-is-built-before-native-code.md:35` | 20.12 | «Каждая программа, включая сам переводчик, при запуске один раз восстанавливает свой чистый граф: `sys.fromLmx` от …» | не помечено (текст агента, итог) |
| A11 | `LMX_blog/2026-12-08-mix-anchors-in-strings.md:8–14` | 08.12 | «да, не забудьте что там якоря из парсера хранят буквально номер символа. В дальнейшем тот же потроитель чистого графа просто заведет отдельный L3 Thread с таблицей адрес–якорь» | автор (первая реплика в `Автор:`) |
| A12 | `…mix-anchors-in-strings.md:29` | 08.12 | «они вообще не будут совпадать пока мы не написали эту таблицу в отдельном сервисе в своем Thread, так как только такой сервис построитель чистого» | автор (`Автор:` блок) |
| A13 | `…mix-anchors-in-strings.md:37` | 08.12 | «Другой путь -- построитель чистого графа может привязать якоря самого парсера к адресам, но в общем случае toLmx() должен работать независимо» | автор (`Автор (ещё одна реплика):`) |
| A14 | `LMX_blog/2026-12-23-program-creates-thread.md:6` | 23.12 | «opus предлагает worker :@Thread sys.thread(@Counter) -- ok, только там еще почтовый менеджер передавался но можно считать что дефолтный» | автор (ответ в `text`-блоке; `q/README.md:3`: «почтовый менеджер по умолчанию») |
| A15 | `LMX_blog/2026-12-07-executor-watches-only-r0.md:7, 26, 30` | 07.12 | «R0, опрашивает ячейку «мира», выполняет раунд manager R0, обслуживает сирот и завершает детей R0» | не помечено (текст агента); слова «manager», «сироты» — в тексте агента |
| A16 | `LMX_blog/2026-11-27-runtime-graph-api.md:5` | 27.11 | «toLmx <-->fromLmx позволяет собирать чистый граф.» | не помечено |
| A17 | `LMX_blog/2026-12-06-no-locks-in-arenas.md:117` | 06.12 | «вычисляет `fromLmx`; разбор и построение графа идут через общий `fromLmx`» | не помечено (текст агента) |

**Не найдено в журнале:** слов «registry», «router», «маршрутизатор», «реестр акторов», «children», «дочерн», «parent» как способа найти актор, и «один на процесс» как решение автора (есть только A7 — вопрос в цитате). Слово «router» в журнале отсутствует; в книге — см. B5.

## B. Книга (`html/LMX_semantics.en.md`) и введение

| # | место | текст (дословно) |
| --- | --- | --- |
| B1 | `html/introduction.en.md:25` | «**runtime** is the environment that executes a program and holds its working state. In LMX it supports **persistence**: the current state can be saved and later restored.» |
| B2 | `html/LMX_semantics.en.md:2837–2842` (`15.3.3 Saving the current graph with sys.toLmx`) | «For an [L3 Thread](#messages) it also saves that Thread arena's tables, including call tables and native descriptors. This works for any admitted L3 Thread» |
| B3 | `:2850–2856` (`15.3.4 sys.fromLmx`) | «`sys.fromLmx(text)` constructs a pure graph from LMX text.» / «Restoring a graph after a restart on the same platform does not require retranslating the entire program.» |
| B4 | `:2860–2862` (`15.4 Messages and serial execution`) | «A Message owns an isolated graph. A **Thread** is a Message that executes; an **L3Thread** is that executing object under the checked L3 model. The runtime schedules turns for it.» |
| B5 | `:2871` (`15.5 Messages, Threads, and serial turns`, начало раздела — `:2867`) | «A child actor inherits its parent's conversion table. Other data and references—parent state, bootstrap settings, method Arrays, eternal branches and service references—are supplied explicitly when creating `lmx_message` or `lmx_thread`.» |
| B6 | `:2886–2888` (`15.5.2 The supervision tree`, заголовок `:2884`) | «A parent manages its immediate children, listed in the reference Array `Thread.children`. … There is no global language scheduler, shared mutable Message registry, or global management lock. A router is another Message with its own state. R0 participates through the same Thread mechanism and has no extra built-in powers or special child Array.» |
| B7 | `:2890` (продолжение 15.5.2) | «The top object of the supervision tree has no supervising parent and gains no extra functions f[rom]…» |
| B8 | `:2892` (`15.5.2`, начальный граф) | «The initial graph belongs to the root Message. Initial settings and launch-service data can reside in the existing parent stub.» |
| B9 | `:2878`, `:2880` (`15.5.1 One owner, one active turn`) | «Native or interpreted execution is selected for each Thread at `endturn`, not for each call.» / «A turn runs on one OS thread; …An L3 Thread may have a dedicated thread or receive turns from its parent or platform.» |
| B10 | `:2978` (`15.9 Completion and supervision`, заголовок `:2972`) | «A child polls its parent and begins orderly closure after sustained lack of response. … Each parent services only the physical addressees in its own `Thread.children`» |
| B11 | `:3079` (`15.13 WorldWideMix placement and navigation`) и `:3095` | «Sorting services can live at WorldWideMix nodes corresponding to placement and routes.» (`:3095`) |

Строки книги `:2860–3110` по словам `manager`, `router`, `registry`, `children`, `parent`, `service`, `fromLmx`, `toLmx`, `sys.thread` — см. B2–B11 (других упоминаний `registry`/`router` в главе 15 нет, кроме B6).

## C. Столкновения рядом (без оценки)

| тема | журнал | книга / введение |
| --- | --- | --- |
| одна таблица имён или по таблице на актор | A1 «ТАБЛИЦА ИМЕН … ТОЛЬКО В fromLmx toLmx»; A2 «одну единственную таблицу address->name в своем Thread»; A1 «парсер, построитель, транслятор — L3 THREAD модули стандартные, вот они и хранят все имена всех арен» | B5 «parent state, bootstrap settings, method Arrays … are supplied explicitly» (о данных потомка, не о таблице имён) |
| таблица-якорь у отдельного Thread | A11 «заведет отдельный L3 Thread с таблицей адрес–якорь» (автор) | — (книга о таблице якорей не пишет) |
| загрузчик и потоки | A4 «НЕТ! L3 Thread абсолютно независим!!! Загрузчик ничего не знает о них!» | B4 «The runtime schedules turns for it.» (планировщик среды, не загрузчик) |
| один затвор на процесс | A7 — вопрос в цитате «затвор один на процесс» (автор спрашивает «Общий lock?») | B6 «There is no global … management lock» |
| R0 и менеджер | A15 «выполняет раунд manager R0» (текст агента, журнал 07.12) | B6 «R0 … has no extra built-in powers or special child Array» |
| почтовый менеджер по умолчанию | A14 (автор, 23.12) «почтовый менеджер … дефолтный» | B6 — менеджера по умолчанию не описывает; `Thread.children` — массив детей |
| сервис в своём Thread | A12 «таблица … в отдельном сервисе в своем Thread» (автор) | B2 «that Thread arena's tables» (таблицы арены Thread) |
| граф — один на Thread | A8 «Он единственный в своём L3 Thread» (текст агента) | B2 «it also saves that Thread arena's tables» |

## D. Что не найдено (для fable_pc)

- Слов автора «родитель актора ядра», «процесс», «корневой актор ядра» в журнале нет.
- Про «who makes an actor of the kernel» автор не отвечал прямо; ближайшие — A1, A3, A5 (вопросы «Куда он его заводит?»), A9.
- Про поиск актора в глубине дерева (3-й вопрос) прямого ответа автора в журнале не найдено; в книге — B6 («parent manages its immediate children»; «Each child manages its own children»), B10.
- «fromLmx и toLmx как сервисные Thread» от 18 декабря: в тексте автора (A1) их называют «системными утилитами» и «L3 THREAD модули стандартные»; слово «сервис» — в A12 (08.12).
