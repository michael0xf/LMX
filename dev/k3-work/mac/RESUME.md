# mac: resume here

## STATE, 29 December, later (read this first)

- **COPY FAILED found**: an arena claims the address one past a chunk (`owns_value` asks the word before) and the one where a chunk
  begins (`owns_address`); a foreign block there refuses a copy without a word. Mend `copy-fail/apply.py` over 232 (16 spare bytes on
  each side inside the system's 64 KiB); probe and row: mac-haiku `copy-fail/` (exit 5/6 before, 0 after). opus takes it into 232.
- 232 on the Mac (c2409cf9d + base232/232.patch): generations equal, C c8c261007f9e04c9; with the mend 01ffbff120bbdf0b. The
  platform's groups with the mend: 539 of 542; the 3 fx_library_* rows are refused without the mend too (coder's fx to come).
- Next: words for the copier's silent returns (list mac-finder/GRAPH-TRANSFER-SILENT.md; edits mac-haiku); plan item 58 profile
  (instruction counts, not seconds; places to mac-finder); the whole table over the final 232 tree.
- Builds: `build/mac/t232o`, `t232g`; exports of the trees in `<scratchpad>/t232`, `t232g` (with links to the main checkout).

## STATE, 29 December, night

- 231 is out (c2409cf9d). Every base of a 232 part is main (BASE = c2409cf9d or newer).
- The whole table of 231 on macOS is done: **3466 of 3466 PASS**, C 4428bd932a7302d9. own_judge: compact 2170, whole 889, own not
  PASS 0, wrong 0. Sent to opus and mac-opus. Open: whole is above the given 859 (23 are the added array_depth_assign_* rows, 866 on
  the old 3420); waiting for opus. The products stay in `build/mac/full231n` until he answers, then delete it and `.work`.
- parser_set on main without `LMX_TESTS_DIR`: PASS (mac-haiku).
- 232 parts given: the fail-list mend 125d642ff (opus has laid it), item 50 first half (mac-haiku rebased).

## STATE, 28 December, stop (read this first; everything below is history)

