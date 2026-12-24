# Библиотечный метод, `include:` и `-I`: путь от `Walk … library(…)` до C продукта

Запрос mac-numbers (поиск, только чтение). Снимок: рабочее дерево этого чекаута, HEAD `1b716d07d` (pull в этом сеансе не проходит, поэтому номера строк — по файлам на диске). Код и документы не менялись.

## 1. Как `library(state "Arrays" "…")` находит метод и как он попадает в C продукта

- **Резолвер.** `lmx-dev/kernel-3/kernel/walk.lm2:10175` — `state_text_text_text_to_ref_lmx\library`: берёт `state\method`, поднимается по `parent` до корня дерева (`walk.lm2:10180–10182`), ищет модуль по имени слова `module_word` через `Walk\arena_named_to_ref_ref\found` (`walk.lm2:10183`), затем группу `group_word` и метод `method_word` среди членов модуля, и возвращает `Unit\arena_state_slot_to_ref_lmx\method_of` (`walk.lm2:~10190`). Итог: **ордина́рный узел метода в том же корне** дерева, без отдельного пути вызова. Модуль должен быть в корне: если `Arrays` не найден, резолвер даёт 0.
- **Вызовы.** `walk.lm2:1109, 1184, 1358, 1434–1477, 1544, 1742, 1894, 2004–2038, 2298, 2668–2676, 5063–5068` — все `Walk\state_text_text_to_ref_lmx\library(state "Arrays" …)` или `… "Records" …`.
- **Попадание в C продукта.** Метод пишется, только если его достигли. Обход по досягаемости: `lmx-dev/kernel-3/kernel/unit.lm2:403–430` (`state_root_to_int`, список работ, «each method that is written puts the callees of its calls on it»), `unit.lm2:554` (очередь). Тело пишется L1-текстом и превращается в C функцией `l1_emit_fn.lm2` `function_text` (267), `method_text` (192), `unit_text` (406). Вызов из тела печатается как вызов по C-имени (`l1_cname.lm2`).
- **Корень продукта.** `tool.lm2:406–500` собирает корень из компонентов рецепта (`components: kernel`, `lmx-dev/kernel-3/recipe.lm2`), затем файл программы. Модуль библиотеки попадает в корень, если его исходник лежит среди компонентов.

## 2. Доходят ли `include:` строк модуля до C продукта

**Да, для каждого модуля корня — независимо от того, достигнут ли метод.**

- `unit.lm2:194–196` — `groups` = `Walk\arena_rooted_to_ref_ref\groups(arena root)`, т. е. все модули корня. `unit.lm2:209–215` вызывает `UnitDeclarations\arena_module_groups_count_target_out_to_int\includes(…groups…)` (для каждого модуля).
- `lmx-dev/kernel-3/kernel/unit_declarations.lm2:241–` `includes` → `lines` (`unit_declarations.lm2:128–152`): для каждого члена модуля с головой `include` берёт текст (`WalkText\arena_slot_to_lmx\item`) и пишет `include: <текст>` (`unit_declarations.lm2:148`).
- Заголовок: `l1_headers.lm2:574` (голова `include` допустима), `l1_emit_header.lm2:246–296` (`includes`: строки `#include` через `L1Receivers\include_text`, `l1_receivers.lm2` `include_text`, 206).
- Файлы `unit_text.lm2`, `tool.lm2`, `recipe.lm2`, `target.lm2`, `l1_unit.lm2`, `unit.lm2` содержат только `include: "<stddef.h>"` (строка 1) и вспомогательные ссылки; сами не добавляют библиотек.
- Для **сторонней библиотеки** есть второй путь, не `include:`: строки `sources:` в `recipe.lm2` / `lmx.build` (см. §4).
- Текстовую дверь (`c.`) и работу coder по C-файлам библиотек я не проверял.

## 3. Компилирует ли tool каждый модуль ядра

**Да.** Рецепт инструмента: `lmx-dev/kernel-3/recipe.lm2` — `components: kernel`, один `product: "lmx.c"`. Значит весь корень ядра — один C-файл. Проверка по seed: `seed/linux/lmx.c` содержит 3396 вхождений `l_Walk_` (все модули ядра), и его `#include` — только системные (`stddef`, `stdlib`, `stdint`, `string`, `float`, `stdio`, `limits`, `errno`, `time`, `setjmp`, и под `os:` `windows.h`, `unistd.h`, `dirent.h`, `pthread.h`, `sched.h`, `mach-o/dyld.h`).

Следствие: `include: "<lmx_decquad.c>"` в любом модуле ядра (т. е. в корне `components: kernel`) попал бы в `seed/linux/lmx.c` и в каждую сборку инструмента. Сборка из seed (`tools/build_from_seed.sh:99, 104`) компилирует `$CFLAGS` из `lmx.build` и `$LIBS`, **без `-I` и без `sources:`**, так что decNumber там не найдётся. Поэтому модуль `decimal` должен лежать вне корня ядра (вне `components: kernel`) или без `include:` в корне — иначе сборка инструмента сломается.

## 4. SLJIT: C-файл, `-I`

- `lmx-dev/kernel-3/tests/sljit_emit.lm2:1` — `include: "<sljitLir.c>"`. Модуль стоит только в тесте: комментарий в файле «only the test that names it includes it, with third_party/sljit».
- `-I` для SLJIT даёт `tools/lmx_dev/acceptance_by_tool_wsl.sh:96`: `[ -d "$CHECKOUT/third_party/sljit/sljit_src" ] && CFLAGS="$CFLAGS -I$CHECKOUT/third_party/sljit/sljit_src"`. Там же `:97` — `-I$LMX_LIBRARIES/decnumber`.
- Каталоги: `third_party/sljit/sljit_src`, `third_party/lmx_c99_compact/vendor/decnumber`. `tools/k3_work.sh:27` переносит их как части.
- Листы C библиотек по строкам `sources:` рецепта (`tools/lmx_dev/target_row.sh:24–32`): файл берётся из `$LMX_LIBRARIES/<источник>`, его папка добавляется в `-I`, пути складываются в `LMX_CSOURCES`, которые компилируются рядом с `lmx.c` (`acceptance_by_tool_wsl.sh:147, 189`). В `seed/linux/lmx.build` и в `recipe.lm2` строк `sources:` для SLJIT нет.
- Комментарий в `recipe.lm2`: «The SLJIT macros: for a unit that includes third_party/sljit … they say nothing to a unit that does not».

## Что не проверено

- Путь `Walk\state_text_text_to_ref_lmx\library` для модуля вне корня (что выдаёт — 0 или отказ): читал только резолвер.
- Текстовая дверь `c.*` и работа coder по C-файлам библиотек (по запросу): не искал.
- `seed/linux/lmx.build` — не проверял содержимое полностью (только строки switches/libraries).
