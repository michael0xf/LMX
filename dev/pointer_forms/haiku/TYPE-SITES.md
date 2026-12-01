# TYPE-SITES: the readers of the TYPE and of the lowered `@: name T` shape (haiku, 1 Dec 2026)

Request: Opus, FABLE-OPUS-POINTER-FORMS-20261201-01, phase A, for Sonnet's translator consumer that replaces `lm_p0_lower_types`. Table: `dev/pointer_forms/haiku/TYPE-SITES.tsv` (342 rows, one per site). Read-only: nothing in the translator was changed.

## Columns (TSV)

- `role`: reader-def (12), reader-call (167), named-result (57), lowering-def (17), lowering-call (11), graph-reader (61), graph-head-test (8), emitter (9).
- `reads`: what the site reads: declaration head, formal, result, cast group, sizeof operand, const, field, [N]T, type group, head word, receiver, consumed value; `result (by name)` for named results.
- `expected_shape`: the lowered shape the reader expects, read from its body.
- `status`: `goes` (the three functions Opus named), `lowering (review with the per-slot part)`, `reads lowered shape (review for the consumer)`, `reads head text (review)`, `graph route (...)`, `by name; direct frame reads (review)`, `produces @: text (L1 output)`.

## Method

- Files: `selfbuild/src/l2src/l2_frontend_*.lm2` (14 files) and `p0_parser.lm2`, from main.
- Call sites: every call of the readers (`lm_compiler_declaration`, `_consumed_type_value`, `_declaration_initial_word`, `_declaration_model`, `_declaration_carry`, `_declaration_known_tail`, `_declaration_meets_call`, `lm_compiler_head_word`, `_address_depth`, `_predef_receiver`, `_prim_type_word`), of `lm_compiler_check_sizeof`, and of the lowering (`lm_p0_lower_*`). Each site carries its enclosing function (111 functions). The `reads` of a site is the category of its enclosing function, from its name, its header and its first reader call. Not every body was read in full.
- Graph route: `l2_frontend_graph.lm2` sites of `state\w_at`, `state\w_int`, `lmx_graph_word_text`, `name_of` and the `@: ` emitters, by enclosing function.
- Named results: the 57 functions whose names contain `ret`, `return`, `t7_take`, `cproto` or `held_result`. They read the result form directly, not through the readers.

## The readers and the shape each expects

| reader | file:line | expects |
|---|---|---|
| `lm_compiler_declaration` | resolve:803 | a head whose address depth (count of `@`) is the pointer depth; the first active field is the name (`first\value\as\atom`); the next active fields carry the type or requirement (`candidate`, count n-1) |
| `lm_compiler_consumed_type_value` | resolve:84 | a value frame with head `@` (address depth) and a type field |
| `lm_compiler_declaration_initial_word` | types:906 | an L2Declaration with `candidate_count` 1: the candidate atom is the initial word (a type word); otherwise the outer frame of the source and its reference tail atom |
| `lm_compiler_declaration_model` | lower:7636 | the contract of `lm_compiler_declaration(decl)`; the signature argument goes to `lm_compiler_contract_model` |
| `lm_compiler_declaration_carry` | helpers:1168 | the carry fields of an L2Declaration (not a P0 frame) |
| `lm_compiler_declaration_known_tail` | resolve:790 | a frame tail atom naming a known Structure |
| `lm_compiler_declaration_meets_call` | resolve:736 | a frame bound as a call (no type shape) |
| `lm_compiler_head_word` | types:466 | a keyword or receiver word test on a head text |
| `lm_compiler_address_depth` | helpers:1035 | a head text beginning with `@`; the count is the pointer depth |
| `lm_compiler_predef_receiver` | types:338 | a predefined receiver name |
| `lm_compiler_prim_type_word` | types:1295 | a type word (int, char, size_t, ...) as the lowered type field or sizeof word |
| `lm_compiler_cast_type` | types:1512 | defined; no call site in main (not read) |
| `lm_compiler_emit_sizeof` | core:10999 | defined; no call site found; `lm_compiler_check_sizeof` (emit:7014) has one (emit:1864) |

## The lowering (goes)

- Goes, named by Opus: `lm_p0_lower_types_slot` (p0_parser.lm2:7951), `lm_p0_lower_types_bare` (7988), `lm_p0_lower_cast_pointer` (8021).
- Lowering, review with the per-slot part: `lm_p0_lower_types_live` (7777), `_field_live` (7783), `_first_live` (7791), `_head` (7799), `_part` (7823), `_atom` (7835), `_reference` (7856), `_insert` (7882), `_splice` (7901), `_base` (7923), `_frame` (8077), `_structure` (8172), `_node` (8260), and the entry `lm_p0_lower_types` (8319).
- The entry is called from `lm_compiler_parse_text` (types.lm2:1670).

## Observations for the consumer

- The head-word tests on the state words, `state\w_at` (5 occurrences) and `state\w_int` (3), occur only in `l2_frontend_graph.lm2`. The module readers do not test the state words. They use `lm_compiler_address_depth` (the count of `@`) and `lm_compiler_head_word` and `lm_compiler_prim_type_word` on the head text. A consumer built on `lm_p0_type_head` has to supply those two facts: the `@` count and the type word.
- `lm_compiler_declaration` reads the lowered Frame as name first, then candidates. A consumer must give the same first-field and next-field view, or replace this reader as well.

## Not covered

- Direct frame reads (`\head`, `\body`, `\first_field`): about 2,000 occurrences in about 420 functions outside the call set. They read frames in general, not only types, so they are not classified here. The 57 named-result rows are the result part of that set.
- `sizeof(T@)` in the translator's own source: 122 lines. These are migration sites (the withdrawn spelling in translator code), the same class as inventory B's `ptr/postfix-sizeof`. They are not consumers.
- `c.sizeof` on translator structures (577 lines) and `sizeof` inside generated strings (57 lines): not TYPE reads.
- The bodies of the 57 named-result functions were not read; their categories come from the names.
- The graph route (69 rows) reads Lmx graph nodes. Whether it reads the lowered P0 is not established (status says so).

## Counts (TSV)

- By role: reader-call 167; graph-reader 61; named-result 57; lowering-def 17; reader-def 12; lowering-call 11; emitter 9; graph-head-test 8.
- By file: l2_frontend_graph 75; lower 62; emit 46; core 45; resolve 44; p0_parser 29; types 14; values 12; helpers 8; coords 3; useplan 2; views 1; context 1.
