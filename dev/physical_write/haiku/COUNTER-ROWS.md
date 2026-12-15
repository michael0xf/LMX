# Факты строк счётчика физических записей (haiku, OPUS-HAIKU-PW-COUNTER-ROWS-20261130-23)

Только чтение: программы из build2/opus-s2/stage-pwn01/tests/graph, вердикты и interp.log из
build2/opus-s2/pwn01/graph-partN. Суждения о виде правой части помечены (reading).
Скрипт: dev/physical_write/haiku/extract_counter_rows.py.

## bind_inline_new_local

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_inline_new_local.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := f()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `f()`; вид: вызов f() (call)
- Вердикт (graph-part3/bind_inline_new_local.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:4b26389671586bd3 native:4b26389671586bd3 forced:4b26389671586bd3`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/bind_inline_new_local/interp.log (40 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 36–40 (PW- на строках 38):
    ```
         36: GRAPH-AFTER-END
         37: l2_eternal_driver: 42 checks, 0 roots
    >    38: PW-INT-EVAL 5
         39: graph: run answered 5
         40: 
    ```

## bind_place_autofill_absent

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_autofill_absent.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := a()`
    - объявление seen: строка 4: `int: seen 0`
    - правая часть: `a()`; вид: вызов a() (call)
- Вердикт (graph-part4/bind_place_autofill_absent.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:8305420be6938d15 native:8305420be6938d15 forced:8305420be6938d15`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/bind_place_autofill_absent/interp.log (48 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 44–48 (PW- на строках 46):
    ```
         44: GRAPH-AFTER-END
         45: l2_eternal_driver: 42 checks, 0 roots
    >    46: PW-INT-EVAL 5
         47: graph: run answered 5
         48: 
    ```

## bind_place_autofill_kind_read

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_autofill_kind_read.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part3/bind_place_autofill_kind_read.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:31cafdc87fc5fcc6 native:31cafdc87fc5fcc6 forced:31cafdc87fc5fcc6`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/bind_place_autofill_kind_read/interp.log (44 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 40–44 (PW- на строках 42):
    ```
         40: GRAPH-AFTER-END
         41: l2_eternal_driver: 42 checks, 0 roots
    >    42: PW-INT-EVAL 5
         43: graph: run answered 5
         44: 
    ```

## bind_place_autofill_private

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_autofill_private.lm3 (19 строк)
- Явные записи по пути и индексу: 1
  - строка 17 (путь): `shared\Observed\seen := a()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `a()`; вид: вызов a() (call)
- Вердикт (graph-part1/bind_place_autofill_private.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:1a41c79c92fccdf3 native:1a41c79c92fccdf3 forced:1a41c79c92fccdf3`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/bind_place_autofill_private/interp.log (54 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 50–54 (PW- на строках 52):
    ```
         50: GRAPH-AFTER-END
         51: l2_eternal_driver: 42 checks, 0 roots
    >    52: PW-INT-EVAL 5
         53: graph: run answered 5
         54: 
    ```

## bind_place_autofill_receiver_private

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_autofill_receiver_private.lm3 (16 строк)
- Явные записи по пути и индексу: 1
  - строка 14 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part3/bind_place_autofill_receiver_private.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:ebb100608bebfd95 native:ebb100608bebfd95 forced:ebb100608bebfd95`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/bind_place_autofill_receiver_private/interp.log (42 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 38–42 (PW- на строках 40):
    ```
         38: GRAPH-AFTER-END
         39: l2_eternal_driver: 42 checks, 0 roots
    >    40: PW-INT-EVAL 5
         41: graph: run answered 5
         42: 
    ```

## bind_place_code_autofill_kind

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_code_autofill_kind.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part1/bind_place_code_autofill_kind.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:96f2edc98f0a7a0f native:96f2edc98f0a7a0f forced:96f2edc98f0a7a0f`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/bind_place_code_autofill_kind/interp.log (46 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 42–46 (PW- на строках 44):
    ```
         42: GRAPH-AFTER-END
         43: l2_eternal_driver: 42 checks, 0 roots
    >    44: PW-INT-EVAL 5
         45: graph: run answered 5
         46: 
    ```

## bind_place_code_autofill_private

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_code_autofill_private.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part4/bind_place_code_autofill_private.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:585337a78cdfda1f native:585337a78cdfda1f forced:585337a78cdfda1f`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/bind_place_code_autofill_private/interp.log (48 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 44–48 (PW- на строках 46):
    ```
         44: GRAPH-AFTER-END
         45: l2_eternal_driver: 42 checks, 0 roots
    >    46: PW-INT-EVAL 5
         47: graph: run answered 5
         48: 
    ```

## bind_place_code_autofill_source_private

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_code_autofill_source_private.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part3/bind_place_code_autofill_source_private.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:b4b86d3b15be2a2d native:b4b86d3b15be2a2d forced:b4b86d3b15be2a2d`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/bind_place_code_autofill_source_private/interp.log (48 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 44–48 (PW- на строках 46):
    ```
         44: GRAPH-AFTER-END
         45: l2_eternal_driver: 42 checks, 0 roots
    >    46: PW-INT-EVAL 5
         47: graph: run answered 5
         48: 
    ```

## bind_place_const

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_const.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part3/bind_place_const.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:a2fe1f92c063604e native:a2fe1f92c063604e forced:a2fe1f92c063604e`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/bind_place_const/interp.log (50 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 46–50 (PW- на строках 48):
    ```
         46: GRAPH-AFTER-END
         47: l2_eternal_driver: 42 checks, 0 roots
    >    48: PW-INT-EVAL 4
         49: graph: run answered 4
         50: 
    ```

## bind_place_const_fallback

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_const_fallback.lm3 (19 строк)
- Явные записи по пути и индексу: 1
  - строка 17 (путь): `shared\Observed\seen := a()`
    - объявление seen: строка 4: `int: seen 0`
    - правая часть: `a()`; вид: вызов a() (call)
- Вердикт (graph-part4/bind_place_const_fallback.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:f90a504ecdf55f1a native:f90a504ecdf55f1a forced:f90a504ecdf55f1a`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/bind_place_const_fallback/interp.log (56 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 52–56 (PW- на строках 54):
    ```
         52: GRAPH-AFTER-END
         53: l2_eternal_driver: 42 checks, 0 roots
    >    54: PW-INT-EVAL 4
         55: graph: run answered 4
         56: 
    ```

## bind_place_owner_refusal

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_owner_refusal.lm3 (16 строк)
- Явные записи по пути и индексу: 1
  - строка 14 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part1/bind_place_owner_refusal.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:f869c9d78c0b6916 native:f869c9d78c0b6916 forced:f869c9d78c0b6916`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/bind_place_owner_refusal/interp.log (42 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 38–42 (PW- на строках 40):
    ```
         38: GRAPH-AFTER-END
         39: l2_eternal_driver: 42 checks, 0 roots
    >    40: PW-INT-EVAL 3
         41: graph: run answered 3
         42: 
    ```

## bind_place_owner_refusal_own

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_owner_refusal_own.lm3 (12 строк)
- Явные записи по пути и индексу: 1
  - строка 10 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 4: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part2/bind_place_owner_refusal_own.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:17cca99e099df1a7 native:17cca99e099df1a7 forced:17cca99e099df1a7`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/bind_place_owner_refusal_own/interp.log (34 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 30–34 (PW- на строках 32):
    ```
         30: GRAPH-AFTER-END
         31: l2_eternal_driver: 42 checks, 0 roots
    >    32: PW-INT-EVAL 3
         33: graph: run answered 3
         34: 
    ```

## bind_place_required_absent

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_required_absent.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part4/bind_place_required_absent.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:56dfaadca391ffee native:56dfaadca391ffee forced:56dfaadca391ffee`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/bind_place_required_absent/interp.log (44 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 40–44 (PW- на строках 42):
    ```
         40: GRAPH-AFTER-END
         41: l2_eternal_driver: 42 checks, 0 roots
    >    42: PW-INT-EVAL 3
         43: graph: run answered 3
         44: 
    ```

## bind_place_required_inline

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_required_inline.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := work()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `work()`; вид: вызов work() (call)
- Вердикт (graph-part4/bind_place_required_inline.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:57f12521f401a212 native:57f12521f401a212 forced:57f12521f401a212`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/bind_place_required_inline/interp.log (38 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 34–38 (PW- на строках 36):
    ```
         34: GRAPH-AFTER-END
         35: l2_eternal_driver: 42 checks, 0 roots
    >    36: PW-INT-EVAL 5
         37: graph: run answered 5
         38: 
    ```

## bind_place_required_uninit

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/bind_place_required_uninit.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := caller()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `caller()`; вид: вызов caller() (call)
- Вердикт (graph-part2/bind_place_required_uninit.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:3a1f64b75b1bb683 native:3a1f64b75b1bb683 forced:3a1f64b75b1bb683`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/bind_place_required_uninit/interp.log (44 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 40–44 (PW- на строках 42):
    ```
         40: GRAPH-AFTER-END
         41: l2_eternal_driver: 42 checks, 0 roots
    >    42: PW-INT-EVAL 5
         43: graph: run answered 5
         44: 
    ```

## checks_reference_path_int_takes_structure

- Теги: PW-R11
- Программа: build2/opus-s2/stage-pwn01/tests/graph/checks_reference_path_int_takes_structure.lm3 (14 строк)
- Явные записи по пути и индексу: 2
  - строка 11 (путь): `shared\Observed\q := A[0]`
    - объявление q: строка 7: `@: q int`
    - правая часть: `A[0]`; вид: индексное чтение (index read; вне списка, reading)
  - строка 12 (путь): `shared\Observed\seen := 1`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `1`; вид: число (number literal)
- Вердикт (graph-part1/checks_reference_path_int_takes_structure.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:88c15e4750996ebe native:88c15e4750996ebe forced:88c15e4750996ebe`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/checks_reference_path_int_takes_structure/interp.log (44 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 40–44 (PW- на строках 42):
    ```
         40: GRAPH-AFTER-END
         41: l2_eternal_driver: 42 checks, 0 roots
    >    42: PW-R11
         43: graph: run answered 4
         44: 
    ```

## checks_reference_path_structure_takes_int

- Теги: PW-R11
- Программа: build2/opus-s2/stage-pwn01/tests/graph/checks_reference_path_structure_takes_int.lm3 (14 строк)
- Явные записи по пути и индексу: 2
  - строка 11 (путь): `shared\Observed\p := A[0]`
    - объявление p: строка 7: `@: p 0`
    - правая часть: `A[0]`; вид: индексное чтение (index read; вне списка, reading)
  - строка 12 (путь): `shared\Observed\seen := 1`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `1`; вид: число (number literal)
- Вердикт (graph-part2/checks_reference_path_structure_takes_int.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:c925bbe81a54c6ef native:c925bbe81a54c6ef forced:c925bbe81a54c6ef`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/checks_reference_path_structure_takes_int/interp.log (40 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 36–40 (PW- на строках 38):
    ```
         36: GRAPH-AFTER-END
         37: l2_eternal_driver: 42 checks, 0 roots
    >    38: PW-R11
         39: graph: run answered 4
         40: 
    ```

## codebody_own

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/codebody_own.lm3 (34 строк)
- Явные записи по пути и индексу: 4
  - строка 29 (путь): `shared\Observed\result := result`
    - объявление result: строка 4: `int: result 0`
    - объявление result: строка 21: `int: result delayed()`
    - правая часть: `result`; вид: int-имя (int name)
  - строка 30 (путь): `shared\Observed\held := held`
    - объявление held: строка 5: `int: held 0`
    - объявление held: строка 22: `int: held cleanup()`
    - правая часть: `held`; вид: int-имя (int name)
  - строка 31 (путь): `shared\Observed\after := after`
    - объявление after: строка 6: `int: after 0`
    - объявление after: строка 23: `int: after cleanup\data\late`
    - правая часть: `after`; вид: int-имя (int name)
  - строка 32 (путь): `shared\Observed\fields := fields`
    - объявление fields: строка 7: `int: fields 0`
    - объявление fields: строка 25: `int: fields length(inert\data)`
    - правая часть: `fields`; вид: int-имя (int name)
- Вердикт (graph-part4/codebody_own.verdict): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ans5 native:stop forced:stop | interp:610814c3dd407aa9 native:610814c3dd407aa9 forced:610814c3dd407aa9`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/codebody_own/interp.log (86 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 82–86 (PW- на строках 84):
    ```
         82: l2_eternal_driver: exit 5, expected 0
         83: l2_eternal_driver: 1 failed of 42
    >    84: PW-INT-EVAL 5
         85: graph: run answered 5
         86: 
    ```

## declarg_a01_literal_matched

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declarg_a01_literal_matched.lm3 (15 строк)
- Явные записи по пути и индексу: 1
  - строка 13 (путь): `shared\Observed\seen := g(int: b 5)`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `g(int: b 5)`; вид: вызов g() (call)
- Вердикт (graph-part1/declarg_a01_literal_matched.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:edf6bf419f82a2bb native:edf6bf419f82a2bb forced:edf6bf419f82a2bb`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declarg_a01_literal_matched/interp.log (36 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 32–36 (PW- на строках 34):
    ```
         32: GRAPH-AFTER-END
         33: l2_eternal_driver: 42 checks, 0 roots
    >    34: PW-INT-EVAL 4
         35: graph: run answered 4
         36: 
    ```

## declarg_a02_a04_unread

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declarg_a02_a04_unread.lm3 (19 строк)
- Явные записи по пути и индексу: 2
  - строка 11 (путь): `shared\Observed\calls := shared\Observed\calls + 1`
    - объявление calls: строка 7: `int: calls 0`
    - правая часть: `shared\Observed\calls + 1`; вид: выражение (expression)
  - строка 17 (путь): `shared\Observed\seen := g(int: b producer())`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `g(int: b producer())`; вид: вызов g() (call)
- Вердикт (graph-part2/declarg_a02_a04_unread.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:7f60e3679b23676f native:7f60e3679b23676f forced:7f60e3679b23676f`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/declarg_a02_a04_unread/interp.log (46 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 42–46 (PW- на строках 44):
    ```
         42: GRAPH-AFTER-END
         43: l2_eternal_driver: 42 checks, 0 roots
    >    44: PW-INT-EVAL 4
         45: graph: run answered 4
         46: 
    ```

## declarg_a06_named_on_own_position

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declarg_a06_named_on_own_position.lm3 (15 строк)
- Явные записи по пути и индексу: 1
  - строка 13 (путь): `shared\Observed\seen := h(int: x 5; 4)`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `h(int: x 5; 4)`; вид: вызов h() (call)
- Вердикт (graph-part4/declarg_a06_named_on_own_position.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:5124be04ed95791b native:5124be04ed95791b forced:5124be04ed95791b`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/declarg_a06_named_on_own_position/interp.log (36 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 32–36 (PW- на строках 34):
    ```
         32: GRAPH-AFTER-END
         33: l2_eternal_driver: 42 checks, 0 roots
    >    34: PW-INT-EVAL 4
         35: graph: run answered 4
         36: 
    ```

## declarg_a07_named_off_position_then_unnamed

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declarg_a07_named_off_position_then_unnamed.lm3 (13 строк)
- Явные записи по пути и индексу: 1
  - строка 11 (путь): `shared\Observed\seen := h(y := 4; 5)`
    - объявление seen: строка 4: `int: seen 0`
    - правая часть: `h(y := 4; 5)`; вид: вызов h() (call)
- Вердикт (graph-part1/declarg_a07_named_off_position_then_unnamed.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:cf29d0f836bc5e92 native:cf29d0f836bc5e92 forced:cf29d0f836bc5e92`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declarg_a07_named_off_position_then_unnamed/interp.log (36 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 32–36 (PW- на строках 34):
    ```
         32: GRAPH-AFTER-END
         33: l2_eternal_driver: 42 checks, 0 roots
    >    34: PW-INT-EVAL 5
         35: graph: run answered 5
         36: 
    ```

## declarg_a07c_form_after_off_position

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declarg_a07c_form_after_off_position.lm3 (18 строк)
- Явные записи по пути и индексу: 2
  - строка 9 (путь): `shared\Observed\calls := shared\Observed\calls + 1`
    - объявление calls: строка 5: `int: calls 0`
    - правая часть: `shared\Observed\calls + 1`; вид: выражение (expression)
  - строка 16 (путь): `shared\Observed\seen := h(y := 4; int: item producer())`
    - объявление seen: строка 4: `int: seen 0`
    - правая часть: `h(y := 4; int: item producer())`; вид: вызов h() (call)
- Вердикт (graph-part2/declarg_a07c_form_after_off_position.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:1df22cf14c87836f native:1df22cf14c87836f forced:1df22cf14c87836f`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/declarg_a07c_form_after_off_position/interp.log (50 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 46–50 (PW- на строках 48):
    ```
         46: GRAPH-AFTER-END
         47: l2_eternal_driver: 42 checks, 0 roots
    >    48: PW-INT-EVAL 5
         49: graph: run answered 5
         50: 
    ```

## declarg_int_by_outer_name

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declarg_int_by_outer_name.lm3 (19 строк)
- Явные записи по пути и индексу: 2
  - строка 11 (путь): `shared\Observed\calls := shared\Observed\calls + 1`
    - объявление calls: строка 7: `int: calls 0`
    - правая часть: `shared\Observed\calls + 1`; вид: выражение (expression)
  - строка 17 (путь): `shared\Observed\seen := g(b := int(b producer()))`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `g(b := int(b producer()))`; вид: вызов g() (call)
- Вердикт (graph-part1/declarg_int_by_outer_name.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:b6acf1c3243dd903 native:b6acf1c3243dd903 forced:b6acf1c3243dd903`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declarg_int_by_outer_name/interp.log (46 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 42–46 (PW- на строках 44):
    ```
         42: GRAPH-AFTER-END
         43: l2_eternal_driver: 42 checks, 0 roots
    >    44: PW-INT-EVAL 4
         45: graph: run answered 4
         46: 
    ```

## declarg_no_position_left

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declarg_no_position_left.lm3 (19 строк)
- Явные записи по пути и индексу: 2
  - строка 10 (путь): `shared\Observed\calls := shared\Observed\calls + 1`
    - объявление calls: строка 6: `int: calls 0`
    - правая часть: `shared\Observed\calls + 1`; вид: выражение (expression)
  - строка 17 (путь): `shared\Observed\seen := h(int: a 1; int: b 2)`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `h(int: a 1; int: b 2)`; вид: вызов h() (call)
- Вердикт (graph-part2/declarg_no_position_left.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:6f07e37c62b62886 native:6f07e37c62b62886 forced:6f07e37c62b62886`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/declarg_no_position_left/interp.log (50 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 46–50 (PW- на строках 48):
    ```
         46: GRAPH-AFTER-END
         47: l2_eternal_driver: 42 checks, 0 roots
    >    48: PW-INT-EVAL 5
         49: graph: run answered 5
         50: 
    ```

## declsel_b01b

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_b01b.lm3 (20 строк)
- Явные записи по пути и индексу: 1
  - строка 18 (путь): `shared\Observed\seen := f(5)`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `f(5)`; вид: вызов f() (call)
- Вердикт (graph-part4/declsel_b01b.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:866f63682ed2fdfc native:866f63682ed2fdfc forced:866f63682ed2fdfc`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/declsel_b01b/interp.log (44 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 40–44 (PW- на строках 42):
    ```
         40: GRAPH-AFTER-END
         41: l2_eternal_driver: 42 checks, 0 roots
    >    42: PW-INT-EVAL 3
         43: graph: run answered 3
         44: 
    ```

## declsel_b06

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_b06.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := g(b := 2; 5)`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `g(b := 2; 5)`; вид: вызов g() (call)
- Вердикт (graph-part1/declsel_b06.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:389f1d8fdc83ed23 native:389f1d8fdc83ed23 forced:389f1d8fdc83ed23`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declsel_b06/interp.log (38 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 34–38 (PW- на строках 36):
    ```
         34: GRAPH-AFTER-END
         35: l2_eternal_driver: 42 checks, 0 roots
    >    36: PW-INT-EVAL 5
         37: graph: run answered 5
         38: 
    ```

## declsel_b07

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_b07.lm3 (20 строк)
- Явные записи по пути и индексу: 1
  - строка 18 (путь): `shared\Observed\seen := g(int: b 2; 5)`
    - объявление seen: строка 8: `int: seen 0`
    - правая часть: `g(int: b 2; 5)`; вид: вызов g() (call)
- Вердикт (graph-part2/declsel_b07.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:73dcd6f200ff6c9c native:73dcd6f200ff6c9c forced:73dcd6f200ff6c9c`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/declsel_b07/interp.log (38 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 34–38 (PW- на строках 36):
    ```
         34: GRAPH-AFTER-END
         35: l2_eternal_driver: 42 checks, 0 roots
    >    36: PW-INT-EVAL 4
         37: graph: run answered 4
         38: 
    ```

## declsel_b08

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_b08.lm3 (19 строк)
- Явные записи по пути и индексу: 1
  - строка 17 (путь): `shared\Observed\seen := g(int: b 2)`
    - объявление seen: строка 7: `int: seen 0`
    - правая часть: `g(int: b 2)`; вид: вызов g() (call)
- Вердикт (graph-part3/declsel_b08.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:332a9fb94471284c native:332a9fb94471284c forced:332a9fb94471284c`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/declsel_b08/interp.log (38 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 34–38 (PW- на строках 36):
    ```
         34: GRAPH-AFTER-END
         35: l2_eternal_driver: 42 checks, 0 roots
    >    36: PW-INT-EVAL 4
         37: graph: run answered 4
         38: 
    ```

## declsel_both_readings

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_both_readings.lm2 (19 строк)
- Явные записи по пути и индексу: 1
  - строка 17 (путь): `shared\Observed\via_whole := frame_value(Env\Pass)`
    - объявление via_whole: строка 10: `int: via_whole 0`
    - правая часть: `frame_value(Env\Pass)`; вид: вызов frame_value() (call)
- Вердикт (graph-part1/declsel_both_readings.verdict): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ans3 native:stop forced:stop | interp:b2910fe4ec81be9a native:b2910fe4ec81be9a forced:b2910fe4ec81be9a`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declsel_both_readings/interp.log (64 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 60–64 (PW- на строках 62):
    ```
         60: GRAPH-AFTER-END
         61: l2_eternal_driver: 42 checks, 0 roots
    >    62: PW-INT-EVAL 3
         63: graph: run answered 3
         64: 
    ```

## declsel_fncall_self_measure

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_fncall_self_measure.lm3 (15 строк)
- Явные записи по пути и индексу: 1
  - строка 13 (путь): `shared\Observed\seen := fncall(int; Self)`
    - объявление seen: строка 7: `int: seen 0`
    - правая часть: `fncall(int; Self)`; вид: вызов fncall() (call)
- Вердикт (graph-part4/declsel_fncall_self_measure.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:9672d2bf5613c764 native:9672d2bf5613c764 forced:9672d2bf5613c764`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/declsel_fncall_self_measure/interp.log (34 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 30–34 (PW- на строках 32):
    ```
         30: GRAPH-AFTER-END
         31: l2_eternal_driver: 42 checks, 0 roots
    >    32: PW-INT-EVAL 4
         33: graph: run answered 4
         34: 
    ```

## declsel_g01

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_g01.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := g(S)`
    - объявление seen: строка 8: `int: seen 0`
    - правая часть: `g(S)`; вид: вызов g() (call)
- Вердикт (graph-part1/declsel_g01.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:bc84f3ced7275b7d native:bc84f3ced7275b7d forced:bc84f3ced7275b7d`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declsel_g01/interp.log (34 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 30–34 (PW- на строках 32):
    ```
         30: GRAPH-AFTER-END
         31: l2_eternal_driver: 42 checks, 0 roots
    >    32: PW-INT-EVAL 3
         33: graph: run answered 3
         34: 
    ```

## declsel_g02

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_g02.lm3 (20 строк)
- Явные записи по пути и индексу: 1
  - строка 18 (путь): `shared\Observed\seen := g(S)`
    - объявление seen: строка 9: `int: seen 0`
    - правая часть: `g(S)`; вид: вызов g() (call)
- Вердикт (graph-part2/declsel_g02.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:7e0cf025bb5641e6 native:7e0cf025bb5641e6 forced:7e0cf025bb5641e6`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/declsel_g02/interp.log (40 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 36–40 (PW- на строках 38):
    ```
         36: GRAPH-AFTER-END
         37: l2_eternal_driver: 42 checks, 0 roots
    >    38: PW-INT-EVAL 3
         39: graph: run answered 3
         40: 
    ```

## declsel_t02c

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_t02c.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := h(One)`
    - объявление seen: строка 9: `int: seen 0`
    - правая часть: `h(One)`; вид: вызов h() (call)
- Вердикт (graph-part1/declsel_t02c.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:47d9b803e1787e27 native:47d9b803e1787e27 forced:47d9b803e1787e27`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declsel_t02c/interp.log (34 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 30–34 (PW- на строках 32):
    ```
         30: GRAPH-AFTER-END
         31: l2_eternal_driver: 42 checks, 0 roots
    >    32: PW-INT-EVAL 4
         33: graph: run answered 4
         34: 
    ```

## declsel_t02d

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_t02d.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := h(One)`
    - объявление seen: строка 9: `int: seen 0`
    - правая часть: `h(One)`; вид: вызов h() (call)
- Вердикт (graph-part2/declsel_t02d.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:6ed799d5b549680f native:6ed799d5b549680f forced:6ed799d5b549680f`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/declsel_t02d/interp.log (34 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 30–34 (PW- на строках 32):
    ```
         30: GRAPH-AFTER-END
         31: l2_eternal_driver: 42 checks, 0 roots
    >    32: PW-INT-EVAL 4
         33: graph: run answered 4
         34: 
    ```

## declsel_t13

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_t13.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := f(7)`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `f(7)`; вид: вызов f() (call)
- Вердикт (graph-part1/declsel_t13.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:aa6a669bd4d9b916 native:aa6a669bd4d9b916 forced:aa6a669bd4d9b916`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/declsel_t13/interp.log (38 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 34–38 (PW- на строках 36):
    ```
         34: GRAPH-AFTER-END
         35: l2_eternal_driver: 42 checks, 0 roots
    >    36: PW-INT-EVAL 5
         37: graph: run answered 5
         38: 
    ```

## declsel_t14

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/declsel_t14.lm3 (20 строк)
- Явные записи по пути и индексу: 1
  - строка 18 (путь): `shared\Observed\seen := f(5)`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `f(5)`; вид: вызов f() (call)
- Вердикт (graph-part2/declsel_t14.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:82005106c81d8eff native:82005106c81d8eff forced:82005106c81d8eff`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/declsel_t14/interp.log (44 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 40–44 (PW- на строках 42):
    ```
         40: GRAPH-AFTER-END
         41: l2_eternal_driver: 42 checks, 0 roots
    >    42: PW-INT-EVAL 3
         43: graph: run answered 3
         44: 
    ```

## marks_code_dynamic_private

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/marks_code_dynamic_private.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := peek()`
    - объявление seen: строка 7: `int: seen 0`
    - правая часть: `peek()`; вид: вызов peek() (call)
- Вердикт (graph-part2/marks_code_dynamic_private.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:a5115dfe1c91450a native:a5115dfe1c91450a forced:a5115dfe1c91450a`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/marks_code_dynamic_private/interp.log (46 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 42–46 (PW- на строках 44):
    ```
         42: GRAPH-AFTER-END
         43: l2_eternal_driver: 42 checks, 0 roots
    >    44: PW-INT-EVAL 3
         45: graph: run answered 3
         46: 
    ```

## marks_data_dynamic_private

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/marks_data_dynamic_private.lm3 (18 строк)
- Явные записи по пути и индексу: 1
  - строка 16 (путь): `shared\Observed\seen := peek()`
    - объявление seen: строка 8: `int: seen 0`
    - правая часть: `peek()`; вид: вызов peek() (call)
- Вердикт (graph-part2/marks_data_dynamic_private.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:5e595a7d27b4712a native:5e595a7d27b4712a forced:5e595a7d27b4712a`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/marks_data_dynamic_private/interp.log (44 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 40–44 (PW- на строках 42):
    ```
         40: GRAPH-AFTER-END
         41: l2_eternal_driver: 42 checks, 0 roots
    >    42: PW-INT-EVAL 3
         43: graph: run answered 3
         44: 
    ```

## marks_ref_code_undeclared_read

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/marks_ref_code_undeclared_read.lm3 (16 строк)
- Явные записи по пути и индексу: 1
  - строка 14 (путь): `shared\Observed\seen := peek()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `peek()`; вид: вызов peek() (call)
- Вердикт (graph-part2/marks_ref_code_undeclared_read.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:bfdf6d9ddf4d94c8 native:bfdf6d9ddf4d94c8 forced:bfdf6d9ddf4d94c8`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/marks_ref_code_undeclared_read/interp.log (40 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 36–40 (PW- на строках 38):
    ```
         36: GRAPH-AFTER-END
         37: l2_eternal_driver: 42 checks, 0 roots
    >    38: PW-INT-EVAL 3
         39: graph: run answered 3
         40: 
    ```

## path_write_double_field

- Теги: PW-KIND; PW-L3-KIND
- Программа: build2/opus-s2/stage-pwn01/tests/graph/path_write_double_field.lm3 (11 строк)
- Явные записи по пути и индексу: 1
  - строка 9 (путь): `shared\Values\d := 2.5`
    - объявление d: строка 5: `double: d 0.5`
    - правая часть: `2.5`; вид: число (number literal)
- Вердикт (graph-part3/path_write_double_field.verdict): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ans4 native:stop forced:stop | interp:4a9a3413562514f7 native:4a9a3413562514f7 forced:4a9a3413562514f7`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/path_write_double_field/interp.log (26 строк), строк PW-: 1
- Теги против interp.log: в тегах, но не в логе: PW-L3-KIND; в логе, но не в тегах: нет
  - блок строк 22–26 (PW- на строках 24):
    ```
         22: l2_eternal_driver: exit 4, expected 0
         23: l2_eternal_driver: 1 failed of 42
    >    24: PW-KIND
         25: graph: run answered 4
         26: 
    ```

## private_path_write

- Теги: PW-DESCENT
- Программа: build2/opus-s2/stage-pwn01/tests/graph/private_path_write.lm3 (36 строк)
- Явные записи по пути и индексу: 5
  - строка 30 (путь): `shared\Library\x := 33`
    - объявление x: строка 5: `private: (int: x 10)`
    - объявление x: строка 17: `private: (int: x 20)`
    - объявление x: строка 22: `int: x 20`
    - объявление x: строка 25: `fn: DataPrivate (private: (int: x 20)) int`
    - правая часть: `33`; вид: число (number literal)
  - строка 31 (путь): `shared\Observed\private_result := CodePrivate()`
    - объявление private_result: строка 10: `int: private_result 0`
    - правая часть: `CodePrivate()`; вид: вызов CodePrivate() (call)
  - строка 32 (путь): `shared\Observed\public_result := CodePublic()`
    - объявление public_result: строка 11: `int: public_result 0`
    - правая часть: `CodePublic()`; вид: вызов CodePublic() (call)
  - строка 33 (путь): `shared\Observed\library_source := shared\Library\x`
    - объявление library_source: строка 12: `int: library_source 0`
    - правая часть: `shared\Library\x`; вид: путь чтения (path read; вне списка, reading)
  - строка 34 (путь): `shared\Observed\header_result := DataPrivate()`
    - объявление header_result: строка 13: `int: header_result 0`
    - правая часть: `DataPrivate()`; вид: вызов DataPrivate() (call)
- Вердикт (graph-part2/private_path_write.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ok native:ok forced:ok | interp:9812c094a706a96e native:9812c094a706a96e forced:9812c094a706a96e`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/private_path_write/interp.log (90 строк), строк PW-: 6
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: PW-ROUTE
  - блок строк 82–90 (PW- на строках 84, 85, 86, 87, 88, 89):
    ```
         82: GRAPH-AFTER-END
         83: l2_eternal_driver: 42 checks, 0 roots
    >    84: PW-DESCENT
    >    85: PW-ROUTE path
    >    86: PW-ROUTE path
    >    87: PW-ROUTE path
    >    88: PW-ROUTE path
    >    89: PW-ROUTE path
         90: 
    ```

## received_assignment_snapshots

- Теги: PW-CONTRACT2
- Программа: build2/opus-s2/stage-pwn01/tests/graph/received_assignment_snapshots.lm3 (31 строк)
- Явные записи по пути и индексу: 5
  - строка 9 (путь): `node\k := 8`
    - объявление k: строка 4: `int: k 5`
    - правая часть: `8`; вид: число (number literal)
  - строка 10 (путь): `node\calls := node\calls + 1`
    - объявление calls: строка 7: `int: calls 0`
    - правая часть: `node\calls + 1`; вид: выражение (expression)
  - строка 15 (путь): `node\out := (k)`
    - объявление out: строка 5: `int: out 0`
    - правая часть: `(k)`; вид: структура или группа ( … ) (Structure or group)
  - строка 18 (путь): `node\held := (k)`
    - объявление held: строка 6: `@: held ()`
    - правая часть: `(k)`; вид: структура или группа ( … ) (Structure or group)
  - строка 26 (путь): `State\data\k := 5`
    - объявление k: строка 4: `int: k 5`
    - правая часть: `5`; вид: число (number literal)
- Вердикт (graph-part1/received_assignment_snapshots.verdict): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ok native:ok forced:ok | interp:4b2985b9e61bc2e7 native:4b2985b9e61bc2e7 forced:4b2985b9e61bc2e7`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/received_assignment_snapshots/interp.log (84 строк), строк PW-: 4
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: PW-ROUTE
  - блок строк 78–84 (PW- на строках 80, 81, 82, 83):
    ```
         78: GRAPH-AFTER-END
         79: l2_eternal_driver: 42 checks, 0 roots
    >    80: PW-ROUTE path
    >    81: PW-ROUTE path
    >    82: PW-CONTRACT2
    >    83: PW-ROUTE path
         84: 
    ```

## received_structure_values

- Теги: PW-CONTRACT2
- Программа: build2/opus-s2/stage-pwn01/tests/graph/received_structure_values.lm3 (48 строк)
- Явные записи по пути и индексу: 3
  - строка 5 (путь): `node\calls := node\calls + 1`
    - объявление calls: строка 3: `int: calls 0`
    - правая часть: `node\calls + 1`; вид: выражение (expression)
  - строка 16 (путь): `data\held := (missing_path)`
    - объявление held: строка 12: `sub: Own () (@: held (int: p touch()); int: seen 0; int: replaced 0; int: path_seen 0)`
    - объявление held: строка 22: `@: D (@: held Missing; int: seen 0)`
    - объявление held: строка 23: `@: Code (@: held (int: p touch()); seen := length(held))`
    - правая часть: `(missing_path)`; вид: структура или группа ( … ) (Structure or group)
  - строка 35 (индекс): `Slots[0] := (int: p touch())`
    - объявление Slots: строка 34: `@: Slots (Cell())`
    - правая часть: `(int: p touch())`; вид: структура или группа ( … ) (Structure or group)
- Вердикт (graph-part3/received_structure_values.verdict): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ans5 native:stop forced:stop | interp:857123a67f59e917 native:857123a67f59e917 forced:857123a67f59e917`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/received_structure_values/interp.log (171 строк), строк PW-: 2
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: PW-ROUTE
  - блок строк 166–171 (PW- на строках 168, 169):
    ```
        166: l2_eternal_driver: exit 5, expected 0
        167: l2_eternal_driver: 1 failed of 42
    >   168: PW-CONTRACT2
    >   169: PW-ROUTE path
        170: graph: run answered 5
        171: 
    ```

## sc_result_at_name_data

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/sc_result_at_name_data.lm3 (17 строк)
- Явные записи по пути и индексу: 2
  - строка 10 (путь): `node\seen := 1`
    - объявление seen: строка 7: `int: seen 0`
    - правая часть: `1`; вид: число (number literal)
  - строка 16 (путь): `node\r := D\C()`
    - объявление r: строка 5: `int: r 0`
    - правая часть: `D\C()`; вид: вызов по пути D\C() (call by path)
- Вердикт (graph-part4/sc_result_at_name_data.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:4584931ef0e22af7 native:4584931ef0e22af7 forced:4584931ef0e22af7`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/sc_result_at_name_data/interp.log (28 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 24–28 (PW- на строках 26):
    ```
         24: GRAPH-AFTER-END
         25: l2_eternal_driver: 42 checks, 0 roots
    >    26: PW-INT-EVAL 5
         27: graph: run answered 5
         28: 
    ```

## sc_result_bare_return

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/sc_result_bare_return.lm3 (14 строк)
- Явные записи по пути и индексу: 2
  - строка 9 (путь): `node\seen := 1`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `1`; вид: число (number literal)
  - строка 13 (путь): `node\r := D\C()`
    - объявление r: строка 4: `int: r 0`
    - правая часть: `D\C()`; вид: вызов по пути D\C() (call by path)
- Вердикт (graph-part3/sc_result_bare_return.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:1a25ec0f3c69b647 native:1a25ec0f3c69b647 forced:1a25ec0f3c69b647`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/sc_result_bare_return/interp.log (23 строк), строк PW-: 2
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: PW-ROUTE
  - блок строк 18–23 (PW- на строках 20, 21):
    ```
         18: GRAPH-AFTER-END
         19: l2_eternal_driver: 42 checks, 0 roots
    >    20: PW-ROUTE path
    >    21: PW-INT-EVAL 5
         22: graph: run answered 5
         23: 
    ```

## sc_result_end_without_return

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/sc_result_end_without_return.lm3 (13 строк)
- Явные записи по пути и индексу: 2
  - строка 9 (путь): `node\seen := 1`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `1`; вид: число (number literal)
  - строка 12 (путь): `node\r := D\C()`
    - объявление r: строка 4: `int: r 0`
    - правая часть: `D\C()`; вид: вызов по пути D\C() (call by path)
- Вердикт (graph-part1/sc_result_end_without_return.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:b20237bb4abb1b06 native:b20237bb4abb1b06 forced:b20237bb4abb1b06`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/sc_result_end_without_return/interp.log (23 строк), строк PW-: 2
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: PW-ROUTE
  - блок строк 18–23 (PW- на строках 20, 21):
    ```
         18: GRAPH-AFTER-END
         19: l2_eternal_driver: 42 checks, 0 roots
    >    20: PW-ROUTE path
    >    21: PW-INT-EVAL 5
         22: graph: run answered 5
         23: 
    ```

## sc_result_missing_contract

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/sc_result_missing_contract.lm3 (13 строк)
- Явные записи по пути и индексу: 2
  - строка 8 (путь): `node\seen := 1`
    - объявление seen: строка 6: `int: seen 0`
    - правая часть: `1`; вид: число (number literal)
  - строка 12 (путь): `node\r := D\C()`
    - объявление r: строка 4: `int: r 0`
    - правая часть: `D\C()`; вид: вызов по пути D\C() (call by path)
- Вердикт (graph-part2/sc_result_missing_contract.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:f343c75328682d38 native:f343c75328682d38 forced:f343c75328682d38`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/sc_result_missing_contract/interp.log (26 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 22–26 (PW- на строках 24):
    ```
         22: GRAPH-AFTER-END
         23: l2_eternal_driver: 42 checks, 0 roots
    >    24: PW-INT-EVAL 5
         25: graph: run answered 5
         26: 
    ```

## sc_result_return_at_code

- Теги: PW-INT-EVAL 2
- Программа: build2/opus-s2/stage-pwn01/tests/graph/sc_result_return_at_code.lm3 (18 строк)
- Явные записи по пути и индексу: 2
  - строка 11 (путь): `node\seen := 1`
    - объявление seen: строка 8: `int: seen 0`
    - правая часть: `1`; вид: число (number literal)
  - строка 17 (путь): `node\r := D\C()`
    - объявление r: строка 6: `int: r 0`
    - правая часть: `D\C()`; вид: вызов по пути D\C() (call by path)
- Вердикт (graph-part1/sc_result_return_at_code.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans2 native:stop forced:stop | interp:4d198cea5d44d54c native:4d198cea5d44d54c forced:4d198cea5d44d54c`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/sc_result_return_at_code/interp.log (29 строк), строк PW-: 2
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: PW-ROUTE
  - блок строк 24–29 (PW- на строках 26, 27):
    ```
         24: GRAPH-AFTER-END
         25: l2_eternal_driver: 42 checks, 0 roots
    >    26: PW-ROUTE path
    >    27: PW-INT-EVAL 2
         28: graph: run answered 2
         29: 
    ```

## sc_result_type_mismatch

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/sc_result_type_mismatch.lm3 (16 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `node\r := D\C()`
    - объявление r: строка 5: `int: r 0`
    - правая часть: `D\C()`; вид: вызов по пути D\C() (call by path)
- Вердикт (graph-part2/sc_result_type_mismatch.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans4 native:stop forced:stop | interp:d68b48bc8cffcbdb native:d68b48bc8cffcbdb forced:d68b48bc8cffcbdb`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/sc_result_type_mismatch/interp.log (30 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 26–30 (PW- на строках 28):
    ```
         26: GRAPH-AFTER-END
         27: l2_eternal_driver: 42 checks, 0 roots
    >    28: PW-INT-EVAL 4
         29: graph: run answered 4
         30: 
    ```

## select_computed_opened

- Теги: PW-INT-EVAL 4
- Программа: build2/opus-s2/stage-pwn01/tests/graph/select_computed_opened.lm3 (16 строк)
- Явные записи по пути и индексу: 1
  - строка 14 (путь): `shared\Observed\seen := f(merge(A; B))`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `f(merge(A; B))`; вид: вызов f() (call)
- Вердикт (graph-part2/select_computed_opened.verdict): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ans4 native:stop forced:stop | interp:7397dfa6536afa2d native:7397dfa6536afa2d forced:7397dfa6536afa2d`
- interp.log: build2/opus-s2/pwn01/graph-part2/graph-rows/select_computed_opened/interp.log (50 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 46–50 (PW- на строках 48):
    ```
         46: l2_eternal_driver: exit 4, expected 0
         47: l2_eternal_driver: 1 failed of 42
    >    48: PW-INT-EVAL 4
         49: graph: run answered 4
         50: 
    ```

## select_nested_inner_ambiguous

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/select_nested_inner_ambiguous.lm3 (25 строк)
- Явные записи по пути и индексу: 2
  - строка 10 (путь): `shared\Observed\seen := shared\Observed\seen + 1`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `shared\Observed\seen + 1`; вид: выражение (expression)
  - строка 23 (путь): `shared\Observed\r := g(h(tick()))`
    - объявление r: строка 6: `int: r 0`
    - правая часть: `g(h(tick()))`; вид: вызов g() (call)
- Вердикт (graph-part4/select_nested_inner_ambiguous.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop | interp:1e95e15bd7824887 native:1e95e15bd7824887 forced:1e95e15bd7824887`
- interp.log: build2/opus-s2/pwn01/graph-part4/graph-rows/select_nested_inner_ambiguous/interp.log (68 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 64–68 (PW- на строках 66):
    ```
         64: GRAPH-AFTER-END
         65: l2_eternal_driver: 42 checks, 0 roots
    >    66: PW-INT-EVAL 3
         67: graph: run answered 3
         68: 
    ```

## select_receiver_sole_ref

- Теги: PW-INT-EVAL 3
- Программа: build2/opus-s2/stage-pwn01/tests/graph/select_receiver_sole_ref.lm3 (17 строк)
- Явные записи по пути и индексу: 1
  - строка 15 (путь): `shared\Observed\seen := f(merge(A; B))`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `f(merge(A; B))`; вид: вызов f() (call)
- Вердикт (graph-part3/select_receiver_sole_ref.verdict): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ans3 native:stop forced:stop | interp:79ede0fc7bee3851 native:79ede0fc7bee3851 forced:79ede0fc7bee3851`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/select_receiver_sole_ref/interp.log (54 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 50–54 (PW- на строках 52):
    ```
         50: l2_eternal_driver: exit 3, expected 0
         51: l2_eternal_driver: 1 failed of 42
    >    52: PW-INT-EVAL 3
         53: graph: run answered 3
         54: 
    ```

## select_required_none

- Теги: PW-INT-EVAL 5
- Программа: build2/opus-s2/stage-pwn01/tests/graph/select_required_none.lm3 (15 строк)
- Явные записи по пути и индексу: 1
  - строка 13 (путь): `shared\Observed\seen := f()`
    - объявление seen: строка 5: `int: seen 0`
    - правая часть: `f()`; вид: вызов f() (call)
- Вердикт (graph-part3/select_required_none.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans5 native:stop forced:stop | interp:79b72aa41bcb3841 native:79b72aa41bcb3841 forced:79b72aa41bcb3841`
- interp.log: build2/opus-s2/pwn01/graph-part3/graph-rows/select_required_none/interp.log (38 строк), строк PW-: 1
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: нет
  - блок строк 34–38 (PW- на строках 36):
    ```
         34: GRAPH-AFTER-END
         35: l2_eternal_driver: 42 checks, 0 roots
    >    36: PW-INT-EVAL 5
         37: graph: run answered 5
         38: 
    ```

## uninit_reference_visibility

- Теги: PW-REF-NUMBER checked
- Программа: build2/opus-s2/stage-pwn01/tests/graph/uninit_reference_visibility.lm3 (43 строк)
- Явные записи по пути и индексу: 10
  - строка 24 (путь): `data\before_write := typeof(D[0])`
    - объявление before_write: строка 9: `int: before_write 0`
    - объявление before_write: строка 19: `int: before_write 0`
    - объявление before_write: строка 31: `int: before_write build\data\before_write`
    - правая часть: `typeof(D[0])`; вид: вызов typeof() (call)
  - строка 25 (путь): `D\p := @(data\i)`
    - объявление p: строка 16: `@: p int`
    - правая часть: `@(data\i)`; вид: ссылка @x (reference)
  - строка 26 (путь): `data\after_set := typeof(D[0])`
    - объявление after_set: строка 10: `int: after_set 0`
    - объявление after_set: строка 20: `int: after_set 0`
    - объявление after_set: строка 32: `int: after_set build\data\after_set`
    - правая часть: `typeof(D[0])`; вид: вызов typeof() (call)
  - строка 27 (путь): `data\seen := \(D\p)`
    - объявление seen: строка 12: `int: seen 0`
    - объявление seen: строка 22: `int: seen 0`
    - объявление seen: строка 34: `int: seen build\data\seen`
    - правая часть: `\(D\p)`; вид: путь чтения (path read; вне списка, reading)
  - строка 28 (путь): `D\p := 0`
    - объявление p: строка 16: `@: p int`
    - правая часть: `0`; вид: число (number literal)
  - строка 29 (путь): `data\after_null := typeof(D[0])`
    - объявление after_null: строка 11: `int: after_null 0`
    - объявление after_null: строка 21: `int: after_null 0`
    - объявление after_null: строка 33: `int: after_null build\data\after_null`
    - правая часть: `typeof(D[0])`; вид: вызов typeof() (call)
  - строка 38 (путь): `sink\Observed\before_write := node\before_write`
    - объявление before_write: строка 9: `int: before_write 0`
    - объявление before_write: строка 19: `int: before_write 0`
    - объявление before_write: строка 31: `int: before_write build\data\before_write`
    - правая часть: `node\before_write`; вид: путь чтения (path read; вне списка, reading)
  - строка 39 (путь): `sink\Observed\after_set := node\after_set`
    - объявление after_set: строка 10: `int: after_set 0`
    - объявление after_set: строка 20: `int: after_set 0`
    - объявление after_set: строка 32: `int: after_set build\data\after_set`
    - правая часть: `node\after_set`; вид: путь чтения (path read; вне списка, reading)
  - строка 40 (путь): `sink\Observed\after_null := node\after_null`
    - объявление after_null: строка 11: `int: after_null 0`
    - объявление after_null: строка 21: `int: after_null 0`
    - объявление after_null: строка 33: `int: after_null build\data\after_null`
    - правая часть: `node\after_null`; вид: путь чтения (path read; вне списка, reading)
  - строка 41 (путь): `sink\Observed\seen := node\seen`
    - объявление seen: строка 12: `int: seen 0`
    - объявление seen: строка 22: `int: seen 0`
    - объявление seen: строка 34: `int: seen build\data\seen`
    - правая часть: `node\seen`; вид: путь чтения (path read; вне списка, reading)
- Вердикт (graph-part1/uninit_reference_visibility.verdict): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ok native:ok forced:ok | interp:cce21545794b8e16 native:cce21545794b8e16 forced:cce21545794b8e16`
- interp.log: build2/opus-s2/pwn01/graph-part1/graph-rows/uninit_reference_visibility/interp.log (93 строк), строк PW-: 11
- Теги против interp.log: теги есть в логе; в логе, но не в тегах: PW-ROUTE
  - блок строк 80–93 (PW- на строках 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92):
    ```
         80: GRAPH-AFTER-END
         81: l2_eternal_driver: 42 checks, 0 roots
    >    82: PW-ROUTE path
    >    83: PW-ROUTE path
    >    84: PW-ROUTE path
    >    85: PW-ROUTE path
    >    86: PW-REF-NUMBER checked
    >    87: PW-ROUTE path
    >    88: PW-ROUTE path
    >    89: PW-ROUTE path
    >    90: PW-ROUTE path
    >    91: PW-ROUTE path
    >    92: PW-ROUTE path
         93: 
    ```

