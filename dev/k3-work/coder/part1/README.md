# coder, part one: what goes to main now (20 December 2026)

The first part of my folder apart, for this once (the lead, 12:35: «Put the first part into a folder of its own for this once,
dev/k3-work/coder/part1/kernel-3/…, or send me the hash of a share that holds only it»). The `BASE` is my folder's:
23be43bbb5069f8ebc65eb9ba5e601910a4124a5. Main's `lmx-dev/kernel-3`, `lmx-dev/bootstrap`, `tools/lmx_dev` and `tools/k3_work.sh` are
the same at that commit and at main of 12:40 (954f0dd62): the merge starts from there.

A run: `sh tools/k3_work.sh run coder/part1 /tmp/k3-work-part1 --wsl`, then in the VM
`sh /tmp/k3-work-part1/tools/lmx_dev/generations_wsl.sh /tmp/k3-work-part1`.

| the file | what it changes against main | state |
| --- | --- | --- |
| `kernel-3/kernel/l1_graph.lm2` | ONE method reads a text for the translator: the Reader, then the Builder (`L1Graph\arena_bytes_count_refusal\read`). Where the reader refuses the text, its document is left open for the caller, which tells the place and closes it; `L1Graph\arena_bytes_count\read` is the same reading with the refusal not kept | the five light checks; GENERATIONS EQUAL on part one alone (below) |
| `kernel-3/kernel/tool.lm2` | the recipe and the sources read by the one method. `LMX_TOOL_KEEP_UNIT` is gone. The tool carries no check of its own, reads no environment variable and writes one file, the C. (Until 20 December 10:35 the Reader alone gave its tree to the walk, and it differed from every other tree of the same text.) | the five light checks; GENERATIONS EQUAL on part one alone (below) and on the lead's joined tree with Sonnet's chain (the lead, 13:12) |
| `kernel-3/kernel/unit.lm2` | the seam, 29 lines: U4 (no start out of the environment on the operator's route) and U2 (a diagnostic that cannot be made is «could not work») | the five light checks |
| `tools/lmx_dev/generations_wsl.sh` | the commit of a small checkout read from its file `.k3-work`; `LMX_GENERATIONS_BOUND` (1800 s); the texts of the program compared where the tool writes `lmx.lmx`; the switch of the tool's check is gone with the check | — |
| `tools/lmx_dev/natives_by_tool_wsl.sh` | the driver of proof 5, new on main; a native's run is measured (its time with the start in it, its memory); the step of a changed byte is gone: the start reads no hash (the author, 12:05) | — |
| `tools/lmx_dev/USAGE.md` | the generation section: three switches, a small checkout without git; the anchor `docs-mcp-check` stands over its own heading again (my section had come between the two at 08:39) | check-docs-edit: every check passed (below) |
| `tools/k3_work.sh` | an agent may be named with a folder of its own (`coder/part1`): only that folder's files are laid over, the `BASE` is the agent's | the checkout of these checks was made by it |

NOT HERE, by the lead's word (12:35–12:45): `alike` and `digest`, the check of the tool (`LMX_TOOL_CHECK_TEXT`) and `LMX_TOOL_KEEP_UNIT`
— the proof that fromLmx(toLmx(root)) = root is a test, it lives in tests/ and is called by its own program; the second file `lmx.lmx`
and `text_name`; `kernel/stub.lm2` with the start by `sys.fromLmx`; the two probes. All of it is at the top level of my folder, as WIP
of the Printer piece, which comes next: `sys.toLmx` writes the base grammar.

FOR THE MERGE WITH SONNET'S CHAIN. His folder holds `kernel-3/kernel/unit.lm2` too (his `BASE` is f7a2a6595). `sonnet+coder/part1` in
one tree would lay my unit.lm2 over his: that is no merge. The three-way of that one file is the lead's.

THE RUN OF PART ONE ALONE (BASE 23be43bbb + part1/; /tmp/k3-work-part1; begun 12:51): **GENERATIONS EQUAL at 13:04.** Generation 1
translated by the bootstrap (182.43 s, 601 MiB) and built by TinyCC (0 warnings); generation 1 on the sources (539.94 s, 201 MiB, under
three other runs); generation 2 built; generation 2 on the sources (67.86 s, 126 MiB). The C of generations 2 and 3: 32,147 lines,
1,850,200 bytes, sha256 01849523…e8ddce3; the binaries sha256 af63e1e4…3a0f26a; `verdict_texts=NONE WRITTEN` (this tool writes no text
of the program beside the C). The step «again» was stopped at 13:10 by the lead's word (the joined tree is EQUAL too); the folder of the
run is gone; the tool of generation 2 is kept at /tmp/k3-coder-tools/lmx-gen2-part1 for the fast loop of the Printer piece.

check-docs-edit on this folder's `tools/lmx_dev/USAGE.md` (13:05, 212 s): every check passed — check_docs, build_semantics,
verify_documentation, render-semantics, render-grammar, the manifest (2,362 entries, 0 stale), the catalogue, the bytes (1 file, 0
findings). The whole answer is «indeterminate, stale» only because the revision of the shared checkout changed while the check ran.

The comments of the two sources carry no history (the lead, 13:12): a comment says what the code does now.
