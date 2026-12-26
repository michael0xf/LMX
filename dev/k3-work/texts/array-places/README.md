# array-places: an Array that is a field of a Structure (mac-opus / texts, begun 26 December 2026; for 222, over 221 when it is on main)

By Opus's order: Array places behind a pointer. What was found before any code, by plain kernel 220 (700447ced0), macOS; the programs are in found/:

| program | asks | 220 answers |
|---|---|---|
| yb1, yb3 | a method of an inner group reads (writes) `xs :[3]int` of its owner, called directly | 11, «the native rows and thunks of the unit are not written»: no word of the cause |
| yc1 | `p\xs[1]`, p :@Box | C that does not build: `p->xs` |
| yc3, yc4 | `(p\xs)[1]`, `(Box\xs)[1]` | C that does not build |
| ya5 | `Box\xs[1]` | refused by words, «this kind of path step is not written yet» |

So it is not of view-methods: the direct call has the same gap, and it comes first.
Cause of the first, as far as seen: the printer of a C signature (`L1EmitDecl\signature_text`) answers nothing for the group, and the thunks stop there (`arena_module_to_int\listed`). I take it to be the hidden formal of the Array, `lm_xs :@[3]int`; the text of the unit was not looked at yet.
Order: (1) words instead of C that does not build; (2) the hidden formal of an Array and the call's own copy of it (LMX_semantics 17.2: the call owns the place, the graph is not written); (3) `S\xs[i]` and `(S\xs)[i]` as reads of the graph; (4) both behind a pointer.
