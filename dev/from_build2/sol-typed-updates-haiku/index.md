# Типизированные скаляры для исследования ++/-- — SOL-HAIKU-GRAPH-NUMERIC-SAMPLES-20261203-03

Сборок не запускал. Git и общие файлы не менял. Всё записано в `build2/sol-typed-updates-haiku/`.

## 1. Принятые формы объявлений (ссылки на тесты)

Точка входа — `# Entry Main:` в заголовке; объявления до `---`; тело `Main:` выполняет копии и сложение (принятая форма, см. 82 файла `selfbuild/tests/graph` с такой шапкой).

| Тип | DATA-объявление | Принятый тест | Формал (только распознавание) |
| --- | --- | --- | --- |
| `unsigned` | `unsigned: a 4000000000U`, `unsigned: b 0U`, копия `node\b := node\a` | `selfbuild/tests/graph/sc_typed_place_unsigned.lm3` (ожидание `.expected`: `b 4000000000U`); `literal_typed_spellings.lm3:8`, `:12` (`3U`, `0xFFFFFFFFU`) | `selfbuild/tests/graph/formal_declarations.lm2:23` (`unsigned: a13`) |
| `size_t` | `size_t: n 3000000000U`, `size_t: r 0U`, копия `node\r := node\n` | `selfbuild/tests/graph/sc_typed_place_wide_copy.lm3` (`.expected`: `r 3000000000U`); `literal_typed_spellings.lm3:17` (`size_t: m 0U`) | `formal_declarations.lm2:23` (`size_t: a17`) |
| `double` | `double: f 0.1`, `double: r 0.0`, `double: d 0.5` в формале | `frame_place_double.lm3` (`double: r 0.0`, `d := 2.5`, `.expected`: `Values: (double r 2.5)`); `literal_typed_spellings.lm3:13–14` | `frame_place_double.lm3:7` (`sub: set (double: d 0.5)`) |
| `char` | `char: c 65`, копия `node\d := node\c` | `selfbuild/tests/graph/sc_typed_place_char.lm3` (`.expected`: `char: d 65`) | `selfbuild/tests/graph/construction_shape_presence.lm3:9` (`fn: chars (char: x; char: y)`) |
| `short` | **нет принятого DATA-теста** | — | `formal_declarations.lm2:23` (`short: a03`) — только распознавание, «declaration recognition is wider than machine lowering» |

Отказ по диапазону: `size_t: x -1` — `selfbuild/tests/graph/sc_typed_place_range_size_t.lm3` (ожидание пусто; в комментарии «The builder answers 2 before any launch»).

## 2. Минимальные исходники

- `src/ctl_unsigned.lm3` — `unsigned` с копией и сложением с 1.
- `src/ctl_size_t.lm3` — `size_t`, `3000000000U`, копия и сложение.
- `src/ctl_double.lm3` — `double`, `1.25`, копия и сложение.
- `src/ctl_char.lm3` — `char`, `65`, копия и сложение.
- `src/ctl_int_add_accepted.lm3` — контроль для сравнения: `int` с той же формой (принятый образец сложения: `admission_structure_values.lm3`, `bind_inner_loop.lm3`).

Таблица ожиданий: `expected.tsv`. Каждое значение помечено: **нормативное** (форма и копия приняты тестом), **нормативно обосновано** (double по C99, `LMX_semantics.en.md:424`), **выведено** (нет принятого теста сложения, C-арифметика предполагается).

## 3. Что норма и принятые тесты не покрывают

- **`short` как DATA-скаляр не принят.** Формал распознаётся, но тест не лоуэрит его в машинный скаляр. Ожидание для `short` не выдаю. В черновике `short: old_short 0`, `short: x 5`, `store_short(short: x)` опираются на непринятую форму.
- **`++`/`--` на типизированных скалярах принятых тестов нет.** В `selfbuild/tests/` совпадения с `++`/`--` — только комментарии. Норма формы: `docs/spec/OPERATION_FORMS.md` §7.2 (таблица), `docs/spec/LMX_semantics.en.md` ~1109–1122 (новое сохранённое значение для `++x`/`--x`, прежнее для `x++`/`x--`).
- **Тип результата смешанного сложения не зафиксирован нормой** (`unsigned + 1`, `char + 1`). Поэтому `4U`, `66`, `3000000001U` — выведенные значения. Для `double` (2.25) опора есть.
- **Отказ шага или допуска** (например, `unsigned` `--` от `0U` даёт -1): норма — `LMX_semantics.en.md` ~1110–1113 («a failed step or admission propagates its real failure without returning a partial success») и `OPERATION_FORMS.md` §8.2. Модельные проверки: `docs/spec/reference/operation_forms/test_translator_reference.py` — `test_step_failure_propagates_without_write`, `test_store_admission_failure_propagates` (26 проверок прошли при прогоне модели; это не LMX). Значение `0U` при отказе сохраняется — выведено из этих мест, принятого LMX-теста нет.

## 4. Почему черновик читает 0 вместо 3

Наблюдения по принятым тестам:
- Точка входа объявлена комментарием `# Entry X:` (82 файла в `selfbuild/tests/graph`). В черновике `typed-update-controls.lm3` такой строки нет, блоки `floats:`, `shorts:`, `pointer:`, `inactive:` и т. д. не вызываются. Поля `Observed\tag` и `Observed\seen` остаются в исходном значении `0`. Это **гипотеза**: я не запускал harness, поэтому не знаю, исполняются ли вложенные блоки без входа.
- Затенение: во вложенном блоке `int: x 9` создаёт собственное место, внешнее `x` читается отдельно. `bind_inner_read.lm3` даёт `seen 95` (внутреннее 9, внешнее 5), `bind_inner_loop.lm3` даёт `seen 205`. Значит, `x` в соседних блоках черновика (`pointer:`, `inactive:`) — разные места, и чтение «3» из другого блока не должно работать. Это соответствует норме, а не ошибке.
- Кандидат на проверку: добавить строку `# Entry Trial:` в черновик и повторить наблюдения. Изменения в общем дереве не делал.

## 5. Что нужно решить автору или проверить

1. Исполняются ли вложенные блоки без `# Entry` (гипотеза из раздела 4).
2. Тип результата и отказ при смешанном сложении `unsigned`/`char`/`size_t` с литералом `int` — норма не фиксирует.
3. Следует ли `short` в DATA считать допустимым: сейчас принят только формал.
4. Ожидание `--` от `0U` (отказ, значение без изменений) — выведено из норм шагов и допуска, без принятого LMX-теста.
