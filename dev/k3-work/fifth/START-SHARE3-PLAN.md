# THE-START, share 3: a program starts by its own text (plan; fifth, 24 December; no code; reading only)
Under `dev/k3-actors/fable/THE-START-20261224.md`. Numbers are helper's and speed's; what is mine is marked D.

## What the Stub loads and seals today (stub.lm2, main)
1. `open`: the TLS, the canonical arena (the system TYPE descriptions are made here, not from text), the root arena.
2. `graph` → `program_to_ref_lmx read`: `<binary>.lmx` whole; `split` = the first `kernel_end` items. Under a sealed run: the address index sized,
   the kernel's text read, the kernel's native rows bound, the two name indexes made. The root = the kernel's cells copied, then the program's text
   continued into it (`Builder\arena_root_bytes_count_refusal\continued`).
3. `begin`: platforms; `Thread\arena_graph_limit\create(arena root)`; arguments and environment; the rows bound from `kernel_end` on.

## What a program of the 605 still needs
- its own graph from its own text; its names (they stay with the reader, later share 4);
- its own rows; the canonical descriptions (from `open`); `Thread`/`Message` as names (given by the language, no kernel cell);
- kernel methods: their C is in the binary. Their Structures are not needed to RUN them. NOT so where someone walks or asks for them (below).

## Who stays whole (the tool writes which, beside `kernel_end`)
`sys.translate`, `sys.fromLmx`, `sys.toLmx`, letters by a path, the Door, the interpreter, `sys.compile` (helper's count: 37).
D, to be counted first, not in that list: (a) a made Thread whose letter is served by a WALKED method (a copy without a row) that calls a kernel
method; (b) a program call of a kernel method that is handed the graph (`takes` bit 1): the caller computes the owner by a path through kernel cells;
(c) a program that reads a kernel place by a path; (d) tests in the kernel's tree.

## The one thing that stands in the way (D)
The owner paths of share 1 (and every root step) are printed as INDICES of a root that has the kernel's cells in front: `…(owner(lm0_graph), 711U)`.
In a root of the program alone the same module is at 711 − N. So the start cannot change before the C does.
Proposal: a step from the root is printed as `arena\kernel_end + k` (k counted in the program's own cells), the kernel's holders as they are.
The same C then runs under a whole start (kernel_end = N) and under an own start (kernel_end = 0): each slice below is green alone.

## Slices
0. COUNT (no kernel change): the four groups (a)–(d) over the acceptance; and helper's double build for the pointer declarations.
1. The translator prints root steps as `kernel_end + k`. Start unchanged. Proof: whole table as before; a product's C differs only in those steps.
2. The translator writes into the main which start the product is (whole or own). Start unchanged. Proof: the list equals the count of 0.
3. A kernel callee called from an own product is handed no path (0) where it reads no graph; a product that needs more is written «whole».
   Proof: the cases of (b) pass under both.
4. The Stub: an own product skips the kernel's items (the `else` branch that helper's P1 already ran through), binds only its own rows.
   Proof: the whole table; an own product's start measured before and after.
Each slice: helper's trial copy for owed/aimed as the second run while coder's share is not laid (share 3 leans on it: the builder must not look
into the kernel).

## What to expect, by the measures
helper (SHARE0-START): the same three-line product, whole text 3.94 MB against its own 1.7 KB: 143 451 393 calls → 114 381 (99.92 % of the start),
user 3.96–4.16 s → 0.00 s (under the clock's step). P1 was a hand-made cut, its C unchanged, its program calls no kernel method with the graph.
D: an own product starts in some tens of milliseconds at most; the figure to report is speed's split of the built product, before and after.
The root collector also loses the kernel's names (today a quarter of each collection). The tool's own start does not change (share 5).

## Not known by me
Whether any of the 38 kernel functions that take the graph is one a program calls; how a WALKED method in a made Thread of an own product finds a
kernel method (fable_pc: by the path a row holds — the interpreter does not do that today).

## fable_pc's four notes, taken (24 December)
1. `kernel_end + k` is SCAFFOLDING. Its day of removal: when no product carries the kernel in its root the term is always 0 and goes. Slice 1 is proved as
   written, and speed measures one product before and after (every root step gains a load and an add).
2. THE BOUNDARY: the step counts from `kernel_end`, so k = index − `kernel_end` as the translator sees it. Not from `system_end`: the Stub zeroes it at
   `begin` (`arena\system_end := 0U`), it does not exist at run. A package's cells lie between the two: a product with packages is «whole» until
   `include`-is-a-package is written (group (e) of the count), so in an own product there is nothing between and k is the program's own index.
3. «WHOLE» IS THE DEFAULT OF DOUBT: «own» only where the tool can show nothing of the kernel's graph is needed; a call handed the graph, a walked method
   in a made Thread, a kernel place by a path, a test of the kernel's tree, a package — all «whole».
4. Later, not in these slices: a kernel place read by a path can leave «whole» without the graph — the kernel stands under `immutable:`, so the
   translator may give the value. Not to be forgotten.
The work starts after coder's share, as fable_pc orders.
