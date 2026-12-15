# INVENTORY-B: withdrawn pointer and array forms in the sources and tests

Haiku, 1 Dec 2026. Request FABLE-OPUS-POINTER-FORMS-20261201-01, part B, with its addition (array forms)
and Fable's review 95f59495f (the c.array lines of the kernel sources; the L1 files listed apart).
Read only: no source, test or document was changed. The scanner is `inventory_b.py` in this folder; run
`python dev/pointer_forms/haiku/inventory_b.py` from anywhere to rebuild both files. The rows are in
`INVENTORY-B.tsv` (file, line, shape, text; the norm untyped and the norm array rows are counted here only).

## 0. Summary

| what | L2 (.lm2, .lm3, .lmx) | L1 (.lm1) |
|---|---|---|
| withdrawn pointer occurrences (`ptr/*`) | 78679 | 45 |
| withdrawn array declarations (`arr/*` except keyword blocks) | 487 | 11 |
| `c.array:` blocks | 1 | 11 |
| `array:` keyword blocks (not in the norm) | 18 | 0 |
| flagged for a person (`review/*`) | 413 | 9 |
| not classified (`other/*`) | 14 | 0 |
| norm `@T:` occurrences (`norm/ptr-typed-*`) | 285 | 0 |

Files scanned: 3243. Occurrences in all: 98841. The norm untyped and norm array occurrences are not listed row by row: untyped pointers 18238, array norm 524.

## 1. Scope

| scope | files | extensions | note |
|---|---|---|---|
| selfbuild/src/l2src | 75 | .lm2 | kernel L2 sources |
| selfbuild/src/l1src | 0 | - | does not exist in the tree: 0 files |
| selfbuild/tests (all subfolders) | 1084 | .lm2, .lm3 | there is no `all` folder; the whole tree is scanned (graph, dyn, lib, os, os_twins, bits, cdoor, rr2, sha, suite, root files) |
| tests (root) | 2040 | .lm1, .lm2, .lm3, .lmx | includes the L1 files (.lm1: tests/parser/imported/02-lingvamyxa/l1src and tests/l1) and the retired .lmx examples |
| dev/leaf_writer, L1.2 and L1.3 copies | 44 | .lm2 | haiku and helper: l1_2_rows, l1_2_sites, l1_3, l1_3_sites; sonnet: l1_2, l1_3 |

Not scanned (dev/leaf_writer folders that are not L1.2 or L1.3 by name): dev/leaf_writer/opus/counter6 (3 files), dev/leaf_writer/opus/l1 (450 files), dev/leaf_writer/sonnet/controls (309 files), dev/leaf_writer/sonnet/convert (1 files), dev/leaf_writer/sonnet/l1_1b (4 files). Their L2 and L1 files are outside the scope the request gave; Fable can ask for them.

## 2. The norm and the withdrawn forms used

