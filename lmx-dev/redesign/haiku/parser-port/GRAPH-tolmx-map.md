# Companion to GRAPH.md: print side, read side, runtime names and side tables (H23, part B)

Source: a read-only pass over `selfbuild/src/l2src` (`lmx_graph.lm2`, `lmx_graph_copy_owned.lm2`, `l2_graph_tool.lm2`,
`lmx_gc_graph.lm2`, `l2_graph_retype.lm2`, `lmx_graph_run.lm2`) at `96925e937`. The pass returned its results in its reply
and did not write a file; the lines marked **checked** were re-read in the source for this file. Other lines are the pass's own.

## 1. toLmx: the print side

| name | file | lines | role |
|---|---|---|---|
| `lmx_graph_dump` | `lmx_graph.lm2` | 3572–3576 | **toLmx**: text of the root's fields (**checked**) |
| `lmx_graph_dump_marked` | `lmx_graph.lm2` | 3579–3588 | print between `GRAPH-<mark>-BEGIN` and `GRAPH-<mark>-END` lines |
| `lmx_graph_dump_child` | `lmx_graph.lm2` | 3497–3505 | fields at a depth, on the print path |
| `lmx_graph_dump_at` | `lmx_graph.lm2` | 3365–3493 | one field per line; dispatch on the record kind |
| `lmx_graph_dump_frame` | `lmx_graph.lm2` | 3511–3569 | Frame or Structure at a depth |
| `lmx_graph_dump_token` | `lmx_graph.lm2` | 2908–3078 | one field in token form |
| `lmx_graph_dump_fields` | `lmx_graph.lm2` | 3082–3095 | fields in line form |
| `lmx_graph_dump_declaration` | `lmx_graph.lm2` | 3140–3219 | fn/sub declaration with `end:` |
| `lmx_graph_dump_block` | `lmx_graph.lm2` | 3233–3270 | block `head:` … `end: head` |
| `lmx_graph_dump_formal` | `lmx_graph.lm2` | 3099–3133 | formals of a declaration |
| `lmx_graph_dump_type_head` | `lmx_graph.lm2` | 2875–2906 | type head |
| `lmx_graph_dump_typed` | `lmx_graph.lm2` | 1554–1566 | typed place `row: name text` |
| `lmx_graph_dump_indent` | `lmx_graph.lm2` | 2755–2762 | indentation per depth |
| `lmx_graph_dump_enter`, `_on_path`, `_again` | `lmx_graph.lm2` | 2769–2797 | cycle test on the print path; a revisited Structure prints its name or `...` |
| `lmx_graph_dump_text` | `lmx_graph.lm2` | 2908–3078 | (see the driver below) |
| `lm_graph_run_file` | `l2_graph_tool.lm2` | 2914–2952 | `run FILE` prints the graph before and after the run |
| `lm_graph_dump_text` | `l2_graph_tool.lm2` | 4477–4510 | prints into a scratch file and returns the bytes (open at 4460–4470) |
| `lm_graph_check_parts_file` | `l2_graph_tool.lm2` | 4544–4688 | compares the whole and the parts prints (`strcmp` at 4642, **checked**) |

Record kinds dispatched in `lmx_graph_dump_at` (`lmx_graph.lm2:3380–3489`): 0 typed place (`row: name text`); 1 int
(`int: name value`, or `int: value`); 2 word (`name: word`, or a bare word); 3 place without value (`int: name`); 4 Lmx
(printed by `lmx_graph_dump_frame`); 5 int reference (`@: name int @head`, `@: name int 0`); 6 reference to Lmx
(`@: name head`, with an unnamed target printed as a block); 8 `@: name int`; 9 `@: name`. Any other kind returns 1, a refusal.
Every printed name comes from `lmx_graph_name_of` (`lmx_graph.lm2:844–854`). A missing name makes the print return 1, except
for words, which print bare.

