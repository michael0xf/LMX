# pf04 step 1: every declaration and TYPE read behind an accessor

Sonnet, 1 December 2026 (Opus approved the plan and the gate: zero direct reads of a declaration or TYPE frame outside
the accessors; pushed after pf06 is measured). Input: `dev/pointer_forms/haiku/DIRECT-TYPE-READS.tsv` (`67b8f64b7`),
block `direct`; the P0 rows are the lowering itself and leave with it in the last step.

## Accessors

In `l2_frontend_helpers.lm2`, beside `lm_compiler_address_depth` and `lm_compiler_frame_head`; each answers from
today's lowered Frame, exactly as the replaced text did; the last step changes only their insides. A node that is not
a Frame answers 0 (as `lm_compiler_frame_head` does).

| accessor | answers | replaces |
|---|---|---|
| `fn: lm_compiler_decl_type_is (const: (c.LmP0Node@: source_node); const: (char@: word)) int` | 1 when the declared TYPE is the one word `word` | `lm_compiler_frame_head(node, word)` where `word` is a primitive or TYPE word |
| `fn: lm_compiler_decl_type_word (const: (c.LmP0Node@: source_node)) const: c.LmP0Text@` | the head text of the declaration, 0 for no Frame | a `frame\head` passed to `lm_compiler_head_word`, `lm_compiler_prim_type_word`, `lm_compiler_predef_receiver` in a declaration or TYPE read |
| `fn: lm_compiler_decl_depth (const: (c.LmP0Node@: source_node)) int` | the pointer depth the head writes | `lm_compiler_address_depth(frame\head)` in a declaration, formal, result, field or TYPE read |
| `fn: lm_compiler_decl_is_array (const: (c.LmP0Node@: source_node)) int` | 1 for an Array declaration | `lm_compiler_frame_head(node, "[]")` |
| `fn: lm_compiler_decl_is_reference (const: (c.LmP0Node@: source_node)) int` | 1 for a declaration whose head is the one `@` | `lm_compiler_frame_head(node, "@")` in a declaration read |
| `fn: lm_compiler_decl_name_field (const: (c.LmP0Node@: source_node)) @c.LmP0Field` | the field of the declared name | `frame\body\first_field` (next active) read as the name |
| `fn: lm_compiler_const_operand (const: (c.LmP0Node@: source_node)) @c.LmP0Field` | the operand field of a `const`, `immutable` or `independent` group | `frame\body\first_field` of such a group |
| `fn: lm_compiler_sig_result_field (const: (c.LmP0Node@: sig)) @c.LmP0Field` | the result field of a signature, the field after the args | `args\next` read as the result in `lm_compiler_t7_take_sig` |
| `fn: lm_compiler_sig_args_field (const: (c.LmP0Node@: sig)) @c.LmP0Field` | the args field of a signature, its first active field | the args read in `lm_compiler_t7_take_sig` |
| `fn: lm_compiler_sig_result_text (const: (c.LmP0Node@: sig)) const: c.LmP0Text@` | the result atom text when the result field, its value and the value's data are present, else 0 | the result presence test and the atom passed to `lm_compiler_ret_type_word` |
| `fn: lm_compiler_decl_head_name (const: (c.LmP0Node@: source_node)) const: c.LmP0Text@` | the written head, 0 for no Frame; compared with names, never reinterpreted | a `frame\head` read as a name where it can reach a TYPE head (Opus, 1 December) |
| `fn: lm_compiler_app_type_word (const: (c.LmP0Node@: source_node)) const: c.LmP0Text@` | the head `lm_compiler_app_head` answers, read as a TYPE or qualifier word | the TYPE and qualifier uses of `lm_compiler_app_head` |
| `fn: lm_compiler_frame_type_word (const: (c.LmP0Frame@: frame)) const: c.LmP0Text@` | the head of a Frame pointer read as a TYPE word | a TYPE read of `frame\head` where no node is at hand |
| `fn: lm_compiler_frame_head_name (const: (c.LmP0Frame@: frame)) const: c.LmP0Text@` | the written head of a Frame pointer, compared with names, never reinterpreted | the name read of `frame\head` where no node is at hand and it can reach a TYPE head |

A TYPE use and a name use never share an accessor: the last step changes the inside of the TYPE ones only. A
predicate fed by both takes them apart: `lm_compiler_head_absent` gets the name text and the TYPE word as two
parameters (a caller holding one plain text passes it twice). `lm_compiler_head_word` answers 0 for every prefix head,
so it reads the written head. A TYPE test of a formal's callable word `fn` is `lm_compiler_decl_type_is`.

A site that takes the TYPE itself takes it from the answering function the table names
(`DIRECT-TYPE-READS.tsv`, column `nearest_answering_function`) when that gives the same value for every input; where it
would not, add no new meaning: report the site.

Not in this step: operator reads of `@x` and receiver words that are no TYPE (`if`, `else`); they are no TYPE
position.

A `const`, `immutable` or `independent` head test is `lm_compiler_decl_type_is`. A function that takes a text or a
head as its parameter reads no Frame: its caller's read is switched. The predicates and readers that answer
(`lm_compiler_address_depth`, `lm_compiler_head_word`, `lm_compiler_prim_type_word`, `lm_compiler_ref_tail_atom`,
`lm_compiler_check_sizeof`) are accessor bodies. A read of these rules that the table lacks is switched the same
way.

## Rules for the change

- Behaviour is unchanged: each accessor holds the replaced expression; no condition is added, dropped or reordered
  (evaluation order of side-effecting calls included).
- Base: the effective file of each module (`pointer_forms/sonnet/src` where it holds one, else `leaf_writer/*/l1_3`,
  else `selfbuild/src`), committed unedited first.
- New exported functions go into the name table of `l2_frontend_helpers` in BOTH `tools/build.lm2`
  (`pointer_forms/sonnet` and `pointer_forms/sonnet/s5`).
- Acceptance: byte-identical L1 over the translator sources and the set (Opus's pf build against pf06's).
