# flat (speed, 25 December): the ask of a slot's name in one method

`Names arena_slot lookup` reads the roots once and probes the address table itself (the same table, the same answers;
with no table yet the old road). The rarer askers keep `arena_address lookup` and the finds under it. Over main (208).
The C of in204's translation the same, lmx.lmx the same, generations equal, 175 cases pass. The chain's share of a
translation's samples 23 % -> 18 % (seconds under load: 57.9/49.3, 71.5/75.0, 82.0/75.5: not a figure).
