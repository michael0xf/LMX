# Pages per join: before and after (helper, 23 December 2026, for fifth)

Products: BEFORE = /tmp/k3-coder-fifth-pairfix/printer/product (root /tmp/k3-fifth-whole); AFTER = /tmp/k3-coder-fifth-joincases/printer/product (root /tmp/k3-fifth-join).
Script: printer/join_count.sh (one process at a time, WSL); counting copy: printer/join_patch.py (a wrapper around the splice
`l_Ownership_destination_source_to_int_spli_7f54bbe6021bb5e4`, one stderr line `CT_JOIN` per call; `pages_chunk_enter` counts its
page entries as (start+capacity)>>12 - start>>12 + 1 per call). Both counting runs print the same output as the plain runs.

| | BEFORE | AFTER |
|---|---|---|
| joins (splice calls) | 2623 | 2623 |
| page entries written, total | 44 659 300 | 5 211 821 |
| page entries per join, mean | 17 026 | 1 987 |
| pages_chunk_enter calls, total | 945 522 | 22 809 |
| donor page count (source->pages->count), total | 15 983 | 15 983 |
| donor page count per join, mean / max | 6.1 / 38 | 6.1 / 38 |

Run times (wall / user, load about 13.7 during the runs, so noisy): BEFORE plain 40.6 / 40.0 s, counting 45.8 / 43.5 s;
AFTER plain 47.7 / 43.9 s, counting 33.8 / 35.6 s.

Sampler on the AFTER product (5 ms CPU timer, 6588 samples, profile: run/join/profile-after.txt):
1. 39.7 % `l_Ownership_destination_source_to_int_dest_f7d9…` (was 32.1 % in BEFORE, the same function);
2. 10.2 % `Arena\arena_address_count_to_ref_KernelC…`;
3. 9.3 % `Arena\page_mask_to_size_t\slot`;
4. 4.0 % `Collection\state_chunk_find`; 3.8 % outside the binary; 2.8 % `Collection\set_value_to_size_t_place`;
5. 2.0 % `Arena\chunk_address_to_ref_KernelOwned…`; 1.5 % `Arena\pages_chunk_enter` (was 8.6 % in BEFORE).

Reading (mine): the page entries fell 8.6 times per join, and `pages_chunk_enter` fell from 8.6 % to 1.5 % of the samples; the
share of `destination_source` rose, because its own walk is untouched: `l_Ownership_destination_source_to_int_dest` walks the
destination's association list from its head to the last row at each join (`while (row->next[0] != 0)`), so its cost grows with
the length of that list, not with the pages. The per-join page work is not what the time is now.