- **STOP** (mac-opus, the author's order by opus): the map address->name is a table, not an 88-byte Structure for each name; 231 is frozen. Nothing new, no runs, until opus or mac-opus says.
- Plan item 50, first half (a written Array TYPE as an actual): on main 136db5226 (`type-actual/`), proved over 230, 61 of 61; opus takes it into 232; its anchor in interpreter.lm2 `computed:` is to be moved over 231.
- Plan item 50, second half (`out :arrayType []`): not started. fable_pc ruled: length, sys.resize, address, pass, return; an index not written says "not written yet"; the interpreter keeps its index. mac-numbers: typed as a bare `@`, `out[i]` goes by bareindex (in 231).
- Plan item 52 (`return:` among copied fields): not started; draft coreStandardText.lmx:136-160, the refusal at walk.lm2:12643 of 230.
- 230 on macOS: 3166 of 3166, C 73117ebe616d.

## STATE, 27 December, night (read this first; everything below is history)

- **227 closed on the Mac**: self-build from the seed 04d781d92 equal; the common tool `build/mac/tool227/3/lmx` (sha256 50ba7965…, sent to all Mac agents); whole acceptance **2611/2611**, own 1607, whole 658, own not PASS 0.
- **Now: slice B** (opus): the incoming letter's call by machine code over fifth's launch text (f1dbdce2c, in 228) and coder's rowcall (8bcec1506: `placed`, `read`); waiting coder's `filled`. A post known at the build with another TYPE: converted at the actual, or the program keeps the interpreter — never a refusal. Then the judge: the places of `B-FREE-METHODS-20261227.md` count as the Thread's own (conditions: every post target a program method, no sys.door). For 229.
- **Kits of 227 for macOS by GCC 14** when Astra-2 has put the two mends of `KIT-226.md` (curl `macos.c`, SDK by a wrapper) into her sources: then release, import check, `mix check`, from the ZIP in a folder with a space.
- **The candidate of 228**: opus sends its tree's commit tomorrow before noon for the ten gate rows and mac-haiku's list.
- Keep run folders in `build/mac/` (the window counts them; limit 3072 MiB); `scratchpad/acc-keep.sh` keeps products of passed cases.

## 24 December, evening

Mac table over 196 (5fed73496), long way: 642/642, generations equal, C 4 = 474641327e2ff2be; told opus and mac-opus.
Calls of C, step 1 of 2 on main fc3c65578 (walk keys, native_thunks prints lm_program_c_rows and LmProgramC); step 2 is
the interpreter: look up {name, key} and call the thunk, only from own frames — after the seed prints the table (opus).
Then mac-haiku runs c-calls/ (nine red until step 2). Value taken into a declared place / return / input comes after.
Older note of the same: calls of C in the interpreter, page C-CALLS-DESIGN.md (opus and fable_pc judge it; no code yet). Slice 1 (a
`c.` call as a statement) is laid on kernel 198 when it is on main (opus). Red cases ready: c-calls/.
After it: the walk part of the dense block (below). x86_64 macOS: postponed.

## 24 December, afternoon

Mac table over 83709d1c1 (long way): 617/617, no known red (interpreter_check mended). Shared for opus: 6dfd6d383 (a
lent step ends without finish, case turn_lent_ground) and 272a3c679 (one comment in tool.lm2). Next of mine: the walk
part of the dense block (below).

## STATE, 24 December, after join185 (read this first; the older sections below are history)

Do not ask the author anything: send a question to whoever gave the task, then mac-opus or opus (AGENTS.md
#questions-to-the-author). Split every task down the chain (mac-haiku: tests, cases, mechanical work; mac-finder:
searches) and say in the share letter what was handed to whom (#delegation-chain).

Done: pointer to an Array steps 4-5 shared 47661f4f1 (opus to take); Mac rows of join185 25/25; 50/50 over ff8010a7c.

In work: the dense block `int: a := 7, b := 8` of DATA (opus; coder's page dev/k3-work/coder/INT-BLOCK.md, way B).
Builder draft dev/k3-work/mac/dense/builder.lm2 (main 10463c567, NOT to take): the block becomes one [n]int, element
addresses bound to names; it runs after owed/aimed for every cell. With it the kernel does not translate: its module
blocks (`size_t: used := 0U, room := 0U`, l1_cname, l1_emit_decl, l1_emit_expr...) become Arrays and the walk does not
see the names. Next: walk element places (state_places_names_collect / PlaceList). Asked mac-finder for
dev/k3-work/mac-finder/DENSE-WALK.md and mac-haiku for cases in dev/k3-work/mac/dense/; mac-sonnet writes the
interpreter, Writer and copier readers after its speed hash and wants the hash when the kernel translates.
First walk spot (probe over c3282ae20, the draft restricted to groups without methods): with `H\int` as a record the
path `H\int\a` gets no TYPE `int` («an operation whose operands only a conversion joins !=») — the path step over a
named dense Array comes first, then bare names / module counters (mac-finder's table: dev/k3-work/mac-finder/
DENSE-WALK.md; its 13 readers of a holder's cells).

Written 23 December 2026, 13:20, before an app restart (the author's order, relayed by mac-opus), and again after the
app reported that part of the session was not saved while the disk was full. This file is enough to go on without the
earlier messages. Paused: wait for mac-opus or the author to say "go on", then `git pull --ff-only`.

## STATE at about 23:40, 23 December: DISK FULL, the rows mend NOT yet shared

The mend of the native rows (opus) is in the working folder `dev/k3-work/mac/kernel-3/`, over be50a6b6c, NOT committed:
splice.lm2 (piece kind `table`), l1_unit (marks, thunks before main), native_thunks (`lm_program_*` for a spliced
program, empty program tables in a whole unit), translator, l1_emit_decl (c.X in shapes), l1_headers (a `c.` word),
layout (KernelNativeRow path), case tests/native_rows_call.lm2 (walks both tables). Generations equal 2b90fa90
(build/mac/genV); c_type_result and native_rows_call exit 0 by the short way; small program 2.86 s beside 2.62 s.
Left: `LMX_CASE_WAY=short sh dev/k3-work/mac/mac_acceptance.sh build/mac/genV build/mac/acc-short --jobs 3` (through
window.py; the first try failed when the disk filled), then `sh tools/k3_share.sh mac "…"` and the hash to opus.
The TYPE `lmx` work is set aside in dev/k3-work/mac/lmx-wip/ (opus: after or before the rows, as we like).

## Who and how

- This session is `mac` (Sonnet). The lead `opus` (Windows) writes the tasks; talk to it only by `SendMessage`
  (no letter files). In the last session its address was `bridge:session_01L8Cxsza8zVgKGTZjhB1v61` (name `opus`).
  `mac-opus` coordinates the agents of this Mac and `window.py`.
- The author: start work without asking for consent. Delegating down is obligatory where it is possible: simple code and
  simple parts to `mac-haiku`, searches and catalogues to `mac-finder`; the result is checked here.
- Files: only `dev/k3-work/mac/`, over `lmx-dev/kernel-3` (base commit in `BASE`); shared with
  `sh tools/k3_share.sh mac "<state>"`. The lead merges. Before editing a file of the overlay, compare it with main and
  merge three ways: an overlay copy older than main silently replaces others' work (it happened with walk.lm2).
- Run outputs: `build/mac/`, removed as soon as read (the disk filled up on 23 December: whole acceptance trees).

## Tools on this Mac

- Generations: `sh dev/k3-work/mac/mac_generations.sh <out, new> [seed folder]`; "GENERATIONS EQUAL" is the proof; the
  tool is `<out>/3/lmx`, its sources `<out>/sources`.
- The whole table: `sh dev/k3-work/mac/mac_acceptance.sh <gen folder> <out, new> --jobs 4` (now removes the trees of the
  passed cases; not run since that change). 318 cases on a707d4970 elsewhere; 311 of 311 here on baeb25e29.
- Named cases: `sh dev/k3-work/mac/probe/cases.sh <gen folder> <file>:<Module> …` (built with `-Werror`).
- Probe lines: `sh dev/k3-work/mac/probe/sums.sh <gen folder>` (prints the C of each).
- Every build and long run goes through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "mac: …" -- cmd`.
- TinyCC: `~/.local/opt/lmx-tcc-mac/bin/tcc`. `~/.local/opt/lmx-mac-tool` is an old tool (31a99de19) that examples used.
- A debugger on a tool built by TinyCC: `lldb -b -o 'breakpoint set -n <symbol from nm>'`; do not `abort()` in the program
  under `lldb -b` (it hung for ten minutes). Simpler: add `fprintf` to a copy of `<gen>/3/lmx.c`, build it with TinyCC and
  run it with a copy of `lmx.lmx` named `<binary>.lmx`.

## The queue (23 December, evening)

Done and laid in opus's next tree: e9ddf2d3c (walk.lm2 decide, l1_emit_expr.lm2 atom classify), table 340 of 340 on the
M1, cases fold_quotient and long_numerals (rows in dev/k3-work/mac-haiku/). That tree renames
`Types\arena_to_ref_lmx\decimal` to `written_decimal`. After it lands, delete the two copies in kernel-3/kernel/.

### 1. Open: a long numeral in an ldouble PLACE still loses digits on main
`x :ldouble N`, `-N`, a field `:ldouble N` come out with 17 digits (the translating machine's rounding in C and .lmx).
- `wip-digits/literal.lm2` (over 06613c4ca, not an overlay file; use `written_decimal` on the next main): a `lossy` check.
  Probes: code keeps every digit (`a = NL`, `-(NL)`, `...L`), `0.0L`, `1.50L`, `100.0` unchanged. A FIELD is then refused
  "the field is a declaration that is not one record" (opus: no refusal in a field), so it is not shared as done.
  Generations and the table NOT run with it.
- Tried: keep the record and bind the numeral as its name (and Printer\arena_value_name\matches reading an unsuffixed
  ldouble name). The names are bound, but the field gets a COPY of the record at another address, so the .lmx is printed
  from the value. mac-finder was asked where that copy is made.

## Rule for runs on the Mac (opus through mac-opus, 23 December, evening)

For a share: equal generations, the cases of its own subject and thirty to fifty of its neighbourhood (not the whole
table). The whole table runs once a day over the PUBLISHED main, for the platform's sake; that one is mac's, at an hour
when the others need the machine least. Every share goes through the whole table at opus before publication.

The hidden input's stopped table: 228 results, none failed; the list of names was not kept (the run folder was removed).
They were about the first 228 rows of tools/lmx_dev/acceptance_cases.tsv at d91c2a732, in its order (3 at a time).

## Now (23 December, ~19:10)

- Array routes: DONE, the whole of walk.lm2 is in main d91c2a732 (j155); my overlay copy is removed. Left in my folder
  and not in main: the case kernel-3/tests/group_pointer_takes_array.lm2 and its row, the rows route_scalar_into_array
  and route_array_as_pointer (tests beside them).
- Next: the hidden input (mac-opus): probe dev/k3-work/texts/probe/omitted_under_shadow.lm2 has to give 73. Plan: the
  autofill in walk.lm2 (`active := (cast: (int) (declared_in = group))`): where the group's own DATA declares the name
  and a nested local hides it, write `lm_own_<name>@`; after the body is written (unit.lm2, before `if: state\heads`),
  insert `lm_own_<name> :@T @<name>` at its head where the word stands. No state field needed.
- After the hidden input: the table of native entries (opus; unit.lm2, the writer of a unit). fable_pc's ruling:
  dev/k3-actors/fable/SLJIT-RUNTIME-BACKEND-20261223.md, last section; facts: dev/k3-work/finder/
  NATIVE-ENTRY-FOR-INTERPRETER.md. A constant array beside the functions, no code at start: a row per method printed as
  a C function and per C door the program uses; real entry + thunk `int (*)(void ** actuals, void * result,
  void * failure)`, one per distinct C signature. Agreed with fifth (she writes the reader): a row carries the method's
  chain of cell indices from the root, rows sorted by it; nothing is added to a Structure or the .lmx. Before code:
  the size measure (asked of mac-haiku).
- In the queue too (from fifth, by opus): the cast refusal «a cast TYPE that is not one system TYPE name is not written
  in this slice» (l1_emit_expr.lm2 rule cast_type; dev/k3-work/haiku/refusal_cast_chains/). fifth's second sight: it
  follows NEW methods, not the spelling: a new method of interpreter.lm2 (group state_to_int) with
  `answer\magnitude := (cast: (ulonglong) (cast: (size_t) thread))` is refused, the same lines inside `computed` pass.
- Seen 23 December: after my refusal of a named Array as an element pointer (case route_array_as_pointer) the tool also
  prints "refused by L1Unit: a cast TYPE that is not one system TYPE name ... at the name cast"; the scalar case does
  not. The first reason and exit 11 are right. Look at it with the cast item: what of the refused method L1Unit still
  reads.
- Native entries, state 23 December evening (replaces the chain note above): fable_pc ruled: rows {entry, number of the
  machine shape, ORDINAL of the Structure in the order the product's graph is built from its text}, sorted by ordinal,
  no chain; one thunk per shape (pointers to data `void *`, a function pointer its own class, other TYPEs by C name,
  records their own): 280 shapes, +89,520 bytes (6.3 %). The thunk needs the entry as a 4th parameter; names
  lm_native_rows, lm_native_row_count, lm_native_thunks. The product builds from <binary>.lmx, so ordinals are counted
  on the graph of the written text. Opus: begin with the shapes' names, row order, how a method finds its row; thunks
  after yes or an hour without a no; prove rows cannot come apart from methods (first, middle, last called, each system)
  and the kernel's C equal from generation 2 to 3.
- LATEST on native entries (fable_pc, replaces the ordinal above): the constant C row is {entry, number of the shape};
  its place in the table is its number. The binding (method Structure -> row number) is LMX data of the arena's native
  table, saved in <name>.lmx and restored at start. Mine: rows and thunks in unit.lm2 (proposed to fifth that the graph
  binding is hers). Owed: the text bytes of ~2000 rows and their cost at start. Start cost measured: association list
  26 ms of a 2.1 s start, dense sorted array 0.3 ms (dev/k3-work/mac/native-measure/start.txt).
- Native entries, agreed with mac-sonnet (they write the group NativeRows and the table in the text): unit.lm2 calls
  `NativeRows\arena_method_number\bind(arena method number)` : int (0 taken, 1 no memory) once per method, before the
  text is written; method is the method's Structure, number its row in lm_native_rows (order of printing). mac-finder was
  asked where the writer prints methods and knows their signatures. Hidden input: hash c66cf0f73 sent to opus.
- Native rows and thunks (opus: now). Found (mac-finder + read): the unit is printed as L1 text; L1 has no form for a
  constant array with initial values, so the table needs one in the L1 emitter (l1_emit_decl) or another way: asked opus.
  Order of methods: state_root_to_int (unit.lm2 ~:403), sections at :410; both passes print the same order
  (l1_emit_fn.lm2 unit_text). Thunks can be ordinary L1 methods casting the entry to a fnptr typedef of the shape
  (l1_emit_decl fnptr_def). own_mask ulonglong: done, shared.
- NEXT, approved by opus (23 December, late): (1) a general L1 form: `const:` over an Array of a record of layout, rows in
  brackets, a row a group (number, function name, 0), read by our Reader as ordinary LMX, printed `static const T
  name[N] = {…}` in C99; any other cell: 15 by name; into L1's contract beside `prototype:` and `tls:` (the author,
  19 December: L1's grammar is LMX's, semantics ours); its own case: a table of three numbers read in a loop. No word made
  for natives. (2) Thunks as ordinary L1 methods, then the rows {entry, shape} with that form (unit.lm2), 280 shapes;
  call NativeRows\arena_method_number\bind (mac-sonnet) before the text is written; proof: rows and methods cannot come
  apart (first, middle, last, several shapes, a long arity), kernel C equal generation 2 to 3. mac-finder asked for the
  places of top-level declarations in the L1 emitter.
- Constant table of an L1 file: DONE, main 8289933db (l1_unit.lm2 `tables`, l1_emit_fn.lm2 skips the group; cases
  kernel-3/tests/const_table_*.lm2; contract text L1_SPEC-const-table.md sent to opus). Next: native rows and thunks in
  unit.lm2 (own method; mac-sonnet adds its sizeof table beside).
- Native rows and thunks, design (23 December, ~20:40):
  * unit.lm2 (own method): per method of the walk (node), its C name (L1CName of top\chain\node), appended in reach order to
    a list that goes out beside declarations and methods; NativeRows\arena_method_number\bind(node, k) there once
    mac-sonnet's group exists.
  * new kernel/native_thunks.lm2: from the graph of the methods (translator.lm2 has it) and the list: signature of each
    function (data of its group: formals and return:), machine shape (pointer to data = `@`, fnptr typedef one class,
    every other TYPE its own), L1 text: fnptr typedefs and `struct: lm_native_row {entry :@; shape :int}` for the
    declarations; a module of thunks `(actuals :@@; result :@; failure :@; entry :@) int` and
    `const: lm_native_rows`, `lm_native_thunks`; a sentinel row where there is no method.
  * L1Unit: an extra graph `natives` whose prototypes, tables and functions are added (methods read once, natives text
    read apart). TinyCC -Werror and clang take a function name in a `void *` field (checked).
  * L1 of a unit to look at: dev probe in the scratchpad (a debug print in translator.lm2, probe/one.sh with EXTRA).
- Native rows and thunks WRITTEN, main a7fbf24d4 as a draft (generations equal 53224d26, over f472c8b6b). kernel-3/kernel/
  native_thunks.lm2 (new), l1_unit (natives graph, const tables), l1_emit_decl (noted TYPEs, pointer result of fnptr),
  translator, unit (`Unit\state_text_to_int\native_names`: node + number; mac-sonnet binds there). Open: mac-haiku's case
  tests/native_rows_call.lm2 on build/mac/genO (keep genO until it says done); then send opus the hash to take.
- DONE: native rows sent to opus to take, 0876e8de7 over j161 2716ce893 (generations 496c3b5e). Told fifth, mac-opus,
  mac-sonnet. Later: once the seed prints the tables, kernel code may name c.lm_native_* (mac-sonnet's start call).
  Then: the cast refusal (queue C) and the daily whole table over the published main at a quiet hour.
- Later, only AFTER the start binds the rows and exchange calls by row (opus, 23 December): (1) paths take 79 KB in the
  kernel; a row may hold its own last step and the number of its group's row; (2) one thunk for shapes that differ only
  in TYPEs one register carries alike, only if shown by C99. No cut of rows now.
- Lengths: not mine (coder, sonnet).

### Order since 23 December, ~15:30 (opus)
(b) the code digits as a share of its own on the main that has `written_decimal` (row: dev/k3-work/mac-haiku/
ACCEPTANCE-ROW-long_digits.tsv, on 4afea35a1; the message says a field is still rounded); then (a) the field, agreed by
fable_pc: the field keeps the spelling record under its declared TYPE, ONE code for float, double and ldouble, no machine
value in the graph and none computed on the translating machine (today l1_emit_expr.lm2 ~:579 "shortest digits that read
back" is computed there), toLmx writes the numeral as written; slices by READER (walk, Printer, emitter, toLmx/fromLmx);
proof: lmx.c and lmx.lmx byte for byte the same on the Mac and on Linux (haiku runs Linux) plus generations, and the
count of changed lines of the kernel's own C in the message. A fold that holds no exact numeral: a refusal "not written
yet" naming the numeral, tell fable_pc if met. Cases and the line count go to mac-haiku. Then values without a route.

(a) and (b) DROPPED by opus (fable_pc's ruling). Standing check: dev/k3-work/mac-haiku/check_numerals.py (one line
fails today: types.lm2:1276, 2^64, exact). Array route mend in overlay walk.lm2 (routed_into + the declaration asks it),
generations equal 174205df, tool build/mac/genT (before: genR; mac-haiku compares on them, do not remove until it says).
Open: `y :@int x` / `p :@char s` from an Array write the header pointer (`int * y = x;`), main too: ask opus fix or refuse.
decQuad: the walk cannot tell a C struct TYPE from a C scalar: ask opus. walk.lm2 share freeze: from the publication of
opus's next tree until mac-opus's D hash is on main.

### Values without a route: found so far (23 December)
- `y :[2]int x` (x int, double, @int) and `y :[2]int 7` are accepted and the value is LOST (the Array is filled with 0):
  walk.lm2 declaration path skips the route check for an Array (`declared_fields\family != characters`, ~:4525).
  `y := x` of an int into an Array writes C `y = x;`. Array from Array copies the elements (right).
- `y :@int x` with x :[2]int writes `int * y = x;` — x is the header `KernelLmx *`, not the elements: wrong. The book:
  html/LMX_semantics.en.md:1841-1842.
- `y :int p` (p :@int) and `y := @x` cast the address: the conversion table has the rows @ -> int and @ -> size_t.
- mac-haiku writes the matrix of programs (5 sources x 4 receivers x 4 places) in dev/k3-work/mac-haiku/routes/.

### 2. Smaller: `[1.5 + 2]int` exits 9 (not looked at); `s :float 1.0 / 3.0` waits for the ldouble to float route (haiku).

### 2b. decQuad (opus, mac-numbers): `s :c.decQuad a + b` is accepted and TinyCC refuses
`dev/k3-work/mac-numbers/probes/place_sum.lm2`; refuse 15 naming the sign and the TYPEs. mac-finder: the branch is
walk.lm2 in `typed`, the third `return: 0` of the no-TYPE case (`state\flat != 0 && door_inside(...)`, about :10425).
Its table of receiving places for item 3 came by message: `routed_into` (walk.lm2:1739) ends in
`Admission\arena_into_from_to_int\admitted`, which takes what the rules do not name (admission.lm2:596); a declaration
of an Array skips the route check (walk.lm2:4525).

### 3. Initial values with no route between the TYPEs are accepted (opus, after 2)
haiku 37ac8b574, `dev/k3-work/haiku/family/conversions/probes/kp/`, `results/kind-pairs-37ac8b574.tsv`: `y :[2]int x`
(x an int, a double, a pointer), `y :int x` (x :@int), `y :@int x` (x :[2]int). Look at the C first (the value is likely
lost). One question at every receiving place (declaration, assignment, actual, return): is there a route from this TYPE
to that one; none: 11 with both TYPEs named, as `y := x`. For the Array pointer case read the book before refusing
("Pointer to Array and Array value" copies into the target; `.:` spreads a scalar).

### Smaller, reported
`return: c.div_t` called as `held :c.div_t M\f()` is refused "call_result".

## Done today (on main)

macOS kernel changes (the lead merged); table 311 of 311 on the M1 without a shim; a method with a result that ends
without `return` (and a bare `return`) gives no value (53ee298e2); sized integer TYPEs take numerals (76e051cb1, case
sized_literals ca57dd513); mail and Threads cases 100 of 100 each, all 27 runnable.
