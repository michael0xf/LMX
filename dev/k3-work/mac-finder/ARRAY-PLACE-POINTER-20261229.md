# Указатель на массив в месте массива (тексты, 29 декабря 2026)

## Итог
По строгим формам (`p := u`, `p .: u`, `p[a:b] := u`, `(p q) := (u v)`, `p :[N]T u`) в текстах не найдено ни одной строки. Проверено на 4000 файлах: `html/` (md: только код в ``` и инлайн-код в обратных кавычках), `docs/spec`, `docs/com.mtk.map`, `docs/core_catalog`, `lmx-dev/libraries` (`.lm2`, `.lmx`, `.md`). Сгенерированные копии и `lmx-dev/old` не считались (как просил mac-numbers); `html/` считан как есть.

## Таблица: файл:строка | строка | тип указателя (строка объявления)
Пусто — строгих совпадений нет.

## Кандидаты, отброшенные как шум
- `return: u` с результатом `[]T` — 32 срабатывания, из них реальных `[]T` нет: результаты `@[]@`, `@`, `int`, `@MapBytesModel`. Единственный `return: []char` (`docs/com.mtk.map/src/bytes.lmx:770`, `return: result`) — ложный: имя `result` объявлено как `:@[]@int` в другом методе того же файла (`bytes.lmx:654`), поиск по имени в файле не различает методы.
- `f(u)` с `u` — указатель на массив, вход функции — 1678 срабатываний. Вход не проверялся (нет сопоставления с объявлением `:[]T` метода), поэтому эта форма не посчитана как найденная; список не приведён.

## Где и каким шаблоном искал (проверяемо)
1. Указатели: `(?<![\w.])([A-Za-z_]\w*)\s*:@\s*\[[^\]]*\]\s*[A-Za-z_]?` — объявления `имя :@[…]T`, включая `:@[N]T`.
2. Места массива: `([A-Za-z_]\w*)\s*:\s*\[[^\]]*\]\s*[A-Za-z_]` (без `@`).
3. Присваивание: `^([A-Za-z_]\w*)\s*(\[[^\]]*\])?\s*(:=|\.:)\s*(.+)$`, где левая часть — место массива, правая — указатель той же строки-области (имя из декларации того же файла) или `@имя` массива.
4. Кортеж: `^\(\s*(…)\s*\)\s*:=\s*\(\s*(…)\s*\)$`.
5. Объявление со значением: `^([A-Za-z_]\w*)\s*:\[[^\]]*\]\s*[A-Za-z_]\w*\s+([A-Za-z_]\w*)\s*$`.
6. Возврат: `^return:\s*([A-Za-z_]\w*)\s*$`.
7. Вызов: `\b([A-Za-z_]\w*)\(\s*([A-Za-z_]\w*)\s*\)`.

Проверка шаблона: на синтетическом файле (`u :@[]int`; `p :[3]int …`; `p := u`; `p .: u`; `q :[3]int u`) шаблон нашёл все три строки (присваивание, `.:`, объявление со значением). В текстах — 0.

Ограничение: имя сопоставляется в пределах одного файла без учёта метода; поэтому кандидаты из п. 6 и 7 ненадёжны.

## Тесты и программы ядра (lmx-dev/kernel-3/tests и programs, включая строки внутри литералов)

Тот же шаблон, что выше, плюс: строки внутри двойных кавычек разворачиваются (`\n` в переводы строк, `\"` в кавычку), и каждая строка литерала проверяется как отдельный текст. Имя объединяет строку с таблицей `tools/lmx_dev/acceptance_cases.tsv` (HEAD) по имени файла.

Строгие формы (`p := u`, `p .: u`, `p[a:b] := u`, `(p q) := (u v)`, `p :[N]T u`), где левая часть — место массива, а правая — указатель: **0** в коде и в строках.

Найденные формы `p := @a` (слева любое место, справа адрес массива): 211 (177 в коде, 34 в строках литералов), в 145 файлах; все 145 файлов есть в таблице приёмки.

Место массива, получающее адрес (единственное по левой части `:[N]T`/`:[]T`): `lmx-dev/kernel-3/programs/array_pointer_refused.lm2:10` — `u := @b` (программа про отказ, см. имя строки).