## 2. fromLmx: the read side

- **Not found.** No definition, call or identifier named `fromLmx`, `from_lmx` or `to_lmx` in `selfbuild/src`, `l1src` or
  `selfbuild/tests` (**checked**). The only occurrences are comments: `lmx_graph.lm2:3`, `lmx_ids.lm2:7`, `lmx_ids.lm2:204`.
- The only reader of text into a graph is the L2 builder: `lm_graph_build_file` (`l2_graph_build.lm2:1646`) parses with
  `lm_p0_parse_file` (`:1658`) and builds with `lm_graph_build_root` (`:1668`, defined at `:1594`). No function parses
  printed graph text back. `lm_graph_dump_text` returns bytes only.
- The printed form is meant to be read again as L2 (comment at `lmx_graph.lm2:3041`: "read again, the text makes the same
  record"). The one print/read pair named in code is `sys\descriptor(` printed at `lmx_graph.lm2:2920` and read at
  `l2_graph_build.lm2:1352–1353`.

## 3. `sys\toLmx` and `sys\fromLmx` outside the sources

- Example programs use them: `tests/draft_examples` 2 files (`message_case.lmx:33`, `tag_cases.lmx:89` and `:141`),
  `tests/doc_examples` 17 files (`sys\fromLmx(bodyText)`), `tests/history` 2 copies (**checked counts** by `git grep`).
- No runner executes them: `draft_examples` is named only in the redesign inventory documents under `lmx-dev/redesign/sonnet`
  (**checked**).
- No test prints a graph and reads it back.

## 4. Checks on printed output (not read-back)

- `lm_graph_check_parts_file` (`l2_graph_tool.lm2:4544–4688`): two prints of two builds, whole against parts.
- `tests/parser/current/expectations.json`: 13 `graph` entries (modes lines, bytes, chunk, each-offsets) compare printed
  output files, e.g. `graph_nested_l2.lm2.graph-lines.out`.
- `selfbuild/tools/build.lm2:3968–4027` (`bld_graph_section_same`) compares the GRAPH-AFTER section of a run with an expected file.

## 5. Names in the graph runtime (62 rows)

Where the former runtime (not the builder) resolves names or does semantics. Line numbers are the runtime's own.

| where | function | what it does |
|---|---|---|
| G:844 | `lmx_graph_name_of` | spelling of an address from the name table |
| G:872 | `lmx_graph_slot_name` | name a slot answers to: cell, Lmx or declaration |
| G:890 | `lmx_graph_named` | slot index by canonical name (pointer compare) |
| G:2118 | `lmx_graph_declaration_place_name` | name of a declared place under a proved contract |
| G:2167 | `lmx_graph_formal` | formal field of a declaration Structure by name |
| G:2233 | `lmx_graph_field` | Structure field; a reference step reads the target's field |
| G:2677 | `lmx_graph_space_find` | latest row of a name in the live block scope |
| G:1987 | `lmx_graph_type_form` | Array TYPE with live operands lowered to a recipe |
| G:1214 | `lmx_graph_number_read` | C99 number literal: kind and magnitude |
| G:3671 | `lmx_graph_language_receiver` | language word test (receiver, declaration, type word) |
| G:968 | `lmx_graph_primitive_receiver` | primitive receiver by canonical name addresses |
| G:4185 | `lmx_expr_climb` | precedence climbing: operator grouping of fields |
| G:4244 | `lmx_expr_tree` | expression tree of chain fields |
| G:4318 | `lmx_expr_apply` | operation on typed values |
| X:2937 | `lmx_graph_select_binding` | binding search: current DATA, inherited inputs, lexical part |
| X:3100 | `lmx_graph_lexical_binding` | lexical part of the binding search |
| X:3230 | `lmx_graph_resolve_binding_context` | binding context chosen for address consumers |
| X:3248 | `lmx_graph_resolve_value` | one resolver for query and consumption |
| X:3267 | `lmx_graph_resolve` | classification and consumption share one search |
| X:2458 | `lmx_graph_binding_name` | name from a field's declaration contract |
| X:2499 | `lmx_graph_data_find_scope` | DATA scope search by name |
| X:2558 | `lmx_graph_data_visible` | declarations of a short name visible in DATA |
| X:781 | `lmx_graph_work_data_visible` | short-name lookup in owner records |
| X:647 | `lmx_graph_space_binding` | local callable binding shadows only the free fallback |
| X:2625 | `lmx_graph_step_index` | slot of the owner named by a raw path step |
| X:2771 | `lmx_graph_step` | `\word` step read from a value |
| X:2808 | `lmx_graph_step_place` | place a step names, for a write |
| X:2701 | `lmx_graph_atom_target_context` | entity an atom refers to |
| X:1734 | `lmx_graph_place_name` | destination by argument index or existing name |
| X:10047 | `lmx_graph_place_slot` | slot holding the place named `name` |
| X:7300 | `lmx_graph_call_candidates` | declarations a call of a name can select |
| X:7741 | `lmx_graph_select_call` | declaration chosen for a call (name and actuals) |
| X:7866 | `lmx_graph_eval_selected` | call of a name declaring callables, by selection |
| X:7404 | `lmx_graph_pair_written` | declaration code paired with written actuals |
| X:3517 | `lmx_graph_bind_formals` | written actuals bound to formals |
| X:3595 | `lmx_graph_bind_inputs` | Structure fields bound to data inputs |
| X:3296 | `lmx_graph_call_shape` | shape and default preflight before any actual is evaluated |
| X:3972 | `lmx_graph_preflight_scope` | admission of a scope before evaluation |
| X:4525 | `lmx_graph_construct` | explicit construction admission |
| X:4763 | `lmx_graph_admit_path` | structural receiving pass for field-reading paths |
| X:7936 | `lmx_graph_eval_structural` | structural call of an ordinary Structure |
| X:8069 | `lmx_graph_structural_diagnosis` | diagnosis of a structural call at translation |
| X:8359 | `lmx_graph_call_diagnosis` | diagnosis of a record call at translation |
| X:10452 | `lmx_graph_receivers_open` | contracts of receivers fn and sub |
| X:10884 | `lmx_graph_receiver_bind` | arguments of a receiver fn/sub bound |
| X:11105 | `lmx_graph_fn_decl_name` | written name of fn/sub |
| X:9052 | `lmx_graph_merge_check` | merge admission check |
| X:10024 | `lmx_graph_eval_merge` | `merge(operand; ...)` evaluation |
| X:11550 | `lmx_graph_record_effect` | whether a record runs anything when evaluated |
| X:11730 | `lmx_graph_described_value` | value of an effect-actual from its description, nothing run |
| X:6361 | `lmx_graph_normalize_array_type` | Array type normalisation |
| X:2068 | `lmx_graph_place_type` | kind and full type of a place |
| X:11871 | `lmx_graph_declared_abi` | ABI of a declared place's type |
| C:3153 | `lmx_copy_name_prepare` | name preparation for graph copy and merge projection |
| C:3106 | `lmx_copy_spelling_prepare` | name of a copied place from its source occurrence |
| C:1127 | `lmx_qualify_tree_preflight` | profile admission of a qualified tree |
| C:798 | `lmx_qualify_edge` | admits one graph edge into the selected tree |
| T:61 | `lm_graph_emit_name_row` | name-table row of a value, as a name call |
| T:1528 | `lm_graph_context_step` | place a step names in the Structure owner |
| T:2866 | `lm_graph_call_entry` | ENTRY path of a body (`Case\run`) |
| T:2735 | `lm_graph_build_sources` | SOURCES; builds roots through `lm_graph_build_root` (2841) |
| T:5112 | `lm_graph_head_proven_fn` | whether the head of a consumed call is an ordinary fn |
| R:162 | `lm_rt_head_kind` | head kind of a Frame (fn, sub, sizeof, …) |
| R:287 | `lm_rt_form` | record classification by fields |
| B:176–179 | (builder) `l2_graph_build.lm2` | `name_of` of a raw node tests its kind |
| B:717–720 | (builder) `l2_graph_build.lm2` | `name_of` tests in assignment classification |
| B:762–793 | (builder) `l2_graph_build.lm2` | registers declared names through `lmx_graph_name_address` |
| B:1352–1353 | (builder) `l2_graph_build.lm2` | `sys\descriptor` head branch builds a type reference |
| B:1495–1497 | (builder) `l2_graph_build.lm2` | `slot_name` and `name_of` tests |

File keys: G `lmx_graph.lm2`, X `lmx_graph_run.lm2`, C `lmx_graph_copy_owned.lm2`, T `l2_graph_tool.lm2`, R `l2_graph_retype.lm2`,
B `l2_graph_build.lm2`. Name-table call lines: `lmx_graph_name_of` on 117 lines of `lmx_graph_run.lm2`, 58 of `lmx_graph.lm2`,
43 of `l2_graph_tool.lm2`, 5 of `l2_graph_build.lm2` (lines, not functions). None in `lmx_graph_copy_owned.lm2`,
`lmx_gc_graph.lm2` or `l2_graph_retype.lm2` apart from the copy rows above.

## 6. Side tables in the former code (19 rows, keyed by address or handle)

| where | keyed by | stores or role |
|---|---|---|
| G:207, G:57, G:92 | spelling bytes (length) | canonical address of each spelling in the state's texts and count table |
| G:611, G:618, G:642, G:660 | address (hash `names_index`, `index_cap`) | name rows `{address, name}`; row index in `names_len` |
| G:335, G:352 | arena | the arena's one address-to-name record; close detaches it |
| G:702, G:744 | arena | name rows moved with arena ownership; freed intervals retired |
| G:2635–2751 | name address (block scope) | live traversal rows: name to value (`space_push`, `space_find`, `space_put`) |
| X:118–167 | activation row (name) | DATA snapshots of an activation; row lookup at X:11390 |
| X:2429–2454 | name | registry of callables in data |
| C:24–88, C:200, C:262 | source address | operation-local identity map: source address to destination address |
| C:90–147, C:302 | stack position | work list of source Structure addresses |
| C:526–720 | address interval | span table of reached physical carriers, sorted, completeness check (address intervals, not source spans) |
| G:2401–2428 | address | traversal-local set of addresses, freed by its caller |
| G:2769–2797 | Structure address | print path: stack of Structures being printed (cycle test) |
| T:73–226 | graph address | temporary map: graph address to generated local number; destroyed by the translation |
| GC:192–222, GC:249–273 | chunk (block) address | mark per pass; a chunk is marked once; block live test |
| GC:367–383 | selected-code key (weak) | conditional retention of a native descriptor |
| G:539–594, G:578 | native code address | native descriptors; explicit installation |
| R:46–62, R:95 | record position | census table: place, form word and keep code per record |
| `lmx_ids.lm2:109, :205, :220` | spelling bytes and numeric code | name-to-code and code-to-name table; not called in the six scope files or `l2_graph_build.lm2` |

Not found in the former code:

- **Diagnostics keyed by address:** none. Diagnostics are status codes plus stderr lines: `l2_graph_tool.lm2:946–990` and
  `2986–2996`; `lmx_graph_run.lm2:8069–8145` and `8359–8399`.
- **Source spans on the graph:** none. Source offsets appear only in the P0 observation code (`l2_graph_tool.lm2:3332–3529`)
  and in the retype edits (`l2_graph_retype.lm2:233–273`). The span-like tables in `lmx_graph_copy_owned.lm2` are address
  intervals (row C:526–720).
