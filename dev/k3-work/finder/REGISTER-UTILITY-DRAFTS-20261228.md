# REGISTER-UTILITY-DRAFTS-20261228 (finder, для fable_pc; только чтение; дословно)

Вопрос автора (28 декабря): «зеркально надо сделать утилиту регистрации в ядро из исходников — тут уже компиляция, но желательно без пересборки ядра». Ниже — что написано о добавлении отдельно скомпилированного кода к готовому ядру. Пункты 1–4 присылаются по частям; это часть пункта 3 и 4 (пункты 1–2 — в следующих письмах).

## Пункт 3. docs/DECISIONS.md — два режима старта и загрузчик

- `docs/DECISIONS.md:469` — якорь `kernel-start-has-two-modes`; заголовок: «У бинарника с ядром два режима старта: весь граф ядра или ничего; промежуточного нет».
- `docs/DECISIONS.md:472` (**Правило.**): «Ничего» — программа, которая стартует по своему тексту: местная ультракомпактная сборка разработчика.
- `docs/DECISIONS.md:478` — якорь `published-compact-build-has-the-loader`; заголовок: «Два варианта для каждой платформы — полный LMX Commander и встраиваемый LMX с загрузчиком».
- `docs/DECISIONS.md:481` (**Правило.**, первые 590 знаков): «Для каждой платформы выпускаются два варианта. В полный LMX Commander встроены все модули LMX, включая загрузчик. Компиляторы Си и Python в поставку не входят. Нужные версии устанавливаются загрузчиком отдельно. Встраиваемый LMX даёт те же возможности языка и получает модули по мере надобности. Во встраиваемой сборке загрузчик доступен вызывающей программе. В нём есть всё необходимое для получения и проверки модулей, включая встроенный libcurl. Загрузчик один для библиотек C, модулей LMX, готовых программ, компиляторов и Python. Список берётся с GitHub, с зеркала GitLab или из местной копии. Только при наличии…» (продолжение в файле строки 481; дальше не переписывал).
- `docs/DECISIONS.md:495` (**Правило.**, якорь `graph-is-data-not-code`): «Граф — данные, а не код: порождённый вывод, растущий вместе с графом, для каждой программы не делается» — «Единственное законное применение кода, строящего граф, — пункты об инструменте и о старте ядра».

## Пункт 4. Ядро (lmx-dev/kernel-3/kernel) и seed/linux/lmx.c

- Загрузка отдельного кода в ядре: `lmx-dev/kernel-3/kernel/walk.lm2:7787` (комментарий, первые 100 знаков): «a pointer to a Structure of the program, a signature among them (`f :@S c.dlsym(…)`): the thunk knows no such TYPE, it takes the call's value as a bare pointer». Это `c.dlsym(…)` внутри LMX-программы (вызов C-функции через имя), не загрузчик ядра.
- dlopen / LoadLibrary / dlsym / GetProcAddress в `*.lm2` ядра, кроме этого комментария, по grep не найдено. В `seed/linux/lmx.c` по grep тех же слов — не найдено (полный список совпадений ищите по имени функции, grep по `dlopen`/`LoadLibrary` дал пусто).
- `packages:` в программах и тестах: строки приёмки `tools/lmx_dev/acceptance_cases.tsv:264` — `catch_break … 0 packages: sljit; throws, throw and catch without values`; заголовок файла acceptance_cases.tsv: «Two folders: a case of tests/ … (built by `packages: test`…)» (строки 1–5).
- Где читается: `tools/lmx_dev/acceptance_by_tool_wsl.sh:139` — `case "${5:-}" in "packages: "*";"*) LMX_CASE_PACKAGES=${5#packages: }; …`; `tools/lmx_dev/prepare_case.sh:18–19` (комментарий): «PACKAGES: a case of the table whose note begins `packages: NAME;` names them in LMX_CASE_PACKAGES; each is a folder of LMX_PACKAGES (else <kernel-3>/../libraries). Its modules (*.lm2, not its tests/) are copied beside the components».
- В самих `.lm2` тестах `packages:` стоит в комментариях шапки, например `lmx-dev/kernel-3/tests/bigint_integers.lm2:1` («(packages: number)»), `bigint_signs.lm2:1`. Это метка для инструмента, в ядро не читается.

Что не делалось: правок, прогонов.
