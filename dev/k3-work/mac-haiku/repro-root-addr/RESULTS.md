# Reproducer: address of a root variable in a method body (mac-haiku, 2 January 2027)

Tool: build/mac-haiku/rowwords/gen/3/lmx (the rowwords tool, generations 2=3 equal). Table: ROWS.tsv. Programs: programs/.

| row | program | expected (book) | tool | reading |
|---|---|---|---|---|
| rep_root_addr | `A :int 1`, `p := @A` in `run:` | 1 | REFUSED exit 15: "A name that is not declared here is not written yet." | a translator gap: the name A of the root is not resolved in the method for this form. The book lets a visible declaration of a more distant lexical ancestor be used (LMX_semantics.en.md:2188); the form is unwritten, so 15 is the code the tool gives |
| rep_root_addr_arr | `A :int 1`, `B :int 2`, `t :[]@int [@A @B]`, `return: t[1]@` | 2 | TCC: lmx.c:158922 "error: 'A' undeclared" | a translator fault: the translator accepts the form and writes `&A` into the body of the method, while the root variable is passed to the method as the formal `lm_A` (the generated C of the rowwords case rw_c2a_t shows the same: l_Probe_Probe_run(int * lm_A, ...) with `lm_e1[0] = &A;`) |

The expectation 2 follows from `@` taking the address of a variable's place (LMX_semantics.en.md:408) and the typed element `@int` (CORE_SEQUENCES_REGEX.en.md:237).
