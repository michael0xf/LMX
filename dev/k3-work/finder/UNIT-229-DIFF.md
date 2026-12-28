# UNIT-229-DIFF (finder, for speed)

Between 6a9eb0ed1 (228) and 96304a03b (229), lmx-dev/kernel-3/kernel/*.lm2. Read-only (git show, git blame). Line numbers are those of 96304a03b. Method = nearest `name:` header above with smaller indent (a heuristic of the script). Commit = `git blame` of the line at 96304a03b (the commit that wrote the line as it stands there).

Counts of call sites of the named methods: 228 -> 229.
- arena_asker_to_int: 3 -> 3, nothing added.
- state_node_root_to_int: 22 -> 25, 3 call sites added (below).
- lmx_text_to_int\among: 351 -> 355, 9 call sites added (below); the other 351 are unchanged text.
- chunk_address_to_ref_KernelOwned: 3 -> 3, nothing added.
- arena_address_count_to_ref_KernelC: 5 -> 5, nothing added.

## state_node_root_to_int call sites added in 229 (commit 96304a03b)

| file:line | method | commit | what |
|---|---|---|---|
| walk.lm2:308 | asking | 96304a03b | `if: state\method != 0 && state\method != state\code_root && Walk\state_node_root_to_int\kernel_cell(...)` |
| walk.lm2:324 | rooted | 96304a03b | same test as line 308, in the root branch |
| walk.lm2:14450 | scan | 96304a03b | `if: below != 0 && Walk\state_node_root_to_int\kernel_cell(state found) != 0 && ...` |

## lmx_text_to_int\among call sites added in 229 (commit 96304a03b)

| file:line | method | commit | what |
|---|---|---|---|
| walk.lm2:10027 | gives_none | 96304a03b | `among(name "return if while else break continue until include end import ...")` keyword test |
| walk.lm2:12168 | statement_once | 96304a03b | `alone := among(word "var++ var-- ++var --var")` |
| walk.lm2:18056 | touched | 96304a03b | written-sign test with `var++ ++var var-- --var ++ -- @ var@ := += -...` |
| walk.lm2:21077 | infix | 96304a03b | comparison operator test `among(name "= !=")` |
| walk.lm2:30654 | stored | 96304a03b | `compound := (cast: (int) (among(word ":=") = 0))` |
| walk.lm2:30655 | stored | 96304a03b | `alone := among(word "var++ var-- ++var --var")` |
| walk.lm2:36802 | changed | 96304a03b | `writes := among(label ":= += -= *= ... var++ ...")` |
| walk.lm2:36813 | changed | 96304a03b | `among(label ":=") = 0` in the assignment test |
| walk.lm2:36818 | changed | 96304a03b | `among(label "@") != 0` in the aimed-length test |

## Allocations (Memory\count_size\allocate, c.calloc, c.malloc): 26 sites added as text (228 -> 229)

Commit of each line at 96304a03b. The multiset of exact line texts is compared, so a line moved or re-spelled counts as added.

| file:line | method | commit | what |
|---|---|---|---|
| calls.lm2:242 | piece | 96304a03b | `dropped := allocate(64U 1U)` |
| calls.lm2:279 | called | 96304a03b | `formals := allocate(length(group) + 1U sizeof(@))` |
| calls.lm2:280 | called | 96304a03b | `actuals := allocate(length(group) + 1U sizeof(@))` |
| calls.lm2:281 | called | 96304a03b | `codes := allocate(length(group) + 1U sizeof(@))` |
| calls.lm2:282 | called | 96304a03b | `failed := allocate(64U 1U)` |
| calls.lm2:361 | filled | 96304a03b | `names := allocate(length(group) + 1U sizeof(@))` |
| calls.lm2:362 | filled | 96304a03b | `given := allocate(length(group) + 1U 1U)` |
| exchange.lm2:998 | by_row | 96304a03b | `places := allocate(room sizeof(@))` |
| exchange.lm2:999 | by_row | 96304a03b | `actuals := allocate(room sizeof(@))` |
| exchange.lm2:1000 | by_row | 96304a03b | `codes := allocate(room sizeof(@))` |
| interpreter.lm2:4208 | stored | 96304a03b | `held := allocate(count * width + 1U 1U)` |
| interpreter.lm2:4226 | stored | 96304a03b | `filling := allocate(2U sizeof(StaticValue))` |
| interpreter_post.lm2:108 | turned | 7a131268f | `value := allocate(1U sizeof(StaticValue))` (commit before 228's tip; its text was not in 228's file at this place) |
| names.lm2:636 | compounded | 96304a03b | `spelling := allocate(length(word) + 1U 1U)` |
| native_rows.lm2:1635 | c_formatted | 6a9eb0ed1 | `answered := allocate(64U 1U)` (written at 228; counted as added by text multiset, check) |
| native_rows.lm2:1636 | c_formatted | 6a9eb0ed1 | `failed := allocate(64U 1U)` (same as above) |
| walk.lm2:4312 | assigned | 96304a03b | `slots := allocate(places * 3U sizeof(@))` |
| walk.lm2:27888 | opened | 96304a03b | `state\loop_marks := allocate(32U sizeof(size_t))` |
| walk.lm2:27889 | opened | 96304a03b | `state\loop_mark_methods := allocate(32U sizeof(@))` |
| walk.lm2:31362 | sign | 96304a03b | `froms := allocate(wider sizeof(@))` |
| walk.lm2:31363 | sign | 96304a03b | `tos := allocate(wider sizeof(@))` |
| walk.lm2:31439 | call | 96304a03b | `froms := allocate(wider sizeof(@))` |
| walk.lm2:31440 | call | 96304a03b | `tos := allocate(wider sizeof(@))` |
| walk.lm2:31519 | mapped | 96304a03b | `froms := allocate(wider sizeof(@))` |
| walk.lm2:31520 | mapped | 96304a03b | `tos := allocate(wider sizeof(@))` |
| walk.lm2:37117 | roomy | 96304a03b | `texts := allocate(wider sizeof(int))` |

Notes:
- The arena_asker_to_int and chunk_address / arena_address_count sites did not change in count or text.
- native_rows.lm2:1635-1636 and interpreter_post.lm2:108 are not 229 code by their commit; they appear as added because the multiset of exact texts differs. Check before counting them.
- The method names come from the nearest header above; a line inside a nested block can have a method name one level off.
