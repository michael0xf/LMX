# TYPE-GROUP-KINDS-20261229 (finder, для fable_pc)

## Часть А — состав групп (сводка; таблица TYPE-GROUP-KINDS-20261229.tsv: одна строка на группу)

**Метод и оговорки (важно).** Группа = голова-тип с двоеточием (`int:`, `size_t:`, `@…:`, `[…]…:`), её члены — в одну строку (`int: a b c := 1`) или столбиком (члены глубже головы). Член: `const` — число, строка, символ, `[…]` из констант; `computed` — вызов, путь, операция, имя; `none` — без `:=`. Состав: all_const / all_none / all_computed / mixed / unclear. **Счёт грубый:** регулярное выражение по строкам, без разбора выражений; группы без членов, распознанные как группы, отброшены; `unclear` — строки, где состав не разобран. Блоки в CODE определяются по ближайшему заголовку (run, code, read, write…), это эвристика.

### Счёт по папкам (состав, без unclear; unclear — отдельно)

| папка | all_const | all_none | all_computed | mixed | unclear | членов (без unclear) |
|---|---|---|---|---|---|---|
| kernel | 203 | 41 | 323 | 83 | 343 | 1277 |
| tests | 268 | 166 | 439 | 37 | 252 | 1733 |
| programs | 70 | 8 | 4 | 7 | 55 | 160 |
| libraries | 13 | 0 | 4 | 1 | 48 | 40 |
| catalog (docs/core_catalog) | 5 | 2 | 33 | 27 | 8025 | 172 |
| commander (docs/com.mtk.map) | 17 | 0 | 0 | 1 | 1 | 45 |
| patterns (docs/spec/patterns) | 55 | 0 | 53 | 41 | 75 | 365 |
| html (примеры в книгах) | 148 | 9 | 882 | 118 | 163 | 2091 |

Catalog — почти весь unclear: это сгенерированные C-подобные привязки, не LMX-группы; счёт по ним не годится.

### DATA и CODE (без unclear)

- DATA: all_computed 1352, all_const 450, all_none 223, mixed 177.
- CODE: all_computed 386, all_const 329, mixed 138, all_none 3.

### mixed — какие сочетания (по 286+27+2 = 315 групп)

- const + computed: 286
- const + none: 27
- none + computed: 2
- все три: 0

### Голова типа в kernel (без unclear; 1 group = 1 строка)

size_t: 316 · @…(указатель): 246 · int: 42 · ulonglong: 21 · uint: 10 · uint64_t: 4 · uintptr_t: 2 · char: 2 · longlong: 2 · long, ldouble, double: по 1.

### Десять самых длинных групп (без unclear)

1. tests/parser_random.lm2:109 — DATA, `size_t`, 34 члена, all_const
2. kernel/types.lm2:13 — DATA, `@KernelLmx`, 14, all_none (скорее блок объявлений, не группа значений — проверить)
3. catalog/bridge/lowering_contract.lmx:12 — `[]char`, 13, all_const
4. patterns/…/tests/regex/case_has_suffix.lmx:9 — `int`, 12, all_computed
5. patterns/…/tests/regex/case_has_prefix.lmx:4 — `int`, 11, all_computed
6. tests/parser_set.lm2:54 — `size_t`, 10, all_computed
7. tests/reader_check.lm2:78 — `size_t`, 10, all_computed
8. tests/parser_random.lm2:147 — `size_t`, 8, all_const
9. kernel/walk.lm2:35674 — `size_t`, 7, mixed
10. tests/parser_random.lm2:90 — `@size_t`, 7, all_const

### Unclear — список

Все строки с state=unclear — в TYPE-GROUP-KINDS-20261229.tsv (колонка state). Главный источник — блоки, где члены не `имя` / `имя := значение` (например, `x :int 5` внутри головы).

## Часть Б — места ядра, которые создают и читают члены группы

Таблица — отдельным коммитом в этом же каталоге (TYPE-GROUP-KINDS-PLACES, если сдам). Найдено (kernel, рабочая копия):
- **creates / reads_path:** builder.lm2:2881 `arena_member_to_ref_ref` (читатель члена группы: block, at, name, held); builder.lm2:2936 `dense_group` (плотная группа записи); builder.lm2:2895–2900 область `value`.
- **reads_frame:** interpreter.lm2:7919 и 7964 — `Builder\arena_member_to_ref_ref\value(...)` в `state_slot_to_int`; interpreter.lm2:6295 `if: Builder\arena_slot_to_int\dense_group(arena slot) != 0`.
- **reads_frame:** unit.lm2:2899 `member_value :@@ Builder\arena_member_to_ref_ref\value(state\arena block at @member_name @member_held)`.
- **reads_path / words:** walk.lm2:7760 и 5392 `Walk\state_grouped_to_ref_ref\left(...)`; walk.lm2:5223 — сообщение «A member of a group written without a label is not written yet.»
- **reads_print:** unit.lm2:1340, 1852 — `while: member < length(group)`; printer — отдельных мест по группе не найдено (grep «grouped» в printer.lm2 пуст).
- **reads_copy:** graph_transfer.lm2:1321 — «its maker's registered operators…» (не группа члена); копирования группы через `members[` в graph_transfer не найдено.
- **creates:** reader.lm2:4168 `grouped_head:`; reader.lm2:1969, 1998, 3166 — `Reader\state_at_past_to_int\grouped_head`; names.lm2:546, 581–589 — `Names\arena_structure_name_to_ref_ref\grouped` (имена членов группы).
- **reads_frame (словами):** interpreter.lm2:473–476 — `grouped` и `pair_cell` (пары ячеек группы).

Не найдено: admission.lm2 и dev/k3-work/sonnet/emit/kernel/emit.lm2 — отдельного создания записи члена группы по этим словам не видно (не проверял построчно); printer.lm2 — не читает группы по слову `grouped`.
