# Slice 2: which calls into C a `test:` needs (fifth, 23 December; for fable_pc and Opus; no code yet)

## What «native» can be in the test phase

`html/LMX_semantics.en.md:1443`: the `test` phase «follows L1/C generation and precedes machine compilation. It starts in the interpreter, which calls native methods
where they exist». So the PROGRAM has no native body yet. What exists is what the tool itself carries: its kernel methods and the C functions it links. A kernel method
needs no native call: its body is in the graph and the interpreter walks it. **D: the native calls a test needs are the `c.` leaves, and only those.**

## The leaves (read, the kernel's sources; counted, the bodies of the tests)

| kind | the functions | does a CHECK need it |
| --- | --- | --- |
| reading memory | `strlen`, `strcmp`, `memcmp` | yes: a check compares names and strings |
| writing memory | `memcpy`, `memmove`, `memset` | where the checked method builds a value |
| storage | `calloc`, `malloc`, `free` | the kernel's scratch texts and tables |
| numbers to text and back | `strtod`, `strtold`, `snprintf` | only a checker of the reader or the printer |
| the process and the machine | files, standard output, `exit`, `abort`, clock, sleep, threads, TLS, atomics, directories, `getenv` | no: a check answers a value |

Where the count stops today (1488 bodies): `c.strlen` 42, `c.lmx_thread_current` 29, `c.getenv` 21, `c.strtod` 2; `length` 11 is no C call but a form of the language,
to be written in the interpreter as any form.

## How a call would be made

C has no call of an arbitrary signature without a generated stub. Two roads:
- **T (thunks):** the translator writes, into the tool, one small function per `c.` name the tool's own sources use, over the interpreter's values; the interpreter finds
  it by name. General, nothing per function in the interpreter. A `c.` function the tool does not use has none and is refused.
- **F (a fixed few):** the interpreter itself does the handful that a check needs.

## D

The check at a WRITE decides it (`:1445` «an invalid write is found in the `test` phase»): a thunk cannot know how many bytes a C function writes through its pointer.
So: `strlen`, `strcmp`, `memcmp` and `memcpy`, `memmove`, `memset` are done by the interpreter, with the bounds of the Array looked at before anything is read or written
(six forms, the C library's meaning, the check the language asks of the interpreter); `calloc`, `malloc`, `free` are its own arena records; everything else is refused by
name as «a `test:` cannot call this», not «not interpreted yet». Road T is for later, when a program's own check needs a C function of its own, and it reads only.

**To decide:** is six forms in the interpreter right, or is that the crutch of a list; and may a `test:` refuse the machine's functions for good?
