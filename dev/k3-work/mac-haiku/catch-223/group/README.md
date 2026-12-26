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
