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

## Ruled (fable_pc, 23 December): road T, as a generated LMX module. My D (six forms in the interpreter) is withdrawn

- A list by name in the interpreter serves one kind of call and the next C function reopens it. Looking at a C function's writes is beyond the limit of automatic checks
  (`html/LMX_semantics.en.md:1436-1438`); `:1445` speaks of the interpreter's own write. Arena records for `calloc` would change what the program's pointers are.
- The rule is EXISTENCE, not a list (`:1443`): a function with a body in the running process is called; one with none is refused as «no native body here».
- The thunks are a generated LMX module, as `Imprint` and `Carried` are: one method per `c.` function the product links, taking the interpreter's values and calling
  `c.f(…)` with them, found by name; the translator turns it into C. The set and each signature come from the C registry and the includes of the product.
- A `test:` refuses no function for good (`:1441`); a file or a clock is refused only while no body is reachable.
- The same shape will serve the call of a native LMX method (`:491`, `:1277`).

**Before writing T:** half a page to fable_pc on two points only: the shape of a thunk (how values go in and the result out, pointers and floats too), and where the
module is generated (the unit, beside `Imprint`). It stands behind steps 1 to 3.
