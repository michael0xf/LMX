# The kernel translated once: the driver (coder, 23 December 2026, half a page before the code)

Law and form: `dev/k3-actors/fable/KERNEL-TRANSLATED-ONCE-20261223.md`; the measure: helper's `C-BY-FUNCTION-20261223.md`.
Read in `unit.lm2`, `stub.lm2`, `tool.lm2` of main 21262ee31; nothing run.

**The tool's own C.** `<tool>.c` beside the binary, named by the rule of `<tool>.lmx` (`Stub\program_bytes_count\name`). The
generations already leave it there; a tool installed or built from the seed is to keep its `.c` too. It is trusted only where
it says which text it was written with: the tool writes into every product's C one comment line, `text <length> <FNV-1a>` of
the `.lmx` it writes beside it (new), and compares the line of its own `.c` with its own `.lmx`. No file, no line or another
line: the whole walk, told in one line.

**When the pieces are taken.** All of: the recipe has no `imprint`; the product's kernel is the tool's own, told by the text of
the product up to the first module that is no kernel's, byte for byte the same span of the tool's text, the `Imprint` section
left out of both (there the tool holds its class and the sources the stand-in); the text is then written before the unit, not
after; the product is not the tool itself (whole text equal: a self-build walks everything, or the generations would compare a
copy with itself).

**The class of the part.** A taken product carries the tool's own `Imprint` (`start build`, `types fill` and its parts), one
more kernel piece verbatim; no reads are kept for the methods not walked. A product with `imprint` in the recipe stands on its
part and is walked whole, as today (9 rows of the table).

**What `R0`, `main` and the walked methods need of a taken method.** (1) Its C name: path and hash, computed as now. (2)
Whether it takes `lm0_graph`: its prototype says it; this seeds the propagation of the hidden formal over the calls. (3) Its
entry where its address is taken: a function of the tool's C where the tool has one, walked where not. Declarations, includes
and registries come from the root, which is read and built whole as now. A method the tool's C does not have (helper met
`GraphPut put_chars_count_name_text`) is walked as now, and so is what only it calls.

**The unit.** The kernel's part of the tool's C (prototypes, functions, the platform blocks; all but `R0`, `Carried` and
the tool's program) verbatim and in the tool's order, then the walked pieces, then `main`.

**Proof.** Over the six cases of helper: the program's functions byte for byte as today's; every kernel function byte for byte
the tool's and today's; the acceptance unchanged; generations equal. Named differences: the kernel whole (binary about 1.07 MB
for 0.33 MB), the tool's order, the part is the kernel's start part and not the one computed for the case.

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

## Step 0, fable_pc's (23 December, from helper's section 7): temporary names start anew in every method

Over five products three kernel methods differ from the tool's C by the numbers of the temporaries `lm_h…`, `lm_d…` only: a
counter that outlives the method it names locals for. It is mended first and by itself, whatever becomes of the driver.
Proof: the three functions the same bytes in the products and in the tool's C; generations equal; no other function changes.

## A second dependency, found with step 0: the positions of the root's cells

With the temporaries numbered per method, two functions of `walk_check` still differ from the tool's C, and only in a position:
`Walk state_slot_text_to_int named_path` and `Walk state_entry_text_to_int name` read the root cell **191** in the tool and
**194** in the product (helper's section 7 showed their first difference, the numbers of the temporaries). The cause: the tool
is built with `imprint`, and the text `tool.lm2` puts in place of `carried.lm2` has neither the file's `include` nor its two
comment lines, three cells of the root, so every module after `Carried` stands three places earlier in the tool's graph than in
a product without `imprint`. A taken method would read the wrong cell. So before the driver: **`carried.lm2` and its substitute
are to have the same cells at the root** (mend: the file is the `immutable:` block alone, its comment inside the module).

## The driver as it is to be written (after fable_pc's second answer, 23 December 08:10)

The unit ASKS `Splice`; `sys.compile(@S)` is unchanged; every condition lives in that one answer.
1. `splice.lm2`: a table row holds `graph` too; `Splice\…\held(arena, root)` answers the tool's own definitions or nothing:
   the program name is `argv[0]` of `Thread\item_to_ref_lmx\launch` (ExecutorSettingsFields\mainArgs); `<name>.c` and
   `<name>.lmx` beside it; the first piece of the C is the line `text <length> <fnv64> <N>` (N = root items of the text that are
   not the program file's), matched against the `.lmx` (hash by `L1CName\fnv\hash`); the product's text (`sys.toLmx(root)`) has
   the same first N root items, `Carried` and `Imprint` apart (the same count), and is not the whole of the tool's text; an entry
   `Imprint` (the product stands on its part) takes nothing. One line says which condition failed.
2. `walk.lm2` `named_path` (:8240-8265): for a taken callee no `reached`, no hole; where its mark says `graph`, a hole `T` that the
   unit's fill writes as `(lm0_graph`, and `reads_graph[writing] := 1` (grown as `note` grows it). The address form (:9160) does
   not enqueue a taken method either.
3. `unit.lm2`: ask `Splice` once after the entries; `fill` knows the hole `T`; the answer is given out to the translator.
4. `translator.lm2`: after the emitter, where something was taken, `Splice\…\join(tool C, product C)`.
5. `tool.lm2`: writes the line `text <length> <fnv64> <N>` before every product's C (the text is then made before the C is written).
   It holds no condition.
6. `layout.lm2`: the walk's state holds the tool's C text, its table and their count.
