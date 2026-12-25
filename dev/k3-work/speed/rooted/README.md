# rooted (speed, 24 December): a source that an `import` names and the root does not hold is not searched for

Over join203's walk.lm2 (`on-join203.patch`; the file here is join203's with the patch).

**Found** (own/askers.py over a translation of f15eab394): 104 M asks of the name of a slot, about 62 to a slot; within one
invocation almost none asks twice, so a local carries nothing. `Walk_state_slot_name_to_ref_lmx_exposed` searched the root
for its source 10 294 times and found nothing 10 293 times (own/probe.sh): each search reads every cell of the root.

**Mend:** the index of the root's names (kind 1, the one the level search reads) is asked first; where it has no entry of
the name, there is no search. Where it has one, or there is no index, the search is as before. Nothing new is kept.

**Proof** (join203 with and without):
- generations equal; the translation of f15eab394's kernel: lmx.lmx the same, lmx.c differs in the hash line only;
- asks of the name of a slot: 113.7 M -> 104.9 M; in the root search: 10.55 M -> 1.95 M;
- user seconds, five pairs in turn, load 5-10 (not a quiet machine): 61.0/51.7, 44.9/42.5, 54.3/47.4, 49.2/41.2, 43.0/38.5;
- 131 cases by the mended tool: 123 pass, 8 not prepared (their libraries' defines name a folder outside my copy).
