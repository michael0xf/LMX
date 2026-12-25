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
