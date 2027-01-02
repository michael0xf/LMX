# Neighbours on in234 (mac-haiku, 2 January 2027)

Tool: build/texts/r234in/gen (today's tool), copied to build/mac-haiku/neighbours-in234/gen; the copy was run, the original not changed. Expectation 2 in all six rows, by the book:
- n1 (a field of a group): LMX_grammar.en.md:108 — the grouped form `int: a := 1, b := 2` has paths `S\int\a` and `S\int\b`.
- n2 (an element of a root Array in a list): LMX_semantics.en.md:2186 — a pointer to an Array element stores the descriptor and an explicit index; `@` takes the address of a place (LMX_semantics.en.md:408).
- n3 (the list [@A @B] as an argument): LMX_semantics.en.md:2946 — a pointer formal such as `@[]int`; Array formal initialization is initial construction.

| row | road | tool | reading |
|---|---|---|---|
| n1_group_run | translator | TCC lmx.c:158939 "assignment makes pointer from integer without a cast" | the field's value is emitted where its address is needed |
| n1_group_letter | letter | exit 139 (crash) | — |
| n2_elem_run | translator | TCC lmx.c:158912 "assignment from incompatible pointer type" at `lm_e1[0] = &(xs[1]);` | the element address has the wrong C type |
| n2_elem_letter | letter | exit 0, expected 2 | silent wrong value |
| n3_list_arg_run | translator | TCC lmx.c:158964 "'A' undeclared" at `lm_e2[0] = &A;` | the root-variable fault of rep_root_addr_arr |
| n3_list_arg_letter | letter | exit 0, expected 2 | silent wrong value |

0 of 6 pass.
