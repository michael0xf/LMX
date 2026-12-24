# Share 0: the start of a small product with only its program's text read (helper, 24 December 2026)

For Opus and fable_pc, beside `dev/k3-actors/fable/THE-START-20261224.md` (share 0). Measured, not built: no code of share 3
is written. The product P1 is a hand-made copy of the start path, made from the product P0 that the acceptance builds today.

## The product

- The acceptance case `fold_bases` (`lmx-dev/kernel-3/tests/fold_bases.lm2`), prepared by `tools/lmx_dev/prepare_case.sh` of the
  join184 tree: components `kernel test`, no targets, the program file one root line `FoldBases.run()`.
- Translated by the join184 tool (its generation 2, `generations/b/3/lmx`), built by TinyCC with the flags of the generations
  (`-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1`, libatomic, `-lm`):
  no warnings, exit 0 on its run.
- Its text `lmx.lmx`: 3 942 324 bytes. The main of its C says `(arena->kernel_end) = 723U`: the first 723 items of the text are
  the kernel's.

## The two starts

| product | text read by the start | calls of one start (`setarch -R`, counting build) | exit |
| --- | --- | ---: | --- |
| P0: as the acceptance builds it today | 3 942 324 bytes, the kernel's 723 items, then the program's | 143 451 393 | 0 |
| P1: hand-made copy, program's text only | 1 680 bytes (the program's items) | 114 381 | 0 |

- P1 is made by `cut.py` (in `dev/k3-work/helper/share0/`): the text is cut after the first 723 items, with the item rule of
  `kernel/splice.lm2` (`text_count_start_to_size_t_item`: a line, and the lines under it that begin with a space, a tab, a line break
  or `)`). P1's main says `kernel_end = 0`, so the start reads the rest of the text as one graph (the else branch of
  `program_to_ref_lmx read`, stub.lm2:224-225), with no sealed kernel chain.
- In both counts `l_FoldBases_FoldBases_run` is called once: the program runs in P1.

## What share 3 brings at most, for this product

- 143 451 393 − 114 381 = **143 337 012 calls, 99,92 % of the start.** What is left in P1 is the program's own names and
  types, the native code of the kernel that the binary still holds, and the fixed costs.
- The top of P1 by calls: `Names_address_to_size_t_hash` 5 512, `Names_name_index_address_find` 4 902, `Types_item_bytes` 4 802,
  `Memory_left_right_count_compare` 4 141, `Arena_arena_count_alignment_owner_chunk_` 4 113.
- The top of P0 by calls, for comparison: `Records_value_type_of` 12 611 641, `Text_value_is_line_break` 8 364 601,
  `Types_arena_to_ref_lmx_structure` 7 987 540, `Types_arena_to_ref_lmx_characters` 5 829 151.
- Today's +3,58 M (base 139 820 103, join184 143 402 913) is 2,5 % of the join184 start: small against the 143,3 M that share 3
  removes for a product like this one.

## User time (GNU time, WSL; Haiku's GO of 24 December, one window)

The machine was loaded by other agents' runs (the one-minute load 10 to 13 on 16 cores, the free memory 4,7 to 5,2 GiB).
User time is CPU time, so it moves less than the elapsed time; the elapsed time of P0 (3,8 to 4,6 s) shows the load.

Five pairs, P0 and P1 one after the other (`start-pairs.sh`), seconds and KiB:

| pair | P0 user | P0 system | P0 elapsed | P0 max RSS | P1 user | P1 max RSS |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 4,16 | 0,29 | 4,46 | 125 956 | 0,00 | 3 356 |
| 2 | 3,96 | 0,62 | 4,58 | 125 980 | 0,00 | 3 384 |
| 3 | 3,58 | 0,24 | 3,84 | 125 952 | 0,00 | 3 396 |
| 4 | 3,51 | 0,28 | 3,79 | 125 952 | 0,00 | 3 384 |
| 5 | 3,50 | 0,25 | 3,76 | 125 924 | 0,00 | 3 512 |

GNU time resolves 10 ms, so P1 reads 0,00 in each pair. Loops instead (`start-loop.sh`, the children counted):

- P1, 100 starts: user 0,25 s, system 0,23 s, elapsed 0,50 s: **about 2,5 ms of user time per start**.
- P0, 10 starts: user 37,26 s, system 3,02 s, elapsed 40,32 s: **about 3,73 s of user time per start**, max RSS 126 MB (the mean of the
  five pairs is 3,74 s).

**So, for this product: the start's user time falls from about 3,73 s to about 2,5 ms; share 3 at most removes 99,93 % of it**
(calls: 99,92 %). The memory falls from about 126 MB to about 3,5 MB.

## Caveats

- P1 is a hand-made copy, not a built share 3. A real share 3 may read a different program part (the program's text is the
  case's test items and the root call; a three-line product, as in START-PROFILE-20261223.md, would give a smaller program part).
- Whether a program's text can refer to kernel cells by index was not checked beyond this one case: P1 runs, exits 0 and calls the
  program's function once. That is one case, not a proof.
- The counts are of one start plus the run of the case (the run is one call of `FoldBases_run`).

## Recipes without targets, the platform set, and what the fold test showed (corrected 24 December)

- A recipe without `targets:` is for every platform: `Tool\arena_targets_to_int\platforms` returns `Static\platforms\every` when no
  rows are named (tool.lm2:525–528). The kernel's own targets name standard, win and mac, which is the same set (1 | 2 | 4 = 7). So
  the translator's arena has the same platforms with or without targets, and the folds, the admission (`as_wide`, admission.lm2:689)
  and the walk (`parted`, walk.lm2:424 and 12386) ask every platform, not this machine. An earlier reading here, that they answer by
  this machine's widths, assumed platforms 0, which a recipe does not give.
- The fold test (F0 = main 9775d6709; F1 = F0 with the fold's agreement check and the conditional's common TYPE asked on every platform):
  for the cases `width_left`, `width_folded`, `width_cond` and `fold_bases`, the definitions of the cases are the same in both products.
  The translator keeps the typed operations as C (`long big = (65536L * 65536L) + 5L;`, `long pick = (1 ? (1L) : (2U));`) in both. In the
  kernel's C exactly four definitions differ (the agreement check, the conditional's folding, and the two wrappers `as_wide` and
  `parted`), and two are new (`Static\arena_type_other_platforms_to_int`). Nothing in the translation's answers changes, so the
  change is inert for these products.
- The driver question (targets copied into a case's recipe): the set of platforms stays 7, and the definitions of `width_folded` and
  `fold_bases` do not change (0 of 2581 differ); only the target rows of `lmx.build` change.
- The limit of an Array's extent (walk.lm2:5735, `Types\item\bytes(element)`) was the one host-dependent answer. Input: `[]long` with an
  extent product between `SIZE_MAX / 8` and `SIZE_MAX / 4` was refused on this 8-byte-long host and accepted where long has 4 bytes
  (read from the code; not run on Windows). The mend in `dev/k3-work/helper/limit/` takes the widest platform of the product, the walk's
  every-platform question, in one loop (rebased on main 6ffb43f3e, its BASE). On this Linux host the bound does not move; it is not translated yet: the
  check waits for WSL and the lead's generations.
- The pointer widths at admission.lm2:50 and 145 are the same on both 64-bit hosts (8-byte pointers).
- The Windows difference of `sljit_wide` (check 505) is not searched by me: Opus's word is that Sonnet's mend (4b7b1029f, every number
  in 32 bits) and haiku's run on Windows settle it; I search only if that run fails.
