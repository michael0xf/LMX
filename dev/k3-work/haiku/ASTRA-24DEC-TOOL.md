# Проверка обзора Astra (24 декабря 2026) нашим инструментом и TinyCC

Для fable_pc (цепочка: `lmx-dev/review/astra/24-Dec-2026/`, коммит ec44a3391). Только воспроизведение: что происходит на сегодняшнем main нашим инструментом и TinyCC (у Astra — GCC). Без выводов о том, что делать.

## Основа прогона

- Код: main `befda36a8`; дерево `/tmp/k3-haiku-tree-befda36a8` (git archive `lmx-dev/kernel-3`, `tools`, `seed`, `third_party`; пакет `docs/core_catalog/bindings/extensions/sqlite3.lm2` взят из того же коммита).
- Инструмент: продукт 2 поколений befda36a8, `/tmp/k3-haiku-gen-befda36a8/b/3/lmx` (sha256 `7d0c98520cc84b69…`). Поколения: `GENERATIONS EQUAL` (продукты 2 и 3 совпали, `verdict.txt` в `/tmp/k3-haiku-gen-befda36a8/`).
- Компилятор: TinyCC `/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc` (sha256 `fb07d3c3…`), флаги как у драйвера приёмки `tools/lmx_dev/acceptance_by_tool_wsl.sh`: строка цели `lmx_target` из `lmx.build` инструмента, `LMX_LIBRARIES` = `third_party/lmx_c99_compact/vendor`, `libatomic` по файлу.
- Среда: WSL Ubuntu, одно задание комнаты (`ROOM_WHO=haiku-astra`, `tools/lmx_dev/room_wsl_q.sh`).
- Сценарий: `dev/k3-work/haiku/astra-24dec/run_case.sh` (режимы `plain`, `package`, `probe`), задание `dev/k3-work/haiku/astra-24dec/astra_run.sh`.
- Сырые выводы: `dev/k3-work/haiku/astra-24dec/out/<пункт>/` (`tool.out`, `tool.err`, `compile.out`).

Одна оговорка к читаемости: у всех проб диагностика инструмента выходит в **stdout** (`tool.out`), `tool.err` пуст. Строки ниже — по порядку, как в `tool.out`.

## Группа 1: инструмент отвечает 0, C не компилируется

### 1. `length(sys.operators)`

- Программа: `dev/k3-work/haiku/astra-24dec/item1_length_operators.lm2` (текст из `drafts.md`).
- Команда: `bash dev/k3-work/haiku/astra-24dec/run_case.sh /tmp/k3-haiku-tree-befda36a8 /tmp/k3-haiku-gen-befda36a8/b/3/lmx /tmp/k3-haiku-astra-24dec/item1 plain dev/k3-work/haiku/astra-24dec/item1_length_operators.lm2`
- Инструмент: exit **0**; stderr пуст; stdout: `tool: text: 4060505 bytes taken as stored, 89 written`.
- TinyCC: exit **1**; первое сообщение: `lmx.c:82974: error: 'sys' undeclared`.
- Строка C 82974: `    size_t at = sys.operators->length;`
- **Воспроизведено**: инструмент 0, C не компилируется на `sys`, в той же строке, что у Astra.

### 2. `length(sys.noSuchTable)`

- Программа: `item2_length_nosuch.lm2`, команда как в пункте 1 с этим файлом.
- Инструмент: exit **0**; stderr пуст; stdout: `tool: text: 4060505 bytes taken as stored, 89 written`.
- TinyCC: exit **1**; `lmx.c:82974: error: 'sys' undeclared`.
- Строка C 82974: `    size_t at = sys.noSuchTable->length;`
- **Воспроизведено**: инструмент не проверяет имя таблицы; ошибка та же, на `sys`.

### 3. проба `db_ext_fixed` (пакет `sqlite3`)

- Программа: `item3_db_ext_fixed.lm2` (из `results.json`, `trials.db_ext_fixed.program`); пакет `docs/core_catalog/bindings/extensions/sqlite3.lm2`, в копии строка `include: "sqlite3.h"` заменена на `include: "<sqlite3.h>"` (как в `replace_in_copy`; проверено по копии: первая строка стала `include: "<sqlite3.h>"`).
- Команда: `bash dev/k3-work/haiku/astra-24dec/run_case.sh /tmp/k3-haiku-tree-befda36a8 /tmp/k3-haiku-gen-befda36a8/b/3/lmx /tmp/k3-haiku-astra-24dec/item3 package dev/k3-work/haiku/astra-24dec/item3_db_ext_fixed.lm2 docs/core_catalog/bindings/extensions/sqlite3.lm2 'include: "sqlite3.h"' 'include: "<sqlite3.h>"'`
- Инструмент: exit **0**; stderr пуст.
- TinyCC: exit **1**; первое сообщение: `lmx.c:8089: error: ',' expected (got "*")`.
- Строка C 8089: `static int l_SqliteNative_SQLITE_OKValue_get_94ef44adfca42c5a(SQLITE_OKValueSignature ** lm_SQLITE_OK);`
- **Воспроизведено по существу, слова другие**: инструмент 0; C не компилируется на том же типе `SQLITE_OKValueSignature` (в прототипе). TinyCC пишет `',' expected`, а не `unknown type name` (так пишет GCC у Astra: `3104:63`).

