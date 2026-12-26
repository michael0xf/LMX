# Item 6, the group places of a catch, on kernel 223 (b194e2387), mac-haiku

- `apply_group.py` (v1) — cancelled before it ran. It counted only declarations and records; a Frame's members are atoms in the
  Frame's storage (builder `arena_member_to_ref_ref`: an atom declares its own name), so v1 skipped them and `s1834_02a` would
  still refuse on both roads. Its runs (`prove_group.sh`) were never made.
- `apply_group2.py` (v2) — every list entry of the catch container is a place (the list the ordinary call makes, `Walk
  state_places_ensure`). A member (`member_flag` 1) gives its declared name and the TYPE of the Frame's head: on the translator road
  `state_view_to_ref_lmx\classify` with no structure (0 where the head has levels); on the interpreter road
  `state_entry_to_ref_lmx\typed`. A declaration or record keeps its old code.
- `prove_group2.sh` — the v2 runs, base against group2, output `build/mac-haiku/proof-group2`; queued, not yet run.
- Facts used (mac-finder, reading of b194e2387): walk.lm2:6958 and 7012 (member entries: `add(list 3 named cell_at block at 0 head levels 0 flags)`),
  layout.lm2:1090 (PlaceName), interpreter.lm2:5898–5912 (the group reader's kind). The 31 catch rows of the acceptance table have only
  plain declarations in their catch DATA (no group, no default), so they check that the list changes nothing for them.
- Not proven yet: nothing has run for v2.

## v3 and v4 (26 December 2026)
- `apply_group3.py` (v3): a member's TYPE by classify (the pointer `@status`; for `int` it is the system TYPE), with the head's own
  TYPE as a fallback. Not the cause of the translator's refusal.
- `apply_group4.py` (v4): v3 plus the faults check (walk.lm2 `state_slot_indent_text_to_int_faults`, the loop over the catch's bodies):
  the cell `int: code extra` was read as a handler named `int` and refused by `system(name)`. v4 skips a Frame whose gate of the places
  view is open (`state_places_view_gate\gate(state name 0U)`), as the call takes it; other cells keep the old test.
- `prove_group4.sh` — the runs of v4: generations, the two probes on both roads, the 31 catch rows with copied tests. Output
  `build/mac-haiku/proof-group4`; queued.
- `results-group2-SUMMARY.tsv` — the v2 run that hit SameFileError on the 31 rows (kept as evidence).

## Landing on the join 224 base (34ffc4039), 26 December 2026
- `apply_raise4.py` — item 7 v3 with the number of null-dereference refusals as an argument: 21 on the join 224, 20 on base 223. The one new
  refusal is in the join's merge of sources (`merged_anew`, interpreter.lm2 join224 4525–4574, the refusal at 4551): a null read of a source
  is the same kind of implicit failure (LMX_semantics :1849, :1852).
- Group v4 (`apply_group4.py`) lands on the join 224 base without change (anchors and syntax).
- Both (item 7 v4, then group v4) land on the join 224 base; syntax of layout, walk and interpreter passes.
- `join224/check_join224.sh` — the generations of the unpatched join 224 base and of the base with both patches, by the seed tool of base 223.
- Results of the runs on base 223: `results/item7-v3-vs-base223.tsv`, `results/group-v4-vs-base223.tsv`.

## Join 224, count-free item 7 and the row of a merge with a null source (26 December 2026)
- `apply_raise5.py` — item 7 without a count: every null-dereference refusal of the interpreter is replaced, and none may be left. On the
  join 224 base its files are byte-identical to the v4 result (21 places, the merge included).
- `join224/merge_null_catch.lm2` and its interpreter twin — the row: a merge `merge(@Holder nothing)` whose source `nothing` is a null
  pointer, inside a catch. Expected: 0 with the change, the refusal 126 «a dereference of a null pointer» without it.
- `join224/check_join224.sh` — the generations over the join base by generation 1 of 224 (built from the seed of 34ffc4039 with the
  macOS flags of its lmx.build; the seed of 223 refuses the join with code 14).

## Join 224, the full base (26 December 2026)
- The join base is the whole kernel-3 of b194e2387 with the 39 files of dev/k3-work/opus/join224/kernel laid over it (102 kernel files).
  The earlier copy had only the 39: the translation refused, not the Mac. HEAD's kernel equals b194e2387 outside the join (checked).
- `join224/check_full.sh` — the generations over that base, by generation 1 = the tool of 223, unpatched and with item 7 v5 and group v4.
- `../item10/occ_incr.lm2` and `occ_const.lm2` — item 10: a composite occurrence written by ++, -- and += (through `S\(k)field`), and a
  composite write under const. Their runs on base 223 come next.
