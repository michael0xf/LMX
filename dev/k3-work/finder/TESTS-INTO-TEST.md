# Тесты в оператор `test`: слова автора, книга, опись акцептанса

Запрос fable_pc (страница 1). Только чтение. Слова автора — дословные цитаты; наши тексты отделены. Таблица по каждому случаю: `dev/k3-work/finder/TESTS-ACCEPTANCE-INVENTORY.tsv`. Скрипт: `tests_acceptance_inventory.py`.

## A. Слова автора

Индексы: `dev/k3-work/finder/AUTHOR-WORDS.md` (поиск «test», «тест»: нет строк о `test` как операторе; строка 50 — о `satisfies`). Полная подборка по `test` уже в `dev/k3-work/finder/TEST-PHASE-AUTHOR.md` (main); ниже — то, что относится к вопросам fable_pc.

**Текущий `LMX_blog/`:**
- `2026-12-23-scripts-to-lm3-tests-to-test.md:8` (автор, дословно): «проверь что в плане после интерпретатора есть перенос всех вообще скриптов на lmx и тестов в оператор test»; `:10` (автор): «lm3 то есть»; `:14` (наш текст): «В списке «После первой сборки» этого не было».
- `2026-12-18-names-only-in-tool-threads-native-default.md:7` (в цитате): «интерпертатор будет первой задачей после самосборки потому что у нас самосборка подразумевает test интерпретатором» (подтверждено по `TEST-PHASE-AUTHOR.md`, раздел A).
- `2026-12-18-names-only-in-tool-threads-native-default.md:51` (в цитате): «интерпретатор вы ещё не делаете -- это отдельный актор, который нужен как минимум для полноценной компиляции (для test).»
- `2026-12-16-checks-no-more-than-jvm.md:17` (автор): «Поэтому test прогоняется перед компиляцией (L2 в первую очередь)»
- `2026-12-05-satisfies-and-conversions.md:7` (автор): «"аналитическая" это относится к test, никакие лексические ветви перед test не проверяются»

**Удалённый журнал (`git show 3324c44b8^:LMX_blog/<файл>`), отдельно:**
- `2026-10-22.md:19–23` (автор, «Уточнение: все тесты и скрипты — на L2/L3»): «и ps1 прекращайте, мы не windows пишем. Я посмотрел -- там у вас простейшие скрипты и тесты,их точно можно написать на L3 и на L2. Не пишите такие вещи на L1-c-py-ps, все тесты и скрипты переписывйте на L2 L3». Этот приказ цитирует `READ.ME:1010` (ссылка на журнал `4a196d8c8b77`, которого в git нет; журнал удалён коммитом `3324c44b8`).
- `2026-10-26.md:13` (автор): «весь анализ остаётся на выбор программиста в блоке test, никаких костылей "на всякий случай" не вводи пожалуйста. Первая часть проверяет только интерфейс»
- `2026-11-13.md:91` (автор): «сразу прекращаем» (на вопрос о нескольких `test` у Consumer)
- `2026-11-18.md:314` (автор): «все test дававй будем прогонять в режиме интерпретации после полной сборки бинарника транслятором и если test дает ошибку то сборка не принимается.»
- `2026-11-18.md:352` (автор): «1- да, ошибка test и компиляции нет, а разве полрная сборка бинарника на заканчивается компилцией?»
- `2026-11-18.md:666–670`: «диапазоны в test пока прописываем…» (автор).

**Тесты Threads и почты, и программы, которые не должны транслироваться.** В словах автора о тестах Thread и почты отдельного указания не найдено. О программе, которая не должна транслироваться, — только «Expected failures use `catch`» (книга, ниже). Слов автора о такой программе не найдено.

## B. Книга (`html/LMX_semantics.en.md`)

