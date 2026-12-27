# Прогон на вышедшем ядре 226: обе матрицы одним заходом

mac-haiku, 27 декабря 2026. Порядок прогона для того дня, когда mac-opus позовёт: вся стопка для 227 ляжет на ядро 226, тогда
обе матрицы (запись по имени и шаг по имени) прогоняются вместе. Из корня репозитория. Каждый прогон — через окно памяти:
`python3 -I dev/k3-work/texts/window/window.py run --jobs 1 --minutes 60 --mib 800 "метка" -- sh -c "команда"`.

## Нужно заранее

1. KERNEL — записываемая копия папки ядра 226, например `build/mac-haiku/k226-copy` (`cp -R <папка ядра 226> build/mac-haiku/k226-copy`).
   Переводчик пишет кейсы в неё, поэтому копия, а не папка mac-opus.
2. TOOL — инструмент 226 с companion-файлами рядом: `build/mac-haiku/tool-226/lmx` вместе с `lmx.c`, `lmx.lmx`, `lmx.build`.
3. RUNNER — раннер LM3 этого ядра: `build/mac-haiku/lm3-runner-226`. Собирается
   `dev/k3-work/mac-haiku/merge-held/build_lm3_nolimits.sh` с `LM3_SOURCES=<экспорт>` и `LM3_REV=340d114cf`. Экспорт:
   `git archive 677f60eed` для `lmx-dev/libraries/door/json/values.lm2`, `lmx-dev/libraries/crypto`, `tools/lmx_dev`,
   `third_party/lmx_c99_compact/vendor`, и папка ядра 226 в `lmx-dev/kernel-3`.
4. RUNNER_PKG — раннер с пакетом `number` для четырёх строк `_pkg`: `dev/k3-work/mac-haiku/step-by-name-227/build_lm3_number.sh`
   с тем же экспортом.

Перед прогоном: `python3 -B -m py_compile` для скриптов, `sh -n` для `run_steps.sh`.

## Прогон

- Запись по имени, 71 строка:
  `python3 -B dev/k3-work/mac-haiku/store-by-name-227/run_store.py KERNEL TOOL RUNNER > build/mac-haiku/store-by-name-226.tsv 2> build/mac-haiku/store-by-name-226.log`
- Шаг по имени, 63 строки без `_pkg` (список ниже):
  `sh dev/k3-work/mac-haiku/step-by-name-227/run_steps.sh KERNEL TOOL RUNNER 226 "<список>"` → `build/mac-haiku/step-by-name-226/ROWS-226.tsv`
- Строки `_pkg`, 4:
  `python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_pkg.py KERNEL TOOL RUNNER_PKG > build/mac-haiku/step-by-name-226/ROWS-pkg-226.tsv`

## Таблицы

- `python3 -B dev/k3-work/mac-haiku/store-by-name-227/make_table.py 226 build/mac-haiku/store-by-name-226.tsv`
  → `ROWS-226.tsv` и `TABLE-226.md` в папке store-by-name-227.
- `MT_FOLDER=dev/k3-work/mac-haiku/step-by-name-227 python3 -B dev/k3-work/mac-haiku/store-by-name-227/make_table.py 226 build/mac-haiku/step-by-name-226/ROWS-226.tsv build/mac-haiku/step-by-name-226/ROWS-pkg-226.tsv`
  → `ROWS-226.tsv` и `TABLE-226.md` в папке step-by-name-227.

## Список имён шага по имени (63, без `_pkg`)

R_int_L,R_int_Z,R_int_I,R_int_E,R_char_L,R_char_Z,R_char_I,R_char_E,R_double_L,R_double_Z,R_double_I,R_double_E,R_size_t_L,R_size_t_Z,R_size_t_I,R_size_t_E,R_bigint_L,R_bigint_Z,R_bigint_I,R_bigint_E,R_pointer_L,R_pointer_Z,R_pointer_I,R_pointer_E,R_pointerint_L,R_pointerint_Z,R_pointerint_I,R_pointerint_E,R_inner_L,R_inner_Z,R_inner_I,R_inner_E,R_array_L,R_array_Z,R_array_I,R_array_E,Q1_declaration,Q2_return,Q3_call_argument,Q4_comparison,Q5_beside_literal,Q6_beside_read,Q7_index,Q8_condition,Q9_while,S1_int_slots,S2_pointer_slots,F1_field_absent,F2_null_pointer,F3_scalar_pointer,W_int,W_char,W_double,W_size_t,W_bigint,W_pointer,W_pointerint,W_inner,W_array,S3_int_slots_unknown,S4_pointer_slots_unknown,S5_loop_two_steps,S6_loop_four_steps

## После прогона

Таблицы и README — в папку, шара `sh tools/k3_share.sh mac-haiku "..."`, хеш — mac-opus. Молчаливые ответы — сразу, отдельным сообщением.
