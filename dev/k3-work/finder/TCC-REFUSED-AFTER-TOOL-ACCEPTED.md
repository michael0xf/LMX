# Случаи: инструмент принял программу, TinyCC отказал (по записям в репозитории)

Запрос coder. Только чтение. Коммит страницы — ниже. Строки ошибок — дословно из файлов.

## Случаи (программа, одна строка ошибки, где лежит)

| # | программа / случай | строка ошибки TinyCC (дословно) | где записано |
| --- | --- | --- | --- |
| 1 | TRANSLATOR-MATRIX, операторы `++`/`--` в формах V, I, F, A (16 ячеек: `preinc`, `predec`, `postinc`, `postdec` × V/I/F/A, `preinc_F`/`predec_F`) | `lmx.c:1941: error: 'var6' undeclared`, `lmx.c:1945: error: 'var' undeclared`, `lvalue expected` | `dev/k3-work/haiku/TRANSLATOR-MATRIX-20261222.md:59–71` (строки `[10]`–`[23]`); раздел «The TCC rows» (строка 138–143): на дереве 5fa85a89c C давал `++var(opa)`, исправление записи 84a8402b1 есть в HEAD, но не в 5fa85a89c |
| 2 | family/conversions, `kind-pairs`, программа `StrArr` (`refuse (no row)`) | `build error: …/product/lmx.c:57067: error: 'S' undeclared` | `dev/k3-work/haiku/family/conversions/results/kind-pairs-37ac8b574.tsv:25` |
| 3 | int-block, программа `int_block_length` (ok по таблице, не собирается) | `lmx.c:79893: error: lvalue expected`, в выражении `(… ->length) != 2` | `dev/k3-work/haiku/int-block/README.md:19` (`not run`) |
| 4 | L1EmitExpr, локал `count` в четырёх методах с тем же именем, что скрытый формал модуля | `TinyCC 0.9.27 refuses a local of the outermost block that carries the name of a parameter … «redeclaration of 'count'»` (C легален) | `dev/k3-actors/coder/README.md:718` (строка таблицы, «9», Sonnet; исправление — формалы получают префикс `lm_`) |
| 5 | product_rounds.sh: 19 раундов, одна строка C вычёркивается на каждом раунде, пока TinyCC не соберёт (`product.c:N: error:`) | первая ошибка каждого раунда — `product.c:N: error: …` (сам текст в записях не приведён) | `dev/k3-actors/coder/README.md:658` («19 rounds»); `:748` (восемнадцатая единица: девять строк члена-шага с локалом-базой `steps[0]\structure := root`, без предупреждения) |

## Что не найдено

- Строк `C is not built` — 0 (в `dev` и `tools`).
- Файлов `compile.out` с `error` в `dev` — 0 найденных (поиск по имени и содержимому).
- Строк `TCC` в `results.tsv` — 0 (поиск по всем `results.tsv` в `dev`).
- В ежедневных сводках (`dev/daily/2026-12-22*.md`, `2026-12-23*.md`) счётчик «0 not built by TinyCC; 0 refused by the tool» — записано нулём последние приёмки (167/167, 316/316, 257/258 PASS).

## Матрицы программ по указателям, Arrays и управлению (пути)

- Операторы × формы × роли операндов (int): `dev/k3-work/haiku/TRANSLATOR-MATRIX-20261222.md` (строки 1–10 — таблица «form by operand kind»; раздел «The refusals with exit 15» — строка 74; раздел «The column P (field behind a pointer)» — строка 123; «The TCC rows» — строка 138).
- Conversions (указатели, Arrays, места): `dev/k3-work/haiku/family/conversions/`:
  - `results/kind-pairs-37ac8b574.tsv` — пары видов;
  - `results/admit-groups-baeb25e29.tsv`;
  - `results/places-06613c4ca/PArr*.txt` (PArrElem, PArrField, PArrGroup, PArrInFrame, PArrInName, PArrInPos, PArrLocal, PArrPath, PArrPtr, PArrResult) и `PDbl*.txt`;
  - `places2/results/places2-a707d4970.tsv`;
  - `float_set/results/floats-a707d4970-*.tsv`;
  - `results/REFUSE-CELLS-NOTE.md`.
- Семейства в ядре (тесты): `lmx-dev/kernel-3/tests/family/`: `pointer_family.lm2`, `arrays_family.lm2`, `control_calls_family.lm2`, `int_family.lm2`, `double_family.lm2`, `family_types`, `arrays_family` и др.; программы — `lmx-dev/kernel-3/programs/`.
- Пробы указателей: `dev/k3-work/haiku/family/conversions/probes/PROBE-LMX-POINTER-20261223.md`.

## Оговорки

- Случай 1 — на дереве 5fa85a89c, а исправление в HEAD; повторный прогон на ядре, которое публикует j95, в записи не отмечен.
- Случаи 2–3 — записи агента, без полного лога TinyCC в репозитории.
- Случай 5 — сами строки ошибок не сохранены, только число раундов и описание.
