# The start 231 → 232: +169 M instructions of 5.09 G (+3.3 %) (callgrind, own cost by method, `self.sh`; 29 December)

1. All of it is building the graph of the kernel's own text at start (`Stub load graph`).
2. The text grew: `lmx.lmx` 6 896 051 → 7 073 279 bytes (+2.57 %); calls of memcmp, memset, calloc and free grew by the same 2.8 %. So about +130 M is the text.
3. The rest, about +40 M (0.8 %): address → name (`Names arena_address lookup`, 949 000 calls) now goes through `Names arena_slot lookup` (names.lm2: one table) instead of `RowTable find`; per call about 120 instructions against about 78 (estimate from the totals).
4. `slot_lookup` itself +138 M own, of which 74 M are the moved calls' old places (`address_lookup`, `find`, the hash), which vanished.
5. Nothing else stands out: no other method moved by more than 14 M.
**No single place worth a mend for 233**: the growth is the kernel's size; the lookup is 232's one table, for the list after the base.
