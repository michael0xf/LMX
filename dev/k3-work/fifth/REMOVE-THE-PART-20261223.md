# Taking the part of the graph out: the list (fifth, 23 December; lines of main 85ed3443f; nothing cut yet)

The author, 23 December: one clean graph in memory, no shadow or start parts (Opus's order). Paths under `lmx-dev/kernel-3/`.

## Two facts that set the order

- **Every product carries the part today**, not only the `imprint:` cases: the tool refuses sources without the module `Imprint` (exit 14), and `main` holds the pointer to
  the BUILT PART and hands it to every method that reads the graph, while the Thread's root is the graph read from the text. Two graphs in every program.
- **The kernel's own binary starts by the same mechanism** (its `recipe.lm2` names `imprint:`), and `seed/linux/lmx.c` alone is what git tracks: its text is not beside it.

## Step A — programs (can be done now)

| file | what |
| --- | --- |
| `kernel/unit.lm2` 254-262 | `main` takes the graph from the text read by the stub (`lm0_graph` = the root), and hands that on |
| `kernel/stub.lm2` 36-61, 221-240 | a method that reads the text and answers the root; no start by commands then by text for a program |
| `kernel/tool.lm2` 684-694 | the stand-in is named to the operator only where the recipe has `imprint` (the kernel's) |
| `tools/lmx_dev/acceptance_cases.tsv` 242-249, 261 | the 9 `_imprint` rows go |
| `acceptance_by_tool_wsl.sh` 99-107, `prepare_case.sh` 4-5, 13, 36 | the column word `imprint:` |

## Step B — the mechanism (waits for fable_pc's page on the kernel's own start)

| file | what goes |
| --- | --- |
| `kernel/graph_part.lm2` (655), `kernel/imprint.lm2` (12), `kernel/carried.lm2` (9) | whole files |
| `tests/graph_part.lm2` (207), `tests/graph_part_cases.lm2` (242), row 69 `graph_part` | whole |
| `kernel/unit.lm2` | the stand-in: 84-87, 214-252 (the `Imprint` entry), 319-384 (`graft` and the method it finds by), 590-658 (the waiting list), 732-735; the records of reads: 36-42, 127-141 |
| `kernel/tool.lm2` | 35-36 (exit 14), 511-528 (`stand_in`), 531-560 (its argument), 565-620 (`arena_root_reads_out`), 628-683 (`imprint`, `Carried`), and the replacing of one source file: 139-146, 216-220, 407-425 |
| `kernel/walk.lm2` 4062-4080, 60-65; `kernel/translator.lm2` 92, 358, 385-392 | the noting of the PATHS of reads. `reads_graph` (4081-4092: which methods take the pointer) STAYS |
| `kernel/layout.lm2` | `GraphPartState` 429-454; the walk's `reads`, `read_count`, `read_room` (824); `SysCompileFields reads` (356) |
| `kernel/recipe.lm2` 43-55 | the field `imprint` |
| `kernel/splice.lm2` 156-162 | the exception for `Carried` (Opus's file) |
| comments | `graph_transfer.lm2` 7-10, 40; `layout_src.sh` 25 (the group list); `form_gate_wsl.sh` 61, `generations_wsl.sh` 113, `syntax_build_wsl.sh` 40, `build_from_seed.sh` 3 |
| docs, both editions | `docs/spec/kernel-implementation` :159 / ru :148 (the part), :1112 / ru :1044 (`sys.compile` answers `reads`); `docs/spec/CORE.md:196` (the field) |

Stays: `graph_tool.lm2`, the one copier with `referred`, the graph pointer in `main` and its handing on (`reads_graph`), one compile.

## The question for the kernel (fable_pc)

The kernel's imprint as the WHOLE graph was measured this morning: 325,628 cells, a class of 15 MB, its translation not done in 600 s. **D:** the kernel starts as any
program does, from its text by the parser, and the seed is two tracked files, `lmx.c` and its `lmx.lmx`; then step B needs no generated class at all. If the class must
stay for the kernel, the tool that writes it has to become far smaller or the translator far faster first.

## Added to step B (fable_pc, 23 December, after `graph_copy_bytes` passed)

- `kernel/graph_tool.lm2`: the `counts` mode (a class written with refused cells missing) goes: a refusal stops the tool.
- At the head of `graph_tool.lm2`, one line: no refusal is one a graph read from a text can produce, so a new kind of cell the builder learns to make needs its command.
- When the class of the kernel's whole graph translates, `graph_copy_bytes`' two builds take the kernel's text as their source: that run is the proof of the imprint.

## Step B written (09:30, UNRUN)

**Delete in the merge** (my folder holds changed files only, so these are named here):

- `lmx-dev/kernel-3/kernel/graph_part.lm2`, `kernel/imprint.lm2`, `kernel/carried.lm2`
- `lmx-dev/kernel-3/tests/graph_part.lm2`, `tests/graph_part_cases.lm2`

Changed, in the folder: kernel `unit`, `tool` (on 8bfd70b30; to be laid again on coder's merge), `walk`, `translator`, `layout`, `recipe`, `stub`, `splice`, `graph_tool`;
`recipe.lm2` of the kernel; tests `graph_tool`, `graph_copy_make`; `build_from_seed.sh`, `layout_src.sh`, `generations_wsl.sh`, `form_gate_wsl.sh`, `syntax_build_wsl.sh`,
the table (row `graph_part` out, `graph_copy_bytes` in); `docs/spec/CORE.md`, `kernel-implementation` both editions, `seed/README.md`.

The seed's second file, `seed/linux/lmx.lmx`, comes from step B's own self-build, beside its `lmx.c`.

**PASSED (09:42), on 8bfd70b30:** generations from the standing tool equal (product 1 = product 2 = product 3); 19 cases by the second product (`graph_tool_types` after
a third caller of the writer was renamed); `build_from_seed.sh` on a seed of `lmx.c` (2,655,426 bytes), `lmx.lmx` (2,883,029 bytes) and `lmx.build` reproduces
itself. The tool's peak went from 187 to 247 MiB with the text read at its start. **Then laid on 95a739610** (`walk.lm2` changed there, in other lines): not rerun.

**What of the 247 MiB stays after the start** (by reading, not measured): the file's text and the reader's document are freed (`Stub program_to_ref_lmx`,
`L1Graph`); the graph stays in the program's arena with its name rows, spellings and their indexes, and so does whatever the Builder allocated there and no longer uses,
since the stub's Thread runs no turn and is never collected.


- After join128: `argc` and `argv` of `Stub load` leave with a later seed (the standing tool writes the call, so the change needs a seed that already writes the new one).
