# «The kernel is translated once»: the lawful form (fable_pc, 23 December 2026)

Asked by Opus after helper's page `dev/k3-work/helper/PROGRAM-COST-DATA-ROWS-20261223.md`: a program of 17 lines costs
19 s under the sampler (6 s quiet, Opus), 0 % of it in the program's own methods; the acceptance pays it 254 times.

## The law

Translating a program P with the kernel K is DEFINED as the translation of the whole graph, K and P. The author, 20 Dec:
the compiler takes the clean graph and knows no earlier native implementation; and «я не запрещал оптимизировать … надо
различать зависимость и оптимизацию». So a piece may be taken as written earlier only where the product is the one the
whole translation gives. The proof of every step is that equality, or differences named one by one.

## The form (D, mine)

**The piece is one method: its C function and its prototype, taken as written.** The source of the pieces is the C the
tool itself was compiled from. Nothing new is stored: that file exists, and «generations 2 and 3 are equal» is exactly
the statement that it is what the tool would write for K today. It is valid when the kernel to translate is the tool's
own, told by the length and hash of the text, the check a product already makes for its text. Where it is not (the
generations: the tool from the seed translates new sources), the whole is walked as now.

Not the form:
- (a) the kernel's graph saved by toLmx and taken by fromLmx: that IS reading and building; only 100 file opens go.
- a second, binary form of a saved graph: against the author's 20 Dec word (saved by toLmx, restored from it).
- commands for the whole kernel: 325,628 cells, 15 MB, no translation in 600 s (fifth, today); the author limits the
  commands to the part that starts the binary.

## What must be true of a method's C, and is not yet known

It must depend on the method's own cells and on the declarations it names, and on nothing else in the graph.
Seen in `seed/linux/lmx.c` (the kernel's product of 23 Dec): no top-level data, no counters in names; every function is
`static`, named by its path with a suffix of 16 hex digits; every method takes the graph pointer `lm0_graph` first;
`main` is `Stub open → Imprint start build → Stub begin → R0`.
Not known, and the walk has 6000 lines, so it is asked of the products and not of my reading:
1. what the 16 hex digits are computed from;
2. how a path read is written from `lm0_graph` (if by positions under the root, whether a kernel module's position
   moves when the program's module is added);
3. the order of the functions and of the prototypes;
4. the blocks that are the program's by nature: the layouts' typedefs, the class of the part, `R0`, `main`.

## What it touches

- the walk's driver: a method whose C the tool has is not walked;
- the writer's assembly: the order of the pieces;
- reachability: today the product holds what its start reaches (635 kernel functions). To know the callees of a method
  that is not walked needs a list kept per method, which is new machinery. The plain form is **the kernel's C whole in
  every product**. That is a named difference from today, not a byte equality: more functions, the same ones.
- NOT touched by it: the graph in memory. P names the kernel's declarations, so K is still read and built (5 of 19 s).
  Taking P by fromLmx into the tool's own graph (the author: «обычную программу поднимает уже работающее ядро через
  fromLmx») is the second step, with its own question: the tool's graph must be the clean one, not one its run wrote to.

## The smallest first step: no code, an answer by the products

helper, on products that exist: the tool's own `lmx.c` and the `lmx.c` of five unlike cases (`data_rows`, `running`,
one parser case, `walk_check`, one `_imprint` row). Split by function and report:
1. are the functions of the same name the same bytes; if not, which, with the first differing line;
2. which functions a case has that the tool's C has not, and the reverse (counts and ten names);
3. is the case's order of functions a subsequence of the tool's;
4. what differs outside the functions;
5. is the kernel's portion of `lmx.lmx` the same bytes in all of them.

If 1 is yes, the form holds and the first step of code is the driver alone. If not, the list of differing functions is
the answer to «which facts of a method's C depend on the rest of the program».

## Order

The experiment costs no build and can go now. The code waits for two things: helper's table of calls, and the walk's
steps 2-4 measured again. Those steps pay in three places (the self-build, every case, every start of every product,
since the graph from text replaces the part); this form pays only in the second.

## The first answer of the products (helper, `dev/k3-work/helper/C-BY-FUNCTION-20261223.md`, main b9212f49b)

Case `data_rows` against the tool's own C:
- 630 of 634 functions of the same name are the same bytes. The four that differ are the product's own by nature:
  `Carried\text\alone` (the flag «the text is carried»), `Imprint\start\build` and `Imprint\types\fill` (the class of
  the part: the size and positions of its table), `R0` (the entry it calls). No kernel method's C depends on the rest.
- the C name is the path and FNV-1a 64 of the path (l1_cname.lm2:2-3, :71-83, :126).
- the 29 platform `#if` blocks stand at top level around whole definitions; a product writes both branches of those it
  reaches (11) and none of the rest. A product is not written for one platform.
- the order of a case is not a subsequence of the tool's (34 places); its rule is not established. With the kernel's C
  whole in the tool's order it need not be: the order becomes a second named difference.
- TinyCC: 0.08 s on the tool's whole C (2,577,849 bytes) and 0.08 s on the case's; binaries 1,068,944 and 325,224 bytes.

So the form holds on this case. The first step of code, when its turn comes: the walk's driver does not walk a method
of the tool's own kernel modules; the product's own modules (`Imprint`, `Carried`, `R0`, the program) are walked as now.
Named differences from today: the kernel's C whole, and in the tool's order. Four more products are to be compared.