| файл:строка | где | строка | форма | имя строки таблицы |
|---|---|---|---|---|
| lmx-dev/kernel-3/programs/array_depth_assign_address.lm2:8 | code | `p := @x` | address-any-lhs | array_depth_assign_address |
| lmx-dev/kernel-3/programs/array_depth_assign_address_letter.lm2:8 | code | `p := @x` | address-any-lhs | array_depth_assign_address_letter |
| lmx-dev/kernel-3/programs/array_elements_assigned.lm2:7 | code | `u := @a` | address-any-lhs | array_elements_assigned |
| lmx-dev/kernel-3/programs/array_list_pointer.lm2:31 | code | `Box\units := @a` | address-any-lhs | array_list_pointer |
| lmx-dev/kernel-3/programs/array_place_compared.lm2:35 | code | `u := @a` | address-any-lhs | array_place_compared |
| lmx-dev/kernel-3/programs/array_pointer.lm2:27 | code | `p := @u` | address-any-lhs | array_pointer |
| lmx-dev/kernel-3/programs/array_pointer.lm2:42 | code | `p := @u` | address-any-lhs | array_pointer |
| lmx-dev/kernel-3/programs/array_pointer.lm2:46 | code | `later := @b` | address-any-lhs | array_pointer |
| lmx-dev/kernel-3/programs/array_pointer_compare_field.lm2:13 | code | `Box\units := @a` | address-any-lhs | array_pointer_compare_field |
| lmx-dev/kernel-3/programs/array_pointer_compare_field.lm2:14 | code | `Box\other := @a` | address-any-lhs | array_pointer_compare_field |
| lmx-dev/kernel-3/programs/array_pointer_compare_field.lm2:21 | code | `Box\other := @b` | address-any-lhs | array_pointer_compare_field |
| lmx-dev/kernel-3/programs/array_pointer_compare_field_letter.lm2:13 | code | `Box\units := @a` | address-any-lhs | array_pointer_compare_field_letter |
| lmx-dev/kernel-3/programs/array_pointer_compare_field_letter.lm2:14 | code | `Box\other := @a` | address-any-lhs | array_pointer_compare_field_letter |
| lmx-dev/kernel-3/programs/array_pointer_compare_field_letter.lm2:21 | code | `Box\other := @b` | address-any-lhs | array_pointer_compare_field_letter |
| lmx-dev/kernel-3/programs/array_pointer_compare_local.lm2:12 | code | `u := @a` | address-any-lhs | array_pointer_compare_local |
| lmx-dev/kernel-3/programs/array_pointer_compare_local.lm2:13 | code | `v := @a` | address-any-lhs | array_pointer_compare_local |
| lmx-dev/kernel-3/programs/array_pointer_compare_local.lm2:20 | code | `v := @b` | address-any-lhs | array_pointer_compare_local |
| lmx-dev/kernel-3/programs/array_pointer_compare_local_letter.lm2:12 | code | `u := @a` | address-any-lhs | array_pointer_compare_local_letter |
| lmx-dev/kernel-3/programs/array_pointer_compare_local_letter.lm2:13 | code | `v := @a` | address-any-lhs | array_pointer_compare_local_letter |
| lmx-dev/kernel-3/programs/array_pointer_compare_local_letter.lm2:20 | code | `v := @b` | address-any-lhs | array_pointer_compare_local_letter |
| lmx-dev/kernel-3/programs/array_pointer_compared.lm2:34 | code | `Box\units := @a` | address-any-lhs | array_pointer_compared |
| lmx-dev/kernel-3/programs/array_pointer_copied.lm2:25 | code | `Box\units := @a` | address-any-lhs | array_pointer_copied |
| lmx-dev/kernel-3/programs/array_pointer_field.lm2:18 | code | `Box\units := @a` | address-any-lhs | array_pointer_field |
| lmx-dev/kernel-3/programs/array_pointer_refused.lm2:10 | code | `u := @b` | address-any-lhs | array_pointer_refused |
| lmx-dev/kernel-3/programs/array_pointer_refused.lm2:10 | code | `u := @b` | assign-address | array_pointer_refused |
| lmx-dev/kernel-3/programs/array_pointer_view.lm2:23 | code | `Box\units := @a` | address-any-lhs | array_pointer_view |
| lmx-dev/kernel-3/programs/bare_local_address_out.lm2:11 | code | `at[0] := @RecB` | address-any-lhs | bare_local_address_out |
| lmx-dev/kernel-3/programs/bare_local_cycle.lm2:14 | code | `o := @RecA` | address-any-lhs | bare_local_cycle |
| lmx-dev/kernel-3/programs/bare_local_cycle.lm2:16 | code | `o := @RecB` | address-any-lhs | bare_local_cycle |
| lmx-dev/kernel-3/programs/bare_local_other_model.lm2:13 | code | `o := @RecB` | address-any-lhs | bare_local_other_model |
| lmx-dev/kernel-3/programs/bare_local_other_model_link.lm2:17 | code | `o := @RecB` | address-any-lhs | bare_local_other_model_link |
| lmx-dev/kernel-3/programs/bare_local_same_model.lm2:13 | code | `o := @RecA` | address-any-lhs | bare_local_same_model |
| lmx-dev/kernel-3/programs/book_guide1066_pointrefs.lm2:12 | code | `p := @y` | address-any-lhs | book_guide1066_pointrefs |
| lmx-dev/kernel-3/programs/compound_name_add.lm2:9 | code | `d := @CnH` | address-any-lhs | compound_name_add |
| lmx-dev/kernel-3/programs/compound_name_address.lm2:8 | code | `d := @CnH` | address-any-lhs | compound_name_address |
| lmx-dev/kernel-3/programs/compound_name_char_uint.lm2:9 | code | `d := @CnH` | address-any-lhs | compound_name_char_uint |
| lmx-dev/kernel-3/programs/compound_name_cycle.lm2:9 | code | `d := @CnH` | address-any-lhs | compound_name_cycle |
| lmx-dev/kernel-3/programs/compound_name_expression.lm2:8 | code | `d := @CnH` | address-any-lhs | compound_name_expression |
| lmx-dev/kernel-3/programs/compound_name_fraction.lm2:9 | code | `d := @CnH` | address-any-lhs | compound_name_fraction |
| lmx-dev/kernel-3/programs/compound_name_fraction_int.lm2:8 | code | `d := @CnH` | address-any-lhs | compound_name_fraction_int |
| lmx-dev/kernel-3/programs/compound_name_immutable.lm2:10 | code | `d := @CnH` | address-any-lhs | compound_name_immutable |
| lmx-dev/kernel-3/programs/compound_name_integer_signs.lm2:9 | code | `d := @CnH` | address-any-lhs | compound_name_integer_signs |
| lmx-dev/kernel-3/programs/compound_name_real.lm2:9 | code | `d := @CnH` | address-any-lhs | compound_name_real |
| lmx-dev/kernel-3/programs/compound_name_real_into_int.lm2:8 | code | `d := @CnH` | address-any-lhs | compound_name_real_into_int |
| lmx-dev/kernel-3/programs/compound_name_right_first.lm2:14 | code | `d := @CnH` | address-any-lhs | compound_name_right_first |
| lmx-dev/kernel-3/programs/compound_name_step.lm2:9 | code | `d := @CnH` | address-any-lhs | compound_name_step |
| lmx-dev/kernel-3/programs/compound_name_through.lm2:10 | code | `d := @CnH` | address-any-lhs | compound_name_through |
| lmx-dev/kernel-3/programs/compound_name_zero.lm2:10 | code | `d := @CnH` | address-any-lhs | compound_name_zero |
| lmx-dev/kernel-3/programs/entry_kind_array.lm2:8 | code | `p[0] := @t` | address-any-lhs | entry_kind_array |
| lmx-dev/kernel-3/programs/entry_lmx_bare_address.lm2:12 | code | `p[1] := @ElNew` | address-any-lhs | entry_lmx_bare_address |
| lmx-dev/kernel-3/programs/entry_lmx_bare_array.lm2:13 | code | `p[1] := @t` | address-any-lhs | entry_lmx_bare_array |
| lmx-dev/kernel-3/programs/entry_lmx_link_address.lm2:12 | code | `p[1] := @ElNew` | address-any-lhs | entry_lmx_link_address |
| lmx-dev/kernel-3/programs/entry_lmx_link_array.lm2:13 | code | `p[1] := @t` | address-any-lhs | entry_lmx_link_array |
| lmx-dev/kernel-3/programs/entry_lmx_link_past.lm2:13 | code | `p[i] := @ElNew` | address-any-lhs | entry_lmx_link_past |
| lmx-dev/kernel-3/programs/entry_lmx_model_address.lm2:12 | code | `p[1] := @ElNew` | address-any-lhs | entry_lmx_model_address |
| lmx-dev/kernel-3/programs/entry_lmx_model_array.lm2:13 | code | `p[1] := @t` | address-any-lhs | entry_lmx_model_array |
| lmx-dev/kernel-3/programs/graph_field_changed.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_changed |
| lmx-dev/kernel-3/programs/graph_field_compared.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_compared |
| lmx-dev/kernel-3/programs/graph_field_copied.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_copied |
| lmx-dev/kernel-3/programs/graph_field_copied.lm2:24 | code | `c\left := @GfOther` | address-any-lhs | graph_field_copied |
| lmx-dev/kernel-3/programs/graph_field_foreign.lm2:20 | code | `p\left := @Other` | address-any-lhs | graph_field_foreign |
| lmx-dev/kernel-3/programs/graph_field_null.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_null |
| lmx-dev/kernel-3/programs/graph_field_read.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_read |
| lmx-dev/kernel-3/programs/graph_field_store.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_store |
| lmx-dev/kernel-3/programs/graph_field_twice.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_twice |
| lmx-dev/kernel-3/programs/graph_field_typed.lm2:17 | code | `GfPair\left := @GfOther` | address-any-lhs | graph_field_typed |
| lmx-dev/kernel-3/programs/group_store_name_cycle.lm2:9 | code | `d := @GnH` | address-any-lhs | group_store_name_cycle |
| lmx-dev/kernel-3/programs/group_store_name_fraction.lm2:9 | code | `d := @GnH` | address-any-lhs | group_store_name_fraction |
| lmx-dev/kernel-3/programs/group_store_name_mixed.lm2:9 | code | `d := @GnH` | address-any-lhs | group_store_name_mixed |
| lmx-dev/kernel-3/programs/group_store_name_no_field.lm2:9 | code | `d := @GnH` | address-any-lhs | group_store_name_no_field |
| lmx-dev/kernel-3/programs/group_store_name_swap.lm2:9 | code | `d := @GnH` | address-any-lhs | group_store_name_swap |
| lmx-dev/kernel-3/programs/group_store_name_two.lm2:9 | code | `d := @GnH` | address-any-lhs | group_store_name_two |
| lmx-dev/kernel-3/programs/import_slot_replaced.lm2:9 | code | `slots[0] := @replacement` | address-any-lhs | import_slot_replaced |
| lmx-dev/kernel-3/programs/lmx_operand_unproven.lm2:9 | code | `x := @Lo228T` | address-any-lhs | lmx_operand_unproven |
| lmx-dev/kernel-3/programs/lmx_operand_unproven_letter.lm2:9 | code | `x := @Lo228T` | address-any-lhs | lmx_operand_unproven_letter |
| lmx-dev/kernel-3/programs/lmx_step_after_store.lm2:10 | code | `x := @Other` | address-any-lhs | lmx_step_after_store |
| lmx-dev/kernel-3/programs/lmx_step_after_store_letter.lm2:10 | code | `x := @Other` | address-any-lhs | lmx_step_after_store_letter |
| lmx-dev/kernel-3/programs/record_pointer.lm2:11 | code | `held := @Right` | address-any-lhs | record_pointer |
| lmx-dev/kernel-3/programs/root_locals.lm2:12 | code | `p := @k` | address-any-lhs | root_locals |
| lmx-dev/kernel-3/programs/store_name_address.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_address |
| lmx-dev/kernel-3/programs/store_name_address.lm2:20 | code | `o\link := @k` | address-any-lhs | store_name_address |
| lmx-dev/kernel-3/programs/store_name_char.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_char |
| lmx-dev/kernel-3/programs/store_name_cycle.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_cycle |
| lmx-dev/kernel-3/programs/store_name_cycle.lm2:21 | code | `o := @StRec` | address-any-lhs | store_name_cycle |
| lmx-dev/kernel-3/programs/store_name_cycle.lm2:23 | code | `o := @StOther` | address-any-lhs | store_name_cycle |
| lmx-dev/kernel-3/programs/store_name_double.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_double |
| lmx-dev/kernel-3/programs/store_name_from_double.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_from_double |
| lmx-dev/kernel-3/programs/store_name_group.lm2:11 | code | `o := @Rec` | address-any-lhs | store_name_group |
| lmx-dev/kernel-3/programs/store_name_immutable.lm2:11 | code | `o := @Rec` | address-any-lhs | store_name_immutable |
| lmx-dev/kernel-3/programs/store_name_int.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_int |
| lmx-dev/kernel-3/programs/store_name_no_field.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_no_field |
| lmx-dev/kernel-3/programs/store_name_no_route.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_no_route |
| lmx-dev/kernel-3/programs/store_name_no_route.lm2:20 | code | `o\n := @k` | address-any-lhs | store_name_no_route |
| lmx-dev/kernel-3/programs/store_name_null.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_null |
| lmx-dev/kernel-3/programs/store_name_through.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_through |
| lmx-dev/kernel-3/programs/store_name_typed.lm2:18 | code | `o := @StRec` | address-any-lhs | store_name_typed |
| lmx-dev/kernel-3/programs/store_name_typed.lm2:20 | code | `o\to := @k` | address-any-lhs | store_name_typed |
| lmx-dev/kernel-3/programs/unnamed_field_replaced.lm2:13 | code | `NvH\part := @NvO` | address-any-lhs | unnamed_field_replaced |
| lmx-dev/kernel-3/programs/value_by_name_address.lm2:13 | code | `d := @VnH` | address-any-lhs | value_by_name_address |
| lmx-dev/kernel-3/programs/value_by_name_address.lm2:15 | code | `e := @VnO` | address-any-lhs | value_by_name_address |
| lmx-dev/kernel-3/programs/value_by_name_compound.lm2:13 | code | `d := @VnH` | address-any-lhs | value_by_name_compound |
| lmx-dev/kernel-3/programs/value_by_name_compound.lm2:15 | code | `e := @VnO` | address-any-lhs | value_by_name_compound |
| lmx-dev/kernel-3/programs/value_by_name_converted.lm2:13 | code | `d := @VnH` | address-any-lhs | value_by_name_converted |
| lmx-dev/kernel-3/programs/value_by_name_converted.lm2:15 | code | `e := @VnO` | address-any-lhs | value_by_name_converted |
| lmx-dev/kernel-3/programs/value_by_name_cycle.lm2:9 | code | `d := @VnH` | address-any-lhs | value_by_name_cycle |
| lmx-dev/kernel-3/programs/value_by_name_int.lm2:13 | code | `d := @VnH` | address-any-lhs | value_by_name_int |
| lmx-dev/kernel-3/programs/value_by_name_int.lm2:15 | code | `e := @VnO` | address-any-lhs | value_by_name_int |
| lmx-dev/kernel-3/programs/value_by_name_no_route.lm2:13 | code | `d := @VnH` | address-any-lhs | value_by_name_no_route |
| lmx-dev/kernel-3/programs/value_by_name_no_route.lm2:15 | code | `e := @VnO` | address-any-lhs | value_by_name_no_route |
| lmx-dev/kernel-3/programs/value_by_name_swap.lm2:9 | code | `d := @VnH` | address-any-lhs | value_by_name_swap |
| lmx-dev/kernel-3/tests/admit_bare_address.lm2:31 | code | `all[0] := @Path` | address-any-lhs | admit_bare_address |
| lmx-dev/kernel-3/tests/admit_same_fields_field.lm2:13 | code | `Holder\link := @Same` | address-any-lhs | admit_same_fields_field |
| lmx-dev/kernel-3/tests/array_of_array_pointers.lm2:18 | code | `two[1] := @word` | address-any-lhs | array_of_array_pointers |
| lmx-dev/kernel-3/tests/array_of_model_pointers.lm2:12 | code | `xs[1] := @Model` | address-any-lhs | array_of_model_pointers |
| lmx-dev/kernel-3/tests/array_of_model_pointers.lm2:18 | code | `xs[0] := @Model` | address-any-lhs | array_of_model_pointers |
| lmx-dev/kernel-3/tests/array_strides.lm2:40 | code | `p := @w` | address-any-lhs | array_strides |
| lmx-dev/kernel-3/tests/array_strides_letter.lm2:40 | code | `p := @w` | address-any-lhs | array_strides_letter |
| lmx-dev/kernel-3/tests/at_declared_names.lm2:10 | code | `p := @y` | address-any-lhs | at_declared_names |
| lmx-dev/kernel-3/tests/at_store_undeclared.lm2:6 | code | `p := @nosuchname` | address-any-lhs | at_store_undeclared |
| lmx-dev/kernel-3/tests/bare_at_store.lm2:15 | code | `SharedPair\left := @OtherValue` | address-any-lhs | bare_at_store |
| lmx-dev/kernel-3/tests/bare_other.lm2:12 | code | `s := @Other` | address-any-lhs | bare_other |
| lmx-dev/kernel-3/tests/book_front_last.lm2:8 | code | `first := @remember` | address-any-lhs | book_front_last |
| lmx-dev/kernel-3/tests/book_front_last.lm2:9 | code | `second := @accumulate` | address-any-lhs | book_front_last |
| lmx-dev/kernel-3/tests/book_front_observer.lm2:8 | code | `first := @remember` | address-any-lhs | book_front_observer |
| lmx-dev/kernel-3/tests/book_front_observer.lm2:9 | code | `second := @accumulate` | address-any-lhs | book_front_observer |
| lmx-dev/kernel-3/tests/bug1_exact.lm2:13 | code | `Box\units := @a` | address-any-lhs | bug1_exact |
| lmx-dev/kernel-3/tests/bug1_exact_size.lm2:14 | code | `Box\units := @a` | address-any-lhs | bug1_exact_size |
| lmx-dev/kernel-3/tests/bug1_local_pointer.lm2:11 | code | `arr[0] := @one` | address-any-lhs | bug1_local_pointer |
| lmx-dev/kernel-3/tests/bug1_local_pointer.lm2:12 | code | `Box\units := @arr` | address-any-lhs | bug1_local_pointer |
| lmx-dev/kernel-3/tests/bug1_local_pointer.lm2:13 | code | `Box\bytes := @Box` | address-any-lhs | bug1_local_pointer |
| lmx-dev/kernel-3/tests/cell_store.lm2:22 | code | `box[1] := @Item` | address-any-lhs | cell_store |
| lmx-dev/kernel-3/tests/cell_store.lm2:27 | code | `Box[k] := @Other` | address-any-lhs | cell_store |
| lmx-dev/kernel-3/tests/elem_pointer_grow.lm2:12 | code | `ys[0] := @Model` | address-any-lhs | elem_pointer_grow |
| lmx-dev/kernel-3/tests/holder_field.lm2:15 | code | `Holder\link := @Model` | address-any-lhs | holder_field, start_by_path |
| lmx-dev/kernel-3/tests/import_at_outer_type.lm2:20 | code | `p := @OuterShape` | address-any-lhs | import_at_outer_type |
| lmx-dev/kernel-3/tests/interpreter_array_forms.lm2:61 | string | `Box\units := @a` | address-any-lhs | interpreter_array_forms |
| lmx-dev/kernel-3/tests/interpreter_array_forms.lm2:77 | string | `Box\units := @a` | address-any-lhs | interpreter_array_forms |
| lmx-dev/kernel-3/tests/interpreter_array_forms.lm2:81 | string | `u := @a` | address-any-lhs | interpreter_array_forms |
| lmx-dev/kernel-3/tests/interpreter_array_of_array_pointers.lm2:40 | string | `two[1] := @word` | address-any-lhs | interpreter_array_of_array_pointers |
| lmx-dev/kernel-3/tests/interpreter_array_pointers.lm2:61 | string | `Box\units := @a` | address-any-lhs | interpreter_array_pointers |
| lmx-dev/kernel-3/tests/interpreter_array_pointers.lm2:69 | string | `Box\units := @a` | address-any-lhs | interpreter_array_pointers |
| lmx-dev/kernel-3/tests/interpreter_array_pointers.lm2:73 | string | `Box\units := @a` | address-any-lhs | interpreter_array_pointers |
| lmx-dev/kernel-3/tests/interpreter_bare_store.lm2:33 | string | `SharedPair\left := @OtherValue` | address-any-lhs | interpreter_bare_store |
| lmx-dev/kernel-3/tests/interpreter_book.lm2:53 | string | `p := @y` | address-any-lhs | interpreter_book |
| lmx-dev/kernel-3/tests/interpreter_check.lm2:26 | string | `p := @t` | address-any-lhs | interpreter_check |
| lmx-dev/kernel-3/tests/interpreter_check.lm2:156 | string | `p := @y` | address-any-lhs | interpreter_check |
| lmx-dev/kernel-3/tests/interpreter_check.lm2:250 | string | `p := @u` | address-any-lhs | interpreter_check |
| lmx-dev/kernel-3/tests/interpreter_check.lm2:424 | string | `p := @u` | address-any-lhs | interpreter_check |
| lmx-dev/kernel-3/tests/interpreter_check.lm2:424 | string | `later := @b` | address-any-lhs | interpreter_check |
| lmx-dev/kernel-3/tests/interpreter_const.lm2:53 | string | `p := @z` | address-any-lhs | interpreter_const |
| lmx-dev/kernel-3/tests/interpreter_elem_pointer_grow.lm2:33 | string | `ys[0] := @Model` | address-any-lhs | interpreter_elem_pointer_grow |
| lmx-dev/kernel-3/tests/interpreter_front_observer.lm2:41 | string | `first := @remember` | address-any-lhs | interpreter_front_observer |
| lmx-dev/kernel-3/tests/interpreter_front_observer.lm2:41 | string | `second := @accumulate` | address-any-lhs | interpreter_front_observer |
| lmx-dev/kernel-3/tests/interpreter_front_observer.lm2:45 | string | `first := @remember` | address-any-lhs | interpreter_front_observer |
| lmx-dev/kernel-3/tests/interpreter_front_observer.lm2:45 | string | `second := @accumulate` | address-any-lhs | interpreter_front_observer |
| lmx-dev/kernel-3/tests/interpreter_front_observer.lm2:53 | string | `first := @remember` | address-any-lhs | interpreter_front_observer |
| lmx-dev/kernel-3/tests/interpreter_front_observer.lm2:53 | string | `second := @accumulate` | address-any-lhs | interpreter_front_observer |
| lmx-dev/kernel-3/tests/interpreter_path.lm2:48 | string | `xs[1] := @Model` | address-any-lhs | interpreter_path |
| lmx-dev/kernel-3/tests/interpreter_slot_view.lm2:63 | string | `slots := @list` | address-any-lhs | interpreter_slot_view |
| lmx-dev/kernel-3/tests/interpreter_store_table.lm2:42 | string | `x := @Box` | address-any-lhs | interpreter_store_table |
| lmx-dev/kernel-3/tests/interpreter_store_table.lm2:50 | string | `x := @y` | address-any-lhs | interpreter_store_table |
| lmx-dev/kernel-3/tests/interpreter_store_table.lm2:54 | string | `d := @Box` | address-any-lhs | interpreter_store_table |
| lmx-dev/kernel-3/tests/interpreter_store_table.lm2:70 | string | `x := @Box` | address-any-lhs | interpreter_store_table |
| lmx-dev/kernel-3/tests/interpreter_store_table.lm2:74 | string | `b[0] := @Box` | address-any-lhs | interpreter_store_table |
| lmx-dev/kernel-3/tests/l1_emit_stmt.lm2:191 | string | `p := @x` | address-any-lhs | l1_emit_stmt |
| lmx-dev/kernel-3/tests/length_lmx.lm2:13 | code | `ptr := @Point` | address-any-lhs | length_lmx |
| lmx-dev/kernel-3/tests/length_lmx.lm2:15 | code | `ptr := @Three` | address-any-lhs | length_lmx |
| lmx-dev/kernel-3/tests/lmx_field.lm2:17 | code | `Holder\worker := @Counter` | address-any-lhs | lmx_field |
| lmx-dev/kernel-3/tests/lmx_number_stored.lm2:8 | code | `x := @n` | address-any-lhs | lmx_number_stored |
| lmx-dev/kernel-3/tests/lmx_places.lm2:70 | code | `ptr := @U` | address-any-lhs | lmx_places |
| lmx-dev/kernel-3/tests/lmx_places.lm2:76 | code | `pa := @ptr` | address-any-lhs | lmx_places |
| lmx-dev/kernel-3/tests/method_ref_bare.lm2:15 | code | `p := @two` | address-any-lhs | method_ref_bare |
| lmx-dev/kernel-3/tests/method_ref_bare.lm2:19 | code | `q := @two` | address-any-lhs | method_ref_bare |
| lmx-dev/kernel-3/tests/observer_omitted.lm2:8 | code | `first := @remember` | address-any-lhs | observer_omitted |
| lmx-dev/kernel-3/tests/observer_omitted.lm2:9 | code | `second := @accumulate` | address-any-lhs | observer_omitted |
| lmx-dev/kernel-3/tests/pointer_field.lm2:18 | code | `S\link := @Model` | address-any-lhs | pointer_field |
| lmx-dev/kernel-3/tests/pointer_told_stores.lm2:16 | code | `Hold\p := @B` | address-any-lhs | pointer_told_stores |
| lmx-dev/kernel-3/tests/pointer_told_stores.lm2:18 | code | `ps[1] := @B` | address-any-lhs | pointer_told_stores |
| lmx-dev/kernel-3/tests/record_under_import.lm2:16 | code | `RecordHolder\p := @RecordModel` | address-any-lhs | record_under_import |
| lmx-dev/kernel-3/tests/refused_const_pointer.lm2:9 | code | `p := @z` | address-any-lhs | refused_const_pointer |
| lmx-dev/kernel-3/tests/refused_rows_b.lm2:58 | string | `S\link := @Other` | address-any-lhs | refused_rows_b |
| lmx-dev/kernel-3/tests/refused_rows_c.lm2:82 | string | `xs[1] := @Model` | address-any-lhs | refused_rows_c |
| lmx-dev/kernel-3/tests/routed_places.lm2:14 | code | `p := @x` | address-any-lhs | routed_places |
| lmx-dev/kernel-3/tests/va_w1.lm2:9 | code | `bytes\units[0] := @m` | address-any-lhs | va_w1 |
| lmx-dev/kernel-3/tests/va_w1.lm2:16 | code | `Box\units := @a` | address-any-lhs | va_w1 |
| lmx-dev/kernel-3/tests/va_y1.lm2:14 | code | `Box\units := @a` | address-any-lhs | va_y1 |
| lmx-dev/kernel-3/tests/va_y2.lm2:14 | code | `Box\units := @a` | address-any-lhs | va_y2 |
| lmx-dev/kernel-3/tests/view_slots.lm2:29 | code | `seen[0] := @y` | address-any-lhs | view_slots |
| lmx-dev/kernel-3/tests/walk_random_gen3.lm2:397 | string | `slots[0] := @cell` | address-any-lhs | walk_random_gen3 |
| lmx-dev/kernel-3/tests/walk_random_gen3.lm2:398 | string | `slots[1] := @other` | address-any-lhs | walk_random_gen3 |
| lmx-dev/kernel-3/tests/walk_v3_p5_slots.lm2:11 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_p5_slots |
| lmx-dev/kernel-3/tests/walk_v3_p5_slots_negative_control.lm2:9 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_p5_slots_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s1.lm2:132 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s1 |
| lmx-dev/kernel-3/tests/walk_v3_s1.lm2:133 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s1 |
| lmx-dev/kernel-3/tests/walk_v3_s1.lm2:153 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s1 |
| lmx-dev/kernel-3/tests/walk_v3_s1.lm2:154 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s1 |
| lmx-dev/kernel-3/tests/walk_v3_s1_negative_control.lm2:133 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s1_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s1_negative_control.lm2:134 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s1_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s1_negative_control.lm2:154 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s1_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s1_negative_control.lm2:155 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s1_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s2.lm2:132 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s2 |
| lmx-dev/kernel-3/tests/walk_v3_s2.lm2:133 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s2 |
| lmx-dev/kernel-3/tests/walk_v3_s2.lm2:165 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s2 |
| lmx-dev/kernel-3/tests/walk_v3_s2.lm2:166 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s2 |
| lmx-dev/kernel-3/tests/walk_v3_s2_negative_control.lm2:133 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s2_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s2_negative_control.lm2:134 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s2_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s2_negative_control.lm2:166 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s2_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s2_negative_control.lm2:167 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s2_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s3.lm2:132 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s3 |
| lmx-dev/kernel-3/tests/walk_v3_s3.lm2:133 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s3 |
| lmx-dev/kernel-3/tests/walk_v3_s3_negative_control.lm2:133 | code | `slots[0] := @cell` | address-any-lhs | walk_v3_s3_negative_control |
| lmx-dev/kernel-3/tests/walk_v3_s3_negative_control.lm2:134 | code | `slots[1] := @other` | address-any-lhs | walk_v3_s3_negative_control |
