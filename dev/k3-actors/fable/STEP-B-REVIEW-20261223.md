# Step B as fifth left it: one graph in a process? (fable_pc, 23 December 2026)

Asked by Opus before publishing. Read, nothing run: `dev/k3-work/fifth/kernel-3/kernel/` at c26f9c8a4 — `stub.lm2`
whole, `unit.lm2` 199-258 and its greps, `tool.lm2` greps and 589-600, `recipe.lm2`, the head and the writer of
`graph_tool.lm2`; `tools/build_from_seed.sh` in the same folder.

## Verdict

**Yes: one graph from `open` to `finish`, for a program and for the kernel alike; nothing chosen, nothing built twice at
the start; the tool is general by the builder's measure.** Three remarks and one finding below; none of them is a
second graph.

## What I read

- `main` (unit.lm2:233-258): `arena := Stub open()`; `lm0_graph := Stub load(arena, argc, argv)`;
  `thread := Stub begin(arena, lm0_graph, argc, argv)`; `R0(thread)`; `Stub finish`. The pointer `main` hands to the
  methods and the root of the Thread are the same Structure (stub.lm2:154, `Message\arena_graph\thread(arena root)`).
  Before step A they were two.
- `load` (stub.lm2:101-117) reads the text beside the binary by the Reader and the Builder, once, before R0. No road
  by commands, no second road for the kernel: the kernel is a product of the same unit.
- Gone: `graph_part.lm2`, `imprint.lm2`, `carried.lm2`; the field `imprint` of the recipe (no match in `recipe.lm2`);
  the stand-in, the graft and the notes of reads in the unit (no match); every call of `GraphTool` in `tool.lm2`.
- The graph tool: the head says its one promise and the measure (`graph_tool.lm2` 3-14); the census mode is gone (no
  `counts`, no census in the file); the writer is `arena_structure_name_bound_out_refused\write`. Its nine refusals
  are stops on a graph no text produces (fifth, by reading the builder). Its proof is the row `graph_copy_bytes`.
- The seed: `lmx.c` and `lmx.lmx`, the text copied beside the built binary (`build_from_seed.sh` 42, 83-99).

## The finding: «beside the binary» is found by `argv[0]`

`load` takes the name the binary was started by (stub.lm2:111-117) and changes its ending to `.lmx` (:49-67). A binary
found by PATH is started as `lmx`; its text is then sought in the current folder, not beside the binary. Until today
only products read a text, and they are started by a path. From step B the KERNEL reads one at every run: by every
script, by the lmx-dev service, on the Mac. Either each of them is checked to start it by a path, or the stub asks
the platform where the binary is (one method of `Platform`, a branch per target). D, mine: the second, because the
rule's own words are «beside the binary» and `argv[0]` is not its place. It need not hold step B: check the callers
now, the method after.

## Remarks

1. **The copier leans on the tool's module.** `GraphTool\table_address\find` and `put` are called by
   `graph_transfer.lm2` :167, :320, :324, and after step B that is the kernel's only use of `GraphTool`. The author,
   today: «не использовать эту тулзу в остальных общих случаях». It is a table of addresses, not the tool; two modules
   ask it, so it stands in a module of its own. A small move, its own commit; then nothing reaches `GraphTool` but its
   tests.
2. **Two graphs in the TOOL's process, of two kinds.** Its own (the root of its Thread, from `lmx.lmx`) and the graph
   of the sources it translates, which is an ordinary value (html/LMX_semantics.en.md:2845). Lawful. It does mean the
   kernel is read and built twice when a program is translated: the tool's own text, then the hundred files. That is
   time, and it goes when the program is raised into the tool's own graph (the second step of «translated once»).
3. **The cost taken on:** the kernel reads 2.9 MB at every start, about a second by helper's measure of a product.
   Mended by the builder's and the walk's steps, or by the commands when their class translates.

## What the proof does not yet show

`graph_copy_bytes` is a small text. A graph of the kernel's size was written by the tool without a refusal (fifth, by
run) but never built: its class does not translate. Until it does, «the tool repeats the kernel's graph» is unproved.
