# A reference to a method in a graph place (sonnet's page, 23 December; for fable_pc, on §20 of WALK-NOTES-20261222)

Nothing written yet. Base: main `e5fce457d`.

## The rule I write by (your D, Opus's answer)

A value whose TYPE is a pointer to a callable of LMX is the NODE's address, in a frame as in the graph. A compiled call through
it is the dynamic call: the native descriptor of the node (`html/LMX_semantics.en.md:2232`, `:3384`), the entry, `parent(node)`.
A direct C call where the target is known stays, as an optimisation. C addresses live in the descriptors and at C's own TYPEs.

One sentence to read with you: `:869` says «Two pointers holding the same C address use the same parent». Under D it is true of
the descriptor's address, not of the pointer's value. If the author's «pointer variable» there holds a C address, D does not hold.

## Today

- A signature alias `S :: @Shape` is printed as a C function-pointer typedef; `@(path to a method)` is the C address.
- A table that is not `immutable` keeps `first :@Op @(M\add_one)` as a kept declaration; a read by a path is refused 15
  (case `method_table_by_path`). Under `immutable` the declaration's own words are written (the C address).
- The graph at run is built from the program's text; no C address is in it, and under D none has to be.
- The relation node -> native body exists for Thread graphs only: `Calls\arena_graph_body\put` (kernel/calls.lm2:24).

## The kernel, counted (`kernel/*.lm2`)

Signature aliases, 9: `Callback Entry`, `Calls Body, Host`, `Post OwnedMatch`, `ProcessDeadline Entry`,
`RunningWork Call, Bridge`, `Thread Enter`, `ThreadMail ReceiveAdmit`. Each is `@(Module\group)` of an LMX group.

Places that take a method's address, 8:

| kind | n | where |
|---|---|---|
| handed to C itself (`pthread_create`) | 1 | platform.lm2:454 |
| a native body for a graph (`Calls\arena_graph_body\put`) | 3 | deliver.lm2:237, interpreter.lm2:914, parser_service.lm2:42 |
| kept at an alias TYPE and called natively, or handed to a native start | 4 | process_deadline.lm2:30, running_work.lm2:102, running_lane.lm2:44, thread.lm2:644 |

Calls through an alias TYPE read back from kernel records: callback.lm2 (two), calls.lm2:62 (`body`), running_work.lm2:120, and
the `Host`, `OwnedMatch`, `ReceiveAdmit` formals.

## Your point 4: by which TYPE the walk tells the two

The alias form cannot tell: every kernel alias names an LMX group, as a program's alias does. So the TYPE of the PLACE has to
say it, and there are two ways:

- **(i)** An alias `S :: @Shape` is an LMX callable: its value is the node. A place that keeps or hands a C address says C's
  TYPE, written as a C function TYPE (`fnptr:` of the foreign declarations). Price: the 9 kernel aliases are read through
  one by one; the 8 takes above become `sys.native(@M)` (the explicit query node -> entry) or keep a C TYPE; every
  dynamic call of the kernel pays the descriptor lookup.
- **(ii)** The same alias, and the representation follows the module's `immutable` mark: an `immutable` kernel cannot
  change which body a name has, so there the C address is the optimisation of D's point 2 everywhere, and no kernel line
  moves; a place that is not `immutable` holds the node. Price: two representations of one TYPE meet where a value passes
  from a mutable table into the kernel, and the walk has to convert there (node -> entry, explicit).

I lean to (i): one TYPE, one representation, as your point 2 says, and the conversion is written in the source where it
happens. (ii) puts a second representation behind a mark the reader of a signature does not see.

## Order of writing, after your word

1. The record: a kept `@(method)` declaration of a place that is not `immutable` gets `{@Op node}` when the graph is built.
2. The call through a node value: descriptor, entry, `parent(node)`; the generated table of node and body is filled by the
   translator for the methods whose reference is taken, the same relation as `Calls\arena_graph_body`.
3. The kernel's places, by the way you choose. `method_table_by_path` turns to expected 0.
