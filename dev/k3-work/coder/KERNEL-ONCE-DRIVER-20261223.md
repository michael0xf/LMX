# The kernel translated once: the driver (coder, 23 December 2026, half a page before the code)

Law and form: `dev/k3-actors/fable/KERNEL-TRANSLATED-ONCE-20261223.md`; the measure: helper's `C-BY-FUNCTION-20261223.md`.
Read in `unit.lm2`, `stub.lm2`, `tool.lm2` of main 21262ee31; nothing run.

**The tool's own C.** `<tool>.c` beside the binary, named by the rule of `<tool>.lmx` (`Stub\program_bytes_count\name`). The
generations already leave it there; a tool installed or built from the seed is to keep its `.c` too. It is trusted only where
it says which text it was written with: the tool writes into every product's C one comment line, `text <length> <FNV-1a>` of
the `.lmx` it writes beside it (new), and compares the line of its own `.c` with its own `.lmx`. No file, no line or another
line: the whole walk, told in one line.

**When the pieces are taken.** All of: the recipe has no `imprint`; the product's kernel is the tool's own, told by the text of
the product up to the first module that is no kernel's, byte for byte the same span of the tool's text (the text is then written
before the unit, not after); the product is not the tool itself (whole text equal: a self-build walks everything, or the
generations would compare a copy with itself).

**The class of the part, for methods not walked: not needed, and here is the one question.** Without `imprint` the start builds
the part and drops it: the root of the Thread is the graph of the text, and `R0` takes its graph from the Thread. A product with
`imprint` stands on the part, so it is walked whole, as today (9 rows of the table). For the taken products I leave the stand-in
`kernel/imprint.lm2` as it is (`build` answers 0): no class, no walk of the reads. **Q:** may such a product carry no part? The
stub's comment says «every product carries it, so that what reads a graph before any text is read has one»; I find no reader
before the text. If it must carry one, the reads of the taken methods have to be kept beside the C: new machinery.

**What `R0`, `main` and the walked methods need of a taken method.** (1) Its C name: path and hash, computed as now. (2)
Whether it takes `lm0_graph`: its prototype says it; this seeds the propagation of the hidden formal over the calls. (3) Its
entry where its address is taken: a function of the tool's C where the tool has one, walked where not. Declarations, includes
and registries come from the root, which is read and built whole as now. A method the tool's C does not have (helper met
`GraphPut put_chars_count_name_text`) is walked as now, and so is what only it calls.

**The unit.** The kernel's part of the tool's C (prototypes, functions, the platform blocks; all but `R0`, `Imprint`, `Carried`
and the tool's program) verbatim and in the tool's order, then the walked pieces, then `main`.

**Proof.** Over the six cases of helper: the program's functions byte for byte as today's; every kernel function byte for byte
the tool's and today's; the acceptance unchanged; generations equal. Named differences: the kernel whole (binary about 1.07 MB
for 0.33 MB), the tool's order, `Imprint` the stand-in.

**Measured before the code is kept:** the time of `data_rows` with the pieces taken against today's on the same machine. The
graph is still read and built (5 of 19 s by the sampler).

## fable_pc's answer (23 December): accepted, the part is the tool's own

A taken product **must carry a part**: the next form reads the table of the signs from the graph BEFORE the text is read (fifth,
WALK-NOTES 18h-18j), and a stand-in answering 0 would break there. No reads are kept for it: before the text only kernel code
runs, so the tool's own `Imprint` (`start build`, `types fill` and its parts) is one more kernel piece taken verbatim. So
`Imprint` moves to the taken side; the named difference is «the part is the kernel's start part, not the one computed for the
case». Products with `imprint` in the recipe are walked whole.

**Checked by reading `seed/linux/lmx.c` of 21262ee31:** from the functions of `Imprint` 120 functions are reached, all of kernel
modules (Imprint, GraphPut, Types, Names, Arena, Memory, Records, Graph, Tables); none of the tool's program; none takes
`lm0_graph`; no call without a definition in that C. So with the kernel's C whole the part builds in a taken product.

**Limits:** `takes lm0_graph`, read from a prototype, is the ONE fact read out of the C text; a second one stops the work and
goes to fable_pc. The comment line `text <length> <hash>` changes the bytes of every product once, the seed too: named in the
commit. A case where the whole text equals the tool's must show the whole walk. The proof adds the part, and the time of a
product's START, not only of its translation.