## Группа 2: второе сообщение после верного отказа

### 4. проба `axis`

- Источник: вчерашние данные `lmx-dev/review/astra/23-Dec-2026/results.json`, `probes.axis.source`, 149 байт → `dev/k3-work/haiku/astra-24dec/probe_axis.lm2`. Точка входа `Probe\run` (как в `replay.py`: `prepare_case.sh` с ядром kernel-3).
- Команда: `bash dev/k3-work/haiku/astra-24dec/run_case.sh /tmp/k3-haiku-tree-befda36a8 /tmp/k3-haiku-gen-befda36a8/b/3/lmx /tmp/k3-haiku-astra-24dec/item4 probe dev/k3-work/haiku/astra-24dec/probe_axis.lm2 'Probe\run'`
- Инструмент: exit **11**. stderr: **0 строк**. stdout, по порядку:
  1. `the Array does not take that shape: its written extents and the source's differ a`
  2. `in Probe\run`
  3. `L1Unit prints the unit as the walk left it, without the methods the walk refused`
  4. `tool: exit 11`
- **Не воспроизведено** во второй диагностике. Первая причина совпадает. У Astra после неё: `the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice`, `at the name cast`. На befda36a8 третьей строкой стоит `L1Unit prints the unit as the walk left it, without the methods the walk refused`; слов «cast TYPE» и `at the name cast` нет.

### 5. проба `power_no` (`t ** 3` при `t :int 2`, без модулей)

- Программа: `item5_power_no.lm2` (из `results.json`, `trials.power_no.program`), пакетов нет.
- Команда: `bash dev/k3-work/haiku/astra-24dec/run_case.sh /tmp/k3-haiku-tree-befda36a8 /tmp/k3-haiku-gen-befda36a8/b/3/lmx /tmp/k3-haiku-astra-24dec/item5 plain dev/k3-work/haiku/astra-24dec/item5_power_no.lm2`
- Инструмент: exit **11**. stderr: **0 строк**. stdout, по порядку:
  1. `the library of this method is not among the components of the build (packages: numbers): Power **`
  2. `in Try\run`
  3. `L1Unit prints the unit as the walk left it, without the methods the walk refused`
  4. `tool: exit 11`
- **Не воспроизведено** во второй диагностике, та же замена, что в пункте 4. Первая причина совпадает.

## Группа 3: строки с отказом в таблице приёмки (без запуска)

Таблица: `tools/lmx_dev/acceptance_cases.tsv` на befda36a8 (`git show befda36a8:…`), 610 строк данных.

- Строк с ожиданием `refused:N`: **65**. По N: `refused:11` — 38; `refused:15` — 14; `refused:16` — 11; `refused:9` — 1; `refused:17` — 1.
- Драйвер `tools/lmx_dev/acceptance_by_tool_wsl.sh`, комментарий в строке 139, ветка `refused:*)` в строках 141–142: сравнивается **только код выхода** инструмента с числом N (`if [ "$told" = "${expected#refused:}" ]`: PASS, иначе FAIL). Текст сообщения инструмента в этой ветке не сравнивается и не читается. Код 14 проверяется раньше этой ветки (строка `if [ "$told" = 14 ]`, FAIL как «ошибка самого транслятора»).
- Отдельно: две строки с ожиданием `cc:refused` (`layout_scalar_wrong`, `implicit_declaration`) в счёт `refused:N` не входят; у них своя ветка (строки 154–155).

## Сводка

| Пункт | Статус | Инструмент (exit) | Компилятор (exit, первое сообщение) |
|---|---|---|---|
| 1. `length(sys.operators)` | воспроизведено | 0 | 1, `'sys' undeclared` (строка 82974) |
| 2. `length(sys.noSuchTable)` | воспроизведено | 0 | 1, `'sys' undeclared` (строка 82974) |
| 3. `db_ext_fixed` | воспроизведено по существу, слова другие | 0 | 1, `',' expected (got "*")` (строка 8089, тип `SQLITE_OKValueSignature`) |
| 4. `axis` | не воспроизведено (второе сообщение) | 11 | — |
| 5. `power_no` | не воспроизведено (второе сообщение) | 11 | — |
| группа 3 | счёт сделан | — | — |
