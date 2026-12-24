# The whole translation of the kernel: the profile (helper, 24 December 2026)

For Opus; the start's profile is `dev/k3-work/helper/START-PROFILE-20261223.md`. The tool: join187's generation 2
(`/tmp/k3-coder-fast-j187/generations/b/3`, with its `lmx.c` and `lmx.lmx`), run as the generations run it: the kernel's recipe,
the kernel's sources and its tool program. The tool walks every method ("every method is walked", its run output). Built for the
sampler by `sampler/build.sh` (-g, 5 ms of CPU); the counts from the counting build (`instrument_counts.py`, no address randomization).
The machine was loaded by other agents' runs (the one-minute load 6 to 11 on 16 cores) during the run.

## The translation

- Under the sampler: exit 0; wall 82,20 s; user 81,25 s; system 0,77 s; greatest resident set 344 892 KiB (about 337 MB);
  16 373 samples (about 82 s at 5 ms).
- The product: `lmx.c` of 4 290 233 bytes, the tool's C line for line except line 2 (the writer mark: `0000…` in the product, `df47…`
  in the tool's C). The text is the same (`f318d849d508c9f4`, 729 items).
- Calls of the same translation (counting build): **4 714 337 223**, measured in this run (Opus's figure was 3,5 G; I did not check the cause of the difference).

## The three greatest costs (own time), with their callers

1. `Names_name_index_address_find`: **19,85 %** (3 250 samples). 96,0 % of the calls come from `Names_arena_address_row_find`, which
   `Names_arena_address_lookup` calls, which `Names_arena_slot_lookup` calls. 227,9 M calls.
2. `Names_arena_address_lookup`: **8,30 %** (1 359). 97,7 % from `Names_arena_slot_lookup`; the next level: `Graph_cell_asked_fill`
   43,3 %, `Walk_state_auto_holder_to_int_opens` 28,7 %, `Walk_state_step_modified…` 6,8 %. 206,1 M calls.
3. Functions of libc outside the binary (`outside the binary`): **6,22 %** (1 018). Its callers: no frame (the chain ends in libc)
   27,6 %; `Printer_arena_name_word_equals` 17,6 % (through `Modifiers_arena_name_to_int_modifier` 8,6 %);
   `Records_arena_description_bytes_alignment` 6,3 % (through `Records_arena_description_source_write`).

The next ones: `Records_value_type_of` 4,54 %, `Walk_lmx_text_to_int_among` 3,11 %, `Names_arena_to_ref_name_index_addresses` 2,78 %,
`Builder_arena_place_named_declared_to_re…` 2,77 %.

## The address table, and what one ask per node would cost

- The functions of the address table take **38,76 %** of the own time; the lookups (the asks, their row find and the probes of the
  find) take **30,37 %**. The bindings of a name (`Names_arena_address_record_bind`, 0,63 %) and the rest of the table stay.
- Asks: 206 059 511 (calls of `Names_arena_address_lookup`). Nodes, proxied by the bindings of a record's name: 1 444 652. So the
  translation asks **142,6 times per node** now.
- If a record's name were asked once per node (estimate, `addr-estimate.py`): about **30,2 % of the own time** saved; the table
  would cost about 8,6 % instead of 38,8 %, and the translation about 57 s instead of 81 s, the rest unchanged.
- The 10 s bound is still far: even then about 57 s remain, so the other costs (the three above and the value types) have to go too.

## For speed: the inclusive shares (the sampler's chain of four frames: the sample and its three callers; a floor)

| function | own | inclusive within three callers |
| --- | ---: | ---: |
| `Printer_arena_place_field` | 0,34 % | 7,18 % |
| `Graph_cell_asked_fill` | 1,78 % | 21,51 % |

## Caveats

- The sampler adds some overhead; it is not separated from the 81 s.
- The nodes are a proxy (the record bindings); a lookup is taken to cost the same whichever record it asks for.
- The run was under load (6 to 11); user time moves less than elapsed time, and the counts do not move.

## Files

`results/profile.txt` (the analyzer's table of the top 200 by own time, and the callers of the top three), `results/estimate.txt`,
`results/inclusive.txt`, `results/times.txt`, `results/counts-top30.txt`; the scripts `translate-profile.sh`, `addr-estimate.py`,
`inclusive.py` in this folder.
