# coder, part one: what goes to main now (20 December 2026)

The first part of my folder apart, for this once (the lead, 12:35: «Put the first part into a folder of its own for this once,
dev/k3-work/coder/part1/kernel-3/…, or send me the hash of a share that holds only it»). The `BASE` is my folder's:
23be43bbb5069f8ebc65eb9ba5e601910a4124a5. Main's `lmx-dev/kernel-3`, `lmx-dev/bootstrap`, `tools/lmx_dev` and `tools/k3_work.sh` are
the same at that commit and at main of 12:40 (954f0dd62): the merge starts from there.

A run: `sh tools/k3_work.sh run coder/part1 /tmp/k3-work-part1 --wsl`, then in the VM
`sh /tmp/k3-work-part1/tools/lmx_dev/generations_wsl.sh /tmp/k3-work-part1`.

| the file | what it changes against main | state |
| --- | --- | --- |
| `kernel-3/kernel/l1_graph.lm2` | ONE method reads a text for the translator: the Reader, then the Builder (`L1Graph\arena_bytes_count_refusal\read`). Where the reader refuses the text, its document is left open for the caller, which tells the place and closes it; `L1Graph\arena_bytes_count\read` is the same reading with the refusal not kept | the five light checks; generations equal on a tree with it (eac81b92…1127, with the tool's check that has left) |
| `kernel-3/kernel/tool.lm2` | the recipe and the sources read by the one method — until 20 December 10:35 the Reader alone gave its tree to the walk, and it differed from every other tree of the same text. `LMX_TOOL_KEEP_UNIT` is gone. The tool carries no check of its own, reads no environment variable and writes one file, the C | the five light checks; its run of the generations: see the README of my folder |
| `kernel-3/kernel/unit.lm2` | the seam, 29 lines: U4 (no start out of the environment on the operator's route) and U2 (a diagnostic that cannot be made is «could not work») | the five light checks |
| `tools/lmx_dev/generations_wsl.sh` | the commit of a small checkout read from its file `.k3-work`; `LMX_GENERATIONS_BOUND` (1800 s); the texts of the program compared where the tool writes `lmx.lmx`; the switch of the tool's check is gone with the check | — |
| `tools/lmx_dev/natives_by_tool_wsl.sh` | the driver of proof 5, new on main; a native's run is measured (its time with the start in it, its memory); the step of a changed byte is gone: the start reads no hash (the author, 12:05) | — |
| `tools/lmx_dev/USAGE.md` | the generation section: three switches, a small checkout without git; the anchor `docs-mcp-check` stands over its own heading again (my section had come between the two at 08:39) | check-docs-edit: see below |
| `tools/k3_work.sh` | an agent may be named with a folder of its own (`coder/part1`): only that folder's files are laid over, the `BASE` is the agent's | the checkout of these checks was made by it |

NOT HERE, by the lead's word (12:35–12:45): `alike` and `digest`, the check of the tool (`LMX_TOOL_CHECK_TEXT`) and `LMX_TOOL_KEEP_UNIT`
— the proof that fromLmx(toLmx(root)) = root is a test, it lives in tests/ and is called by its own program; the second file `lmx.lmx`
and `text_name`; `kernel/stub.lm2` with the start by `sys.fromLmx`; the two probes. All of it is at the top level of my folder, as WIP
of the Printer piece, which comes next: `sys.toLmx` writes the base grammar.

FOR THE MERGE WITH SONNET'S CHAIN. His folder holds `kernel-3/kernel/unit.lm2` too (his `BASE` is f7a2a6595). `sonnet+coder/part1` in
one tree would lay my unit.lm2 over his: that is no merge. The three-way of that one file is the lead's.
