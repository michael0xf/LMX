# reg (speed, 25 December, for 207): the walk at a Thread's registration

Over main 50bf6699d (`on-50bf6699d.patch`: reparent.lm2, arena.lm2, layout.lm2; the files here are main's with it),
the case `tests/registration_walk.lm2` and its row `ACCEPTANCE-ROW.tsv`.

1. `Reparent` scan does not follow a `parent` that is the root record of the record's own arena: «the arena's own, no
   lexical parent» (fable_pc; dev/k3-work/finder/parent-readers/READERS.md: the kernel's convention, 33 makers, leaned on
   by the copier, the collection and the graph tool, so the header stays).
2. The walk's lists keep their members in a table by address in its scratch arena, not by a search of the list (which
   is quadratic: a whole program did not end).

The case: red without the change (exit 4: a child Thread with one named field was refused), green with it; a child
holding a value of its parent's arena is still refused to a Thread whose chain lacks that arena. Generations equal, 108
cases of threads, mail, checks and ownership pass.

Measured on the program of `test_in_data` (scratch, join206; its root in the new Thread's graph before registration):
answer ok, 788 681 items, 3.8 and 4.6 s (loaded); before: owner_refused after 6 375 314 items. mac's order
«register, then fill» stays until share 3.

Seen on the way, not changed: the walk finds a value's arena only in the chain of the record's arena and of the new
parent; a reference into an arena outside both is answered ok (15.7.2 speaks of the owners a Message uses; whether such
a reference can arise is not looked into).
