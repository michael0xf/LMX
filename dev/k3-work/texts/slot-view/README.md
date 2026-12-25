# A view of the slots of a Structure in the interpreter (25 December 2026, over 206, c9e72137e)

`slots :@[]@ @S` (LMX_semantics 12.1.5, 14.1.1) was refused, «a place of this TYPE is not interpreted yet»: `@[]@` took an Array of addresses alone.

`apply.py KERNELFOLDER`, interpreter.lm2, three places: `@[]@` takes the address of a Structure; its elements are the slots; an index outside is the failure `interpreter`, as of any Array.

Test interpreter_slot_view, eight cases.

NOT HERE, and nothing of it is written: what a path of the source, `S\a`, leads to after `slots[0] := @(S\b)`. The author's three sentences of today (the name is the record's; a written path stays bound to its slot; there is a frame and there is a graph, and toLmx saves the graph) make the binding a matter of the graph, for the compiled program, the interpreter and toLmx at once: fable_pc's page is awaited. view_slots stays open till then: the compiled program answers 2 for S\a, in a method called after the store too, and the interpreter refuses, for it looks the step up by the name of the record.

PROOF: none of its own yet.