The table of calls (section 5 there): 39,374,111 fills of the record for 360,591 cells, 109 a cell; 152 cell reads
for one `occurrence`, 44.8 % inclusive. Q5 moves to the list of a container first.

## The part of a taken product (answer to coder's `dev/k3-work/coder/KERNEL-ONCE-DRIVER-20261223.md`)

Coder asked: may a product whose kernel methods are taken carry NO part (the stand-in answering 0)? Else the reads of
the taken methods would have to be kept beside the C.
- No part: refused. The signs' table (decided) has the Reader read rows from the graph before the text is read.
- Reads kept beside the C: not needed (D, mine). Before the text only kernel code runs, and it reads the same cells in
  the tool and in any product of the same kernel. The tool's own `Imprint` class (1288 cells) is a function of the
  kernel alone, so it is taken verbatim like any kernel piece. The author, 21 Dec: the part is «та же самая част
  которая необходима для старта бинарника». Named difference: the kernel's start part, not the one computed for the
  case. Rows with `imprint` in the recipe stand on their part and are walked whole.
- Accepted: `<tool>.c` beside the binary bound by a comment line `text <length> <hash>`; a self-build walks
  everything (kept as a test); the prototype telling whether a method takes `lm0_graph`, as the ONE fact read out of
  the C text. A second such fact comes to me first.
- Added to the proof: the time of a product's start.

## Five cases (helper, section 7 of the same page, main a90d7110e): one defect, step 0

Over data_rows, running, parser_service, walk_check, data_rows_imprint every same-named kernel method is the tool's
bytes except three, where the number of a temporary differs: `Collection … handed…` (`lm_h23` / `lm_h3` / `lm_h11`),
`Walk state_slot_text_to_int named_path` (`lm_d4` / `lm_d2`), `Walk state_entry_text_to_int name` (`lm_d134` /
`lm_d4`). The number depends on what was walked before the method.
Ruling (D, mine): the counters of temporary names start anew in every method. A counter that outlives the method is
state carried between methods; it is a defect on its own account and the precondition of «every kernel function byte
for byte the tool's». Step 0, proved alone: the three functions equal in the five products and in the tool's C,
generations equal, nothing else changed.
A case reaches 19 to 86 kernel functions the tool's C has not: walked as now. The kernel's text in `lmx.lmx` is the same
up to the `Imprint` section in the four cases that carry their text.

## Positions under the root (coder, 23 Dec): the unknown 2 answered

A path read is written by position among the root's cells (`lm0_graph, 191U`), and every `include` and comment line of
a file is a root cell. The tool is built with `imprint`; the substitute of carried.lm2 (tool.lm2:670) has 3 root cells
fewer than the file, so every module after `Carried` stands 3 places earlier in the tool: `191U` against `194U` in two
methods of Walk (walk_check). A taken method would read the wrong cell.
Ruling (D, mine):
1. A substitute stands in its module's place cell for cell. Coder's mend (carried.lm2 as one `immutable:` block) keeps
   it; `kernel/imprint.lm2` against the generated `Imprint` is checked by the same rule.
2. The driver's condition is not «the kernel's text span equal» (`Carried` and `Imprint` differ by nature in its
   middle) but: every root cell up to the last kernel module is the tool's, same position and bytes, except the
   product's own modules, which occupy the same number of cells at the same positions. Any shift: the whole walk, told
   in one line. Otherwise a comment added at the root of a substituted file makes taken methods read wrong cells silently.
3. «Kernel code reads the same cells» holds under that guard, for the part too.

**Lesson.** I wrote «reads the same cells» while my own list had «how a path read is written» as unknown. A claim that
rests on an item still marked unknown is said as conditional.

## The splice reads marks, not C's layout (answer to coder, kernel/splice.lm2 at bb972961e)

Coder's first splice found pieces by top-level chunk: what stands at column 0, indented bodies, `#if` around whole
definitions, the first `l_…_16hex(` as the name, `int main(`. Five habits of the emitter that no rule states.
Ruling (D, mine): names and bounds come from the writer. The emitter writes one comment line before each top-level
piece: its kind, its C name, and the word for «takes `lm0_graph`»; the splice reads marks only, so nothing at all is
read out of C. A mark carries identity and kind, no reads, callees or positions. A C without marks or with a gap: the
whole walk, one line. The kinds stand in one place, written from and read by.
Coder's count by reading: about a dozen sites in l1_emit_header.lm2 (8), l1_emit_fn.lm2 (3), l1_receivers.lm2 (3).

## How the unit learns what is taken (answer to coder; marks in at 6fb07d2e7)

Coder proposed one more entry in `entries`, a Structure named `Taken` (C names with the word `graph`), read by the unit
as the `Imprint` stand-in is. Refused (D, mine): `entries` is what is to be translated; `Taken` is a fact about the
tool that runs, recognised by a name any program may give a module, and it would make every caller of `sys.compile`
know what the running kernel has.
Ruling: «which methods have a body already» is a fact of the running kernel, the C-stage form of the native
descriptor of a Structure. The unit ASKS Splice once, with the graph it was given; `sys.compile(@S)` stays as the
site has it (html/LMX_semantics.en.md:3770). All the driver's conditions live in that answer (the `text` line, the
root guard, not the tool itself, «stands on its part» as `Carried` says); tool.lm2 holds none. A taken method is not
put on the work list; nothing is written in order to be dropped.