- Norm (kept): TYPE_DECLARATION_FORMS section 1 (`@Model: p`, `@int: left`, `[]Model: arr`, `[]int: values [1 2 3]`, the anonymous `[]int: [1 2 3]`), section 2 (`@@int`, `[]@int`, `@[]int`, `[][]int`, `[2][5]int`, `[]@`, `@[]@int`, grouped `@(Model)`), section 6 (`[](N)T`, `@(N)T`, `[](sizes)T`), and L2 section 18 (`@Type: name value`, `@: name value`, `@: p Model` with a role).
- Withdrawn: design section 3 (the postfix `T@:`, the casts `(T@)`, `sizeof(T@)`, the result `T@`, `@: name T v`, `@: name T`, the formal `(@: p int)`, the result `@: T`, `@: name void v`). Also the type before the name (`@: T name`), which is not in the norm (the norm puts the type before the colon).
- Concrete types: the primitive C words the tree uses (int, char, void, size_t, unsigned, and the other C primitives in the scanner, an approximation of the profile rows to check against the profile table) and the c.* door types (`c.LmxArena`, `c.FILE`, `c.L2Tm`; a `c.` name with a lower-case letter). A bare word that is neither is off-list.
- Off-list words (author rule: "a word not on the list is flagged for a person, never guessed"): after `@: name`, a lower-case off-list word in a declaration is a value or role (norm, kept); a capitalised one is flagged; in a formal, any off-list word is flagged (a formal has no value, so the word must be a type); in a result or cast, an off-list word is flagged.
- Arrays: the norm is `[dims]T: name` with `dims` any run of `[]`, `[N]`, `[](N)`, `[](sizes)`, `@` (sections 1, 2, 6) and the anonymous `[]T: [ ... ]`. Old: the postfix `T[...]: name`; `[]: T name` (type after the colon); `[]: name` (no element type); `@[]: name` (no type); `c.array:` and `array:` blocks. `name[i]: v` is an element write, not a declaration, and is counted as info only.
- Context: formal (the parentheses after `fn:`/`sub:` and `args:`), result (after the formal group), cast (the group after `cast:`), decl (the rest). A `sub:` header whose group holds body declarations counts those as formals.
- Masking: string literals are blanked and `#` comments are cut before matching. The generated L2 text inside string literals (for example the kernel's code generators) is therefore not counted.

## 3. Counts by shape (all scanned files)

| shape | total | L2 files | L1 files | meaning |
|---|---|---|---|---|
| arr/bare-colon-name-only-decl | 44 | 44 | 0 | [...]: name, no element type |
| arr/bare-colon-name-only-formal | 1 | 1 | 0 | ([...]: name) in a formal, no element type |
| arr/bare-colon-type-decl | 54 | 43 | 11 | [...]: T name, element type after the colon |
| arr/bare-colon-type-formal | 1 | 1 | 0 | ([...]: T name) in a formal, element type after the colon |
| arr/keyword-block-array | 18 | 18 | 0 | array: block keyword (not in the norm) |
| arr/keyword-block-c.array | 12 | 1 | 11 | c.array: block (L2 section 19: no entity c.array) |
| arr/pointer-prefix-bracket-decl | 51 | 51 | 0 | @[...]: name, pointer to array without an element type |
| arr/postfix-decl | 347 | 347 | 0 | T[...]: name, postfix array declaration (concrete T) |
| info/arr-element-colon-write | 54 | 33 | 21 | name[i]: v, an element write in colon form (not a declaration) |
| l1/ptr-grouped-decl | 25 | 0 | 25 | L1: @(T) without a colon in a declaration (L1 spelling or address-of) |
| l1/ptr-grouped-formal | 16 | 0 | 16 | L1: (const: @(char a)) formal in the L1 spelling |
| l1/ptr-grouped-result | 3 | 0 | 3 | L1: result @(T), the L1 spelling (L1 section 19 unifies) |
| norm/arr-prefix-decl | 424 | 424 | 0 | [dims]T: name, with a value or not (norm, sections 1, 2, 6) |
| norm/arr-prefix-ptr-elem-decl | 100 | 100 | 0 | []@: name (norm, section 2) |
| norm/ptr-counted-decl | 8 | 8 | 0 | @(N)T: name (norm, section 6) |
| norm/ptr-typed-cast | 1 | 1 | 0 | (cast: (@T) x) (norm) |
| norm/ptr-typed-decl | 284 | 284 | 0 | @T: name (norm) |
| norm/ptr-untyped-cast | 7922 | 7922 | 0 | (cast: (@) x) (norm) |
| norm/ptr-untyped-decl | 7521 | 7521 | 0 | @: name value or @: name (norm, kept) |
| norm/ptr-untyped-decl-path | 3 | 3 | 0 | @: name Box\x (path value, norm) |
| norm/ptr-untyped-formal | 2364 | 2364 | 0 | @: name in a formal (norm, kept) |
| norm/ptr-untyped-result | 428 | 428 | 0 | result @ (norm) |
| other/arr-bare-colon-decl | 6 | 6 | 0 | []: followed by neither a type nor a name (parser fragment) |
| other/parser-fragment-noname-decl | 6 | 6 | 0 | @: with no name (parser test fragment) |
| other/ptr-group-noncount-decl | 2 | 2 | 0 | @(...): with a group that is no count (not classified) |
| ptr/2arg-cast | 1863 | 1863 | 0 | (cast: (@: T) x), type after the colon in a cast |
| ptr/2arg-decl | 17 | 17 | 0 | @: name T, concrete T without a value (design row 6) |
| ptr/2arg-formal | 919 | 919 | 0 | (@: name T), concrete T in a formal (design row 7) |
| ptr/2arg-result | 106 | 99 | 7 | result @: T (design row 8) |
| ptr/3arg-decl | 4800 | 4800 | 0 | @: name T value, concrete T (design rows 5 and 9; incl. @: name void v) |
| ptr/postfix-cast | 26424 | 26424 | 0 | (cast: (T@) x), postfix type in a cast |
| ptr/postfix-decl | 22760 | 22760 | 0 | T@: name value (postfix declaration) |
| ptr/postfix-formal | 20450 | 20450 | 0 | T@: name in a formal (postfix) |
| ptr/postfix-other | 32 | 32 | 0 | T@ in another position (return:, signature notation, parser fragments) |
| ptr/postfix-result | 928 | 928 | 0 | result T@ (postfix) |
| ptr/postfix-sizeof | 345 | 345 | 0 | sizeof(T@), postfix type in sizeof |
| ptr/type-first-decl | 60 | 41 | 19 | @: T name value, concrete T before the name (norm is @T: name) |
| ptr/type-first-formal | 20 | 1 | 19 | (@: T name), concrete T before the name in a formal |
| review/arr-postfix-offlist-decl | 2 | 2 | 0 | Cap[...]: name, postfix array of an off-list base |
| review/ptr-offlist-3tok-decl | 24 | 24 | 0 | @: name word value, off-list word followed by a value |
| review/ptr-offlist-formal | 124 | 124 | 0 | (@: name word), off-list word in a formal (a formal has no value, so the word is a type) |
| review/ptr-offlist-result | 5 | 4 | 1 | result @: Word, off-list word as result |
| review/ptr-role-or-type-cap-decl | 211 | 211 | 0 | @: name Cap, capitalised word after the name: a Structure role (kept) or an unlisted type (old) |
| review/ptr-type-first-offlist-decl | 54 | 47 | 7 | @: Cap name, capitalised word before the name (declaration) |
| review/ptr-type-first-offlist-formal | 2 | 1 | 1 | (@: Cap name), as above, in a formal |

The `norm/ptr-untyped-*`, `norm/arr-*` and `info/*` shapes are counted in this table but are not in the TSV.

## 4. c.array blocks (the kernel sources, each file:line)

Kernel sources (`selfbuild/src/l2src`): **0** `c.array:` blocks. The text `c.array:` occurs 3 times there as raw text, none of them a block (each is a comment or a string literal, listed below).

| file | line | where | text |
|---|---|---|---|
| selfbuild/src/l2src/l1_backend_emit.lm2 | 1122 | comment | # `c.array: [c.NAME]:` -- not the text `c.NAME`, which is no C expression. |
| selfbuild/src/l2src/l2_frontend_emit.lm2 | 1001 | string literal | if: c.fprintf(out, "c.array:\n    const:\n        [1]: LmxScalarABI lmx_scalar_abi%d ((c.LMX_SCALAR_SIZE%d c.lmx_scalar_init%d c.lmx_scalar_ |
| selfbuild/src/l2src/l2_frontend_types.lm2 | 1275 | comment | # c.* is the raw door; a leading c.array: local declarator is gone too |

All `c.array:` blocks in scope (none in the kernel; the rest are in the L1 tests and one L2 test):

| file | line | text |
|---|---|---|
| tests/parser/imported/01-old-worked/tests/trans_c_surface_compact.lm2 | 30 | . . . c.array: [2]: LmRawBox boxes |
| tests/parser/imported/02-lingvamyxa/l1src/make.lm1 | 66 | c.array: []: char command 8192 |
| tests/parser/imported/02-lingvamyxa/l1src/make.lm1 | 82 | c.array: []: char command 8192 |
| tests/parser/imported/02-lingvamyxa/l1src/make.lm1 | 106 | c.array: []: char buffer 32768 |
| tests/parser/imported/02-lingvamyxa/l1src/make.lm1 | 168 | c.array: []: char command 8192 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_arg_segments.lm1 | 11 | c.array: []: int arr 4 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_c_surface_reference.lm1 | 19 | c.array: [2]: LmP0Text boxes |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_arg.lm1 | 7 | c.array: []: int xs 3 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_call.lm1 | 14 | c.array: []: int xs 2 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_deref.lm1 | 7 | c.array: []: int xs 4 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_inc.lm1 | 7 | c.array: []: int xs 4 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_strict_slash.lm1 | 19 | c.array: [2]: size_t xs 0U 0U |

Count per file: tests/parser/imported/01-old-worked/tests/trans_c_surface_compact.lm2 1, tests/parser/imported/02-lingvamyxa/l1src/make.lm1 4, tests/parser/imported/02-lingvamyxa/tests/l1/expr_arg_segments.lm1 1, tests/parser/imported/02-lingvamyxa/tests/l1/expr_c_surface_reference.lm1 1, tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_arg.lm1 1, tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_call.lm1 1, tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_deref.lm1 1, tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_inc.lm1 1, tests/parser/imported/02-lingvamyxa/tests/l1/expr_strict_slash.lm1 1.

## 5. L1 files (.lm1), listed apart

The L1 files are in `tests/parser/imported/02-lingvamyxa`: `l1src/make.lm1` (the only `l1src` folder in the tree) and `tests/l1/*.lm1`. The L1 spelling (`@: T name`, `@(T)`) is the one the unified spelling of L1 section 19 replaces (`@int: p`); the rules above are applied to them as they are, so the shapes below are candidates.

| shape | count | meaning |
|---|---|---|
| arr/bare-colon-type-decl | 11 | [...]: T name, element type after the colon |
| arr/keyword-block-c.array | 11 | c.array: block (L2 section 19: no entity c.array) |
| info/arr-element-colon-write | 21 | name[i]: v, an element write in colon form (not a declaration) |
| l1/ptr-grouped-decl | 25 | L1: @(T) without a colon in a declaration (L1 spelling or address-of) |
| l1/ptr-grouped-formal | 16 | L1: (const: @(char a)) formal in the L1 spelling |
| l1/ptr-grouped-result | 3 | L1: result @(T), the L1 spelling (L1 section 19 unifies) |
| ptr/2arg-result | 7 | result @: T (design row 8) |
| ptr/type-first-decl | 19 | @: T name value, concrete T before the name (norm is @T: name) |
| ptr/type-first-formal | 19 | (@: T name), concrete T before the name in a formal |
| review/ptr-offlist-result | 1 | result @: Word, off-list word as result |
| review/ptr-type-first-offlist-decl | 7 | @: Cap name, capitalised word before the name (declaration) |
| review/ptr-type-first-offlist-formal | 1 | (@: Cap name), as above, in a formal |

L1 files: 30, with occurrences in 20 of them.

| file | postfix | 3arg | 2arg | type-first | arr-postfix | arr-bare | arr-ptr-bracket | c.array | array: | flagged | other | norm @T: | l1 spelling |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tests/parser/imported/02-lingvamyxa/l1src/make.lm1 | 0 | 0 | 5 | 23 | 0 | 4 | 0 | 4 | 0 | 2 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_arg_segments.lm1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_c_surface_reference.lm1 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | 0 | 2 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_arg.lm1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_assign.lm1 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_call.lm1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_mix.lm1 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_read.lm1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_field_arg.lm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_arg.lm1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_call.lm1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_deref.lm1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_inc.lm1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_mix_anchor.lm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_fence.lm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_quoted.lm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_triple_args.lm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_triple_double.lm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_triple_single.lm1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_strict_slash.lm1 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 1 | 0 | 4 | 0 | 0 | 0 |

The `@: T name` (type before the name) rows of the L1 files are the `ptr/type-first-*` shape in the TSV, with file:line.

## 6. Per file (L2 files: .lm2, .lm3, .lmx), files with an occurrence in an old, flagged or other shape

| file | postfix | 3arg | 2arg | type-first | arr-postfix | arr-bare | arr-ptr-bracket | c.array | array: | flagged | other | norm @T: |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2 | 1026 | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_2_sites/src/l2src/lmx_graph_copy_owned.lm2 | 945 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_2_sites/src/l2src/lmx_value_owned.lm2 | 192 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_2_sites/src/l2src/lmx_walk_values.lm2 | 2313 | 233 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/src/l2src/l2_frontend_graph.lm2 | 340 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/src/l2src/lmx_walk_values.lm2 | 2332 | 237 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/frame_description_gc.lm2 | 0 | 17 | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_call_explicit_roots.lm2 | 1 | 31 | 44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_call_frames.lm2 | 0 | 31 | 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_call_values.lm2 | 0 | 102 | 161 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_context_ownership.lm2 | 0 | 29 | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_fn_data_typed.lm2 | 0 | 203 | 194 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_input_pass.lm2 | 2 | 8 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_merge_receivers.lm2 | 0 | 13 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_mutation.lm2 | 82 | 34 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_name_lifetime.lm2 | 0 | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_private_binding.lm2 | 0 | 23 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/graph_scalar_working.lm2 | 0 | 99 | 173 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/haiku/l1_3/tests/dyn/native_descriptor_storage.lm2 | 0 | 86 | 85 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/helper/l1_2_sites/src/l2src/lmx_graph_run.lm2 | 2466 | 308 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/helper/l1_3/src/l2src/lmx_graph_copy_owned.lm2 | 945 | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/helper/l1_3/src/l2src/lmx_graph_run.lm2 | 2558 | 329 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/helper/l1_3/src/l2src/lmx_value_owned.lm2 | 192 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/l2_frontend_graph.lm2 | 341 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/l2_graph_build.lm2 | 326 | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/lmx_arena.lm2 | 182 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/lmx_checks.lm2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/lmx_gc_graph.lm2 | 135 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/lmx_graph.lm2 | 855 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/lmx_pool.lm2 | 122 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/lmx_range.lm2 | 99 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/src/l2src/lmx_types.lm2 | 270 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/tests/dyn/graph_leaf_rows.lm2 | 34 | 19 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/tests/dyn/graph_typed_terminal.lm2 | 7 | 3 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_2/tools/build.lm2 | 718 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/src/l2src/l2_frontend_emit.lm2 | 5533 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/src/l2src/l2_graph_build.lm2 | 314 | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/src/l2src/l2_graph_tool.lm2 | 1035 | 42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/src/l2src/lmx_gc_graph.lm2 | 136 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/src/l2src/lmx_graph.lm2 | 908 | 91 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/src/l2src/lmx_types.lm2 | 297 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/tests/dyn/graph_leaf_rows.lm2 | 43 | 29 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/tests/dyn/types_ref_prefix.lm2 | 25 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet/l1_3/tools/build.lm2 | 718 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_emit.lm2 | 2057 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_platform_posix.lm2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_platform_win.lm2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_state_helpers.lm2 | 480 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_text.lm2 | 304 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_consumer_uses.lm2 | 119 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_copy_uses.lm2 | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_driver.lm2 | 695 | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_alloc.lm2 | 153 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_context.lm2 | 1111 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_coords.lm2 | 877 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_core.lm2 | 6438 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_emit.lm2 | 5497 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_graph.lm2 | 340 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_helpers.lm2 | 983 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_intern.lm2 | 336 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_lower.lm2 | 7079 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_resolve.lm2 | 1510 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_types.lm2 | 722 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_useplan.lm2 | 1710 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_values.lm2 | 1101 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_views.lm2 | 482 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_graph_build.lm2 | 314 | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_graph_retype.lm2 | 109 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 1025 | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_libc.lm2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/l2_receiving_source.lm2 | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_arena.lm2 | 172 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_arena_blocks.lm2 | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_arena_refs.lm2 | 67 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_array_owned.lm2 | 37 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_array_ref_owned.lm2 | 18 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_call.lm2 | 151 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_chars.lm2 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_chars_owned.lm2 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_checks.lm2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_child.lm2 | 57 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_gc.lm2 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_gc_graph.lm2 | 135 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_graph.lm2 | 755 | 82 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_graph_copy_owned.lm2 | 936 | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 2453 | 305 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_ids.lm2 | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_implements.lm2 | 1321 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_language_words.lm2 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_list_owned.lm2 | 40 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_manager.lm2 | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_manager_running.lm2 | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_manager_running_lane.lm2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_merge_owned.lm2 | 279 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_orphan.lm2 | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_pool.lm2 | 115 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_post.lm2 | 121 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_process_deadline.lm2 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_range.lm2 | 99 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_reparent.lm2 | 206 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_root.lm2 | 254 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_schedule.lm2 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_scratch.lm2 | 16 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_service.lm2 | 55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_settle.lm2 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_source_names.lm2 | 73 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_thread.lm2 | 153 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_turn.lm2 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_types.lm2 | 190 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_value_owned.lm2 | 185 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/lmx_walk_values.lm2 | 2248 | 224 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/p0_own.lm2 | 45 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/p0_parser.lm2 | 1134 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/p0_scan.lm2 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src/p0_text.lm2 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/bits/bit_reference_refused.lm2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/cdoor/c_call_one_actual.lm2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/cdoor/c_call_one_actual_root.lm2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/cdoor/deadline_machine.lm2 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/cdoor/define_struct_tm.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/cdoor/schedule_machine.lm2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/address_of_local.lm2 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/arena_hot_subsequence.lm2 | 5 | 14 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/bound_order_axby.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/bound_typed_reception.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/callable_place_fields.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 |
| selfbuild/tests/dyn/callable_place_signature.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 |
| selfbuild/tests/dyn/code_place_absent_assigned.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/code_place_data_input.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/code_write_walked.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/code_write_words.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 0 | 0 |
| selfbuild/tests/dyn/colon_known_deref_refused.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/colon_known_index_refused.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/comma_boundary.lm2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/comma_path_refused.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/common_numeric_array.lm2 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/common_numeric_value.lm2 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/composed_reference_refused.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| selfbuild/tests/dyn/copy_name_codes.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/data_source_cells.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/declaration_site.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/declaration_site_part.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/declared_source_interface.lm2 | 0 | 12 | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/entry_admission_order.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 |
| selfbuild/tests/dyn/exact_scalar_storage.lm2 | 0 | 188 | 220 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/execution_gc_native.lm2 | 0 | 2 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/execution_gc_roots.lm2 | 0 | 83 | 155 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/explicit_data_var_field.lm2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/formal_defaults.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/frame_description_gc.lm2 | 0 | 17 | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/free_c_abi.lm2 | 0 | 8 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/free_c_pointer.lm2 | 0 | 6 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/free_entry_binding.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/free_field_places.lm2 | 0 | 1 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/free_graph_address.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 0 |
| selfbuild/tests/dyn/free_index_places.lm2 | 0 | 5 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/free_machine_ops.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/free_model_admit.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/free_number_places.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/free_pointer_paths.lm2 | 0 | 9 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/free_result_convert.lm2 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/free_slot_rebind.lm2 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/free_value_consumers.lm2 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_call_explicit_roots.lm2 | 1 | 28 | 44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_call_frames.lm2 | 0 | 30 | 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_call_values.lm2 | 0 | 97 | 157 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_call_word.lm2 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_context_ownership.lm2 | 0 | 26 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_copy_names.lm2 | 0 | 9 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_fn_data_typed.lm2 | 0 | 198 | 189 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_input_pass.lm2 | 2 | 8 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_merge_receivers.lm2 | 0 | 13 | 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_mutation.lm2 | 81 | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_name_lifetime.lm2 | 0 | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_place_owner.lm2 | 0 | 14 | 25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_private_binding.lm2 | 0 | 23 | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_scalar_working.lm2 | 0 | 98 | 172 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_structure_result.lm2 | 0 | 27 | 53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/graph_typed_terminal.lm2 | 8 | 2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/head_index_array_refused.lm2 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/head_index_old.lm2 | 0 | 2 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/head_index_typed.lm2 | 2 | 2 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/held_structure_places.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/immutable_formal.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/immutable_formal_cell.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/immutable_reached_write.lm2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 25 | 0 | 0 |
| selfbuild/tests/dyn/index_checked_access.lm2 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/index_integer_value.lm2 | 5 | 37 | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/index_numeric_receive.lm2 | 0 | 7 | 4 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/index_numeric_unavailable.lm2 | 0 | 5 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/local_array_binding.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/local_array_const_index.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/local_array_pointer_read.lm2 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/local_array_store_only.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/local_array_var_index.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/map_chain.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/named_actuals_selected.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/native_descriptor_storage.lm2 | 0 | 86 | 85 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/numeric_unavailable_norow.lm2 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/occurrence_glued_refused.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/own_graph_reference_place.lm2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/place_map.lm2 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 7 | 0 | 0 |
| selfbuild/tests/dyn/place_struct_root_input.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/place_write_form.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/public_pointer_names.lm2 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/public_scalar_calls.lm2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/public_scalar_resolver.lm2 | 0 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/root_pointer_index.lm2 | 0 | 6 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/source_occurrences.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 | 0 |
| selfbuild/tests/dyn/split_selected_code.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/struct_call_selected.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/structure_path_write.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/structure_slot_write.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 | 0 |
| selfbuild/tests/dyn/sub_parts.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/typed_value_write.lm2 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/types_arena_drop.lm2 | 0 | 4 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/types_arena_release.lm2 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/types_attach.lm2 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/types_codes.lm2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/types_compositions.lm2 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/types_ref_prefix.lm2 | 25 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/types_rollback.lm2 | 0 | 6 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/unary_complement.lm2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/unary_data_selection.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/var_ordinary_child.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/whole_arguments.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/write_through_address.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/written_form.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 0 |
| selfbuild/tests/dyn/written_path_form.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/graph/address_array_type_refs.lm3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_index.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_missing.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_snapshot.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_type_refused.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_values.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/graph/bind_inner_other_type.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/bind_place_address_fallback.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/bind_place_address_free.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/bind_place_address_own.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/bind_place_autofill_kind.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/bind_place_autofill_kind_read.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/bind_place_chain_reference_pass.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_kind.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/cdoor_declarations.lm2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_data_pointer_null_read.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_data_pointer_nulled.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_data_read.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_data_read_not_reference.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_pointer_null_path_write.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/checks_pointer_null_step.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/checks_pointer_nulled.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/checks_pointer_nulled_path.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_pointer_takes_number.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/checks_reference_int_takes_structure.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_reference_path_int_takes_structure.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/checks_reference_structure_takes_int.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/computed_body_privacy.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/construction_paths.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/construction_redirect_current.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/construction_shape_path_group.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/copy_held_state.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/declaration_site_reference.lm3 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/declare_forms.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declare_place_reference.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/declared_model_interface.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declared_model_missing.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a03c_absent_computed_alone.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a03c_absent_computed_then_positional.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a03c_then_named_own_position.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a03m_absent_literal_alone.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a03m_absent_literal_then_positional.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a03n_literal_and_computed_forms_same_kind.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a03r_reference_declaration_absent_name.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declarg_a05c_outer_named_computed.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a05m_outer_named_literal.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a07c_form_after_off_position.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a08c_reversed_with_form.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_no_position_left.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_outer_name_literal_length.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_outer_name_same_inner.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_same_name_by_position.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_same_name_then_positional.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declsel_both_readings.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declsel_c02.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declsel_c03.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declsel_c12.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declsel_g04.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declsel_t02.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declsel_t04.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declsel_t05.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declsel_t06.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declsel_t08.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declsel_t09.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declsel_t10.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/deferred_numeric_type_refused.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_head_refused.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_places.lm3 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_read_refused.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_type_refused.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/fn_return_forms.lm2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/formal_declarations.lm2 | 0 | 0 | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/frame_computed_description.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/grouped_actual_contract.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/indirect_int.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/k3_reference_places.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/known_assignment.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/marks_ref_code_private.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/marks_ref_code_public.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/merge_reference.lm3 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/named_arguments.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/nested_expressions.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/graph/p0_argument_structure.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/path_context_alias_chain.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/path_write_native_level2.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/physical_reference_int_refused.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/physical_reference_records.lm3 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/physical_reference_structure_refused.lm3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/physical_reference_type_only.lm3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/place_missing_selector_reached.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/place_reference_launch.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/place_reference_unknown.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/point_fields.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/point_missing.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/point_required.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/point_take.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/received_structure_values.lm3 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/receiving_bare_read.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/receiving_group_roles.lm2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/graph/receiving_names.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/receiving_qualified_read.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/receiving_whole_read.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/receiving_whole_read_list.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/reference_alias.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/reference_int_work.lm3 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/reference_model_refused.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/reference_state_in_frame.lm3 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/reference_work.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/root_frame_snapshots.lm3 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/saved_address.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/saved_address_unfilled.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/scan_free_name_address_assigned.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/scan_free_name_address_first_use.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/select_both_one_decl.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| selfbuild/tests/graph/select_both_one_field.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/select_named_whole.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/select_nested_carried.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| selfbuild/tests/graph/select_nested_inner_ambiguous.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/select_opened_name_field.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/select_opened_value_field.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/select_receiver_sole_ref.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/select_receiver_two_ref.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/select_w_e_two_decls.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/select_whole_w.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/selector_admission.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/selector_admission_missing.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/selector_collision.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/selector_root.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| selfbuild/tests/graph/slot_atom_copy.lm3 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/slot_fact_growth.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/slot_typed_rhs_refused.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_actual_reference.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_actual_reference_not_default.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_actual_reference_other_shape.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_actual_reference_path_absent.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_index.lm3 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/struct_launch_operand_root.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/typeof.lm3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/uninit_reference_merge.lm3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/uninit_reference_missing.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/uninit_reference_places.lm3 | 0 | 2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/uninit_reference_visibility.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/uninit_reference_wrong.lm3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/lib/lib_m.lm2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| selfbuild/tests/lib/lib_owner.lm2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 |
| selfbuild/tests/native_closure_values.lm2 | 0 | 101 | 178 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/unit_os_prologue.lm2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/sha/sha256_vectors.lm2 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/03_domain_and_persistence__016_repository_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/03_domain_and_persistence__026_table_module_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/04_events_and_consistency__051_sharding_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/04_events_and_consistency__057_claim_check_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/05_cloud_and_resilience__097_retry_library_implementation_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/06_async_and_messages__088_structured_concurrency_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/09_functional_computation__082_monad_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/09_functional_computation__082_monad_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/09_functional_computation__091_maybe_container_and_bind_implementation_comparision.b01.lm3 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/09_functional_computation__092_trampoline_container_and_runner_implementation_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/10_algorithms__102_topological_sort_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__106_double_buffer_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__106_double_buffer_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__106_double_buffer_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__107_dirty_flag_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__107_dirty_flag_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__107_dirty_flag_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/11_state_and_simulation_patterns__108_fixed_timestep_comparision.b03.lm3 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/23_interpreter_comparison.b02.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/ARROW_EXAMPLES.b13.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_Fn_Receivers__PUBLICATION_CONTRACT.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_examples_and_analogies.ru.b02.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_examples_and_analogies.ru.b03.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_examples_and_analogies.ru.b05.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_examples_and_analogies.ru.b33.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b05.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b10.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b11.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b12.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b20.lm3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b22.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b23.lm3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b27.lm3 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b28.lm3 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b29.lm3 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b30.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b31.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b32.lm3 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b41.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/LMX_regression_examples.to_fable.en.b42.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S01_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S01_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S01_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S01_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S01_comparision.b05.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S02_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S02_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S02_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S02_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S02_comparision.b05.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S03_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S03_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S03_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S03_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S03_comparision.b05.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S04_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S04_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S04_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S04_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S04_comparision.b05.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S05_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S05_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S05_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S06_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S06_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S06_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S06_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S06_comparision.b05.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S07_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S07_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S08_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S08_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S08_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S08_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S09_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S09_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S09_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S09_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S11_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S11_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S11_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S11_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S17_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S17_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S22_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S23_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S23_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S23_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S24_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__S24_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__library_comparisons__SI02_comparision.b01.lm3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__library_comparisons__SI06_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.lmx | 2 | 0 | 0 | 0 | 9 | 1 | 2 | 0 | 1 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v02.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v03.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 |
| tests/doc_examples/retired/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v04.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 |
| tests/doc_examples/retired/src/examples__julia_comparison__J01_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J04_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J04_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J05_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J05_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J05_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J05_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J06_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J06_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J06_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J06_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J07_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J07_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J07_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J07_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J08_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J08_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J08_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J08_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J09_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J09_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J09_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J10_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J10_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J10_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J10_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J11_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J11_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J11_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J11_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J12_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J12_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J12_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J12_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J13_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J13_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J13_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J13_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J14_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J14_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J14_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J14_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J15_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J15_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J16_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J16_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J16_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J16_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J17_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J17_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J19_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J19_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J21_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J21_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J22_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J22_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J22_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J22_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J24_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J24_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J24_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__J24_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__JI01.lmx | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__JI01_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__JI04.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v02.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v03.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v04.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__julia_comparison__library_comparisons__shared_dependencies.v05.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 |
| tests/doc_examples/retired/src/examples__perl_comparison__P01_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P01_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P01_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P01_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P02_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P02_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P02_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P02_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P03_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P03_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P03_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P04_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P04_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P05_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P05_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P06_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P06_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P06_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P06_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P09_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P09_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P09_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P09_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P10_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P10_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P11_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P11_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P14_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P14_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P14_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P14_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P15_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P15_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P15_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P15_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P16_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P16_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P16_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P17_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P17_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P17_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P17_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P18_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P18_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P18_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P18_comparision.b04.lm3 | 1 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P19_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P19_comparision.b02.lm3 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P20_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P20_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P20_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P20_comparision.b04.lm3 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P21_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P21_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P21_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P21_comparision.b04.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P22_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__P23_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__PI02_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__PI04_comparision.b01.lm3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__PI07_comparision.b01.lm3 | 12 | 0 | 0 | 0 | 7 | 0 | 7 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.lmx | 20 | 0 | 0 | 0 | 13 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v02.lmx | 21 | 0 | 0 | 0 | 13 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v03.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 19 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v04.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 19 |
| tests/doc_examples/retired/src/examples__perl_comparison__library_comparisons__shared_dependencies.v05.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 21 |
| tests/doc_examples/retired/src/examples__perl_comparison__source__lmx__procedural__P15.lm3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__source__lmx__procedural__P16.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__source__lmx__procedural__P17.lm3 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__perl_comparison__source__lmx__procedural__P20.lm3 | 0 | 0 | 0 | 0 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired/src/examples__signatures__arrow_signatures.lm3 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/src/01_ui_and_navigation__001_mvc_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| tests/doc_examples/src/01_ui_and_navigation__002_mvp_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| tests/doc_examples/src/02_architecture_and_boundaries__014_blackboard_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/03_factory_method_node_prototype_comparison.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/08_objects_and_composition__073_service_locator_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/08_objects_and_composition__075_object_pool_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/08_objects_and_composition__080_type_object_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| tests/doc_examples/src/08_objects_and_composition__081_extension_object_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/LMX_examples_and_analogies.ru.b20.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| tests/doc_examples/src/LMX_examples_and_analogies.ru.b24.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/LMX_regression_examples.to_fable.en.b13.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/LMX_regression_examples.to_fable.en.b48.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/LMX_regression_examples.to_fable.en.b99.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/UNIFIED_OPERATIONS.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/src/examples__SBCL_comparison__S22_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/examples__SBCL_comparison__source__implementations__lmx__shared_dependencies.v05.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 |
| tests/doc_examples/src/examples__julia_comparison__J05_comparision.b06.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/examples__julia_comparison__J25_comparision.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/examples__julia_comparison__J26_comparision.b02.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/examples__julia_comparison__library_comparisons__JI01_comparision.b03.lm3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/src/examples__julia_comparison__library_comparisons__shared_dependencies.v06.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 |
| tests/doc_examples/src/examples__perl_comparison__P01_comparision.b06.lm3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/doc_examples/src/examples__perl_comparison__library_comparisons__shared_dependencies.v06.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 21 |
| tests/draft_examples/src/com.mtk.map/examples/tag_cases.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/draft_examples/src/com.mtk.map/p0/example.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 2 |
| tests/draft_examples/src/runtime_server/01_table_and_tree.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/bits/bit_reference_refused.lm2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/call/status_transport.lm2 | 0 | 11 | 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/cdoor/c_call_one_actual.lm2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/cdoor/c_call_one_actual_root.lm2 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/cdoor/define_struct_tm.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/child/reserve_values.lm2 | 0 | 14 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/lib_m.lm2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/lib_owner.lm2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/qualified_pointer_owner.lm2 | 0 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/qualified_pointer_provider.lm2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/mail/post_transport.lm2 | 0 | 18 | 31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/manager/running_values.lm2 | 0 | 16 | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/native_closure_values.lm2 | 0 | 104 | 178 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/settle/values.lm2 | 0 | 13 | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/sha/sha256_million.lm2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/sha/sha256_vectors.lm2 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/timing/values.lm2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/blank_01_factory.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/parser/current/call_data_revision/symbolic_head_at_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/current/call_data_revision/symbolic_head_at_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/current/call_data_revision/symbolic_head_square_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/current/call_data_revision/symbolic_head_square_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/current/call_data_revision/t233_c05_group_two_atoms_value_return.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/current/call_data_revision/t233_c06_empty_group_suffix_value_return.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/current/composed_head_array_toplevel_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/dynamic_binding/008_fused_update.lmx | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/dynamic_binding/009_fused_assignment.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/foreign_c_forms.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/foreign_py_forms.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/prefix_type_and_index_roles.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/parser/current/prefix_type_counter_value_boundary.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/prefix_type_grouped_heads.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/prefix_type_reference_arrays.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a01_array_init.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a02_array_empty_init.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a03_array_uninit.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a04_array_anonymous.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a05_generic_anonymous.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/current/t233_a06_ref_typed_value.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a07_ref_typed_null.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a08_ref_typed_uninit.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a09_refarray.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a10_generic_uninit.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a12_any_any.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a13_depth3.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a14_ptr_array.lmx | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a16_array_array.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a17_universal_ref.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/parser/current/t233_a19_array_destination.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/parser/current/t233_a20_lmx_ptr.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a21_char_array.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a22_empty_suffix_space.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a24_exact_name_suffix.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a30_square_base_plain.lmx | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a31_char_ptr_ptr.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_a32_size_array_init.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_d10_after_name_and_before_item.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_f01_postfix_name.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_f02_postfix_series.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_f04_two_actuals_semicolon.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_f05_postfix_space_operand.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_f10_typed_head_with_address.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t233_g01_old_three_argument.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| tests/parser/current/t236_a01_place_plain.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a02_place_value.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a03_depth2.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a04_depth3.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a05_c_type.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a06_named_type.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a08_call_value.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a10_const_group.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a11_in_blocks.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a12_two_in_a_row.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_a13_semicolons.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c01_cast.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c02_cast_depth2.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c03_cast_const.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c05_sizeof.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c06_sizeof_depth2.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c07_cast_in_cast.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c08_cast_of_call.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c09_cast_c_type.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c10_sizeof_c_type.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_c11_cast_const_c_type.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_d02_mixed.lmx | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_d03_empty_base.lmx | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_d06_inactive_array.lmx | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_d07_mix_mark.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_d08_assign_head.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_d09_compact_head.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_e01_array_head.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_e02_ref_array_head.lmx | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_e05_no_name.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_p01_c_name_postfix.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_p02_c_name_postfix_run.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_p03_c_name_in_call.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_p04_c_name_in_cast.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_q05_c_name_prefix_at.lmx | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t236_q08_c_head_whole.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t237_a08_flags_postfix.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t237_a10_flags_lowered_place.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t237_a11_flags_lowered_sizeof_bare.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/current/t237_a13_flags_inactive.lmx | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_array_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_array_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_ref_bare_return_is_item.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_ref_value_return_is_item.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_at_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_at_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_refarray_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_square_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_square_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_a09_in_function.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b01_const_formal.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b02_formals.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b03_result.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b04_result_depth2.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b05_result_void.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b06_const_result.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b07_sub.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b08_result_c_type.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b09_two_functions.lmx | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b10_c_formal_and_result.lmx | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_d01_internal_form.lmx | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_e04_array_in_function.lmx | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i01_result_bare.lmx | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i05_all_places.lmx | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i06_qualifier_group.lmx | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i08_formals_not_result.lmx | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t237_a04_flags_separator_closed.lmx | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t237_a12_flags_lowered_cast_result.lmx | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/fixtures/registry_view_parity_base.lm2 | 0 | 0 | 0 | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/repeat_head_groups.lmx | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| tests/parser/imported/01-old-worked/tests/short_form_body_after_inline_return.lmx | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_array_reference_quoted_formal.lm2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_c_surface_compact.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_getenv_index_probe.lm2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_index_bracket_spaces.lm2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_index_semantic_nested.lm2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_l4_generic_table_key.lmx | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_parser_managed_abi.lm2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_parser_thread_registry_isolation.lm2 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_multicolumn.lmx | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_none_cell.lmx | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_view_parity.lmx | 0 | 0 | 0 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/spec_revision_examples/src/GENERIC_EQUALITY.b01.lm3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| tests/spec_revision_examples/src/MONADIC_OPERATIONS.b04.lm3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

Files in scope with no occurrence of these families: 1314.

## 7. Per directory (the first three path parts)

| directory | files | postfix | 3arg | 2arg | type-first | arr-postfix | arr-bare | arr-ptr-bracket | c.array | array: | flagged | other | norm @T: |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dev/leaf_writer/haiku | 19 | 7233 | 1256 | 831 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/helper | 4 | 6161 | 683 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dev/leaf_writer/sonnet | 21 | 12102 | 403 | 58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/src/l2src | 75 | 45126 | 917 | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/bits | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/cdoor | 6 | 0 | 9 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn | 204 | 132 | 1166 | 1441 | 0 | 1 | 37 | 0 | 0 | 0 | 223 | 1 | 0 |
| selfbuild/tests/graph | 820 | 0 | 59 | 26 | 0 | 0 | 3 | 0 | 0 | 0 | 129 | 1 | 1 |
| selfbuild/tests/lib | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 | 0 |
| selfbuild/tests/native_closure_values.lm2 | 1 | 0 | 101 | 178 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os | 17 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os_twins | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/rr2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/sha | 1 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild/tests/suite | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests/doc_examples/retired | 435 | 105 | 0 | 0 | 0 | 329 | 21 | 49 | 0 | 14 | 4 | 0 | 119 |
| tests/doc_examples/src | 494 | 0 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 3 | 22 | 0 | 72 |
| tests/draft_examples/src | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 0 | 11 |
| tests/l2/current | 59 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 32 |
| tests/l2/history | 67 | 0 | 193 | 332 | 0 | 0 | 0 | 0 | 0 | 0 | 12 | 0 | 0 |
| tests/parser/current | 671 | 56 | 2 | 2 | 0 | 14 | 11 | 1 | 0 | 0 | 5 | 7 | 32 |
| tests/parser/history | 52 | 24 | 3 | 8 | 0 | 3 | 0 | 1 | 0 | 0 | 0 | 4 | 0 |
| tests/parser/imported | 229 | 0 | 0 | 8 | 80 | 0 | 18 | 0 | 12 | 0 | 9 | 1 | 0 |
| tests/spec_revision_examples/src | 25 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 18 |

## 8. What Fable and Opus must decide

- The flagged rows (`review/*`): a capitalised word after `@: name`, any off-list word in a formal, and the capitalised bases of postfix arrays. A Structure role is norm; an unlisted type is old. The list of concrete types decides; the scanner does not guess.
- The concrete list: the primitive words are the C words in use (`double`, `float`, `long`, `short` among them). If a word is not a profile row, its rows move from old to flagged.
- `ptr/2arg-cast` (`(cast: (@: T) x)`) is old by analogy with the result rule `@: T` to `@T` (design section 3, row 8); the design table lists only the result, so Opus should confirm the cast.
- `ptr/postfix-other` (return:, `::` signature notation, parser fragments) and `other/*` are not classified further.
- The kernel has no `c.array:` block; the `array:` and `c.array:` blocks in tests are for the parser tests.
- Limits: the classification is textual. The parenthesised group after `sub:` may hold body declarations, which are then counted as formals. Declarations split over several lines are matched line by line.

## 9. fn: and sub: definitions, kept apart (Fable review 7712636f3, point 3)

A definition is a line whose head is `fn:` or `sub:`, followed by a name and a formal group on the same line, after string literals and comments are masked. Scope: the kernel sources (`selfbuild/src/l2src`) and the tests (`selfbuild/tests`, `tests`); the copies under `dev/leaf_writer` are not counted. `fn col 0` and `sub col 0` count the definitions that start at column 0; `no formal group` counts the heads without a formal group on the same line. The L1 files (.lm1) are listed apart.

### L2 files (.lm2, .lm3, .lmx)

| file | fn | sub | fn col 0 | sub col 0 | no formal group |
|---|---|---|---|---|---|
| selfbuild/src/l2src/l1_backend_emit.lm2 | 53 | 0 | 53 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_platform_posix.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_platform_win.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/src/l2src/l1_backend_state_helpers.lm2 | 52 | 2 | 52 | 2 | 0 |
| selfbuild/src/l2src/l1_backend_text.lm2 | 74 | 1 | 74 | 1 | 0 |
| selfbuild/src/l2src/l2_consumer_uses.lm2 | 11 | 0 | 11 | 0 | 0 |
| selfbuild/src/l2src/l2_copy_uses.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/src/l2src/l2_driver.lm2 | 54 | 9 | 54 | 9 | 0 |
| selfbuild/src/l2src/l2_frontend_alloc.lm2 | 23 | 0 | 23 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_context.lm2 | 141 | 0 | 141 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_coords.lm2 | 116 | 0 | 116 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_core.lm2 | 512 | 2 | 512 | 2 | 0 |
| selfbuild/src/l2src/l2_frontend_emit.lm2 | 412 | 0 | 412 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_graph.lm2 | 39 | 4 | 39 | 4 | 0 |
| selfbuild/src/l2src/l2_frontend_helpers.lm2 | 267 | 3 | 265 | 3 | 0 |
| selfbuild/src/l2src/l2_frontend_intern.lm2 | 19 | 0 | 19 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_lower.lm2 | 621 | 0 | 621 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_resolve.lm2 | 148 | 0 | 148 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_types.lm2 | 87 | 0 | 87 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_useplan.lm2 | 164 | 0 | 164 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_values.lm2 | 204 | 0 | 204 | 0 | 0 |
| selfbuild/src/l2src/l2_frontend_views.lm2 | 87 | 0 | 87 | 0 | 0 |
| selfbuild/src/l2src/l2_graph_build.lm2 | 58 | 0 | 58 | 0 | 0 |
| selfbuild/src/l2src/l2_graph_retype.lm2 | 17 | 5 | 17 | 5 | 0 |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 111 | 30 | 109 | 30 | 0 |
| selfbuild/src/l2src/l2_libc.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/src/l2src/l2_machine_types.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/src/l2src/l2_receiving_source.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/src/l2src/lmx_arena.lm2 | 33 | 9 | 33 | 9 | 0 |
| selfbuild/src/l2src/lmx_arena_blocks.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/src/l2src/lmx_arena_refs.lm2 | 16 | 0 | 16 | 0 | 0 |
| selfbuild/src/l2src/lmx_array_owned.lm2 | 10 | 0 | 10 | 0 | 0 |
| selfbuild/src/l2src/lmx_array_ref_owned.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/src/l2src/lmx_call.lm2 | 32 | 4 | 32 | 4 | 0 |
| selfbuild/src/l2src/lmx_chars.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/src/l2src/lmx_chars_owned.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/src/l2src/lmx_checks.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/src/l2src/lmx_child.lm2 | 9 | 0 | 9 | 0 | 0 |
| selfbuild/src/l2src/lmx_clock.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/src/l2src/lmx_gc.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/src/l2src/lmx_gc_graph.lm2 | 19 | 1 | 19 | 1 | 0 |
| selfbuild/src/l2src/lmx_graph.lm2 | 187 | 6 | 187 | 6 | 0 |
| selfbuild/src/l2src/lmx_graph_copy_owned.lm2 | 106 | 10 | 106 | 10 | 0 |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 354 | 3 | 354 | 3 | 0 |
| selfbuild/src/l2src/lmx_ids.lm2 | 13 | 2 | 13 | 2 | 0 |
| selfbuild/src/l2src/lmx_implements.lm2 | 159 | 1 | 159 | 1 | 0 |
| selfbuild/src/l2src/lmx_language_words.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/src/l2src/lmx_list_owned.lm2 | 11 | 0 | 11 | 0 | 0 |
| selfbuild/src/l2src/lmx_manager.lm2 | 9 | 0 | 9 | 0 | 0 |
| selfbuild/src/l2src/lmx_manager_running.lm2 | 11 | 0 | 11 | 0 | 0 |
| selfbuild/src/l2src/lmx_manager_running_lane.lm2 | 7 | 0 | 7 | 0 | 0 |
| selfbuild/src/l2src/lmx_merge_owned.lm2 | 37 | 1 | 37 | 1 | 0 |
| selfbuild/src/l2src/lmx_orphan.lm2 | 7 | 0 | 7 | 0 | 0 |
| selfbuild/src/l2src/lmx_pool.lm2 | 22 | 2 | 22 | 2 | 0 |
| selfbuild/src/l2src/lmx_post.lm2 | 22 | 4 | 22 | 4 | 0 |
| selfbuild/src/l2src/lmx_process_deadline.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/src/l2src/lmx_range.lm2 | 34 | 1 | 34 | 1 | 0 |
| selfbuild/src/l2src/lmx_reparent.lm2 | 34 | 0 | 34 | 0 | 0 |
| selfbuild/src/l2src/lmx_root.lm2 | 48 | 0 | 44 | 0 | 0 |
| selfbuild/src/l2src/lmx_schedule.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/src/l2src/lmx_scratch.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/src/l2src/lmx_service.lm2 | 17 | 3 | 17 | 3 | 0 |
| selfbuild/src/l2src/lmx_settle.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/src/l2src/lmx_source_names.lm2 | 15 | 3 | 15 | 3 | 0 |
| selfbuild/src/l2src/lmx_thread.lm2 | 47 | 0 | 47 | 0 | 0 |
| selfbuild/src/l2src/lmx_turn.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/src/l2src/lmx_types.lm2 | 42 | 7 | 42 | 7 | 0 |
| selfbuild/src/l2src/lmx_value_owned.lm2 | 64 | 1 | 64 | 1 | 0 |
| selfbuild/src/l2src/lmx_walk_values.lm2 | 295 | 9 | 295 | 9 | 0 |
| selfbuild/src/l2src/p0_own.lm2 | 16 | 9 | 16 | 9 | 0 |
| selfbuild/src/l2src/p0_parser.lm2 | 248 | 61 | 248 | 61 | 0 |
| selfbuild/src/l2src/p0_scan.lm2 | 16 | 0 | 16 | 0 | 0 |
| selfbuild/src/l2src/p0_text.lm2 | 14 | 1 | 14 | 1 | 0 |
| selfbuild/tests/bits/bit_mixed_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/bits/bit_reference_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/bits/bit_values.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/cdoor/c_call_one_actual.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/cdoor/clock_machine.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/cdoor/deadline_machine.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/cdoor/define_struct_tm.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/cdoor/schedule_machine.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/absent_head_definition.lm2 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/dyn/absent_head_definition_part.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/absent_head_return_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/address_of_local.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/arena_hot_subsequence.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/assign_known.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/assign_launch_data_root.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/assign_method_name_refused.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/assign_quoted_head_limit.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/assign_typed_known.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/assign_typed_unknown_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/assign_unknown_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/bound_order_axby.lm2 | 15 | 0 | 12 | 0 | 0 |
| selfbuild/tests/dyn/bound_typed_reception.lm2 | 11 | 0 | 9 | 0 | 0 |
| selfbuild/tests/dyn/call_data_first.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/call_launch_throws_obligation.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/call_throws_obligation.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/callable_place_fields.lm2 | 35 | 4 | 26 | 2 | 0 |
| selfbuild/tests/dyn/callable_place_signature.lm2 | 21 | 2 | 18 | 1 | 0 |
| selfbuild/tests/dyn/code_place_absent_assigned.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/code_place_data_input.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/code_write_walked.lm2 | 4 | 1 | 4 | 1 | 0 |
| selfbuild/tests/dyn/code_write_words.lm2 | 17 | 5 | 17 | 5 | 0 |
| selfbuild/tests/dyn/colon_known_call_refused.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/colon_known_deref_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/colon_known_literal_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/colon_known_name_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/colon_known_path_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/comma_boundary.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/common_numeric_array.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/common_numeric_value.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/composed_declares_structure.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/composed_known_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/composed_value_method_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/copy_name_codes.lm2 | 6 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/data_field_top_and_nested_control.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/declaration_site.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/declaration_site_part.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/declared_source_interface.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/entry_admission_order.lm2 | 29 | 0 | 26 | 0 | 0 |
| selfbuild/tests/dyn/exact_scalar_storage.lm2 | 19 | 0 | 19 | 0 | 0 |
| selfbuild/tests/dyn/execution_gc_native.lm2 | 12 | 1 | 12 | 1 | 0 |
| selfbuild/tests/dyn/execution_gc_roots.lm2 | 23 | 1 | 23 | 1 | 0 |
| selfbuild/tests/dyn/formal_default_form_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/formal_default_none_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/formal_default_type_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/formal_defaults.lm2 | 26 | 1 | 24 | 1 | 0 |
| selfbuild/tests/dyn/frame_description_gc.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/free_c_abi.lm2 | 22 | 0 | 22 | 0 | 0 |
| selfbuild/tests/dyn/free_c_pointer.lm2 | 21 | 0 | 21 | 0 | 0 |
| selfbuild/tests/dyn/free_entry_binding.lm2 | 15 | 0 | 13 | 0 | 0 |
| selfbuild/tests/dyn/free_field_places.lm2 | 13 | 4 | 13 | 4 | 0 |
| selfbuild/tests/dyn/free_graph_address.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/dyn/free_held_model.lm2 | 7 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/free_held_receive.lm2 | 13 | 0 | 11 | 0 | 0 |
| selfbuild/tests/dyn/free_index_places.lm2 | 12 | 2 | 12 | 2 | 0 |
| selfbuild/tests/dyn/free_machine_ops.lm2 | 19 | 1 | 19 | 1 | 0 |
| selfbuild/tests/dyn/free_model_admit.lm2 | 9 | 0 | 9 | 0 | 0 |
| selfbuild/tests/dyn/free_name_chain.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/dyn/free_number_places.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/free_pointer_paths.lm2 | 14 | 1 | 14 | 1 | 0 |
| selfbuild/tests/dyn/free_result_convert.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/dyn/free_slot_rebind.lm2 | 8 | 5 | 8 | 5 | 0 |
| selfbuild/tests/dyn/free_value_consumers.lm2 | 12 | 1 | 12 | 1 | 0 |
| selfbuild/tests/dyn/free_value_types.lm2 | 15 | 1 | 15 | 1 | 0 |
| selfbuild/tests/dyn/graph_call_explicit_roots.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/graph_call_frames.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/graph_call_values.lm2 | 16 | 1 | 16 | 1 | 0 |
| selfbuild/tests/dyn/graph_call_word.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/graph_context_ownership.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/graph_copy_names.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/graph_fn_data_typed.lm2 | 22 | 0 | 22 | 0 | 0 |
| selfbuild/tests/dyn/graph_input_pass.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/graph_merge_receivers.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/graph_mutation.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/dyn/graph_name_lifetime.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/graph_place_owner.lm2 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/dyn/graph_private_binding.lm2 | 7 | 0 | 7 | 0 | 0 |
| selfbuild/tests/dyn/graph_scalar_working.lm2 | 10 | 0 | 10 | 0 | 0 |
| selfbuild/tests/dyn/graph_structure_result.lm2 | 7 | 0 | 7 | 0 | 0 |
| selfbuild/tests/dyn/graph_typed_terminal.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/head_index_array_refused.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/head_index_old.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/head_index_typed.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/held_structure_places.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/immutable_formal.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/immutable_formal_cell.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/immutable_reached_write.lm2 | 22 | 0 | 22 | 0 | 0 |
| selfbuild/tests/dyn/index_checked_access.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/index_integer_value.lm2 | 13 | 0 | 13 | 0 | 0 |
| selfbuild/tests/dyn/index_numeric_receive.lm2 | 8 | 1 | 8 | 1 | 0 |
| selfbuild/tests/dyn/index_numeric_unavailable.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/launch_data_root_free.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/local_array_binding.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/local_array_const_index.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/local_array_pointer_read.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/local_array_store_only.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/local_array_var_index.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/map_chain.lm2 | 12 | 0 | 12 | 0 | 0 |
| selfbuild/tests/dyn/merge_args_computed_default_refused.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/merge_args_model_formal_refused.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/merge_args_operand.lm2 | 11 | 0 | 11 | 0 | 0 |
| selfbuild/tests/dyn/merge_args_unfilled_refused.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/merge_assign_operand_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/merge_named_field_operand.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/merge_named_field_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/named_actuals_selected.lm2 | 47 | 0 | 42 | 0 | 0 |
| selfbuild/tests/dyn/named_assign_actuals.lm2 | 10 | 0 | 10 | 0 | 0 |
| selfbuild/tests/dyn/named_assign_positional_after_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/named_assign_quoted.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/named_assign_unknown_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/native_descriptor_storage.lm2 | 13 | 0 | 13 | 0 | 0 |
| selfbuild/tests/dyn/nested_else_data_field.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/nested_if_data_field.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/nested_until_data_field.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/nested_while_data_field.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/numeric_unavailable_norow.lm2 | 11 | 0 | 11 | 0 | 0 |
| selfbuild/tests/dyn/numeric_unavailable_route.lm2 | 9 | 0 | 9 | 0 | 0 |
| selfbuild/tests/dyn/occurrence_node_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/own_graph_reference_place.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/p0_groups.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/part_root_hidden.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/part_root_hidden_part.lm2 | 3 | 2 | 3 | 2 | 0 |
| selfbuild/tests/dyn/place_map.lm2 | 12 | 5 | 12 | 5 | 0 |
| selfbuild/tests/dyn/place_struct_root_input.lm2 | 3 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/place_write_form.lm2 | 26 | 0 | 19 | 0 | 0 |
| selfbuild/tests/dyn/place_write_signature_refused.lm2 | 2 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/place_write_struct_refused.lm2 | 1 | 0 | 0 | 0 | 0 |
| selfbuild/tests/dyn/private_hidden_binding.lm2 | 20 | 0 | 14 | 0 | 0 |
| selfbuild/tests/dyn/public_pointer_names.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/public_scalar_active.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/public_scalar_calls.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/dyn/public_scalar_resolver.lm2 | 13 | 0 | 13 | 0 | 0 |
| selfbuild/tests/dyn/quoted_colon_head_limit.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/receiver_check_statement.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/receiver_literal_range.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/receiver_literal_unrepresentable_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/root_block_declaration.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/root_data_path.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/root_pointer_index.lm2 | 5 | 1 | 5 | 1 | 0 |
| selfbuild/tests/dyn/source_occurrences.lm2 | 35 | 2 | 35 | 2 | 0 |
| selfbuild/tests/dyn/split_copy_bound_data.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/split_formal_data.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/split_selected_code.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/struct_call_selected.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/struct_call_throws.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/struct_formal_launch.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/struct_formal_static.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/structure_path_write.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/dyn/structure_slot_write.lm2 | 36 | 2 | 36 | 2 | 0 |
| selfbuild/tests/dyn/sub_parts.lm2 | 6 | 14 | 6 | 11 | 0 |
| selfbuild/tests/dyn/sub_return_refused.lm2 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/dyn/typed_shift_guards.lm2 | 6 | 0 | 6 | 0 | 0 |
| selfbuild/tests/dyn/typed_value_write.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/types_arena_drop.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/types_arena_release.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/types_attach.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/types_codes.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/types_compositions.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/types_ref_prefix.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/types_rollback.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/unary_complement.lm2 | 13 | 0 | 13 | 0 | 0 |
| selfbuild/tests/dyn/unary_data_selection.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/dyn/until_body_locals.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/until_outer_local_control.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/var_ordinary_child.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/var_own_fields.lm2 | 12 | 3 | 12 | 3 | 0 |
| selfbuild/tests/dyn/var_own_nested.lm2 | 8 | 1 | 8 | 1 | 0 |
| selfbuild/tests/dyn/var_own_repeat_receive.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/var_own_repeat_unavailable.lm2 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/dyn/walk_private_header.lm2 | 3 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/walk_public_header_control.lm2 | 3 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/whole_arguments.lm2 | 24 | 0 | 23 | 0 | 0 |
| selfbuild/tests/dyn/whole_direct_fields.lm2 | 4 | 0 | 4 | 0 | 0 |
| selfbuild/tests/dyn/whole_field_refused.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/whole_unsupplied_formal.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/dyn/write_through_address.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/dyn/written_form.lm2 | 33 | 0 | 30 | 0 | 0 |
| selfbuild/tests/dyn/written_path_form.lm2 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_index.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/admission_structure_missing.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_snapshot.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/admission_structure_type_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/admission_structure_values.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/ambig_place_structure.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/anonymous_code_value.lm3 | 1 | 2 | 1 | 2 | 0 |
| selfbuild/tests/graph/atom_path_write.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/atom_unknown_refused.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/bind_before_own_decl.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_inline_new_local.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_inner_loop.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_inner_other_type.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_inner_over_data.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_inner_read.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_inner_same_type.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_place_address_fallback.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_address_free.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_address_own.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_absent.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_entry.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_kind.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_kind_read.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_own.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_private.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_read.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_autofill_receiver_private.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_chain_alias.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_chain_copy.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_chain_fallback.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_chain_reference_pass.lm3 | 4 | 1 | 4 | 1 | 0 |
| selfbuild/tests/graph/bind_place_chain_reference_read.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_kind.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_nested.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_own.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_private.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_read.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_repeat.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_code_autofill_source_private.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_computed_context.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_computed_default.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_computed_once.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_const.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_const_fallback.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_default_kept.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_fallback_lexical.lm3 | 3 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_place_free_write.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_nested_sees.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_owner_refusal.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_owner_refusal_own.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_place_reference.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_required_absent.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_required_autofilled.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_required_computed.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_place_required_connected.lm3 | 4 | 1 | 4 | 1 | 0 |
| selfbuild/tests/graph/bind_place_required_inline.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_place_required_transit.lm3 | 4 | 1 | 4 | 1 | 0 |
| selfbuild/tests/graph/bind_place_required_uninit.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_stale_caller.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_place_stale_current.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_place_type.lm3 | 5 | 1 | 5 | 1 | 0 |
| selfbuild/tests/graph/bind_place_uninit_caller.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_private_formal_explicit.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_private_inner_shadows.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_private_outer_not_barrier.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_private_receiver.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/bind_private_receiver_write.lm3 | 3 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_private_skip_continue.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/bind_private_source_explicit.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_private_write_own_copy.lm3 | 3 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/bind_same_level_repeat.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/body_fields.lm3 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/graph/bridge_calls_structure.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/bridge_explicit_store.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/bridge_explicit_wide.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/bridge_fn_dispatch.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/bridge_head_once.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/bridge_local_head.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/bridge_reference_store.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/c6_call_argument.lm3 | 2 | 2 | 2 | 2 | 0 |
| selfbuild/tests/graph/c6_call_result_type.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_decl_folded.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_effect_after_selection.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_effect_in_expression.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_expr_type_selects.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_fncall_result.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_no_effect_ambiguous.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_no_effect_no_pair.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/c6_one_decl_ok.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/c6_one_decl_refused.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/c6_receiver_result.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/c6_sub_argument.lm3 | 2 | 2 | 2 | 2 | 0 |
| selfbuild/tests/graph/call_arity.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/call_computed_line_parent_place.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/call_data_lacks.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/call_data_whole.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/call_frame_local.lm3 | 5 | 1 | 5 | 1 | 0 |
| selfbuild/tests/graph/call_in_fn.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/call_literal_line_parent_place.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/call_named.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/call_own_place_not_published.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/call_parent_place_missing_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/call_point_own_and_parent.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/call_receivers.lm3 | 2 | 2 | 1 | 2 | 0 |
| selfbuild/tests/graph/call_returns_value.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/call_self_repeat.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/call_var_not_selected.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/callable_data_call.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/callable_data_code_atom.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/callable_data_path_write.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/callable_data_shadow.lm3 | 1 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/callable_data_structure.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/callable_data_write.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/callable_if_write.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/callable_part_names.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/callable_part_names_data.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/caller_data_dynamic.lm3 | 2 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/caller_place_write_stays_local.lm3 | 0 | 3 | 0 | 3 | 0 |
| selfbuild/tests/graph/cdoor_declarations.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/checks_data_pointer_null_read.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_data_pointer_nulled.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_data_read.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_data_read_not_reference.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_index_read_negative.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_index_read_past.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_index_write_any_address.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_index_write_past.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_pointer_null_call.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/checks_pointer_null_path_write.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_pointer_null_step.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_pointer_nulled.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_pointer_nulled_path.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_pointer_takes_number.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_reference_int_takes_structure.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_reference_path_int_takes_structure.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_reference_path_structure_takes_int.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/checks_reference_structure_takes_int.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/close_fn_target.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/close_if_word.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/close_stray_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/close_stray_end.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/close_sub_two_levels.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/close_sub_word.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/close_two_levels.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/closed_data_missing.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/closed_names.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/closed_names_path.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/code_data.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/code_data_missing.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/code_data_no_var.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/codebody_boundaries.lm3 | 0 | 3 | 0 | 3 | 0 |
| selfbuild/tests/graph/codebody_error.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/codebody_lexical.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/codebody_own.lm3 | 2 | 2 | 2 | 2 | 0 |
| selfbuild/tests/graph/codebody_unwind.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/computed_body_ambiguous_refused.lm3 | 0 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/computed_body_closed_refused.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/computed_body_dynamic.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/computed_body_fallback.lm3 | 3 | 1 | 3 | 1 | 1 |
| selfbuild/tests/graph/computed_body_groups.lm3 | 3 | 1 | 3 | 1 | 1 |
| selfbuild/tests/graph/computed_body_inline.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/computed_body_known.lm3 | 1 | 1 | 1 | 1 | 1 |
| selfbuild/tests/graph/computed_body_literal_refused.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/computed_body_loop.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/computed_body_mixed_refused.lm3 | 2 | 0 | 2 | 0 | 1 |
| selfbuild/tests/graph/computed_body_number_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/computed_body_ordinary.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/computed_body_privacy.lm3 | 3 | 0 | 0 | 0 | 2 |
| selfbuild/tests/graph/computed_body_reentry.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/computed_body_subs.lm3 | 0 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/computed_body_unknown.lm3 | 1 | 1 | 1 | 1 | 1 |
| selfbuild/tests/graph/computed_body_write_refused.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/computed_data_named.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/computed_data_producer_kind_refused.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/computed_data_producer_named.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/computed_data_producer_reused.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/computed_data_producer_shadow_callable.lm3 | 3 | 0 | 3 | 0 | 1 |
| selfbuild/tests/graph/computed_data_producer_shadow_caller.lm3 | 2 | 0 | 2 | 0 | 1 |
| selfbuild/tests/graph/computed_data_producer_shadow_outer.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/computed_data_producer_unknown_refused.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/computed_data_reentry.lm3 | 2 | 0 | 2 | 0 | 2 |
| selfbuild/tests/graph/computed_data_refused.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/computed_line_publishes.lm3 | 1 | 2 | 1 | 2 | 0 |
| selfbuild/tests/graph/computed_self_refused.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/construction_paths.lm3 | 7 | 0 | 7 | 0 | 0 |
| selfbuild/tests/graph/construction_paths_fn_data.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/construction_paths_owned_data.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/construction_private_ref.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/construction_shape_controls.lm2 | 4 | 1 | 4 | 1 | 0 |
| selfbuild/tests/graph/construction_shape_duplicate.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/construction_shape_for_body.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/construction_shape_free.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/construction_shape_missing.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/construction_shape_nested.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/construction_shape_order.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/construction_shape_path_group.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/construction_shape_presence.lm3 | 5 | 0 | 5 | 0 | 0 |
| selfbuild/tests/graph/construction_shape_runtime_guard.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/construction_shape_unknown.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/construction_shape_zero_word.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/control_flow.lm3 | 7 | 1 | 7 | 1 | 0 |
| selfbuild/tests/graph/control_missing.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/copy_ambiguous_refused.lm3 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/copy_binding_walk.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/copy_callable_current.lm3 | 1 | 1 | 1 | 1 | 1 |
| selfbuild/tests/graph/copy_declaration_refused.lm3 | 1 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/copy_descriptor_refused.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/copy_held_state.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/copy_named_parts.lm3 | 0 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/copy_pending_refused.lm3 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/copy_scope_methods.lm3 | 2 | 2 | 0 | 1 | 0 |
| selfbuild/tests/graph/copy_scope_unentered.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/data_declared_method.lm3 | 2 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/data_launch_current.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/data_launch_method.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/data_launch_two.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/data_part_launch_record_declares.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/data_part_occurrence_index.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/data_part_repeat_refused.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declaration_site_auto.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declaration_site_formal_self.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declaration_site_missing.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declaration_site_overlap.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declaration_site_reference.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declaration_site_wrong_type.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declare_forms.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declare_merge.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declare_nested.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/declare_place_body.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declare_place_call.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declare_place_path.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declare_structure.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/declared_model_interface.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declarg_a01_literal_matched.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a02_a04_unread.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03_absent_name_alone.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03_absent_name_then_positional.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03c_absent_computed_alone.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03c_absent_computed_then_positional.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03c_absent_computed_untyped.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03c_then_named_own_position.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03m_absent_literal_alone.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03m_absent_literal_then_positional.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03n_literal_and_computed_forms_same_kind.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a03r_reference_declaration_absent_name.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a05_outer_named_inner_name.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a05c_outer_named_computed.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a05m_outer_named_literal.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a06_named_on_own_position.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a07_named_off_position_then_unnamed.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a07c_form_after_off_position.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a08_both_named_reversed.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_a08c_reversed_with_form.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a16_ordinary_call_stays_call.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a16c_producer_call_not_a_form.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_a17_structure_passed_as_value.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declarg_fn_arguments_keep_contract.lm3 | 1 | 1 | 1 | 1 | 1 |
| selfbuild/tests/graph/declarg_int_by_outer_name.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_no_position_left.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_outer_name_literal_length.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_outer_name_same_inner.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_same_name_by_position.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declarg_same_name_then_positional.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declsel_b01.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declsel_b01b.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declsel_b02.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_b03.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b04.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b05.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b06.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b07.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b08.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b09.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b10.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b10direct.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_b11.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declsel_b12.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declsel_both_readings.lm2 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_c01.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c02.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c03.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c04.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c05.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c06.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c07.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c08.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c09.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/declsel_c09_by_name.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declsel_c09_data.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/declsel_c10.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/declsel_c11.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_c12.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_fncall_self_measure.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_g01.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_g02.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_g03.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_g04.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_launch_calls.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/declsel_t01.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_t02.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t02b.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t02c.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t02d.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t03.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t04.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t05.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t06.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t07.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_t08.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t09.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t10.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t11.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t12.lm3 | 2 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/declsel_t13.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/declsel_t14.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/deferred_binding_priority.lm3 | 6 | 0 | 5 | 0 | 0 |
| selfbuild/tests/graph/deferred_numeric_type_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_head_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_places.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_read_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/deferred_reference_type_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/defined_call_actuals.lm3 | 2 | 0 | 2 | 0 | 1 |
| selfbuild/tests/graph/defined_call_body.lm3 | 2 | 1 | 2 | 1 | 1 |
| selfbuild/tests/graph/descriptor.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/descriptor_body.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/descriptor_merge.lm3 | 2 | 1 | 2 | 1 | 1 |
| selfbuild/tests/graph/discarded_values.lm3 | 1 | 6 | 1 | 6 | 0 |
| selfbuild/tests/graph/dynamic_inputs.lm3 | 8 | 1 | 6 | 1 | 0 |
| selfbuild/tests/graph/dynamic_missing.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/entry_callable.lm3 | 1 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/entry_callable_root.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/entry_sources_lib.lm3 | 1 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/expr_c01.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c03.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c04.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c09.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c10.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c17.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c18.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c19.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c20.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c21.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c23.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c24.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_c29.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_d06.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_d07.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_d08a.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/expr_d08b.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/expr_d13a.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/expr_d13b.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/expr_d13c.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/expr_d13d.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/expr_d14.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_g01.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_g02.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_n01.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_n02.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_p01.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_p02.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_p03.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_p04.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_p13.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_p15.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/expr_p16.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_p17.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_r01.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_u01.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_u02.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_u03.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_w05.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/expr_w06.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/finally_body_error.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/finally_error.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/finally_scope.lm3 | 8 | 0 | 8 | 0 | 0 |
| selfbuild/tests/graph/first_assign.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/flow_bare_return_ends_body.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/fn_alias_call.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/fn_author_forms.lm3 | 0 | 0 | 0 | 0 | 2 |
| selfbuild/tests/graph/fn_bad_args.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/fn_name_call.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/fn_name_collision.lm3 | 1 | 1 | 1 | 1 | 1 |
| selfbuild/tests/graph/fn_named_supply.lm3 | 0 | 1 | 0 | 1 | 10 |
| selfbuild/tests/graph/fn_new_name.lm3 | 2 | 0 | 2 | 0 | 1 |
| selfbuild/tests/graph/fn_prepared.lm3 | 0 | 1 | 0 | 1 | 2 |
| selfbuild/tests/graph/fn_return_forms.lm2 | 1 | 1 | 1 | 1 | 2 |
| selfbuild/tests/graph/fn_without_name.lm3 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/graph/fncall_arity.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/fncall_no_result.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/fncall_result_word.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/formal_declarations.lm2 | 8 | 1 | 8 | 1 | 0 |
| selfbuild/tests/graph/formal_descriptor_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/formal_empty_structure_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/formal_named_structure_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/formal_noncell_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/formal_qualified_structure_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/formal_quoted.lm3 | 1 | 1 | 1 | 1 | 2 |
| selfbuild/tests/graph/formal_quoted_node_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/formal_structure_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/former_body_part.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/former_call_order.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/former_var_block.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/former_var_part.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/frame_computed_description.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/frame_place_double.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/fresh_traversals.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/grouped_actual_contract.lm3 | 7 | 0 | 7 | 0 | 5 |
| selfbuild/tests/graph/head_arity_refused.lm3 | 1 | 1 | 1 | 0 | 0 |
| selfbuild/tests/graph/head_methods.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/head_primitive_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/head_result_refused.lm3 | 1 | 1 | 1 | 0 | 0 |
| selfbuild/tests/graph/head_selected.lm3 | 4 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/head_signature_refused.lm3 | 2 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/head_structures.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/holder_name_atom.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/index_cycle_dump.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/index_cycle_paths.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/indirect_int.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/init_arith.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/inner_reads_outer.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/inner_write_local.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/k1_data_producer.lm3 | 1 | 1 | 1 | 1 | 2 |
| selfbuild/tests/graph/k3_reference_places.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/known_assignment.lm3 | 5 | 3 | 5 | 3 | 0 |
| selfbuild/tests/graph/known_assignment_method.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/known_assignment_path_missing.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/known_assignment_selected.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/known_assignment_unknown.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/known_data_ambiguous.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/known_data_construction.lm3 | 17 | 0 | 13 | 0 | 0 |
| selfbuild/tests/graph/known_data_deferred.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/known_data_formal_mask.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/known_data_identity_twice.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/known_data_mutable_alias.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/known_data_own_mask.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/launch_input_after_modifier.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/launch_input_after_return.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/launch_input_after_structure.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/launch_input_under_modifier.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/level2_record_body.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/level2_record_file.lm3 | 1 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/level2_record_hidden.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/level2_record_method.lm3 | 3 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/level2_record_node.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/level2_record_node_inner.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/literal_line.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/literal_line_count.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/literal_typed_spellings.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_chain_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_chain_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_code_dynamic_private.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_code_dynamic_public.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_code_dynamic_read.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_const_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_const_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_const_write_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_const_write_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_data_dynamic_private.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_data_dynamic_public.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_data_dynamic_read.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_formal_default.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_immutable_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_immutable_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_independent_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_independent_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_many_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_private_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_private_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_ref_code_private.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_ref_code_public.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_ref_code_undeclared_read.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/marks_required_code.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/marks_required_data.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/mention_before_declaration.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/merge_arguments.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/merge_call_colon.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/merge_call_paren.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/merge_callable.lm3 | 1 | 1 | 1 | 1 | 1 |
| selfbuild/tests/graph/merge_code_descriptions.lm3 | 1 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/merge_description.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/merge_held.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/merge_nested_part.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/merge_recursion.lm3 | 1 | 1 | 1 | 1 | 1 |
| selfbuild/tests/graph/merge_reference.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/merge_repeat.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/named_admission_order.lm3 | 3 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/named_arguments.lm3 | 5 | 3 | 4 | 3 | 0 |
| selfbuild/tests/graph/named_duplicate.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/named_mixed_duplicate.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/named_positional_after.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/named_required.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/named_unknown.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/nested_expressions.lm3 | 6 | 2 | 3 | 2 | 0 |
| selfbuild/tests/graph/nested_missing.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/node_assign.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/node_bare_local.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/node_fn_name.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/node_formal.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/node_if_body.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/node_inner_read.lm3 | 2 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/node_inner_write.lm3 | 1 | 2 | 1 | 1 | 0 |
| selfbuild/tests/graph/node_read.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/node_record.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/node_structure.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/node_structure_given.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/node_unexecuted.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/node_vs_dynamic.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/node_write.lm3 | 0 | 3 | 0 | 3 | 0 |
| selfbuild/tests/graph/occurrence_bare_refused.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/occurrence_index.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/open_data_missing.lm3 | 2 | 0 | 2 | 0 | 1 |
| selfbuild/tests/graph/ordinary_nested_duplicate_refused.lm3 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/graph/ordinary_nested_methods.lm3 | 4 | 2 | 1 | 1 | 0 |
| selfbuild/tests/graph/own_effects.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/own_error.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/own_initializer.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/own_publication.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/p0_argument_structure.lm3 | 2 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/p0_method_data.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/path_context_alias_after_call.lm2 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/path_context_alias_chain.lm2 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/path_context_alias_reassigned.lm2 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/path_context_rhs_call_once.lm2 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/path_write.lm3 | 1 | 3 | 0 | 2 | 0 |
| selfbuild/tests/graph/path_write_double_field.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/path_write_native_level2.lm2 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/path_write_replaces_one_cell.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/physical_reference_int_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/physical_reference_records.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/physical_reference_structure_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/place_reference_launch.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/point_fields.lm3 | 2 | 2 | 1 | 2 | 0 |
| selfbuild/tests/graph/point_missing.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/point_required.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/point_take.lm3 | 1 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/post_error.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/post_loop.lm3 | 7 | 1 | 7 | 1 | 0 |
| selfbuild/tests/graph/precedence.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/private_binding.lm3 | 4 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/private_data_write.lm3 | 4 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/private_path_write.lm3 | 4 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/received_assignment_preflight_refused.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/received_assignment_snapshots.lm3 | 5 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/received_field_read_refused.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/received_structure_values.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/receiver_actual_order.lm3 | 2 | 0 | 2 | 0 | 1 |
| selfbuild/tests/graph/receiver_args_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/receiver_code_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/receiver_colon_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/receiver_data_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/receiver_forms.lm3 | 0 | 1 | 0 | 1 | 2 |
| selfbuild/tests/graph/receiver_inert_group.lm3 | 0 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/receiver_name_refused.lm3 | 0 | 0 | 0 | 0 | 1 |
| selfbuild/tests/graph/receiving_bare_read.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/receiving_group_roles.lm2 | 8 | 1 | 8 | 1 | 0 |
| selfbuild/tests/graph/receiving_names.lm2 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/receiving_unknown_door.lm2 | 2 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/receiving_whole_read.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/receiving_whole_read_list.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/reference_alias.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/reference_int_work.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/reference_model_refused.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/reference_number_refused.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/reference_state_in_frame.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/reference_work.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/requirement_at_use_ok.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/requirement_at_use_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/retained_declaration_rhs_write.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/root_callable_before_line.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/root_closed_names.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/root_computed_early_refused.lm3 | 1 | 0 | 1 | 0 | 1 |
| selfbuild/tests/graph/root_computed_namespace.lm3 | 0 | 0 | 0 | 0 | 2 |
| selfbuild/tests/graph/root_frame_snapshots.lm3 | 1 | 2 | 1 | 2 | 0 |
| selfbuild/tests/graph/root_occurrence_index.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/root_repeat_refused.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/saved_address.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/sc_nested_emitted_body.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/sc_result_as_actual.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/scan_callable_below_call.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/scan_free_name_address_assigned.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/scan_free_name_address_first_use.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/scan_free_name_held.lm3 | 1 | 2 | 1 | 2 | 0 |
| selfbuild/tests/graph/scan_free_name_held_argument.lm3 | 2 | 2 | 2 | 2 | 0 |
| selfbuild/tests/graph/scan_free_name_written.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/scan_structure_below_use.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/scan_unknown_after_effect.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/scan_unreached_branch_unknown.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/scan_variable_below_read.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/select_autofill_after.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_both_one_decl.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_both_one_field.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_computed_opened.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_form_before_effect.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/select_group_receiver.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_named_reverse_effects.lm3 | 3 | 1 | 3 | 1 | 0 |
| selfbuild/tests/graph/select_named_whole.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/select_nested_carried.lm3 | 7 | 1 | 7 | 1 | 0 |
| selfbuild/tests/graph/select_nested_inner_ambiguous.lm3 | 5 | 1 | 5 | 1 | 0 |
| selfbuild/tests/graph/select_opened_name_field.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_opened_one.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_opened_two.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_opened_value_field.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/select_operator_long.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/select_operator_u8.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/select_receiver_sole_ref.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_receiver_two_ref.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_required_default.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_required_hidden.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/select_required_none.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/select_sub_two_decls.lm3 | 2 | 2 | 2 | 2 | 0 |
| selfbuild/tests/graph/select_w_e_two_decls.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/select_whole_w.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/selector_admission.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/selector_admission_missing.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/selector_call_heads.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/selector_collision.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/selector_colon.lm3 | 0 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/selector_component.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/selector_escaped.lm3 | 0 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/selector_lookahead.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/selector_root.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/self_record_dispatch.lm3 | 0 | 3 | 0 | 3 | 0 |
| selfbuild/tests/graph/send_exit.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/send_in_fn.lm3 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/graph/slot_atom_copy.lm3 | 0 | 1 | 0 | 1 | 1 |
| selfbuild/tests/graph/slot_atom_lexical.lm3 | 1 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/slot_atom_replace.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/slot_atom_rhs.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/slot_bounds_rhs_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/slot_fact_growth.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/slot_typed_refused.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/slot_typed_rhs_refused.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/struct_actual_declaration.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_actual_default_suppressed.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_actual_named_data.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_actual_named_unknown_refused.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_index.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/struct_index_admit.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/struct_index_range.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/struct_launch_args.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/struct_launch_literal.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/struct_launch_method.lm3 | 1 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/struct_launch_operand.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/struct_launch_operand_root.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/struct_launch_two.lm3 | 1 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/sub_calls.lm3 | 1 | 6 | 1 | 5 | 0 |
| selfbuild/tests/graph/sub_error.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/sub_void_value.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/trailer_return_fn_body.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/trailer_return_fn_data.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/trailer_return_fn_empty.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/trailer_return_fn_structure_type.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/trailer_return_named.lm3 | 0 | 1 | 0 | 1 | 0 |
| selfbuild/tests/graph/trailer_return_sub.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/typeof.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/uninit_reference_merge.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/uninit_reference_missing.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/uninit_reference_places.lm3 | 1 | 3 | 1 | 3 | 0 |
| selfbuild/tests/graph/uninit_reference_visibility.lm3 | 0 | 2 | 0 | 2 | 0 |
| selfbuild/tests/graph/uninit_reference_wrong.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/var_copy_nesting.lm3 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/graph/whole_arguments.lm3 | 4 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/whole_empty.lm3 | 2 | 1 | 2 | 1 | 0 |
| selfbuild/tests/graph/whole_kind.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/graph/whole_missing.lm3 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/lib/lib_a.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/lib/lib_b.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/lib/lib_c.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/lib/lib_m.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/lib/lib_owner.lm2 | 18 | 0 | 13 | 0 | 0 |
| selfbuild/tests/native_closure_values.lm2 | 13 | 0 | 13 | 0 | 0 |
| selfbuild/tests/os/os_bodies.lm2 | 8 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os/os_branch_head_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_branch_twice_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_callable_result.lm2 | 4 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_duplicate_refused.lm2 | 3 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_implements.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_implements_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_item_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_requirements.lm2 | 7 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os/os_second_block_refused.lm2 | 4 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_select_only.lm2 | 3 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_signatures_differ.lm2 | 6 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_throws.lm2 | 3 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os/os_unknown_name_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_unselected_invalid.lm2 | 3 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os/os_walk_values.lm2 | 5 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os/unit_os_prologue.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os_twins/callable_value_os.lm2 | 4 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os_twins/callable_value_unit.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/os_twins/calls_unit_below_os.lm2 | 4 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os_twins/calls_unit_below_unit.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/os_twins/forward_header_os.lm2 | 4 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os_twins/forward_header_unit.lm2 | 3 | 0 | 3 | 0 | 0 |
| selfbuild/tests/os_twins/hidden_input_os.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os_twins/hidden_input_unit.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/method_above_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/method_above_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os_twins/named_call_below_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/named_call_below_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os_twins/recursion_os.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os_twins/recursion_unit.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/root_colon_above_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/root_colon_above_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os_twins/root_path_read_os.lm2 | 2 | 0 | 0 | 0 | 0 |
| selfbuild/tests/os_twins/root_path_read_unit.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/root_vertical_above_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/root_vertical_above_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/os_twins/sub_call_os.lm2 | 1 | 2 | 1 | 0 | 0 |
| selfbuild/tests/os_twins/sub_call_unit.lm2 | 1 | 1 | 1 | 1 | 0 |
| selfbuild/tests/rr2/unit_rr2_qualified_merge_callable.lm2 | 2 | 0 | 2 | 0 | 1 |
| selfbuild/tests/rr2/unit_rr2_qualified_merge_immutable.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/sha/sha256_vectors.lm2 | 2 | 0 | 2 | 0 | 0 |
| selfbuild/tests/suite/entry_large.lm2 | 1 | 0 | 1 | 0 | 0 |
| selfbuild/tests/suite/entry_negative.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/bits/bit_mixed_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/bits/bit_reference_refused.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/bits/bit_values.lm2 | 3 | 0 | 3 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/call/status_transport.lm2 | 4 | 0 | 4 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/cdoor/c_call_one_actual.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/cdoor/define_struct_tm.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/child/reserve_values.lm2 | 3 | 0 | 3 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/lib_a.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/lib_b.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/lib_c.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/lib_m.lm2 | 3 | 0 | 3 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/lib_owner.lm2 | 18 | 0 | 13 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/qualified_pointer_owner.lm2 | 3 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/lib/qualified_pointer_provider.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/mail/post_transport.lm2 | 2 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/manager/running_values.lm2 | 3 | 0 | 3 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/native_closure_values.lm2 | 13 | 0 | 13 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_bodies.lm2 | 8 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_branch_head_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_branch_twice_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_callable_result.lm2 | 4 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_duplicate_refused.lm2 | 3 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_implements.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_implements_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_item_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_requirements.lm2 | 7 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_second_block_refused.lm2 | 4 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_select_header_poison.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_select_only.lm2 | 3 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_signatures_differ.lm2 | 6 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_throws.lm2 | 3 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_unknown_name_refused.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_unselected_invalid.lm2 | 3 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_walk_values.lm2 | 5 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os/os_walk_values_const.lm2 | 5 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/callable_value_os.lm2 | 4 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/callable_value_unit.lm2 | 3 | 0 | 3 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/calls_unit_below_os.lm2 | 4 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/calls_unit_below_unit.lm2 | 3 | 0 | 3 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/forward_header_os.lm2 | 4 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/forward_header_unit.lm2 | 3 | 0 | 3 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/hidden_input_os.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/hidden_input_unit.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/method_above_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/method_above_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/named_call_below_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/named_call_below_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/recursion_os.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/recursion_unit.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/root_colon_above_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/root_colon_above_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/root_path_read_os.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/root_path_read_unit.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/root_vertical_above_os.lm2 | 3 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/root_vertical_above_unit.lm2 | 2 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/sub_call_os.lm2 | 1 | 2 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/os_twins/sub_call_unit.lm2 | 1 | 1 | 1 | 1 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/rr2/unit_rr2_qualified_merge_callable.lm2 | 2 | 0 | 2 | 0 | 1 |
| tests/l2/history/call_data_revision_2026-11-30/rr2/unit_rr2_qualified_merge_immutable.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/settle/values.lm2 | 2 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/sha/sha256_million.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/sha/sha256_vectors.lm2 | 2 | 0 | 2 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/suite/entry_large.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/suite/entry_negative.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/l2/history/call_data_revision_2026-11-30/timing/values.lm2 | 1 | 0 | 1 | 0 | 0 |
| tests/parser/current/call_data_revision/raw_fn_name_is_data.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/closed_fn_then_column0_return.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_array_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_array_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_ref_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/composed_head_ref_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/depth_dotted_fn_head_refused.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/else_then_bare_return.lmx | 0 | 1 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/empty_parenthesized_trailer.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/empty_vertical_trailer.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/open_fn_then_column0_return.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/sub_closed_by_bare_return.lmx | 0 | 1 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/sub_then_value_return.lmx | 0 | 1 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_at_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_at_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_empty_group_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_empty_group_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_refarray_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_square_bare_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/symbolic_head_square_value_return_is_item.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t233_b10_in_function_body.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t233_c01_group_depth2_value_return.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t233_c02_group_depth2_bare_return.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t233_c03_group_plain_value_return.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t233_c04_group_plain_bare_return.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t233_c05_group_two_atoms_value_return.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t233_c06_empty_group_suffix_value_return.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/history/call_data_revision_2026-11-30/t236_a09_in_function.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b01_const_formal.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b02_formals.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b03_result.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b04_result_depth2.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b05_result_void.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b06_const_result.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b07_sub.lmx | 0 | 1 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b08_result_c_type.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b09_two_functions.lmx | 2 | 0 | 2 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_b10_c_formal_and_result.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_d01_internal_form.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_e04_array_in_function.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_g06_path_base_formal.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_h02_result_path.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i01_result_bare.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i02_result_bare_depth2.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i05_all_places.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i06_qualifier_group.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t236_i08_formals_not_result.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t237_a04_flags_separator_closed.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t237_a05_flags_tail_cutter.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t237_a06_nodes_positions_lines.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/t237_a12_flags_lowered_cast_result.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/throws_then_bare_return.lmx | 0 | 1 | 0 | 1 | 0 |
| tests/parser/history/call_data_revision_2026-11-30/value_return_l2_record_in_fn.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/A_header_then_body.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/G_fn_nested_cut.lmx | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/G_fn_nested_end.lmx | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_comment_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_bare_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_comment_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_empty_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/p0_tree_contract/return_colon_vertical_body.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/repeat_head_groups.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/return_inside_parenthesized_form.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/short_form_body_after_inline_return.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/t1.lmx | 2 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/t2.lmx | 2 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/tail_multilevel_cutters.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/tail_receiver_words.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/01-old-worked/tests/trans_anonymous_structure_quoted_names.lm2 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_array_reference_quoted_formal.lm2 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_c_surface_call_parens.lm2 | 3 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_c_surface_variable_expr.lm2 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_contextual_literal_none_ok.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_getenv_index_probe.lm2 | 2 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_index_bracket_spaces.lm2 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_index_semantic_nested.lm2 | 3 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_l2_table_module_c_surface_prefix_collision.lm2 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_l4_generic_table_key.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_multiline_paren_expr.lm2 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_parser_managed_abi.lm2 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_parser_thread_registry_isolation.lm2 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_default_lookup.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_empty_join.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_multicolumn.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_none_cell.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/01-old-worked/tests/trans_registry_view_parity.lmx | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/return_bare.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/02-lingvamyxa/tests/l1/return_bare_comment.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_eq_long_opener.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_mixed_trailer.lmx | 0 | 0 | 0 | 0 | 2 |
| tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract/F_star_long.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/return_bare_comment_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/02-lingvamyxa/tests/return_bare_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/02-lingvamyxa/tests/return_colon_comment_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/02-lingvamyxa/tests/return_colon_empty_trailer.lmx | 0 | 0 | 0 | 0 | 1 |
| tests/parser/imported/03-l1/tests/p0_tree_contract/A_header_then_body.lmx | 1 | 0 | 1 | 0 | 0 |
| tests/parser/imported/03-l1/tests/p0_tree_contract/G_fn_nested_cut.lmx | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/03-l1/tests/p0_tree_contract/G_fn_nested_end.lmx | 2 | 0 | 1 | 0 | 0 |

Total: fn 7753, sub 864 (col 0: fn 7378, sub 847; no formal group 118); files in scope 3169, with a head 1138.

### L1 files (.lm1)

| file | fn | sub | fn col 0 | sub col 0 | no formal group |
|---|---|---|---|---|---|
| tests/parser/imported/02-lingvamyxa/l1src/make.lm1 | 12 | 1 | 9 | 1 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_arg_segments.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_binop_unary_arg.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_c_surface_reference.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_cast.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_cast_bound.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_arg.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_assign.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_call.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_mix.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_deref_read.lm1 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_field_arg.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_inc_arg.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_arg.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_call.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_deref.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_index_inc.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_mix_anchor.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_nested_call.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_parens.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_fence.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_quoted.lm1 | 2 | 0 | 1 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_triple_args.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_triple_double.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_str_triple_single.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/expr_strict_slash.lm1 | 3 | 0 | 2 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/integer_add.lm1 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/invalid_deref_target.lm1 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/quote_run.lm1 | 1 | 0 | 0 | 0 | 0 |
| tests/parser/imported/02-lingvamyxa/tests/l1/shift_ops.lm1 | 1 | 0 | 0 | 0 | 0 |

Total: fn 76, sub 1 (col 0: fn 44, sub 1; no formal group 0); files in scope 30, with a head 30.

