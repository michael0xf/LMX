# Cut A: an «own» product carries the code it reaches (mac, 27 December 2026)

`apply.py KERNELFOLDER/kernel`, over 677f60eed (225): the group `Splice\text_count_out_to_int_reached` and one call in `tool.lm2` for a product judged «own».

Proven on macOS arm64:
- generations equal;
- the whole table of 225: 2354 of 2358, the four reds are the known ones of 225 (`book_s0056_01d`, `03b`, `f04_k2_s2113_04a`, `f04_k2_s2207_01a`); `own_judge`: own 1463, whole 611, **own not PASS 0**;
- the empty program: binary (clang -O1, stripped) 1975 KB to 998 KB, C 6.81 MB to 3.61 MB; `throws_propagate`: 1975 KB to 998 KB, C 6.81 to 3.61 MB; `decimal_ops`: C 6.88 to 3.68 MB;
- translating the empty program: 12.14 to 12.32 G instructions (+1.5 %);
- a «whole» product is not filtered; its C differs from today's only as the kernel itself differs (the filter's own methods).

998 KB and not 881 KB of the hand measure: the thunk table stays whole. Over 226 the same cut will show more (speed's finding: the interpreter calls 17 methods of the walk).

## Over 226 (d52cb02c7), for 227: `reach-cut/apply.py KERNELFOLDER/kernel`, then `../switches/apply.py KERNELFOLDER`

Both lay without a change. Generations equal; 151 rows of 151 on the cut tool (every row of 226 whose program says `sys.fromLmx` or `sys.toLmx`, and 22 of other kinds): own 82, whole 61, own not PASS 0. The whole table was not run here with the cut.
The empty program (clang -O1, stripped): **1495 KB with the cut against 2041 KB without** (C 5.20 MB against 6.98 MB); over 225 it was 998 KB. The difference is what the interpreter now calls of the walk. Translating it: 13.02 against 12.81 G instructions (+1.7 %).
