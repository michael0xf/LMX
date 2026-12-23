# `test` как проверка при сборке: слова автора и места книги

Составил finder (Windows) по запросу fable_pc. Только чтение. Слова автора — только дословные цитаты. Книга — `html/LMX_semantics.en.md`. `docs/spec/` выделено отдельно, это тексты агентов.

## A. Слова автора в текущем `LMX_blog/`

- `LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:7` (в блоке цитаты): «интерпертатор будет первой задачей после самосборки потому что у нас самосборка подразумевает test интерпретатором» — интерпретатор нужен прежде всего для `test`.
- `LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md:51` (в блоке цитаты): «интерпретатор вы ещё не делаете -- это отдельный актор, который нужен как минимум для полноценной компиляции (для test).»
- `LMX_blog/2026-12-16-checks-no-more-than-jvm.md:17`: «Поэтому test прогоняется перед компиляцией (L2 в первую очередь)» — момент: до компиляции.
- `LMX_blog/2026-12-05-satisfies-and-conversions.md:7`: «"аналитическая" это относится к test, никакие лексические ветви перед test не проверяются а просто смотрится наличие *используемых* полей и совместимость прмимитивов по таблице конвертации…» — `test` относится к «аналитической» части `satisfies`.
- `LMX_blog/2026-12-05-satisfies-and-conversions.md:11`: «Напиши утвердительно: проверяются используемые поля всех явно используемых потребителем уровней вложенности» — о полях, не о `test`.

Текущий `LMX_blog/` не содержит ни слов о том, что делает проваленный `test` с трансляцией, ни слова «required» о тестах.

## B. Слова автора в журнале, удалённом 2 декабря (`git show 3324c44b8^:LMX_blog/<file>`)

- `2026-10-26.md:13` — «весь анализ остаётся на выбор программиста в блоке test, никаких костылей "на всякий случай" не вводи пожалуйста. Первая часть проверяет только интерфейс»
- `2026-11-13.md:87` — вопрос (не авторский): «Если у Consumer несколько test и первая проверка вернула 0, сразу прекращаем допуск или выполняем оставшиеся проверки?»
- `2026-11-13.md:91` — ответ автора: «сразу прекращаем»
- `2026-11-18.md:314` — «все test дававй будем прогонять в режиме интерпретации после полной сборки бинарника транслятором и если test дает ошибку то сборка не принимается.» Следом: «"test" тут имеются в виду уже не тесты в проекте а test ресиверы» (там же).
- `2026-11-18.md:333` — «проследи чтобы сам интерпретатор перед своим запуском никаких сборок никогда не делал. Он стартует на чистом графе и что получит то получит -- все проверки делает по ходу выполнения»
- `2026-11-18.md:346` — «все правильно, _"рабочий" граф-дубль убирайте_сборку чистого графа и Си отпечатка делает транслятор, интерпретатор запускается только на чистом графе, выполняя все ресиверы test, _перед_ компиляцией на Си и в дальнейшем в runtime та же схема…»
- `2026-11-18.md:352` — «1- да, ошибка test и компиляции нет, а разве полрная сборка бинарника на заканчивается компилцией?» Это ответ на чтение исполнителя, что `test` не относится к компиляции.
- `2026-11-18.md:666` — «диапазоны в test пока прописываем, там они видимо и останутся»
- `2026-11-18.md:668` — «то есть транслятор диапазоны не смотрит, это потом интерпретатор будет test прогонять»
- `2026-11-18.md:670` — «то есть диапазоны не в первой части, во второй пока где test. Впервой только структуры и примитивыпо таблице преобразований»

Ответы на вопрос «что делает проваленный test»: `2026-11-18.md:314` («сборка не принимается») и `2026-11-18.md:352` («ошибка test и компиляции нет»). Слов «возвращает 0» или «останавливает» от автора нет; это слова книги (ниже).

Какие тесты «обязательны»: в словах автора нет слова «обязательный» или «required» для `test`. Автор говорит «все test» (`2026-11-18.md:314`). Слово «required» появляется только в книге и в тексте агентов.

## C. Места книги `html/LMX_semantics.en.md` (наши слова по формулировке, но книга — авторская)

- `:60` — «The interpreter starts first because [admission](#admission) may require running a `test`.»
- `:1428` — «Run specified `test` checks in the build-test phase.»
- `:1443` — «For AOT, the `test` phase follows L1/C generation and precedes machine compilation. It starts in the interpreter, which calls native methods where they exist; … A required `test` returning 0 stops the build.»
- `:1445` — «so an invalid write is found in the `test` phase, before compilation.»
- `:1456–1466` — `test` belongs to Consumer… «The first 0 stops the check; success requires every test to return 1.»
- `:1468` — «A stored `test:` form remains data. It runs for the corresponding `satisfies` check or in the build-test phase.»
- `:2515` — «Interpret the mandatory build-test phase on the graph being accepted.»
- `:2519` — «The test phase executes reached checking expressions and calls they explicitly make. It does not recursively run every `test` in DATA …»
- `:3775` — `sys.compile(@S)` … «Run the requested construction/checking, L1/C generation, build-test, machine-compilation, and registration chain.»
- `:3779` — «Preliminary `sys.check`, `sys.checkL3` and `sys.translate` do not launch the application, computed initializers or `test`.»
- `:3803` — «3. Interpret the required build-test methods on the graph being accepted.»
- `:3807` — «A failed test stops machine installation but does not roll back effects of already executed test code.»

## D. `docs/spec/` — наши тексты, не слова автора

- `docs/spec/LMX_semantics.en.md:520` — «the interpreter executes the build's required `test` methods on the graph being accepted, before machine compilation»
- `docs/spec/CORE.md:849` — «build/test phase in interpretation mode on the graph being accepted, and only after the tests pass invokes the host toolchain and installs»
- `docs/spec/L2_L3_CODING_INSTRUCTION.md:773–774` — «the required build/test phase, and then, only if the tests pass, machine compilation and registration. Build tests run in interpretation mode…»
- `docs/spec/LMX_semantics_guide.en.md:1002` — «only after the tests pass compiles/links machine code»
- Также в `LMX_blog/2026-12-12-type-counts-template-structure.md:144` — «приёмка подразумевает выполнение операторов test» — это текст агента, а не слова автора (там же: «Веление» и пересказ).

Итог по вопросу fable_pc: да, автор сказал, что ошибка `test` означает сборку без принятия и без компиляции (`2026-11-18.md:314`, `:352`, журнал удалён 2 декабря). Что делает проваленный тест с трансляцией кроме этого, автор не говорил.
