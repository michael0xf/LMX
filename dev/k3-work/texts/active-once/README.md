# The direct calls behind an owner's active frame are read once (mac-opus, 26 December 2026)

A regression of kernel 224, found by opus: `state_owner_group_to_int_active\reached` gathered everything that an owner reaches, by the names in every body, anew at each question. Over the released 224 (a705e6c4e); touches `layout.lm2` and `walk.lm2`.

Now the calls of a group are read once, and the closure of an owner is gathered once, over the groups already read; an answer is a look through the kept list. `state_owner_to_int_hidden\passed` takes the same kept calls. No answer changes: the graph stands still while a unit is written.

Translation alone, user seconds, macOS M1, second generations built by one compiler (clang -O1), the machine busy:

| Program | 223 | 224 | mended |
| --- | --- | --- | --- |
| services, `tools/astra_mcp/native` | 5.5 | more than 49, stopped | 7.3 |
| Commander | 12.8 | not measured | 15.2 |

What is left above 223 is the first reading of the calls, which 223 did not do at all for this question.
