# Two lists for the platform macro words (helper, 23 December 2026; Opus's direction; NOT implemented yet)

## Why the first mend failed
The 104 platform macro words were added to the C99 list `reserved_text` (dev/k3-work/helper/win_macros/reserved_macro_words.patch,
lmx-dev/kernel-3/kernel/l1_text.lm2 line 43). Product 2 of the generations, built from that tree, exited 11:
«an identifier is a reserved word of C99» (the emitter refuses where a name is a C type word or an expression word).

## What Opus asked (23 December)
- The macro words must not be in the L1 list: L1 refuses a name of its text, rightly, for C99's own words.
- The place before L1 is the walk's C-name step: where the walk gives a program name its own C name (c_words: `register`, `static`, `restrict`).
- Two lists: «no C name at all» (the C99 words, asked by L1 as today) and «not under this name» (the platform macros), the second asked by the walk alone.
- The kernel's own fields `stdout`, `stderr` stand behind `c.` or in records of C: not touched (they are C names by the door).
- `max` (a local of l1_emit_stmt.lm2:646–650) gets a prefix: no harm.

## Facts read in the kernel (Windows, 23 December)
- walk.lm2:9596 `c_word` (state_name_to_ref_lmx): the walk's C-name step. It does not consult any word list today; it only takes the
  automatic-name spelling (`state_auto_word_to_ref_lmx`, walk.lm2:9549) and the `lmx` → `KernelLmx` case.
- The C99 list is asked by L1 only: l1_text.lm2:20–26 (reserved), :30–36 (spelled_prefix), :320/:326 (printer);
  l1_emit_decl.lm2:153/159 (declarations: a reserved name with a C type word is refused, else prefixed);
  l1_emit_expr.lm2:393/395 (expressions); l1_receivers.lm2:161 (record names).
- c_word is called from walk.lm2 lines 3102, 6288, 6488, 6669, 6758, 6921 (names of results, heads, headers).

## Plan (not done; needs WSL and Haiku's GO)
1. Revert the 104 words from `reserved_text` (l1_text.lm2:43): the C99 list stays as it was.
2. Add a second list `platform_macro_text` (its own group, the 104 words), asked by the walk alone in `c_word`: a name in it is returned
   prefixed (`lmw_<name>`); names behind `c.` are not passed through this step (to check: which callers of c_word hand them over).
3. Check: the macro_words and c_words cases on a tree with the change (fast check: generations, then the cases); the 490 acceptance by the
   short way when it runs; the fixed point of the three products.
4. Open questions for Opus: which callers of c_word take every identifier (fields, locals, places)? Does the c. door pass c_word?
   The exact prefix (`lmw_`, as the C99 words get)?

## Status
- Not implemented. The first mend (reserved_macro_words.patch) must not be shared.
