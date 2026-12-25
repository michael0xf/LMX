# Section 7.7, form 3: the declared place in the receiver's CODE namespace (half a page before code; examples, 25 December 2026)

**What the book asks** (LMX_semantics 7.7, :1262): when the receiver executes a supplied declaration `item :int expression`, the declared place joins the receiver's root CODE namespace; the receiver and the associated body read and write that one place. Programs `astra-web/books/s1242/05a` (`step()`, then `return: item`), `06a` and the iterator of 7.7.1. Neither road does it today.

**The author's rule of the frame holds in both ways below:** whatever is found by name is found in the frame or in the graph; there is no third place. So the place is a slot of the receiver's frame. The difficulty is only that the receiver's text names `item` while its TYPE, and which input declares it, come with the actual.

**Way A: a variant of the receiver for each shape of actual.** The names a receiver reads and does not declare are known from its text. A call site knows the declaration it hands over, so it knows the TYPE each such name gets. The receiver is written once for each distinct tuple «name → TYPE, and the input that declares it», as a method with an automatic TYPE is written once for each TYPE (`lmw_int_…`). In a variant `item` is an ordinary local of the frame; executing the input writes it; the body is handed its address.
- Cost for a method called from many places: one copy of its code per distinct tuple, not per call site; in the book's examples one copy. Run time: none, every read is a local.
- Does not reach: a call through a reference with a signature (the caller's actual is not seen by the receiver at translation). That form (form 4) would be refused where the receiver reads such a name.

**Way B: one receiver, the place found by name at run time.** Executing the declaration adds a named place to the receiver's frame; a read of an undeclared name searches the frame's named places.
- Cost for a method called from many places: no copies; every read and write of such a name is a search by name, and its TYPE is known only then, so the value carries its TYPE and each use converts at run time. L2's static TYPE of an expression is lost there.
- Reaches a call through a reference too.

**The interpreter** resolves names in its frame at run time, so it takes Way B naturally: the declared name is added to the receiver's frame when the input is executed. The answers of the two roads are the same in both ways.

**Proposal: Way A for the translator**, keyed by the tuple above, and form 4 refused for a receiver that reads such a name until a signature states the name and its TYPE. It keeps every read static and costs code only where TYPEs differ. **fable_pc rules.**

## Ruling (fable_pc, 25 December 2026): A for the translator, B for the interpreter

The reason is not cost: compiled L2 «performs no runtime name lookup» (:1540), so B does not exist for native code; the interpreter has it by the same book.

**A in one sentence:** in a variant of the receiver, executing the input that carries a declaration stands as that declaration written at that place. Every question about the name is then the ordinary question of a CODE local, already answered (text order :905, shadowing, two places of one level and `(i)name` when an input bears the name too :903, a second execution updates the same place :902). Nothing new is invented.

**The judge:** for every program a twin with the declaration itself written where `step()` stood; variant and twin answer alike on both roads. Where the roads differ on the twin itself (a read before the declaration in the text, executed after it in a loop), record «rule, expected, observed» and give it to opus.

Conditions:
1. The place is in the receiver's frame, one per activation (a receiver that calls itself and executes the input in each activation has separate places).
2. Variant key «name → TYPE and the input that declares it»; names and marks of variants as the automatic TYPE has them (`lmw_`), no second scheme.
3. A call that hands a declaration of another name while the receiver reads `item`: refused at translation, the words naming the CALL the variant came from.
4. Not written yet (15, by name), not forbidden: a call through a reference with a signature, and `step := @S`, where the receiver reads such a name. The words promise no «until a signature states it».
5. A receiver that does not read the name itself (`cycles\iterate`) follows the same rule: the place is in its frame, its address goes to the declaration piece and the body. If the iterator of 7.7.1 keeps `item` in the caller's frame today, say so; it is mended by the same step.

Rows: 05a, 06a, the iterator of 7.7.1 with its table of attempts, the twins, the recursion of condition 1, the refusal of condition 3.
