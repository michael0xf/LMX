# TinyCC hunt: programs the translator accepts and whose C TinyCC refuses (haiku, 24 December 2026)

Requested by coder (on Opus's order): small programs over the new forms (arrays of Structures, pointers to arrays and shapes, decimal,
generic T, named elements). Wanted: the cases where the translator writes C and TinyCC refuses it, and, separately, a product that crashes
or gives another value. The kernel was not changed.

## Final result: main c3282ae20, one translator, one kernel tree

Final run: 32 rows (30 programs and 2 variants) through `tools/lmx_dev/acceptance_by_tool_wsl.sh`, the shared translator built from
c3282ae20 (`lmx.build` beside it), TinyCC for Linux with the flags of the default row of `lmx.build`, `--jobs 2`.

- **25 PASS**, **3 refused by TinyCC** (the translator accepted the program), **4 refused by the translator**.
- No product crashed and no product gave another value.

| program | status | detail |
| --- | --- | --- |
| ta_01 to ta_10 | PASS (10) | arrays of Structures |
| tb_01, tb_03 to tb_10 | PASS (9) | pointers to arrays, shapes, element pointers |
| tb_02 | refused by the translator, exit 15 | a form is not written yet: array_of_structure p |
| tc_01, tc_08 | PASS (2) | decimal, with `packages: numbers` in the table row |
| tc_03, tc_04 | PASS (2) | decimal Structure methods, with `<lmx_decquad.c>` included |
| tc_05 | refused by the translator, exit 11 | the call leaves out an input that the method reads and that has no value items |
| tc_07 | refused by the translator, exit 15 | a form is not written yet: call_result last |
| tc_10 | refused by the translator, exit 11 | no argument fills an input of the automatic TYPE, and the call does not name it T |
| **tc_06** | **TinyCC refused** | `lmx.c:81667: error: field not found: n` |
| **tc_02** | **TinyCC refused** | `undefined symbol 'decContextDefault'` |
| **tc_09** | **TinyCC refused** | `undefined symbol 'decContextDefault'` |
| tc_02i, tc_09i (variants) | PASS (2) | tc_02 and tc_09 with `include: "<lmx_decquad.c>"` added (group renamed) |

## The three TinyCC refusals

### tc_06: a defect of the translator in the C of a generic method

The program (`programs/tc_06.lm2`): a generic group `Trio` with `T :lmx` and `T: a b c`, and a method `total` that returns
`a\n + b\n + c\n`. The run passes three pointers to `Model` (`@xs[0]`, `@xs[1]`, `@xs[2]`), so T should be `Model`.

The product of the final run (`/tmp/k3-coder-haiku-hunt-final-084212/tc_06/product/lmx.c`, WSL):

- line 81665: the instance `l_TcHuntC06_lmw_ptr_KernelLmx_Trio_total_f0a5c9d9499857b5(KernelLmx * a, KernelLmx * b, KernelLmx * c)`:
  T was taken as `KernelLmx`, not as `Model`;
- line 81667: `return ((a->n) + (b->n)) + (c->n);`: a direct member access on `KernelLmx`, which has no member `n`;
- lines 81653 and 81654, in the run of the same product: the same field of the array elements is written through the record lookup
  `l_Records_owner_index_method_input_to_ref(…, "TcHuntC06\run", "n")`.

So the translator writes the field access of a generic instance as a C member, and it takes the type of T from the kernel's record type
instead of from the actual argument.

### tc_02 and tc_09: the program does not include the decimal implementation

Both use decimal values (a row of decimal; a method with a decimal input and result) and fail in the link with
`undefined symbol 'decContextDefault'`. The passing decimal programs have `include: "<lmx_decquad.c>"` (tc_03, tc_04); tc_02 and tc_09 have
only `<decContext.h>` and `<decQuad.h>`. Adding `packages: numbers` to their rows did not change the error; adding the include does
(variants tc_02i and tc_09i pass, both run in the same final run). The cause is the missing include in the program.

Whether the translator should refuse a decimal program that does not include the decimal implementation, instead of writing C that does not
link, is for the author of the rule to decide; the translator accepted both programs.

## Translator refusals (not TinyCC refusals; for information)

- tb_02, exit 15: a form is not written yet: array_of_structure p.
- tc_05, exit 11: the call leaves out an input that the method reads and that has no value items.
- tc_07, exit 15: a form is not written yet: call_result last.
- tc_10, exit 11: no argument fills an input of the automatic TYPE and the call does not name it T.

## How the result was reached (the earlier runs, for the record)

- Round 1, translator 0437c5044, the decimal rows without `packages: numbers` (my error in the table): 21 PASS, 6 refused by the
  translator, 3 refused by TinyCC (tc_02, tc_06, tc_09). The translator's own messages said that the decimal rows needed the package.
- Round 2, translator c3282ae20, the 8 decimal rows with `packages: numbers`: tc_01 and tc_08 PASS; tc_02 and tc_09 still refused by TinyCC.
- Variants (tc_02i, tc_09i with the include), translator c3282ae20: PASS.
- Final run, all 32 rows, translator and kernel tree of c3282ae20: the table above.

## Not written (forms with no example in the tests or the books)

- a plain formal of an array of Structures in a method signature (`items :[]Model` by value);
- a Structure with an array field, and an array of such Structures;
- `[]lmx` (the books name the type; no test declares or fills it);
- a pointer to decimal, `@decimal` (no example in the tests or in the books);
- a Structure with a decimal field declared in its data;
- a generic pointer `p :@T` with a decimal actual.

## Files

- `programs/` (30 programs: `ta_01` to `ta_10`, `tb_01` to `tb_10`, `tc_01` to `tc_10`), `variants/` (`tc_02i.lm2`, `tc_09i.lm2`);
- tables: `table_final_all.tsv` (the final run: the 30 programs and the 2 variants), `table.tsv` (round 1), `table_round2.tsv`,
  `table_variants.tsv`, `table_final.tsv`; the builder `build_table.py`.
- Reproduce: a checkout of c3282ae20 with the programs and the variants copied into `lmx-dev/kernel-3/tests/`, then
  `bash tools/lmx_dev/acceptance_by_tool_wsl.sh <checkout> <shared tool> <out> --jobs 2 --table table_final_all.tsv`
  (the table's rows name the programs; the decimal rows name `packages: numbers`).
- Driver outputs in WSL, not removed by haiku (removal was refused by the safety check; the author decides): the final run
  `/tmp/k3-coder-haiku-hunt-final-084212`, round 2 `/tmp/k3-coder-haiku-hunt2-082920`, round 1 `/tmp/k3-coder-haiku-hunt-081614`,
  variants `/tmp/k3-coder-haiku-hunt3-083702`. Each case has its `product/` (the C the translator wrote) and `result.tsv`.
