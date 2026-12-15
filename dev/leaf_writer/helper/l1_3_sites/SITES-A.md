# SITES-A — места L1.3 в пяти файлах helper (каталог, read only)

Скан tree1c: kind-тесты 1/3 и списки с 1/3, own_kind/deferred/required/expected/contract-виды,
int-функции (assign_int, value_int, uninit_int, int_typed, int_ref_of, ref_int, named_int, known_int,
read_int, deref_int, store_field, store_name, store_path_int, path_int_store, merge_write,
replace_leaf, graph_int, int_value_known, int_store_known, int_new), постройки мест (build_place /
typed_place / build_leaf selection), место c.* (Fable 16). Не-int срабатывания отброшены (14:
контракты 2 структур, branch 1 профильных скаляров, kind 6/6, word-stores, категории чисел в
number_read/scalar_text — их kind не вид листа).

Счёт: L 136, E 21, B 14, всего 171.

## Случаи B
- lmx_graph_run.lm2:2253 lmx_graph_store_path_reference — replace_leaf is shared; the int-reference side (5) moves, the LMX side (6) stays
- lmx_graph_run.lm2:7019 lmx_graph_eval_value — @ operand: the reference moves, the expression cell stays
- lmx_graph_run.lm2:7141 lmx_graph_eval_number — value_int moves (core learns 10); this call serves expression cells
- lmx_graph_run.lm2:7211 lmx_graph_eval_number — value_int moves; the call serves expression values
- lmx_graph_run.lm2:7226 lmx_graph_eval_number — deref read: the reference moves, the cell stays
- lmx_graph_run.lm2:9360 lmx_graph_field_value — unnamed int field feeds admission; the leaf field changes the projection
- lmx_graph.lm2:403 lmx_graph_int — the int cell constructor serves declaration leaves and expression cells
- lmx_graph.lm2:406 lmx_graph_int — same
- lmx_graph.lm2:2905 lmx_graph_reference_target — int value as an address; the convention moves with int leaves but serves references
- lmx_graph.lm2:2939 lmx_graph_reference_payload — int zero as the null address
- l2_graph_build.lm2:717 lm_graph_build_assignment — the unnamed int single as the assignment operand; the leaf atom changes the test
- l2_graph_build.lm2:1387 lm_graph_build_node — the int atom cell: declaration value and expression operand
- l2_graph_build.lm2:1394 lm_graph_build_node — same
- l2_graph_build.lm2:1477 lm_graph_build_node — int literal fallback: declaration value and expression operand

## Прочее

- c.* (Fable 16): единственное место выбора — l2_graph_build.lm2:1444-1454 (former_head +
  primitive_receiver → build_leaf; int/@/c.* идут прежним путём через typed_place/build_place,
  строки 1450/1454). Печать формы `@: c.FILE` — dump_formal :3679-3693.