- `:60` — «The interpreter starts first because [admission](#admission) may require running a `test`.»
- `:1428` — «Compilation | Check the affected calls and their data; cache `satisfies` results. Run specified `test` checks in the build-test phase.»
- `:1443` — «For AOT, the `test` phase follows L1/C generation and precedes machine compilation. It starts in the interpreter, which calls native methods where they exist; … A required `test` returning 0 stops the build.»
- `:1445` — «The interpreter writes through a pointer by means of the same wrapper as L3, so an invalid write is found in the `test` phase, before compilation.»
- `:1466` — «`test` belongs to Consumer, or to `requirement` when Consumer is omitted. Multiple tests run in order. The first 0 stops the check; success requires every test to return 1. Expected failures use `catch`; an uncaught failure does not become a successful check. The checking method must also have access to the fields it uses.»
- `:1468` — «A stored `test:` form remains data. It runs for the corresponding `satisfies` check or in the build-test phase. A nested Consumer owns its own tests; reading the graph does not run them.»
- `:2515` — «Interpret the mandatory build-test phase on the graph being accepted.»
- `:2519` — «The test phase executes reached checking expressions and calls they explicitly make. It does not recursively run every `test` in DATA …»
- `:3779` — «Preliminary `sys.check`, `sys.checkL3` and `sys.translate` do not launch the application, computed initializers or `test`.»
- `:3803` — «3. Interpret the required build-test methods on the graph being accepted.» (шаги пути сборки, `:3800–3805`)
- `:3807` — «A failed test stops machine installation but does not roll back effects of already executed test code.»
- Место `test` в книге: «belongs to Consumer, or to `requirement`» (`:1466`) — то есть при потребителе или требовании; отдельного места в DATA или в методе книга не называет.

**Что возвращают `sys.check`, `sys.checkL3`, `sys.translate` (книга):**
- `:3776` — «`sys.check(@S)` | Check names and statically known requirements for the selected calls and the data affecting them.»
- `:3777` — «`sys.checkL3(@S)` | Check whether the selected body belongs to L3.»
- `:3778` — «`sys.translate(@S)` | Produce L1 text and diagnostics, returned as an ordinary Structure with `l1` and `errors`.»
- `:3785` — «`sys.translate` produces L1 without installing machine code; an error leaves no completed L1 result.»
- `:3813` — «`sys.translate(@S)` has its separate result contract: L1 text and diagnostics. It does not become a hidden c[onsequence]…» (строка обрезана при выводе)
- Для `sys.check` и `sys.checkL3` книга не говорит, что возвращают, кроме «check» и «whether».

**Ответ на вопрос о данных.** Книга говорит, что `sys.translate` возвращает обычную Structure с полями `l1` и `errors` (`:3778`). Значит программа может запросить перевод и прочитать отказ как данные. Прямого правила «программа, которая не должна транслироваться, проверяется так-то» книга не даёт.

## C. Опись акцептанса (`lmx-dev/kernel-3/tests` и `tools/lmx_dev/acceptance_cases.tsv`)

Файл: `dev/k3-work/finder/TESTS-ACCEPTANCE-INVENTORY.tsv` (401 строка, по одному на случай). Метки по тексту файла — эвристика: `components` ищется по `components:`, `recipe`, `sys\check`, `Tool\`; Thread/mail/post — по словам `Thread`, `mail`, `post`, `endturn`, `Message` (в комментариях тоже); файлы — по `TestFile\`, `Platform\name\environment`, `open(`, `.txt"`; вход — по `stdin`, `argv`, `arguments`; эталонный файл — по строке `"...reference...txt"`.

**Счётчики по исходу** (колонка `expected`):

| исход | случаев |
|---|---|
| pass 0 | 257 |
| refused:11 | 64 |
| refused:15 | 41 |
| refused:9 / 16 / 17 | 1 / 2 / 1 |
| end by abort (ожидаемый abort) | 3 |
| refusal of the C compiler (`cc:refused`) | 2 |
| other number 1 / 3 / 7 | 25 / 2 / 1 |
| composite (`two:…`, `path:0`) | 2 |

Итого отказов (`refused:N`): **109** из 401. Завершений сигналом (например 134) в таблице нет: единственный вид «аварийного» конца — `abort` (3).

**Счётчики по меткам:**
- программа сама по себе (program alone): 398; с компонентами (components): 3 — метка слабая (см. выше);
- Thread, mail, post (в тексте): **64** случая;
- файлы: 71 случай; вход (stdin, аргументы): 45;
- эталонный текстовый файл: 15 случаев (крупнейший — `extents-reference.txt`, 25 случаев внутри);
- головной комментарий называет код ядра (файл `.lm2` или метод `Модуль\метод`): **172** случая.

**Тесты, не записанные в акцептанс:** 21 из 391 файлов `.lm2` в `tests/`.

## D. Что интерпретатор сейчас делает

Список «написано / не написано» для интерпретатора ведёт fifth; я его не составлял. Страницы fifth: `dev/k3-work/fifth/INTERPRETER-NEXT-20261223.md` (таблица «что останавливает» по счётчикам, раздел «Written since the first count»), `dev/k3-work/fifth/INTERPRETER-SLICE2-NATIVE-20261223.md`. Строка 70 `INTERPRETER-NEXT-20261223.md`: «Written since the first count: comments, «no value», locals with no value, block declarations in CODE, imported TYPE names …».

## Три строки

1. Есть ли у автора или в книге предложение о том, где стоит тест метода? Книга: тест принадлежит Consumer или `requirement` (`LMX_semantics.en.md:1466`); DATA-места и места в методе в книге не названы; у автора такого предложения не найдено.
2. Есть ли предложение о том, как тестируется программа, которая не должна транслироваться? Книга: «Expected failures use `catch`» (`:1466`), и `sys.translate` возвращает `errors` как данные (`:3778`). Слов автора на эту тему не найдено.
3. Сколько случаев — отказы, концы по сигналу, Thread или почта? Отказы — 109 из 401; концы по сигналу — 0 (`abort` — 3); Thread или почта по тексту — 64.
