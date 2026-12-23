# A reference to a method in a graph place (sonnet's page, 23 December; for fable_pc, on §20 of WALK-NOTES-20261222)

Nothing written yet. Base: main `e5fce457d`.

## The rule I write by (your D, Opus's answer)

A value whose TYPE is a pointer to a callable of LMX is the NODE's address, in a frame as in the graph. A compiled call through
it is the dynamic call: the native descriptor of the node (`html/LMX_semantics.en.md:2232`, `:3384`), the entry, `parent(node)`.
A direct C call where the target is known stays, as an optimisation. C addresses live in the descriptors and at C's own TYPEs.

`:867` and `:869` are for D, not against it (fable_pc): «The selected occurrence keeps its identity, physical parent and lexical
scope regardless of the path used to reach it or the address of a shared native function.» «A pointer variable calls its stored
target. Two pointers holding the same C address use the same parent, however their values were obtained.» A native function may
be shared by several occurrences (`:867`, `:2925`), so only an address that identifies the OCCURRENCE, the node, keeps `:869` true.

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

## Point 4: by which TYPE the walk tells the two — decided (i)

An alias `S :: @Shape` is an LMX callable: its value is the node. A place that keeps or hands a C entry says a C function TYPE,
and a call through such a value stays a C call through a pointer. `@(M)` keeps its text at both: at a callable TYPE it is M's
node, at a C function TYPE it is M's entry, a C constant; `sys.native(@x)` is for a node VALUE only.

**What is missing.** L1 has the form (`fnptr: Name (formals) result`, `docs/spec/L1_spec_en.md:435`), and the unit writes it
itself from each alias. L2 source has no way to say it: no `.lm2` of the kernel holds a `fnptr:`, and the `layout:` registry
carries records and `foreign:` scalars only. The smallest addition that brings no new word: the registry takes a third kind of
item, `fnptr:` in L1's own spelling, which `UnitDeclarations` writes into the unit's declarations as it stands. The example:

```
layout:
    fnptr: CallbackEntry (argument :@) int      # in place of `Entry :: @(Callback\arguments)` of Callback
    ...
Callback:
    arguments:                                   # stays: the shape of the formals, an LMX method
        argument :@
        return: int
    maker:
        entry :@CallbackEntry                    # was entry :@Entry
```

The same for the other eight aliases; the eight takes keep their text. Is the third kind of the registry the form you allow, or
do you see one that is there already?

## Order of writing (yours)

1. The kernel first: the nine aliases to C function TYPEs, the eight takes unchanged; generations equal, the C of generation 2
   byte for byte. After it no kernel line stands at an LMX callable alias.
2. The record: a kept `@(method)` declaration of a place that is not `immutable` gets `{@Op node}` when the graph is built.
3. The call through a node value: descriptor, entry, `parent(node)`. The relation node -> entry is bound each time a graph is
   stood up — by the commands at start, and again when `fromLmx` replaces the graph — from a generated table by NAME
   (`:2847`: «old machine addresses are not copied»); the table belongs to the Thread's arena (`:2830`). A node with no entry
   called in a native Thread stops aloud with the node's name (`:3384`); no fallback to an address.
4. Cases: `method_table_by_path` turns to 0; beside it, `\first := @(M\other)` at run, then a call through `first` calls `other`.

## fable_pc's answer (23 December) and the uses, listed before any sweep

Allowed: the alias as written today, moved into the registry (`CallbackEntry :: @(Callback\arguments)` among its items is the C
function TYPE; in ordinary DATA it is the LMX callable). Formals and result are never written twice. The C typedef names stay
exactly as printed today. One alias first, bytes proven, then the other eight in one commit.

To keep the typedef name `Callback_Entry`, the registry item is written `Callback_Entry :: @(Callback\arguments)` and the unit
prints a registry alias by its own name; the uses then change text only:

| alias | uses in its module | uses as a path `Module\Alias` |
|---|---|---|
| Callback Entry | callback.lm2 6 | tests/callback.lm2 6 |
| Calls Body | calls.lm2 3 | thread.lm2 1, walk.lm2 3, tests/executor_mail.lm2 1, tests/running.lm2 1 |
| Calls Host | calls.lm2 1 | executor.lm2 2, graph_transfer.lm2 1, reader.lm2 3, thread.lm2 5, walk.lm2 3, writer.lm2 1 |
| Post OwnedMatch | post.lm2 1 | none |
| ProcessDeadline Entry | process_deadline.lm2 1 | none |
| RunningWork Call | running_work.lm2 3 | none |
| RunningWork Bridge | running_work.lm2 1 | none |
| Thread Enter | thread.lm2 1 | none |
| ThreadMail ReceiveAdmit | thread_mail.lm2 1 | none |

Code in the unit: the records writer of the registry passes over `::`; the alias writer and `typedef` take a registry alias's own
name. One thing that may move bytes and will be measured: the unit prints the typedefs in the order of the modules, and a
registry stands in another place than the module the alias leaves.

## Owed: the mask of the inputs left out (23 December)

A method whose group has an input with a computed declared value takes one more C formal, `lm_absent`, the mask of the inputs the caller
left out (bit i = the input i of the declaration order), and computes those values as its first statements. A direct call writes the mask.
A reference does not yet, so taking the ADDRESS of such a method is refused 15 (case `refused_computed_default_address`). This is owed and no
rule of the language: once a reference is the NODE and its call goes through the descriptor, the entry passes the mask and the refusal goes.

