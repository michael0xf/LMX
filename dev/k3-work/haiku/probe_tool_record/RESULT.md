# Probe of a declared Structure with a place written by a method (haiku, 23 December 2026, for fifth; the probe asked by Opus, slice 3)

The question: can a Structure `build:` with one place (`stage :int 0`) be declared, can a method write its place (`Module\build\stage := 1`)
and another method read it back, and what the translator says in each form. Expected value: 1.

Every program here is prepared as the Linux acceptance prepares a case (`tools/lmx_dev/prepare_case.sh` of main), translated by the
generation-3 tool of the j156 run (`generations/b/3/lmx`), built by the pinned TinyCC with the acceptance's flags, and run. The exit of the
program is the value it returns. Kernel probe 2 used a scratch copy of main's kernel (`git archive HEAD lmx-dev/kernel-3`, not committed).

## Part 1: a program (no kernel change)

| file | form | result | value |
|---|---|---|---|
| `probe_record_module.lm2` | module `ProbeRecordModule` not under `immutable:`; `build:` declared inside it | translated, built, run: exit 1 | 1 (expected 1) |
| `probe_record_mixed.lm2` | `ProbeRecordBuild:` (block of its own, outside `immutable:`, holds `build:` with `stage`); module `ProbeRecordMixed` under `immutable:` writes `ProbeRecordBuild\build\stage` | translated, built, run: exit 1 | 1 (expected 1) |
| `probe_record_immutable.lm2` | the whole module, `build:` included, under `immutable:` | REFUSED, exit 11, first line: `the place is immutable: nothing writes it (LMX_semantics :1548) stage` | - |

Notes on the form. The variant with the same module name declared twice (outside and inside `immutable:`) was refused at first by the
translator with `the name is declared more than once at this level` (exit 11); a module has one name, so the variant with a block of its
own is the form that can be asked. My first version of probe 1 was refused for a form error of mine (the module lacked its `return: int`
line, which describes the result of its methods); it is corrected in the file.

## Part 2: the kernel (a scratch copy of main's `lmx-dev/kernel-3`, `kernel/tool.lm2`, module `Tool`)

The launch method of the tool (`arena_launch`, `run:`) gets six lines at its start: the write of the place to 1, the read back, and
a printed line. The tool's launch method runs on every translation, so the line is printed for every run of the tool.

| variant | the change | generation 2 (the j156 tool translates the changed kernel) | generation 3 (the generation-2 tool translates it again) | the tool on `hello_probe.lm2` |
|---|---|---|---|---|
| A | `build:` with `stage :int 0` declared inside `Tool`, under its `immutable:` | REFUSED, exit 11. The first line is `every method is walked, for:`; the cause is the third line: `the place is immutable: nothing writes it (LMX_semantics :1548) stage`, `in immutable\Tool\arena_launch\run` | not reached | not reached |
| B | `ToolBuild:` block of its own, with `build:` and `stage :int 0`, outside `immutable:`; the method writes `ToolBuild\build\stage` | translated, exit 0 | translated, exit 0; printed `tool record probe: the stage read back is 1` | translated, exit 0; printed `tool record probe: the stage read back is 1` |

Correction (after the walk finding of mac-opus): both generations of variant B were WALKS, not whole translations. Generation 2 says
`every method is walked, for: the kernel of the graph is not the program's own` (the j156 tool's C beside it is not the changed kernel); generation 3
says `every method is walked, for: the program is the tool itself`. A walk writes only what the program reaches (63725 and 63770 lines of C).
So the difference of the two C texts is a property of the walk, not a disagreement of the translators, and no fixed-point statement follows from it.
What stands: the text of the `ToolBuild` block is the same in both and holds `stage :int 0` from the source; the tool built from generation 2 prints
the value 1 and translates hello_probe.lm2 (exit 0).

Note on the hello program: the repository has no `tests/hello`; `hello_probe.lm2` (a one-line program, `HelloProbe\run`) stands for it.

## Files

- `probe_record_module.lm2`, `probe_record_mixed.lm2`, `probe_record_immutable.lm2`: part 1.
- `kernel_record_edit.py`, `kernel_record_probe.sh`: part 2 (the edit of the scratch copy, and the two generations plus the hello run).
- `hello_probe.lm2`: the hello program of part 2.
- `probe_run.sh`: the part-1 runner (prepare, translate with the j156 tool, build, run).
