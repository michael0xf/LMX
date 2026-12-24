# Строки с `method|callee|sys_method|named_method …\parent` в walk.lm2 и unit.lm2

Каталог по запросу haiku. База 2e15fd470 (рабочая копия `lmx-dev/kernel-3/kernel/`, сверено с HEAD cf6ba80b6). Выборка: слово, начинающееся с `method`, `callee`, `sys_method` или `named_method`, затем `\parent`; строки-комментарии (с `#` в начале) не брались. Охватывающая группа или метод — ближайшая строка выше с меньшим отступом, заканчивающаяся на `:`. Слово левее `\parent` — колонка «слово».

Всего строк: 46; из них в walk.lm2: 41, в unit.lm2: 5.

| файл | строка | текст строки | охватывающая группа/метод (строка) | слово | совпадение |
| --- | ---: | --- | --- | --- | --- |
| walk.lm2 | 201 | `if: state\auto_type != 0 && Walk\state_auto_to_ref_lmx\of_group(state state\callee\parent) != 0` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 610 | `if: method = 0 \|\| method = state\code_root \|\| method\parent = 0` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 627 | `parts[1] := method\parent` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 5093 | `if: wants_return != 0 && !(state\callee != 0 && state\callee\parent != 0 && Walk\state_group_to_int\declares_result(state state\callee\parent) = 0)` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 5786 | `if: name != 0 && Walk\lmx_text_to_int\among(name "return") != 0 && state\group != 0 && state\method != 0 && state\method\parent = state\group` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 5996 | `if: length(body) = 0U && state\group != 0 && state\method != 0 && state\method\parent = state\group` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 6628 | `if: callee != 0 && callee\parent != 0` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 6629 | `group_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) callee\parent))` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 7644 | `if: method = state\code_root \|\| method\parent = 0` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 7650 | `if: Walk\state_holder_text_to_int\signature(state method\parent mine 0U) = 0` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 7720 | `module :@KernelLmx method\parent` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 7726 | `if: Walk\state_group_text_to_int\chain(state method\parent scratch) != 0 \|\| LowerOut\text_word_to_int\add(scratch "_lm_entry\\") != 0 \|\| Walk\state_node_text_to` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 7742 | `group :@KernelLmx method\parent` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 8015 | `state\group := state\bind_callee\parent` | `immutable` (стр. 9) | `bind_callee` | `bind_callee\parent` |
| walk.lm2 | 8667 | `out\container := sys_method\parent` | `immutable` (стр. 9) | `sys_method` | `sys_method\parent` |
| walk.lm2 | 8976 | `out\container := state\method\parent` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 9020 | `owner_above :@KernelLmx named_method\parent\parent` | `immutable` (стр. 9) | `named_method` | `named_method\parent` |
| walk.lm2 | 9034 | `if: Walk\state_shadow_to_int\between(state named_method\parent owner_above state\want_name) = 0 && Walk\state_owner_to_int\needed(state owner_above named_method` | `immutable` (стр. 9) | `named_method` | `named_method\parent` |
| walk.lm2 | 9048 | `Walk\state_container_cell_size_to_int\before(state named_method\parent 0 @counted_inputs)` | `immutable` (стр. 9) | `named_method` | `named_method\parent` |
| walk.lm2 | 9068 | `if: refused_here = 0 && named_method != 0 && Walk\state_default_to_int\any(state named_method\parent) != 0` | `immutable` (стр. 9) | `named_method` | `named_method\parent` |
| walk.lm2 | 9885 | `if: state\method != 0 && state\method\parent = 0 && state\list = root && state\index < state\arena\system_end` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 11162 | `if: state\method != 0 && state\method\parent != 0 && Walk\state_into_to_int\find(state @rooted) = 1 && rooted\owner != 0 && rooted\owner\parent = 0 && rooted\ow` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 11615 | `if: state\method = 0 \|\| state\method\parent = 0 \|\| state\root_used = 0 \|\| state\root_used\used = 0U` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 11686 | `if: state\root_cell = 0 && state\method != 0 && state\method\parent != 0 && state\root_used != 0 && Walk\arena_type_to_int\pointer(arena met\type) != 0` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 11690 | `if: state\root_cell = 0 && state\method != 0 && state\method\parent != 0 && state\root_used != 0` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 12433 | `current_group :@KernelLmx Names\arena_address\lookup(arena (cast: (@) state\callee\parent))` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 12443 | `result_group :@KernelLmx state\callee\parent` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 12519 | `generic := Walk\state_auto_to_ref_lmx\of_group(state state\callee\parent)` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 12534 | `module :@KernelLmx state\callee\parent` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 12540 | `if: Walk\state_group_text_to_int\chain(state state\callee\parent scratch) != 0 \|\| LowerOut\text_char_to_int\put(scratch '\\') != 0 \|\| Walk\state_node_text_to_in` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 12841 | `above :@KernelLmx state\callee\parent\parent` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 12877 | `if: Walk\state_shadow_to_int\between(state state\callee\parent above state\want_name) != 0` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 12881 | `if: Walk\state_owner_to_int\needed(state above state\callee\parent state\want_name) = 0` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 14025 | `if: method\parent = holder` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 14421 | `state\group := method\parent` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 14487 | `if: method\parent = group && Walk\state_holder_to_int_faults\declares(state method) != 0` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 14586 | `outcome :int Walk\state_group_values_to_int\gathered(state callee\parent @values)` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 14677 | `outcome :int Walk\state_group_values_to_int\gathered(state callee\parent @values)` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| walk.lm2 | 14679 | `outcome := Walk\state_group_values_to_int\gathered(state state\method\parent @own)` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 14773 | `outcome :int Walk\state_group_values_to_int\gathered(state state\method\parent @values)` | `immutable` (стр. 9) | `method` | `method\parent` |
| walk.lm2 | 15029 | `if: callee = 0 \|\| Walk\state_holder_to_int_faults\any(state callee\parent) = 0` | `immutable` (стр. 9) | `callee` | `callee\parent` |
| unit.lm2 | 1092 | `while: g < groups && (entry_kind[g] != 0 \|\| (cast: (@byte) gnodes[g]) != (cast: (@byte) method\parent) \|\| (cast: (@byte) gbound[g]) != (cast: (@byte) state\reac` | `immutable` (стр. 16) | `method` | `method\parent` |
| unit.lm2 | 1825 | `if: state\group != 0 && state\method != 0 && state\method\parent = state\group` | `immutable` (стр. 16) | `method` | `method\parent` |
| unit.lm2 | 1830 | `if: arrayed = 0 && state\group != 0 && state\method != 0 && state\method\parent = state\group && Walk\state_default_to_int\any(state state\group) != 0` | `immutable` (стр. 16) | `method` | `method\parent` |
| unit.lm2 | 1840 | `if: outcome = 0 && state\group != 0 && state\method != 0 && state\method\parent = state\group` | `immutable` (стр. 16) | `method` | `method\parent` |
| unit.lm2 | 1851 | `if: outcome = 0 && state\group != 0 && state\method != 0 && state\method\parent = state\group` | `immutable` (стр. 16) | `method` | `method\parent` |

