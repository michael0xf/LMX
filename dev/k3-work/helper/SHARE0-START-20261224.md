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

- P1 is made by `run/share0/cut.py` (scratch copy in `dev/k3-work/helper/share0/`): the text is cut after the first 723 items, with
  the item rule of `kernel/splice.lm2` (`text_count_start_to_size_t_item`: a line, and the lines under it that begin with a space,
  a tab, a line break or `)`). P1's main says `kernel_end = 0`, so the start reads the rest of the text as one graph (the else
  branch of `program_to_ref_lmx read`, stub.lm2:224-225), with no sealed kernel chain.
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

## User time: pending

The time of the same two products (five pairs, GNU time, quiet machine) waits for Haiku's GO (WAIT: Haiku's translation of 437
programs loads WSL; the request was REQUEST-START helper start-share0-time WSL 15 700). Its numbers are appended here when measured.

## Caveats

- P1 is a hand-made copy, not a built share 3. A real share 3 may read a different program part (the program's text is the
  case's test items and the root call; a three-line product, as in START-PROFILE-20261223.md, would give a smaller program part).
- Whether a program's text can refer to kernel cells by index was not checked beyond this one case: P1 runs, exits 0 and calls the
  program's function once. That is one case, not a proof.
- The counts are of one start plus the run of the case (the run is one call of `FoldBases_run`).
