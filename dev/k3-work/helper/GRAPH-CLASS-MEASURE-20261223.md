# The class GraphTool writes, translated at two sizes (helper, 23 December 2026)

**Superseded.** The translator of this page was built from a kernel that predates the names list (the head-e2 tree), not from
`bc1f9b928` as written below; its numbers describe that old translator, which walked the whole kernel in every second pass.
The current figures (the shared tool of commit 1af02713a, the class alone) are on `CALLERS-CURRENT-20261223.md`.

For Opus and fable_pc. Measured in one window (09:31–10:03, load 5.9 at its start, other windows running in parallel).
No code of the kernel or of the translator was changed for it.

## What was measured

- Tree: `bc1f9b928` (its `lmx-dev/kernel-3`, `tools`, `seed`), a copy made in WSL. Translator: the product of `head-e2` on
  that tree, compiled by TinyCC; the same translator for all steps.
- Input texts, read by the first build from a file (not a literal): `a` = `graph_tool.lm2` + `unit.lm2` (267 508 bytes);
  `b` = `a` + `reader.lm2` (534 404 bytes).
- Method (fifth's `graph_copy_bytes`, copies with the text read from the file and their own group names): the first build
  writes the class `GraphBuilt` from the graph of the text; the second build translates the class with its run file and
  the whole kernel (101 modules, 4.6 MB of sources for `n`, 5.8 MB for `2n`). The class is the first program's output, not
  imitated: its commands are the tool's own.
- The write call of the copies is `GraphTool\arena_structure_name_bound_out_refused_counts_first\write(... 0 0)`, the form
  `bc1f9b928` has (fifth's step B is not in that tree).

## Results

| | `n` | `2n` |
| --- | ---: | ---: |
| commands in the class | 20 749 | 40 253 |
| class text, bytes | 1 254 897 | 2 471 101 |
| C written by the second build, bytes | 2 500 106 | 3 993 696 |
| translation of the second build, wall / user, s (run 1) | 105.20 / 104.84 | 124.20 / 123.85 |
| translation of the second build, wall / user, s (run 2) | 91.64 / 91.32 | 129.44 / 129.04 |
| maximum resident set, KiB | 196 760 | 300 392 |
| TinyCC on that C, wall / user, s | 0.07 / 0.06 | 0.12 / 0.09 |
| acceptance (both builds, the run compares the texts) | PASS, exit 0 | PASS, exit 0 |

Growth: commands ×1.94; translation time ×1.29 (two sizes, two runs each; the runs differ by about ±10 % at `n`).

Counts (exact, from the counting build of the same second build):

| | `n` | `2n` | ratio |
| --- | ---: | ---: | ---: |
| distinct cells given to the record fill | 606 075 | 825 897 | ×1.36 |
| `Records_value_type_of` calls | 1 768 019 263 | 3 159 271 716 | ×1.79 |
| calls of it per cell | 2 917.2 | 3 825.3 | ×1.31 |
| `Names_name_index_address_find` calls | 274 961 460 | 477 051 437 | ×1.74 |

The repeated questions per cell grow with the size: the counts grow faster than the cells.

Ten heaviest functions by self % (sampled; the same ten at both sizes):

| function | `n` self % | `2n` self % |
| --- | ---: | ---: |
| `Names_name_index_address_find` | 16.74 | 17.84 |
| `Names_arena_address_lookup` | 7.40 | 7.30 |
| `Records_value_type_of` | 5.58 | 6.08 |
| `Types_arena_to_ref_lmx_structure` | 5.17 | 4.10 |
| `Types_arena_to_ref_lmx_characters` | 4.57 | 4.12 |
| `Text_value_is_sign` | 4.40 | 4.80 |
| `Printer_arena_name_word_equals` | 4.17 | 3.85 |
| `Text_value_is_word_byte` | 3.98 | 4.13 |
| `Builder_arena_place_named_declared_to_ref` | 3.91 | 3.92 |
| `Graph_cell_asked_fill` (self; with its callees 61.7 % and 63.2 %) | 3.06 | 3.03 |

The full tables (151 and the rest of the functions) are in the working copy of the helper, not in git.

## Caveats

1. Two sizes, two plain runs each. The repeats differ by about 10 % at `n` and 2 % at `2n`.
2. The translation of the second build includes the whole kernel, so 92–129 s here is not the 24 s of the `head-e2`
   measure (that translated a different program). The fixed part (the kernel and the run file) is not separated yet.
3. The sampled and counted runs of `2n` took 407 s and 470 s, against 124 s for the plain run of the same program: the
   machine was shared at that time. Their times are not used; the shares and the counts are.
4. The window ran 1 885 s, 85 s over its 30-minute GO: the optional pair for `2n` started at 1 005 s and then ran
   15 minutes. The guard checked the start time of the pair, not its length.
5. Not measured: the 15 MB class of 325 628 commands (fifth did not keep it). A straight line through the two sizes gives
   about 9–10 minutes for it; the counts say it grows faster. That is an estimate, not a measure.

## Next steps

- The second build with an empty class (same kernel and run file): the fixed part, so the class part is known.
- The sampled run of `2n` again, in a quiet window.
