# One-pass Walk and arena: 12.3 MB graph class, 2026-12-21

The isolated snapshot has BASE `64e056f5c47786eee03dad9eb9b5d0e495e40692`, with the Coder overlay shared in `7ddfd44ca`. The generation-2 binary SHA-256 is `b6872ae522f6634db8b78b5898ce43be233f52e1c51e9ebcb14b33b8f4351379`. The pinned TinyCC SHA-256 is `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`. Generation 1 bootstrap and translation and both TinyCC builds passed; building generation 2 took 207.54 s and 188284 KiB peak.

The measured `graph_built_0.lm2` was 12,329,576 bytes, SHA-256 `a85868f743041bf310cde8d3935b95145a403dcd084183a5778ca2d9b54ca7d8`; its proof driver SHA-256 was `b80e24538d72f1b719539c4453bd24b16b72fde0ffb39f39b891bf24ed044a28`. Generation 2 translated the class in **237.17 s**, exit 0, peak 818292 KiB, under `ulimit -v 1241088` and `timeout 3600`. The generated C SHA-256 is `287428b65ef555a3707912bc9036570ce8a400849e708cf26a61725e3f30e49d`. Earlier old-Walk trials reached the 3600 s timeout, so they do not establish a precise speedup. For 90 s of this run, a second profiler ran concurrently; this is an observed wall time, not an isolated benchmark.

## Round-trip qualification

Pinned TinyCC built the generated C, exit 0, 0.41 s and 50908 KiB peak. Its native ran against the exact source list used to generate the class: the copy in the same arena passed, but the copy in a fresh arena refused byte equality at pair 1176, `why=4`, process exit 1 (7.83 s, 493720 KiB). This is not an exact-copy PASS.

To check version skew, the updated `GraphToolCheck` producer was translated and run against the same source with `GT_BOUND=100`, without `GT_ANYWAY`: it wrote one class, with zero refused cells; both the class and proof driver have exactly the hashes above. This rules out an old generated class as an explanation, but does not establish whether the copy or comparator is wrong.

A separate diagnostic binary inserted a print into the generated C comparator only; the pristine output and measured binary were not changed. It reported family 33, width 24, with differences in the first and third eight-byte groups. The comparator currently compares that family as raw bytes; the pattern is consistent with arena-specific addresses, but their interpretation and the exact cause need a source-level check. The existing proof's diagnostic resolves both sides using the first arena, so its `family=-1` for the second object is not evidence of a missing type.

## Separate initial profile

An instrumented copy of the same generation-2 C used Sonnet's SIGPROF sampler (2 ms CPU interval, frame pointers, `nm` symbols); it ran in parallel with the timed translation and was stopped after 90.05 s, exit 124 by design, peak 475796 KiB. This covers the initial part of a separate run, not the complete translation or a correctness verdict. Its top samples and stacks:

```text
samples=22105
malformed_rows=0
self:
8655 39.15% l_Names_name_index_address_find_10570ed9e81fd241
1312 5.94% l_Types_arena_bytes_description_get_d95b1510575c2650
953 4.31% l_Builder_arena_place_declared_to_ref_lmx__c1aa0997ece4b304
825 3.73% l_Names_arena_address_held_50b2fe541553eeea
777 3.52% <shared-library>
727 3.29% l_Names_arena_address_row_held_6672dc41aff4d487
681 3.08% l_Records_value_type_of_c049245e97768a6c
660 2.99% l_Names_arena_address_lookup_1735bcae148265ef
624 2.82% l_Names_arena_address_row_find_1088f4b89df623b3
593 2.68% l_Text_value_is_sign_dcc6bebceeaee3f7
stacks:
2905 l_Names_name_index_address_find_10570ed9e81fd241 > l_Names_arena_address_row_held_6672dc41aff4d487 > l_Names_arena_address_held_50b2fe541553eeea > l_Names_arena_slot_held_2d53fdda6cb4d3c4 > l_Types_arena_bytes_description_get_d95b1510575c2650 > l_Types_arena_spelling_system_6b100e4caf98612d > l_Builder_arena_word_base_f704c711b4335f0d
1323 l_Names_name_index_address_find_10570ed9e81fd241 > l_Names_arena_address_row_find_1088f4b89df623b3 > l_Names_arena_address_lookup_1735bcae148265ef > l_Names_arena_slot_lookup_8783aa280e3cc2e5 > l_Walk_state_slot_name_to_ref_lmx_exposed_69fe95ded5942794 > l_Walk_state_holder_at_to_int_import_cell_c1f87e5b48820874 > l_Walk_state_holder_name_to_ref_lmx_level_5c7ea83a886bd078
1138 l_Names_name_index_address_find_10570ed9e81fd241 > l_Names_arena_address_row_find_1088f4b89df623b3 > l_Names_arena_address_lookup_1735bcae148265ef > l_Names_arena_slot_lookup_8783aa280e3cc2e5 > l_Builder_arena_place_declared_to_ref_lmx__c1aa0997ece4b304 > l_Printer_arena_place_field_3beeca4ea3bc28f8 > l_Walk_state_container_cell_size_to_int_be_43587971f71219a3
1094 l_Names_name_index_address_find_10570ed9e81fd241 > l_Names_arena_address_row_find_1088f4b89df623b3 > l_Names_arena_address_lookup_1735bcae148265ef > l_Names_arena_slot_lookup_8783aa280e3cc2e5 > l_Printer_arena_place_field_3beeca4ea3bc28f8 > l_Walk_state_container_cell_size_to_int_be_43587971f71219a3 > l_Walk_state_slot_text_to_int_hidden_ce955d4de9ed70de
873 l_Types_arena_bytes_description_get_d95b1510575c2650 > l_Types_arena_spelling_system_6b100e4caf98612d > l_Builder_arena_word_base_f704c711b4335f0d > l_Builder_arena_head_status_to_ref_lmx_cla_5a193d830fdc095b > l_Walk_state_container_cell_size_to_int_be_43587971f71219a3 > l_Walk_state_slot_text_to_int_hidden_ce955d4de9ed70de > l_Walk_state_slot_text_to_int_bind_write_14fdd2c93ecfcfd9
```

## Source review of pair 1176

`layout.lm2:15–17` defines the 24-byte `KernelLmx` as `parent` pointer, `length`, `storage` pointer. `GraphTool\arena_item\kind` maps `roots\meta` to family 33, and `Types.start` constructs that meta description for `sizeof(KernelLmx)`. In `GraphTool\arena_pairs_address_address\record`, the whole-object path recognizes family 42 and family 32 of `sizeof(KernelLmx)`, but not family 33; the latter falls through to `Memory\left_right_count\compare(one two width)`. Thus the first and third differing 8-byte words are at `parent` and `storage` offsets for the 24-byte KernelLmx layout. This identifies a raw-address comparison in this case; it does not determine whether the generated copy has correctly relocated the pointers.

Next distinguishing check: inspect each object's parent and storage against the appropriate original or fresh arena and compare the objects reached through the existing graph pairing rules. This determines whether the failure is solely the comparator or also a writer relocation defect. Do not treat a change to the comparator as proof of correct relocation.