## Часть 2: `arena_method_to_ref_lmx` и метод, возвращающий `method\parent`

- `arena_method_to_ref_lmx` в дереве 2e15fd470 **не найдено** (`git grep` по `lmx-dev`: 0 совпадений; поиск по `walk.lm2` и `unit.lm2`: 0). Ближайшие по имени:
  - `lmx-dev/kernel-3/kernel/walk.lm2:14362` — группа `state_slot_method_to_ref_lmx` (`return: @KernelLmx`, метод `asked`, строки 14367–14372 — текст ниже, «the TYPE of the expression at slot, read in the place that state names, and the method it calls where it is a call»). В этой группе `\parent` не возвращается (проверено: в 14362–14420 строк с `parent` нет).
  - `walk.lm2:14402` — группа `state_method_name_number_to_ref_lmx` (аргумент `method :@KernelLmx`); строка `walk.lm2:14421` — `state\group := method\parent`, то есть `\parent` читается, но не возвращается.
- Метод, который возвращает `method\parent`: в `walk.lm2` и `unit.lm2` **не найден** (поиск `return:.*parent`: только `walk.lm2:8804` и `8817` — `state_form_to_int\note("call_parent")`, не `\parent` и не метод; `unit.lm2:863` — `left\parent` в аргументе `left_right_to_int\written`).
- Git-поиск истории по имени `arena_method_to_ref_lmx` (`git log -S`) запущен в фоне и не дождался; результата нет.
