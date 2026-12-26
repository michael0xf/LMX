# Блоки `L1:` / `L2:` / `L3:` в начале строки — сводка (mac-finder, 2026-12-26)

Таблица: [L2-BLOCKS-IN-METHODS-20261226.tsv](L2-BLOCKS-IN-METHODS-20261226.tsv).

Поиск: строки, где метка `L1:`, `L2:` или `L3:` стоит в начале строки (с отступом или без). Области: `html/**/*.md`, `docs/spec/**/*.md`, `docs/spec/patterns/**`, `docs/core_catalog/**`, `docs/com.mtk.map/src/**`. Без json и `html/search-index`. Ничего не менял.

## Сводка

- Всего блоков-заголовков: **14** в **11** файлах (`.md` и `.lm2`, `.lm3`, `.lmx`).
  - `L2:` — 14. `L1:` — 0. `L3:` — 0.
- Внутри кода метода: **6**.
  - только `return` — 3: `html/operators/math.en.md:45`, `html/operators/math.ru.md:47`, `docs/core_catalog/core/wrapper_examples.lm2:14`.
  - несколько строк (объявление и `return`) — 3: `docs/spec/examples/expression_slices/README.md:125`, `…/007_pointer_neighbor.lm3:5`, `…/doc_examples/src/expression_slices__007_pointer_neighbor.lm3:5`.
  - вызова без результата, управления `if`/`while` внутри блока нет.
  - после блока в методе кода нет во всех 6 случаях.
- Вне метода: **8**.
  - только `include:` на верхнем уровне — 3: `math.en.md:34`, `math.ru.md:36`, `wrapper_examples.lm2:3` (лишь посчитаны).
  - фрагменты примеров без метода — 4: `TERNARY_AND_SLICES.en.md:143` и `.ru.md:143` (объявления), `LMX_grammar.en.md:1219` и `.ru.md:1221` (присваивание и `return` в выписке).
  - данные без тела метода — 1: `docs/core_catalog/core/selfbuild_index.lmx:5`.

## Где правило сказано словами

- `docs/spec/LMX_semantics.en.md:62` (ru: `docs/spec/LMX_semantics.ru.md:62`): «L2 code is placed under `L2:`. This record remains in the graph and tells the executor the code level. A `.lm2` file implies that wrapper around its contents. The spellings `L1` and `L3` remain ordinary names by themselves.»
- `docs/spec/LMX_grammar.en.md:1206`: «The names `L1` and `L3` alone do not switch the profile.» Про явный `L2: (...)`: «a written `L2: (...)` remains in the graph».
- `READ.ME:445` (ru): «явный `L2:` исполняется в любом месте кода … интерпретатор исполняет на месте, в той же активации, как тело `else`». Это единственное место, где сказано, что блок исполняется внутри метода в той же активации.
- Видимость объявлений внутри блока словами не описана: ни в `LMX_semantics`, ни в `LMX_grammar`, ни в `READ.ME` прямого текста нет. Поэтому столбец «объявления наружу» стоит «в тексте правила не сказано». Из `READ.ME:445` (та же активация, как `else`) вывод не однозначен.

## Примечания

- В `html/operators/math.*.md` и `wrapper_examples.lm2` один и тот же метод `sqrt` в `sqrtContext`; это один пример в трёх местах.
- `007_pointer_neighbor.lm3` есть в двух копиях (`examples/` и `doc_examples/src/`), строка одинаковая.
- `html/LMX_semantics.en.md:84–88` упоминает `L2:` словами, но блока там нет; в таблицу не вошло.
