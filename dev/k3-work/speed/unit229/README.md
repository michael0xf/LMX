# Why the kernel's unit costs more on 229 (28 December; `run.sh`; perf samples of instructions, self)

| Tool | Text | G instructions |
| --- | --- | --- |
| 228 (6a9eb0ed1) | 228, 115 919 lines of kernel | 150.56 |
| 229 | 228's | 165.85 (+15.3: the translator itself) |
| 229 | 229's, 118 695 lines | 171.62 (+5.8: the text grew) |

The translator grew (same text), ten largest, G: `Builder arena_asker_to_int systems` +2.94 (6.28 → 9.22); `_int_malloc` +2.66 (2.32 → 4.98); `arena_slot lookup` +1.58; `strchr` +1.12;
`Walk state_node_root_to_int kernel_cell` +0.88 (0.80 → 1.68); `Builder … place_named_declared` +0.74; `Walk lmx_text_to_int among` +0.74; `strncmp` +0.70; `Arena chunk_address_to_ref_KernelOwned` +0.50;
`Arena arena_address_count_to_ref_KernelC…` +0.46.
The text grew (same tool), ten largest, G: `Printer arena_place field` +1.82; `Walk … container_limit_into` +0.66; `container_to_ref_index_get` +0.58; `holder_name_to_size_t occurrence` +0.54;
`name_index_text find` +0.50; `into_to_int find` +0.40; `Types bytes_description get` +0.38; `lookup` +0.38; `root_from_graph` +0.34; `record_bind` +0.34.

## First mend (`apply.py`, over 96304a03b; `mend.sh`)
`asker_to_int\systems` is read by one rare condition of `level_name_told … lexical` and was asked at every resolution; it is asked there now, after the cheap questions; and `kernel_cell` of the root's-order edge
only where `inside = 0` (both readers of `below` want it). The unit of 229: 171.66 → 162.15 G, its `lmx.c` and `lmx.lmx` byte for byte, generations equal, 4 rows of 4. Mix, Commander and astra_mcp not measured.
