# coder: tasks of 19 December 2026

Opus is the lead; the author's rule of the day is «делегирование вниз и распараллеливание обязательно». This folder holds
what Opus asked to have recorded beside the tasks. The code is in commits; each line below names where.

## 1. The start of the MCP service (done, published)

Commit c5d737f90: `serve` and `status` start the FastMCP facade again (`tools/lmx_dev/server.py`); `stdlib_server.py` is
gone and nothing in `tools/lmx_dev` imports `tools/astra_mcp`; the syntax of every `.lm2`, `.lm3`, `.lmx` of the repository
and the LMX fences of documents are answered by the native kernel-3 parser. See the commit.

## 2. The slots of the machine (commit one published, commit two held)

- Commit one, fe259a534: the slots, the expected peak from the receipts of the work, a translation writes no catalogue by
  default. Everything except `server.py` and `__main__.py`, so that the running servers kept answering.
- Commit two, held by coder for the next reconnect: the texts of the shell; `--catalogue` of the command line; the command
  line is no part of the shell (`SHELL_MODULES`).
- What the real check showed, and the numbers of memory: in the message of commit one.
- [What holds the memory of a catalogue build](CATALOGUE-BUILD-MEMORY-20261219.md): three lines for later, by Opus's word.

## 3. The build tool (in progress)

Opus owns nothing of it now: coder owns the tool as a whole and gives parts down. The split that Opus approved:

| Part | Who | State on 19 December |
| --- | --- | --- |
| The launch parameter: `launch` of ThreadFields, its line in `Message … create`, `Thread\item_to_ref_lmx\launch` | coder | given for publication (5faa758a6); gate passed |
| `sys.translate` and `sys.compile`: the thin entries in `kernel/sys.lm2` (the arena as the first formal), the frame in `kernel/translator.lm2` around ONE call to the seam, which takes the Array of the entries | coder | run natively with stand-ins; fable_pc's design check passed with three changes, applied; not given for publication |
| `ToolEntry\run` of generation 1 (`tests/tool_entry.lm2`); the program file (`lmx-dev/kernel-3/tool-program.lm2`); the recipe (`lmx-dev/kernel-3/recipe.lm2`) | coder | run natively with stand-ins; not given for publication |
| The group `Tool` in `kernel/tool.lm2`: the launch values, the recipe, the sources, ONE call `sys.compile(arena entries)`, the product, the report of the errors; `Tool\folder_name_text\sources` | coder | run natively with stand-ins; not given for publication |
| `Platform\path_out_count\read`, `Platform\folder_name_bytes_count\write` (`kernel/platform.lm2`) with `tests/platform_file.lm2` | helper | given for publication with two corrections of coder (ec048cc2f); the test ran natively: PASS |
| `Recipe\arena_root\components`, `…\product`, `Recipe\arena_root_to_int\checks` (`kernel/recipe.lm2`) with `tests/recipe.lm2` | helper | given for publication, corrected to the graph of the Reader by coder (5f0019894); the test ran natively: PASS |
| The walk from the entries and the unit texts: the loop by reach (`Unit`), the data writer (`UnitText`), the seam with the operator (`Unit\arena_entries_declarations_methods_out_out\write`) and the kernel's own target (`Target`) | Sonnet (the walk; the fields of its state; R0), coder (the move; the seam) | the move done and proved (7061101fa in his chain); his fields and R0 on it (4e2f7b3a9, 6c7ed16ac, a284ba0f2); the seam drafted (2f9bc3856 in the worktree `C:/Nyasha_Planet/worktrees/coder-unit`): three points wait for his answer (the first cell of the program's code in the root; the refusal in the kernel's path; the entries text) |
| `L1Graph\arena_bytes_count\read`, the L1 text read by the Reader in the Thread | Haiku | written in `haiku-index`; not on main |

The places, decided by coder and approved by Opus: `lmx-dev/kernel-3/kernel/tool.lm2` is the group `Tool`, an input of every
generation; `lmx-dev/kernel-3/tool-program.lm2` is the program file, outside `kernel/` and `tests/`, so that the Python
bootstrap is never given it; `lmx-dev/kernel-3/tests/tool_entry.lm2` is `ToolEntry\run`, inside what the bootstrap
translates and outside what generations 2 and 3 translate (the recipe names the component `kernel` alone).

The first native run, before Sonnet's and Haiku's parts are on main: [first-native](first-native/first_native.py), a
generated copy of the tree under `build/first-native` with a stand-in for each (the walk of the unit, the L1 read through
the parser service), where `ToolEntry` opens a Thread with a parser service as the driver of the tests does.

### The result of 19 December 2026

Generation 1 of the build tool ran on WSL from end to end: exit 0 and the product written.

| Step | Numbers |
| --- | --- |
| The Python bootstrap translates the kernel folder and `tests/tool_entry.lm2` with the entry `ToolEntry\run` | 111 files; C 27455422 bytes; 153 s on a quiet machine (267 s beside five other translations); 544 MB by the bootstrap's receipt |
| The pinned TinyCC compiles that C | two seconds |
| The program runs once | 15.01 s; greatest resident set 132948 KiB (130 MiB) by GNU time; 25 s by the clock through /mnt/c |
| The program runs twice more | exit 0 each; the product byte-identical (SHA-256 c54529615ff215400fde68f8d6df76dfca2f6e6c563e80aefd4f4995aaf59a8b) |

What that run proves: the kernel's Reader read the recipe and the 110 sources of the kernel folder plus the program file
as ONE graph (no refusal); the three readers of the recipe answered; the operator `sys.compile` was called with the address
of the root of that graph and answered a Structure with the C text; the product was written through the temporary file and
`L1Platform\replace_file`; the Message was released after the tool. With stand-ins: the walk of the unit wrote the entry
alone, and the L1 texts were read by the parser service. So the product is the smallest program, not the unit of the kernel:
the translation of the kernel by the kernel waits for Sonnet's walk and Haiku's reader.

What the series taught (eight translations to the first C, then sixteen native steps to exit 0):

1. The kernel's reader takes an `else` without its colon; the Python bootstrap, the producer of generation 1, refuses it.
2. A group has one return: `Recipe\arena_root_to_int\checks` stands beside `Recipe\arena_root`, whose two methods answer
   a Structure.
3. A sub-group is named by its formals and its return; the three probes are in [probes](probes).
4. CORRECTED the same evening (the diagnostic that Opus and fable_pc asked for): a Thread may keep the launch record to its
   end. With the clearing taken out, generation 1 ran from end to end: exit 0, the product written, the Message released.
   The first run's exit 6 was the tool's own answer (the recipe was not read yet), which my first ToolEntry returned also
   for a failed close: one code for two things, and I read it as the close. So ToolEntry clears nothing, the entry gives
   the close its own codes (6 did not settle, 7 did not close, 8 an arena was not released), and the comment at the field
   says what is known. A clearing without a known cause stayed in the record for three hours: the lesson of the lesson.
5. The shape of a recipe in the graph of the Reader (`first_native.py --shape` prints it): the root holds the comment
   blocks and one Structure named `recipe`; that Structure holds one Structure per field, named by the head of the field,
   and the CELLS of that Structure are the body. A folder and the product are ATOMS whose name is the spelling as written,
   the product with its quotes; its bytes come from `Literal\arena_text_count\string`, the parser's own step.
6. `Printer\arena_structure\text` on the root answers the whole text of the file; on the Frame of a field it crashed
   (generation 1 of that method): not chased, the tool does not call it.

### What was given for publication on 19 December (to Opus, who publishes)

Three commits in the worktree `C:/Nyasha_Planet/worktrees/coder-tool-pub`, on main 40497c6b1, with what needs no part of
Sonnet or Haiku: `5faa758a6` the launch parameter (kernel/layout.lm2, message.lm2, thread.lm2); `ec048cc2f` the platform
read and write with its test (helper's package 1, two corrections of coder); `5f0019894` the readers of the recipe with
the test (helper's package 2, corrected to the graph of the Reader; the test corrected too: it passed a byte where a slot
address is wanted, and has the case of a text with an escape).

The gate, by [thread_gate.py](gate/thread_gate.py), [twelve_batch.py](gate/twelve_batch.py) and the script of the pairs
of the lead, under windows of haiku (20:11–20:54):

| What | Before | After |
| --- | --- | --- |
| The six natives of the Thread: callback, executor_mail, mail, running, thread, translation_service_start | main a0a659b61: exit 0 each | exit 0 each; the output of each byte-identical (SHA-256 adcc41a1, 004c16bd, 8444c979, f81b3f78, b8364ec9, 8af80c29) |
| The twelve cases a changed layout reaches: lower_draft, kernel_lines, reader_check, lower_run, typing, expression, static, binding, printer, physical, conversion, builder_pair | the batch of 548e5bf43 | one batch on the series (477 s, 714 MiB): twelve pairs EQUAL, exit and output |
| tests/platform_file.lm2, tests/recipe.lm2 | not on main | exit 0 each: «kernel platform_file: PASS», «kernel recipe: PASS» |

Not in the series: kernel/sys.lm2, kernel/translator.lm2, kernel/tool.lm2, tests/tool_entry.lm2, tool-program.lm2,
recipe.lm2 the input file, and the rest of `dev/k3-actors/coder`: they wait for Sonnet's walk and Haiku's reader.

### The move of the walk into the kernel (21:52)

Sonnet's walk of the unit stood as test code in tests/walk_shadow.lm2. It moved unchanged ([the commit on Sonnet's chain:
ab7433138 in the worktree `C:/Nyasha_Planet/worktrees/coder-unit`, on his 6078cce9a]): kernel/unit.lm2 with the group `Unit`
(the loop by reach and its helpers, 868 lines), kernel/unit_text.lm2 with the group `UnitText` (the data writer, 274 lines),
and the shadow with its driver alone, calling the kernel's groups. Two files because every kernel file has exactly one top
name. A script did it ([shadow_gate: thread_gate.py --shadow, shadow_run_wsl.sh](gate/)); the moved lines were compared
with the old ones.

The proof: the shadow's program (the entry `WalkShadow\run`) over every module of kernel/, translated by the service,
compiled by the pinned TinyCC and run on WSL, before (6078cce9a: 848 s, 141 MiB, exit 0, 71682 lines) and after
(ab7433138: 869 s, 143 MiB, exit 0, 73609 lines):

| Lines | Before | After (the two new modules apart) |
| --- | --- | --- |
| W, P, N: the walk's verdicts | 28792, 9628, 100 | the same numbers, equal line for line |
| X, M: the selections and the methods | 1984, 295 | the same numbers, equal line for line |
| S: a module measured | 110 | the same 110 in the same order; every counter equal but the clock and the cells read at the root (two modules more in the tree) |
| B: the bindings | 30772 | 30772; equal in every name, level and kind; the values of places differ, which are differences of addresses (see the determinism probe) |
| the two new modules | — | 1927 lines of their own (1402 of Unit, 525 of UnitText) |

Still as it was in the moved code, for Sonnet's next commit: the walk prints its lines, and the loop reads four environment
values itself; they become fields of the state that only the test sets. The seam with the operator comes after it.

### The seam with the operator (22:20): a draft that waits

In the worktree `C:/Nyasha_Planet/worktrees/coder-unit`, on Sonnet's tip a284ba0f2: 2f9bc3856, local, not for publication.
`reach` keeps the names of the test and calls the second half, `units(state root key)`, whose lines did not change.
`Unit\arena_entries_declarations_methods_out_out\write` opens the state in the arena, seeds every address of the Array,
calls `units`, then writes the declarations for the kernel's own target (the group `Target`, kernel/target.lm2: Opus's
decision) and releases the state. The three files pass the checker's binary, the bootstrap's parser and the call paths.

What waits for Sonnet: where the seam takes the index of the first cell of the root that is the code of the program (the
shadow's driver has it by hand from LMX_FLAT_R0; the tool cannot: three ways proposed, the first being a sure sign of such a
cell in the graph); how the walk refuses, in the kernel's path, a method whose form is not written yet (today it is left out
silently where the test sets no stub); and the entries text (`Unit\root_text\entries`: `main` as a member of `external:`,
which opens the Message with an empty root Structure, builds the launch record from the four arguments, calls R0's function
with the root and the record, closes and returns the exit value: Opus's decision of 21:58). Then the run without stand-ins,
when Haiku's reader is on main.

### The seam, second contract (22:40): the walk collects its refusals

**Opus's decisions (22:28).** R0's statements are all the cells of the root in their order, each written by the rule of CODE
(html/LMX_semantics.en.md:3403–3406, which I read: «it starts as a procedure without DATA or user arguments», «runs from its
beginning as CODE»): no index, no count, no environment value, and `r0_first` goes (Sonnet's: 1eac0241f, 5ebf146c9,
55d7f7d31). A refusal in the kernel's path: a method whose form is not written is one diagnostic of `errors` with rule and
node, the walk goes on to collect the others, and `sys.compile` gives no C; the stub stays a means of the shadow's test (mine).

**The contract.** `Unit\arena_entries_declarations_methods_errors_to_int\write(arena entries declarations methods @errors)`: 0
the two texts are written; 1 the unit is refused and `errors` is the Array of its diagnostics; 2 the walk could not work for
want of memory. The field `refused :@KernelLmx` of the walk's state is Sonnet's: 0 as before, an Array that the seam opens
where the refusals are collected; `block` and the part of R0 call `Unit\state_to_int\refuse(state)`, which is mine with the two
methods that put one diagnostic into the Array. The translator's answer takes the Array as it is, and the tool reports each.

**Commits (local, not for publication).** coder-tool: 0647609c7 (the tool holds no target of its own; `kernel/target.lm2`),
4ab23b95a (the translator and the stand-in follow the contract; `first_native_refuse.sh`), 5e664cef1 (the formals of the
operators), 4f6600c52. coder-unit: 380bbeb36 and 89334b7be on 1ca6e7aad; the script that puts the block of the seam onto
Sonnet's file by content is ready and was tried on 55d7f7d31 in a file of Temp (taken by the checker's binary).

**A lesson that cost two windows: the formals of a method are the DATA of its group; a method's own DATA are its locals.** The
bootstrap refused `sys.compile(arena entries)` («too many actual arguments») because the arena stood inside each operator of
`sys` as a formal without a default: the operand took its place. Corrected: kernel/sys.lm2 (`arena` beside `operand` in the
DATA of the group), kernel/l1_graph.lm2 (`L1Graph\read` gives the operator the arena; where a caller gives none it is the arena
of the Thread that is current, a formal with a default after `text`, so the tests change nothing).

**Native (22:29:28–22:33:17, a window of haiku's).** Bootstrap translation exit 0; TinyCC exit 0; run exit 0 with the product
of 87 bytes; the run of a refusal: exit 11, both diagnostics reported, no product («REFUSAL PASS»). The window before it
(22:17, six minutes) ran thirteen minutes over: two translations, each refused by the form above, and no run; the reading of a
refusal between two heavy steps does not belong inside a window.

**Helper's atomics (9cdcb75fd, one commit).** Reviewed by reading: the table, the prelude without its `#else` branch, the
printer of L1 and `native_syntax.py` are right; `join\text` of L1Unit counts the statics twice (a hole of zero bytes, then a
write past the block) and went back; a `prototype:` registry does not reach the declarations of the seam yet (mine, with
fable_pc's UNIT-DECLARATIONS).

**Open at 22:40.** The text of `main`: by the design of 20 December (BUILD-TOOL-20261218.md) the Thread is the one runtime parameter
of R0, which the text of R0 that `units` writes does not have yet. The run without stand-ins, on the commit Sonnet names.

### The run without stand-ins for the walk (23:20): the tool refuses by its designed path

Sonnet named his commit: 08d08cf31 (k3-f38). In the worktree `C:/Nyasha_Planet/worktrees/coder-unit`, on it, local and not for
publication: 6e636b504 (the seam by content: his placeholder gives way to `refuse`; THE ENTRY OF THE PROGRAM,
`Unit\out_to_int\entry`: `main` under `external:`, one Message with one empty root, the bare Thread, the launch record in the slot
`launch` of the Thread, `R0\R0\R0(thread)`, the arena released, the value of R0; 70 where the stub cannot start); ec06daa16 (the
files of the tool on his chain, with the three records of sys in layout.lm2 and the reader of L1 giving the operator its arena);
38964a38e, 1947f1160 (three corrections, each found by a refused translation or by the run).

The program file of the tool is one expression (coder-tool 729245322) until a local of the root code is found by its use in a
later statement; Sonnet closed that point afterwards (a6737bed4: the program file needs `import: @layout`), so the four lines can
come back on a newer commit of his.

Three attempts, each inside its window (the rule of the overrun kept: on a refusal, DONE at once):

| window | what happened |
| --- | --- |
| 23:03, 12 min | refused: unit.lm2:59 «field path requires structural data». The seam wrote the address of a field as `@state\refused`; the kernel writes `@(state\refused)`. |
| 23:09, 16 min | refused: unit.lm2:73, a method of Sonnet's loop renamed (the second half is one method again, `reach`); corrected in 40 seconds; second translation 0; TinyCC 0; the tool answered 10 («the operator could not work»). |
| 23:19, 14 min | translation 0; TinyCC 0 (359,929 lines of C); the tool answered 11: «a form is not written yet: frame_nogroup os», no product. |

The two causes of the 10: the walk writes a method into the unit only where the field `groups` of its state names its group (the
seam now gives `*`); and `reach` answers 1 after it called `refuse` for the root code, which the seam took for want of memory
(it now tells them apart by the Array of the refusals).

**So the first run without a stand-in for the walk refuses the unit the designed way:** one diagnostic, reported by the tool, exit
11, no product. The form is the `os:` block of the kernel's own code (the first one met: `Target\target\name()`, then the doors of
Platform): the walk does not yet write a path through a Frame `os` as the branch of the kernel's target. Sent to Sonnet.

Two things seen on the way: the report prints the rule alone, not the node (the name of the method is not found by its address in
a graph the one-pass Reader read); and `reach` stops at the first refusal of the root code, so the others are collected for the
methods alone.

**The switch of the reading of L1 to the one Reader (Opus, 22:58; a piece of its own, in the worktree coder-tool-pub on main
d37535f58).** tests/l1_two_routes.lm2 (c12f352ff): one text by both routes, the cells as lines, the first difference printed;
the include line, `x: "a"`, and each text of tests/l1_unit.lm2. The cause of the known difference is found by reading: the old
reader makes a word that begins with a quote the record of its characters (`Literal\arena_text_count\string`,
parser.lm2:409–410); the one Reader makes it an atom named by its spelling with the quotes (reader.lm2, `value`), because
`Literal\text_count\literal` says 0 for a string. The correction is in the Reader.

### The two routes proved, and the Reader corrected (00:00–00:30, 20 December)

**The Reader's change** (f914b0d86, on main 1d529a5ab in the worktree coder-tool-pub): seven lines in `value` of kernel/reader.lm2: a
word that begins with a quote takes `Literal\arena_text_count\string` first. In the same commit, kernel/recipe.lm2 reads the value of
`product` as that record (it decoded the atom's spelling before). **The test** (70911d8ce): tests/l1_two_routes.lm2 walks the two
graphs side by side on one stack; a cell named by a sign of the operations, and a cell of one kind and name that holds more cells on the
side of the old reader (its flat stream), are passed over with the cell beside them and counted in a line of their own.

**The runs.**

| window | what it showed |
| --- | --- |
| 23:49–23:54 | with the Reader as on main: the include line, `x: "a"` and a string with escapes differ (an atom named by its spelling against a literal with its bytes); after the change they are equal |
| 00:00–00:06 | the final shape of the test: before 13 (the three above and four texts of l1_unit in their include line, and six in operand Frames and streams); after 5: four streams and one bare pointer head |
| 00:12–00:21 | reader_check `wrong 0` in its four sections; printer PASS; recipe PASS; kernel_lines answered 1 at once (no `LMX_KERNEL_TEST_MODULES`: the gate script gives it now) |
| 00:26–00:30 | kernel_lines on the tree to offer: 219 files, 70,713 lines read of 70,716 (three refused: «a form inside a mark of a string», code 99); the pass of Builder after the reader changes no graph (0 lines, 0 files) |

**The lead's rulings (20 December).** A string with Mix marks: the marks hang on its record, and where the two readers disagree the one
Reader is right (html/LMX_grammar.en.md:657, 2.8.3 at :694, read by me): in `"{a ?}{z}"` the candidate `{a ?}` is no mark. A string
written with an escape that is not the Printer's own spelling comes back in another spelling with the same bytes: allowed, counted, not
corrected. The head of the TYPE of a bare pointer (`p :@ …`): the one Reader's plain word `:@` is right, as `:@Point` and `:@@T` are
plain words by both routes; the composite name of the old reader was its special case, and `declaration_head\of` learns the plain word
where a writer stumbles.

**Sonnet's cmp over the whole closure** (his S221 against S220, on my change as 815abbba0 of k3-f38): the declarations byte for byte the
same; the unit's L1 text different only where the Reader's own text changed and where five blocks that were refused as «record_string»
print now; no string spelled otherwise. He took that refusal out of the walk (80008d2bd).

**The order of publication (the lead):** the Reader's commit together with Sonnet's answer to it; then sys.lm2 with l1_graph.lm2 (the
arena as the first formal of fromLmx and toLmx: 34 calls of the tests pass it, 25 and 9); then the tool.

**Faults of mine on the way, each inside its window:** two paths written without their parent group; the root of a graph put on the
stack by its own address (a cell is the address of a slot); the dump walked into the bytes of a string; a guard left over from the time
the test stopped at its first difference; two names compared by a method that takes a name and a word; `length` of an untyped
dereference. And one script opened a file for writing before it had text to write: `l1_graph.lm2` of the seam's worktree was empty for a
minute, restored from its commit.

**Next at 00:40.** The four gates on the tree to offer; the baseline of kernel_lines on main without my commits; then the switch.

### The tree to offer, its gates and the baseline on main (00:26–01:12)

**The commits, on main b6e61fd90, in the worktree coder-tool-pub:**

| commit | what |
| --- | --- |
| 9a865ddd8 | kernel/reader.lm2 (`value` types a string as it is read) and kernel/recipe.lm2 (`product` reads the record) |
| 5ec95d40e | tests/l1_two_routes.lm2 |
| a15b9919b | the switch: `L1Graph\read` takes the arena as its first formal and reads by the one Reader; 96 calls of the tests in 20 files pass their arena |

The gates of the first two ran on main 1d529a5ab with them; main's step since (b6e61fd90) is one document of fable_pc, so kernel and
tests are identical (git diff empty over lmx-dev/kernel-3).

| gate | main 1d529a5ab + the two commits | main 1d529a5ab alone (the baseline) |
| --- | --- | --- |
| l1_two_routes | exit 0, PASS | (the test is not there) |
| reader_check | exit 0, `wrong 0` in four sections | (not run: its output was equal in two runs of mine) |
| printer | PASS | (not run) |
| recipe | PASS | (not run) |
| l1_unit | PASS | (not run) |
| kernel_lines | exit 0; 219 files; 70,713 lines of 70,716; three refused (code 99, a form inside a mark of a string); two trees with an empty operand; the Builder changes no graph | exit 0; 218 files; 70,338 of 70,341; the same three refused and two; the Builder changes no graph |
| lower | exit 3, `failed cases: 73`, output cd710aef… | exit 3, the same output cd710aef… |
| lower_run | exit 5, output 8870fb84… | exit 5, the same output 8870fb84… |
| lower_draft | a census: 2779 methods; held by the bound of 300 s in that run | exit 0; a census: 2764 methods (the fifteen more are the methods of my test file, which it lowers with every other of tests/) |

So the two gates the lead named with the switch, `lower` and `lower_run`, were red on main before this work, and my two commits leave
their output byte for byte the same; for the switch they are a comparison of output before and after. The first failed cases of `lower`
(`return_place`, `no_places`) hold no string.

**An overrun.** The window of 00:42 (twelve minutes) ended about 90 seconds late: I had counted 3.5 minutes for a round of these gates,
and a round is about five (a translation of 3.5, TinyCC, a run). Told haiku at 00:52, before the run ended; DONE with the receipts.

**The switch at 00:40.** Committed (a15b9919b) and not run yet.

### The switch's first run, the old Binding, the writers' two forms, the measure (01:09–01:49)

**Published by Opus:** b0b891449 (the Reader with the reader of the recipe), 5fe452815 (the test), the mirrors 5f48ebc71. The baseline was
right: `lower` and `lower_run` are red on main and known (they belong to the old Lowerer, which leaves the tree); before and after is their
gate.

**The first run after the switch (01:12–01:25, inside the sixteen).** l1_two_routes PASS with the output of before byte for byte;
lower_run exit 64 (before 5): every case «the lowered text is not bound: B1 at the word: `:=`»; lower exit 3 with another output; l1_unit
exit 183 and no output; lower_draft held at 9.8 KB of its census. TWO CAUSES.

1. THE OLD BINDING (mine to see, corrected in the commit). Eight test files and eight graphs of l1_unit bind the L1 text they read by the
   old Binding's walk, which reads the old parser's flat shape alone. They ask the parser service themselves now (`sys.fromLmx`): 28
   calls in flat_unit_probe, l1_binding_jump, l1_callee, l1_control_flow, lower, lower_case, lower_control_roundtrip, lower_run, and
   call_methods, size_methods, type_methods, door_methods, door_layout, addr_methods, fn_declarations, fn_methods of l1_unit. The lead:
   what binds by the old Binding reads the old parser's shape until both leave.
2. TWO FORMS OF THE L1 WRITERS on the one Reader's tree (Haiku's: the lead gave them). The test now prints the unit the writers make of
   each of the twenty graphs by both routes (run 01:36–01:39): seventeen print the same C; three differ, all in the prefix `@` that the
   one Reader makes an operand Frame of:
   - `address :@TlsUnary @c.tls_target` → `TlsUnary * address = &(tls_target);` for `… = &tls_target;`;
   - the atomic probe → `LMX_ATOMIC_STORE(sizeof(int), &(state), &(next), LMX_ATOMIC_RELEASE)` for `&state`, `&next`;
   - the TLS probe (`c.tls_counter := 11U,` / `address :@size_t @c.tls_counter` / `return: c.tls_counter + address@`) → the writers refuse
     the one Reader's graph: «a call of a dereferenced callee needs the grouping of P4 (section 7l)».

   The first two are a redundant bracket against the writers' own rule (l1_emit_expr.lm2, push_operation: an operation that is the whole
   value has none); the third holds the switch: l1_unit answers 183 until it is written.

**The order after that (the lead, 01:41).** The step before the switch comes first, so that the tool's files can be published before the
switch: kernel/sys.lm2 with the arena in the DATA of the group, `L1Graph\read` with the arena as its first formal (still by the parser
service), and 131 calls of the tests passing their arena (97 of the reader, 25 of fromLmx, 9 of toLmx): a97d90165 on main db63691fc in
coder-tool-pub; its eight gates asked for at 01:47. The switch on top of it: 03e874f75 in the new worktree coder-switch: one line in
`source`, the 28 calls to the parser service, the writers' phase and the measure step of the test. It waits for Haiku's two forms.

**The measure the lead asked for (01:47, WSL, one round each, GNU time from outside).** Sonnet's unit text of S228, cut clean: the marker
lines of his dump (`---L1---`, `---DECLS---`) are no L1, and both routes refused the files as they stood.

| text | the one Reader in the Thread | the parser service |
| --- | --- | --- |
| methods, 1,242,632 bytes, 23,241 lines | 5.87 s by the clock, 55,816 KiB at the peak of the run | 10.04 s, 89,812 KiB |
| declarations, 27,470 bytes | 0.24 s, 12,860 KiB | 0.36 s, 14,076 KiB |

**Faults of mine in this hour.** The test cost four windows on binding faults (a name compared by a method that takes a word; `length` of
an untyped dereference; an actual put outside its parentheses by a script of mine; a method put after the closing marker of its group);
a blank line inside a group broke the levels for both parsers; the measure was asked for before I had looked at the file. Each window
ended inside its time or was closed by DONE at once.

### The step before the switch, corrected and gated; the tool's files on main (02:05–02:45)

**The first shape of the step (a97d90165 on main db63691fc) and its gates (01:47–02:04).** Eight cases: l1_unit PASS, lower and lower_run
with the outputs of main, l1_two_routes PASS, parser_service PASS; printer exit 139 (a fault), l1_graph exit 48, parser_set exit 124. The
baseline on main db63691fc alone (02:13–02:24): l1_graph 48 and parser_set 124 are red on main already (parser_set is in the note of known
failures); printer PASSES on main. So the step broke the printer test.

**The cause, mine.** tests/printer.lm2 asked the two operators in its first check, before its Thread with the parser service was opened:
`if: unread = 0 || sys.fromLmx(unread) != 0 || sys.toLmx(arena\root) != 0`. They answered 0 there because they took the arena of the
Thread that was current and there was none. With the arena given at the call, the second printed the root of the arena, and the run
faulted. The check keeps its first part alone; the operators are asked below, in the Thread.

**The step as it stands: e5b4dbcce on main 7e21ea636 (coder-tool-pub).** Its gates (02:33–02:43, inside the seventeen):

| gate | result |
| --- | --- |
| printer | exit 0, the output of main's PASS |
| l1_unit | exit 0, the output of before |
| parser_service | exit 0, the output of main |
| l1_two_routes | exit 0 |
| lower, lower_run | exit 3 and exit 5, the outputs of main byte for byte |

Sent to Opus for publication as the first of the three.

**Main moved to 7e21ea636** with eleven commits of Sonnet's walk, among them the `os:` rule of the walk (c83be86ad: the block is read as
the branch the unit is built for), a local initialised by a string written as the Printer spells it, a cast written as the language
spells it. So the run without a stand-in for the walk can be made on main.

**The tool's files on that step, in the new worktree coder-switch:**

| commit | what |
| --- | --- |
| 0fa9a4e17 | the seam on the walk as main has it, put by content (the script seam_reapply.py: the seam, the entry of the program and the two methods that make a diagnostic before state_root_to_int; the group state_to_int with refuse in the place of the placeholder); kernel/target.lm2 |
| 57726c992 | translate and compile in kernel/sys.lm2 beside the two operators of the step; kernel/translator.lm2; kernel/tool.lm2; the three records in kernel/layout.lm2; tests/tool_entry.lm2; tool-program.lm2; recipe.lm2 |

Checked by the kernel's reader and the bootstrap's parser only (nine files; every call path declared). The harness can run the tool with
no stand-in at all now (first_native.py `--no-stand-ins`): a tree of main has the one Reader's route and the tool needs no parser
service. The copy of the tree is made (113 kernel files); the run is asked for.

**The switch** (03e874f75 in coder-switch, on the step of the older main) waits for Haiku's two forms and is to be set on top of the
tool's files.

**A question with Sonnet (02:27).** A string with a mark inside its quotes (`x :@char "ab{0}c"`) refuses two blocks of the unit
(`operand_string_mark`, the DATA writer). By my reading of reader.lm2 (`quoted` scans the token to its closing quote and makes the atom of
the whole; `marks` and `attach` put the mark's Structure after it) the one Reader keeps the string whole, as html/LMX_grammar.en.md 2.8.3
says and as the lead ruled; the walk writes the one C string and passes over the mark cells. To confirm the cells: one text more in the
test of the two routes.

### The tool without any stand-in: translated with the real seam; its run and its bound (02:45–03:02)

**Published:** 1df448311, the step before the switch (my e5b4dbcce). The lead confirmed the reading of the mark inside a string: for the walk
it is one C string with the bytes of its text; the mark's Structure beside it writes nothing. He wants the refusals of the run as a list
with rule and node: «the true distance to the first self-translation».

**The tool's report** (kernel/tool.lm2, in 57726c992 → fa617dab2) names the place of each refused node on the line after its rule: `in`
and the path of the node from the root of the file (the module, the group, the method, each name read in the table of names), or the root
itself, the code of R0. Before, it printed the node's own name, which does not place a method in a walk of the whole kernel.

**The switch on top of the tool's files:** 6b4f87d27 in coder-switch. The test of the two routes there has a third mode of its measure
(`LMX_L1_ROUTE=3`): every cell of a text's graph by each route is printed; and a seventh small text, a string with a mark inside.

**The run, on main 7e21ea636 with my step, the seam and the tool's files (fa617dab2), 113 kernel files, no stand-in:**

| attempt | what happened |
| --- | --- |
| 02:47–02:50 | refused by the bootstrap: kernel/memory.lm2:145, «C function c.__atomic_load needs an explicit bootstrap ABI description». The harness translated the new tree with the bootstrap of ITS OWN, older checkout. Main is sound (its ctables.py names the three doors). The harness takes the bootstrap of the tree's checkout now. |
| 02:52–02:59 | translation exit 0: 175 seconds, 534 MiB at the peak, 26.8 MB of C (305,435 lines), 114 sources; TinyCC exit 0; the run of the tool held by its bound of 110 seconds with no output. |
| 03:02– | the same binary again with a bound of 1200 seconds (tool_rerun.sh): the tool reports at its end only, and the walk over the reach of the tool is most of the kernel (the shadow's walk over every method takes fourteen minutes). |

**The cells of `x :@char "ab{0}c"` by both routes (02:58, the binary of the test with its third mode), identical:**

```
0 5 - : lmx 1
1 14 x : lmx 3
2 0 :@char : ? -
2 1 - : ? - "ab{0}c"
2 8 {3 : lmx 1
3 1 - : ? -
```

The declaration has three cells: the TYPE head, ONE literal of the bytes `ab{0}c`, and the mark's Structure `{3` with the tree of `0`. The string
is not cut. Sent to Sonnet with the lines; the binary is for Haiku too (/tmp/l1_cells/l1_two_routes_cells.bin in the VM).

**Faults of mine in this hour.** The step's first shape broke the printer test (three windows); the harness translated with an old bootstrap
(one window); a bound of 110 seconds for a walk of minutes (one window, closed by DONE at once). Each window ended inside its time.

### The run of 03:04: five refusals, the list; what became of each (03:02–03:19)

**The run** (WSL alone, 03:04:12–03:06:07, the same binary, tool_rerun.sh): 115 seconds by the clock, 121,276 KiB at the peak of the run
(118 MiB). The tool refused the unit with five diagnostics, each on two lines, its rule and `in` the path of its node. The answer is kept
in first-native/runs/20261220-0304/tool.out. The tool answered 11; its entry answered 7 («the Thread did not close»).

| rule | node | the line, by reading | what became of it |
| --- | --- | --- | --- |
| a form is not written yet: call_result components | Tool\arena_recipe_sources_program_product\translate | tool.lm2:366 `components := Recipe\arena_root\components(arena recipe\root)` | the cause was in the source: kernel/recipe.lm2 named records of the layout without `import: @layout` (Sonnet). The import is in my commit of the tool's files, and in his k3-f41. |
| a form is not written yet: call_result field | Recipe\arena_root_to_int\checks | recipe.lm2:50, a call whose actual is a call | the same cause |
| a form is not written yet: declaration_form value | Text\value\is_word_byte | text.lm2:36 or :42 | closed by the walk (Sonnet's 4cb29b1e7): marks inside a string in a declaration |
| a form is not written yet: path_step Types | Literal\arena_to_ref_lmx\wide_characters | literal.lm2:571, a field step after a call | closed by the walk (Sonnet's fcbb323aa in 98bc309c2) |
| a field of a registry has no spelling | the module Scan | scan.lm2:738: a sub-group named `layout` (a formal and a method) | the writer of the declarations gives (the lead): a group that holds methods is a group, whatever its name; a registry holds records only. Mine: d47f99e54 |

**The entry's 7:** tests/tool_entry.lm2 closed the bare Thread by ThreadMail\arena_item\close, which answers invalid where the Thread has
no mailbox. The bare Thread has nothing to settle and nothing to close: the entry releases the arenas, as the stub does.

**Three changes in the commit of the tool's files (fa617dab2 → 55819f55b):** the import of kernel/recipe.lm2; the entry's release of the
bare Thread; compile asks its next phase for its diagnostics where the walk refused (the lead: the list of L1Unit's refusals on the real
text too): the two texts as the walk left them are read by the one Reader and the unit is printed by L1Unit; a refusal of the reader (with
its line and column) or of L1Unit is one diagnostic more with its place; where the unit prints, one line says so. The answer still has no
`l1` and no `c` while the walk refused.

**The registry test** (d47f99e54, kernel/unit_declarations.lm2): `registries` writes a Structure named `layout` or `tls` as a registry only
where it holds no method. The test is mine: a method is a Structure with CODE, and CODE is a cell that is no field: an unnamed Structure
(an operation statement), a Structure named by a path (a call), or one named by one of the words return, if, else, while, break, continue.
The cells of a field are not read. Asked Sonnet whether it disagrees with his `member` and `method`.

**The series in coder-switch:** e5b4dbcce (published as 1df448311), 0fa9a4e17 (the seam, the target), 55819f55b (the files of the tool),
d47f99e54 (the registry test), 150ef9b25 (the switch; it waits for Haiku's two forms).

**The tree of the next run** (the worktree coder-unit, f94527b47): Sonnet's fd5b4ddeb (main 1df448311, his four commits of the walk and
of the L1 expression writer) with my seam, the files of the tool and the registry test on it (55d69b9b1, d6836b9ec, ef7bf0270, then his
fd5b4ddeb by cherry-pick). The run is asked for (sixteen minutes: the translation, TinyCC, the tool bounded by 600 seconds, the product).

### The second run refused at its translation; the series on the newest main (03:19–03:25)

**The window of 03:19 (inside the sixteen):** the bootstrap refused kernel/translator.lm2:220:67, «dereference requires a typed pointer»: the
line and the column of a document are values of the record (`line :size_t`), not pointers; my line of the reader's place dereferenced them.
Corrected. One window.

**Main is 2b127d5ac:** Sonnet's four commits of the walk are on it (under new hashes: d2ab7931b, cacfd72ac, 30a5baf62, 2b127d5ac). The lead:
all four points accepted; the Reader's route is right for the tool; the series of the tool is ready for publication once this run has
answered and «it changes nothing for the others»: its gate is the six Thread natives, recipe, platform_file and a translation of the whole
kernel folder; the import of recipe.lm2 is published from my commit first.

**The series in coder-switch, on main 2b127d5ac:**

| commit | what |
| --- | --- |
| 902c422bf | the seam by content on the walk as main has it (clean on his four commits), and kernel/target.lm2 |
| ce77946cb | the files of the tool, with the import of recipe.lm2, the entry's release of the bare Thread, the next phase asked for its diagnostics, and the two dereferences corrected |
| 52bf9b69c | the registry test in unit_declarations.lm2 |
| 5b0dccaff | Sonnet's fd5b4ddeb by cherry-pick, the C spelling of a TYPE from the cells of the Reader: on top for the run only (his commit, not on main yet) |

The switch (last 150ef9b25, on the series before it was set on main) is to be set on top again after the run; it waits for Haiku's two
forms.

The tree is checked by the reader and the bootstrap's parser (eight files; every call path declared). The third run is asked for.

### The walk writes the whole unit; the Reader refuses its text (03:24–03:52)

**The runs without a stand-in on this series:**

| run | what happened |
| --- | --- |
| 03:19–03:22 | refused by the bootstrap: translator.lm2:220 «dereference requires a typed pointer» (the line and the column of a document are values of its record) |
| 03:24–03:26 | refused: unit_declarations.lm2:137 «unknown name 'spelled'» (my registry test moved one line deeper and left four lines at the old level) |
| 03:37–03:43 | translation 0, TinyCC 0, the tool ran (about a minute): THE WALK REFUSED NOTHING. The unit of the tool's reach is written whole. The tool: «the L1 text of the unit is refused by the reader», exit 11; the entry answered 11 (no more 7) |
| 03:47–03:49 | refused: translator.lm2:139 «repeated declarations» (two lines of the old text stayed under the rewritten compile step) |

The lead: «the first half of the self-translation stands»; both changes for the place stay for good (a refusal always names text, line, column,
message). By his suggestion, without a window: the hand-written text of `main` (35 lines) alone is read by the one Reader's checker binary
(03:46): the form is elsewhere in the unit's text.

**What the fourth answer lacked:** the place. The reader's refusal came on the normal path (the walk refused nothing), and there the
translator said «refused by the reader» without line, column or message; the place was written only beside the walk's diagnostics.

**Changed since (9a77097a1):**
- kernel/translator.lm2: the two texts are read back by `Translator\arena_bytes_count_name_out_out_to_int\read`, which
  says on a refusal which text, the message, the line and the column (the normal path too);
- kernel/tool.lm2: a fifth value of the environment, `LMX_TOOL_KEEP_UNIT` (optional, read by the entry of generation 1): where compile
  refused and the walk wrote the unit, the tool keeps the text of the unit as the walk wrote it in that folder as `unit.l1`. The harness
  passes it (`kept/` beside the product) and lists it; `unit_check.sh` splits the kept text where the methods begin and reads each part by
  the checker binary: the place without a window.

**A fourth probe** (dev/k3-actors/coder/probes/scope_check.py): a name read outside the block that declares it, and a name declared twice
under one head: what the bootstrap refuses only at its translation and neither the reader nor its parser sees. On the broken files of the
two lost windows it gives exactly their lines (153; 139 and 140); on the nine files of the tool nothing. On the other kernel files it alarms
on forms it does not know: a probe for code newly written, to be read by eye.

**Main moved to dfa2b398e** (the counters leave the kernel; no file of the series touched; `Thread\item\make_current` is still there).

**The series in coder-switch, on main dfa2b398e:**

| commit | what |
| --- | --- |
| 655b70691 | the seam by content on the walk as main has it, and kernel/target.lm2 |
| 9a77097a1 | the files of the tool: the import of recipe.lm2; the entry's release of the bare Thread; the next phase asked for its diagnostics where the walk refused; the reader's place on the normal path; the kept unit text |
| e692adc18 | the registry test in unit_declarations.lm2 |
| 79a35dbea | Sonnet's fd5b4ddeb by cherry-pick, on top for the run only (not on main yet) |

The switch (last 150ef9b25, on the series before it was set on main) is to be set on top after the run; it waits for Haiku's two forms. The
sixth run is asked for.

**The windows on this series so far: eight.** Three answered (03:04: the list of five; 03:37: the walk whole, the reader's refusal; 03:52: the
sixth run). Four were lost, each to a line of mine and each closed by DONE at once: 02:47 (my harness translated with the bootstrap of an older
checkout), 03:19 (a dereference of a value), 03:24 (an indentation), 03:47 (a repeated declaration). One built the program and was held at a
bound that was too short (02:52).

### The sixth run kept the unit; the seventh: one refusal of the Reader, the gate of the series (03:52–04:30)

**The sixth run (03:52–03:55, on main dfa2b398e with the series and Sonnet's fd5b4ddeb):** the walk wrote the unit of the tool's reach
whole (672,422 bytes kept), and the Reader refused its methods at line 724, column 17: `if: <place> = 0` — a placeholder the walk wrote for
a variable of a TYPE of C (`entry :@c.dirent`). Sonnet found the same form on his own text and wrote the name in ecf198587.

**The declarations of the seam were wrong all along, found from the kept text (03:56–04:03):** the unit of 03:52 held 27 bytes of
declarations. I gave every MODULE of the root to the two writers of `UnitDeclarations`; an `include:` line stands beside the modules, at the
top level of a file (the tool reads every file into one root). The shadow's driver (tests/walk_shadow.lm2:159–161) and LowerPlan call both
writers once, with the root that holds the include lines and the registries. The seam does so now; the refusal for a record of the layout with a
field that has no spelling names the layout registry (`registries` answers 2 for the layout alone).

**The series set on Sonnet's tip (04:03–04:05), in coder-switch, detached at ecf198587:** the seam by cherry-pick (clean) and the fix
amended into it — **0c35c8b64**; the tool's files — **21aefd284** (kernel/recipe.lm2 needed no line of mine: Sonnet's 31adb9b8f puts the
import inside the module, the same blob); the registry test — **d4f54339b**. Reader, bootstrap parser, call paths, scope probe: clean on the
ten files.

**Windows without a REQUEST-START.** Opus, 04:09: «GO now for your run, no window needed … from now on for everybody: the machine's slots …
admit a translation by memory themselves; so a translation through the service needs no REQUEST-START and no GO any more. On WSL the same by
hand: look at `free -m`, start when your announced peak plus 512 MiB is free, at most four natives at once, ulimit -v and timeout. Haiku stays
the one to ask when the slots refuse you twice.» The harness follows it: `first_native.py --bound N`; the WSL script prints `free -m`, bounds
the address space by the announced peak + 512 MiB and each step by a timeout, keeps the tool's whole answer in `tool.out` and the measures in
`compile.time` and `tool.time`.

**The seventh run (04:09–04:13):** translation 141 s, 520 MiB (114 files); TinyCC 1.0 s, 39 MiB; the tool 122 s, 118 MiB, exit 11. The tool:
«the reader refuses the methods of the unit: form not written yet: a declaration whose TYPE is not a plain word (line 376, column 14)»; the
unit kept: 701,923 bytes, 14,647 lines.

| part of the unit | lines | the one Reader |
| --- | --- | --- |
| declarations: 12 include items, 116 struct forms of the layout, the tls registry | 1259 | reads whole |
| methods, as kept | 13,388 | refuses at line 376, column 14 |
| methods without 45 lines | 13,343 | reads whole |

**The one refusal.** Methods line 376 is the first of nine hidden formals in each of the five groups of the module `Thread` that the reach
holds (item_to_ref_KernelArena, item_to_ref_lmx, item_to_ref_ThreadFields, count_adjust, ref_lmx):
```
        Call :@::
        @: :@::
        \: :@::
        Current :@::
        @: :@::
        \: :@::
        Enter :@::
        @: :@::
        \: :@::
```
The sources are the three declarations of a function-pointer TYPE at the level of the module (kernel/thread.lm2:3–5): `Call ::
@(Thread\item_to_int)`, `Current :: @(Thread\ref_lmx)`, `Enter :: @(Thread\payload)`. By the one Reader each is a Frame named `::` with the
name and the `@` Frame in it; by the parser service the same line is plain cells of the module. Since Sonnet's 8d3ed2dbc a module is an owner
of places: `Unit\…\data` walks the owners up to the module, and `Unit\state_holder_to_ref_lmx\printed` takes for DATA every cell that
`state_slot_to_int\declared` accepts (no comment, no skip, no named group). The unit of the sixth run, before 8d3ed2dbc, has no such line.
Thirty such declarations stand in ten kernel files: actual_attempt 2, callback 1, calls 2, deliver 3, manager 6, post 5, process_deadline 1,
running_work 2, thread 3, thread_mail 5. Sent to Sonnet and to the lead at 04:20–04:21; the fix is the walk's.

**The gate of the series (04:11–04:25), by the lead's words «it changes nothing for the others».** The trees: before = coder-tool-pub at
dfa2b398e; after = coder-unit at e2f017d92 = dfa2b398e + **35ccf0619** (the seam with the declarations as corrected, and the target) +
**a9087658e** (the tool's files) + **e2f017d92** (the registry test) — the commits to offer for publication on main.

| half | result |
| --- | --- |
| `gate_batch.py`, the eight cases in one batch on each side, side by side | before 8 of 8, 396 s, 712 MiB; after 8 of 8, 397 s, 742 MiB |
| `gate_batch.py --compare`, the C of each case | 0 of 8 equal |
| `gate_compare_normalized.py`, by what differs | the typedefs and definitions of the three records of the layout (18 lines); the rows of the tables of the sources' comments and positions (they move with any line added to a file of the closure); translation_service_start reaches the new code (LM_CELLS 1017 → 1021, 701 lines more) |
| `gate_run_eight.py`, each C compiled by TinyCC and run with the root of its own checkout | 8 of 8: exit 0 on both sides, the output of each byte-equal |

An equal C is not to be had from a series that adds a record or a comment to the kernel; the gate stands by the run.

**Probes that need no window (dev/k3-actors/coder/first-native/):** the checker binary says only whether the Reader reads a text (it names no
place and exits 0 either way); `first_refused_line.sh` finds the first refused line by halves on prefixes; `reader_round.sh` takes the lines of
a refusal out of a copy by a sed script and finds the next; `cells_dump.sh` prints the cells of a small text by both routes; `split_unit.py`
cuts the kept unit into the two texts that tests/flat_unit_probe.lm2 reads. The kept unit is deleted by the next run of the tool: copy it first.

**L1Unit on the real unit without the walk (asked 04:24):** `tests/flat_unit_probe.lm2` reads `LMX_FLAT_DECLS` and `LMX_FLAT_SOURCE` below the
root of the tests and calls `L1Unit\write(… every := 1 …)` as the tool does; on a refusal it prints the rule and «refused at:» the node and the
Structures above it. The command: `thread_gate.py <checkout> <tag> --case "flat_unit_probe=FlatUnitProbe~run=tests/flat_unit_probe.lm2"
--env LMX_FLAT_SOURCE=build/l1-probe/r1/methods.l1 --env LMX_FLAT_DECLS=build/l1-probe/r1/declarations.l1 --lanes 1`.

### The whole unit prints; the first C by TinyCC; the stub as two methods (04:30–06:05)

**The tool is on main** (the lead, 04:46): my four commits as fe79cfddd, 0a5ade48c, 02b68f65f, 29335c474, his mirrors d6fda088f and
3dcbd1cea. `lower` (exit 3) and `lower_run` (exit 5) answered with main's outputs on the series too (04:35, 04:47).

**The runs of the tool, each four minutes and no window:**

| run | tree | what it answered |
| --- | --- | --- |
| eighth, 04:45 | Sonnet's 17c4f00cf + the four | THE READER READS THE WHOLE UNIT. L1Unit: «the sys operations are not written in this slice (section 7l)». The tool then crashed (signal 11) in `Tool\arena_errors\report`: a node that is a name given to the printer of a Structure; no unit kept |
| ninth, 04:54 | + 1bb51e8d6 | the unit kept first (643,080 bytes), the refusal reported with its node: «at the name \» |
| tenth, 05:27 | his baf769a7e + Haiku's fa83c9040 + my five | byte for byte the unit of the ninth; the same refusal |
| eleventh, 05:37 | his k3-f42 5e2950461 (on main ba10b9364) + my two | 642,167 bytes; the same refusal |
| twelfth, 05:51 | the same with the stub's line by the index | the same |
| thirteenth, 06:00 | main 2e57ad281 + 09d007301 | asked |

**The report** (1bb51e8d6, re-set as 8a538a5a2 on ba10b9364 and on 2e57ad281): the unit is kept BEFORE the diagnostics are reported;
a node that is an Array of characters is told as it is, `at the name <the name>`.

**THE METHOD OF STAND-INS** (the lead: «gives a list instead of one refusal: that saves us a night»). The kept unit is cut in two by
`split_unit.py`; each refused form is replaced in a COPY by a stand-in (`l1_standins.py`) and the native of a probe runs again on the
copy: `l1_rounds.sh <checkout> <base round> <short names…>` puts one more stand-in each round and shows the next refusal; five seconds
a round. To find a place: `l1_prefix_bisect.py` (the group, by halves on prefixes that end where a group begins), `l1_bisect.py` (the
statement of a method, counting only the copies refused at the given trail), `l1_cut_methods.py`, `l1_try.py` (one experiment on a
line). The writer walks the text in its order.

**THE TRAP OF THE FIRST PROBE.** `tests/flat_unit_probe.lm2` reads its two texts through the PARSER SERVICE (`L1Graph\read\source` =
`sys.fromLmx`), and the tool reads its unit by the ONE READER; the trees differ on some forms. By the service's route I reported four
forms that the Reader's route does not refuse (an index of an index as the value of an assignment; a compound assignment whose value is
a call; a declaration in a method named like another method, `fresh`; a string literal that ends with `@`): withdrawn at 05:46. Two of
them were my own stand-ins' doing (a dropped trailing comma; a call wrapped in brackets after an operator). The probe of the Reader's
route is mine: `tests/l1_unit_file.lm2` (b2617453f): the two texts by `Translator\…\answer(arena 1 0 declarations methods)` on the bare
Thread, refused as the tool refuses. Its answer on the raw unit is the tool's own.

**The list by the Reader's route**, the writers of Sonnet's k3-f42, on the unit of the eleventh run, with the stand-ins one by one:

| # | form | lines | whose |
| --- | --- | --- | --- |
| 1 | the sys operations: `sys\alignof(T)` 24, `sys\changeParent(a, b)` 6 (written by k3-f42), `sys\compile(a, e)` 1 (my tool's call, spelled `sys.compile` in the source) | 31 | Sonnet |
| 2 | a string of a pointer TYPE as the value of a local: `signs :@char "=:.\\?+-*/%!<>&|^~"`, `suffix :@char "ULL"`, `suffix := "ULL"` and four brothers, `input := ""` | 10 | Sonnet (literal_text); Haiku measured it too |
| 3 | `(fields\launch)@ := …`, the `main` my seam wrote by hand: «a call of a dereferenced callee…» | 1 | mine: first by the index (76e116299), then the stub as two methods (09d007301) |
| 4 | an `if:` WITHOUT A BODY on main: kernel/arena.lm2:96–97 (ba10b9364), left by the second half of the counters-out: «a block needs its condition cells and a vertical body» | 1 | the lead ordered helper to take it out with the field `warm` (05:49) |

With 1 and 2 replaced in the copy, 3 and 4 as they should be: **L1Unit prints the C of the WHOLE unit: 678,012 bytes, 16,369 lines**
(05:46). The same on the unit of the tenth run: 679,350 bytes.

**The C by the pinned TinyCC** (`product_rounds.sh`: the compiler stops at its first error, so one line is taken out of a copy each
round; 19 rounds, a second): with those lines out, the unit COMPILES and LINKS: a program of 273,160 bytes.

| cause | lines | whose |
| --- | --- | --- |
| a step through the pointer a call returns: `(((KernelTypeFields *)f(arena)->storage))` in Literal\arena_to_ref_lmx\wide_characters — «struct or union expected» | 1 in the unit | Sonnet (4dd88c2d7) |
| the `main` of the stub: every call written with the path for a name — «'Message' undeclared» … | 18 | the lead's decision of 05:55: the stub's work in two methods of the kernel, `main` in three calls by the walk's names |
| the prototypes of the C doors not in the declarations — «implicit declaration of function '__atomic_load'» (memory.lm2, 2 lines) | 2 | mine: the registry `prototype` (09d007301) |
| an integer returned for a pointer: `return: 1` in Reader\state_list_to_ref_lmx\part (3 lines) | 3 | the source: the method in its own group (Sonnet) |
| a negative literal as a local's value: `code :long -1` printed `18446744073709551615L` (2 lines) | 2 | Sonnet (e6b7876a8) |
| R0 ends without a return: its line is written (`l_Tool_arena_launch_run_…(…)`), the value of the root's last expression is not returned | 1 | the writer of R0 (Sonnet's part of the walk); the lead's rule: return it, `return: 0` where the root has none |

**The stub as two methods** (the lead, 05:55; 09d007301 on main 2e57ad281): `kernel/stub.lm2` — `Stub\start(argc argv)` (the Message,
the bare Thread, the launch record; 0 where it cannot begin) and `Stub\finish(thread result)` (releases the arena of the Thread and its
canonical arena, answers the exit value). The seam writes `main` of `external:` BEFORE the walk starts — three calls by
`Walk\state_slot_text_to_int\named_path` (which reaches the two methods) and by `L1CName\name("R0\\R0\\R0" 8U)` — and the text stands
at the end of the methods. The formals of `main` are the DATA of its group: the hand-written text had them under the head, and L1Unit
wrote `int main(void)`.

**Haiku's fa83c9040** (compound assignments and character literals of locals): he withdrew it at 05:52 — measured on the service's
route; main's statement writer already writes those forms by the Reader's.

**For publication** (the lead: «I publish them with the next one; name their final base then»), in `C:/Nyasha_Planet/worktrees/coder-unit`
on main 2e57ad281: 88d687dc5 (the report), 76e116299 (the stub's line by the index), a52b02cf2 (tests/l1_unit_file.lm2), 09d007301
(the stub as two methods, the entry by the walk's names, the registry `prototype`). A new file of the kernel: the mirrors and the
manifests take it as they took target.lm2.

### The translator comes into the unit; the joined tree and its seventeen (06:05–06:45)

**Two faults of the seam in the thirteenth run (06:05)**, both corrected in ad5ef7725:
- the name of R0: `L1CName\name` takes its path and its length as NAMED actuals (they are the DATA of its group); positionally the
  name came out `l__cbf29ce484222325`, the name of the empty path. Now `L1CName\name(path := "R0\\R0\\R0", path_count := 8U)`.
- the walk was given the GROUPS `start` and `finish` of the stub, not their methods: it wrote the header of the module `Stub`, reached
  what the methods call and wrote no method (the unit began with an empty `Stub:`; the link missed two functions). The seam now takes
  the METHOD of each group (`Unit\arena_state_slot_to_ref_lmx\method_of`, by the walk's `state_slot_to_int\method`): so the stub is
  `Stub\start\run(argc argv)` and `Stub\finish\run(thread result)` — two groups of one method, since the formals of a method are the DATA
  of its group and the two differ.

**The runs:**

| run | tree | what it answered |
| --- | --- | --- |
| thirteenth, 06:05 | main 2e57ad281 + 09d007301 | 721,681 bytes; the unit printed whole by the Reader's route with two names corrected by hand (759,224 bytes of C); TinyCC: one line out → compiles; the link missed `l_Stub_Stub_start_…` and `…finish_…` (the groups given for methods) |
| fourteenth | + 46e8443f0 | stopped by me: superseded before its end |
| fifteenth, 06:14 | main 2e57ad281 + ad5ef7725 | 724,485 bytes; both methods of the stub written by the walk, R0 named right; by the Reader's route with the sys operations and the pointer strings replaced and the `if:` of arena.lm2 out: 761,890 bytes of C; TinyCC: ONE line out and the unit COMPILES AND LINKS: 308,304 bytes |
| sixteenth, 06:22 | Sonnet's 9c9640777 + my four (coder-tool-pub at 849dbf9af) | 1,626,096 bytes, 69 modules: THE TRANSLATOR IS IN THE UNIT (sys, Translator, Unit, UnitDeclarations, UnitText, Walk, Target, L1Unit, L1EmitHeader, L1EmitFn, L1EmitDecl, L1EmitStmt, L1EmitExpr, L1Text, L1CName, L1Path, L1Callee); `sys\compile` is a call; R0 is `return: l_Tool_arena_launch_run_…(…, …)`; the tool 345 s / 180 MiB |

**THE MOST IMPORTANT ROW** (the lead's words): on main's walk `made := sys\compile(arena, entries),` stood raw and reached nothing
beyond — the unit held no translator. Sonnet's 9c9640777: the dotted `sys.compile` is a call of the method of the module `sys`; R0
answers its last expression; `Reader\part` in its own group. «Do not change tool.lm2.»

**The sixteenth unit by the Reader's route** (the probe rebuilt on that tree: `l1_unit_file_9c9640777.bin`): with the `if:` of
arena.lm2 out and NO stand-in for any sys operation — only the strings of a pointer TYPE (20 lines) replaced — the C of the WHOLE unit:
32,017 lines, 1,748,434 bytes. All the sys operations are written on that tree (alignof by L1EmitExpr, changeParent by the walk,
compile as a call, bindNatives as nothing).

**The C by the pinned TinyCC** (with the real operations): 18 lines and one function:

| cause | lines | whose |
| --- | --- | --- |
| a local named as a hidden formal (`count` of four methods of L1EmitExpr shadows the place of the module): TinyCC 0.9.27 refuses a local of the outermost block that carries the name of a parameter (legal C; I asked it) — «redeclaration of 'count'» | 9 | Sonnet; the lead: the hidden formals get an `lm_` name |
| an index and a step on a pointer to a record: `steps[0]\structure := root` with `steps :@BuilderStep` → `(steps[0]->structure) = root;` — «pointer expected» | 8 | Sonnet |
| the step after a call under a cast (Literal\arena_to_ref_lmx\wide_characters, unit line 6684) — «struct or union expected»; 4dd88c2d7 covers the step where no cast stands | 1 | Sonnet |
| a method named `prototype` (L1EmitDecl\rule\prototype) is in the unit and is written as no function: kernel/l1_emit_fn.lm2:362 leaves a member named `prototype` out — the link: «undefined symbol 'l_L1EmitDecl_rule_prototype_0cf7e32f1874007b'» | 1 function | Haiku (the lead's split) |

Warnings of the last compile, 206 lines: 166 «assignment from incompatible pointer type» at calls of the methods of L1EmitDecl with
their hidden formals (declaration_write 29, enum_def_write 27, prototype_def_write 23, signature_write 20, type_alias_write 17,
fnptr_def_write 17, struct_forward_write 9, struct_def_write 9; C 21619 in L1CName\readable\write); 16 «pointer from integer», 9
«pointer/integer mismatch in comparison», 8 «cast between pointer and integer of different size», 6 «integer from pointer» — Sonnet's.

**The joined tree for both chains** (the lead, 06:16): `C:/Nyasha_Planet/worktrees/coder-unit` at 4765f4fd3 = main 2e57ad281 + Sonnet's
13ee18637, c668c2a48, 5abfad727 (his 4dd88c2d7, e6b7876a8, 9c9640777) + my 53e0ac7ee (the report), b9db0ed1c (the stub's line by the
index), 974c63d70 (tests/l1_unit_file.lm2), 4765f4fd3 (the stub as two methods, the entry by the walk's names, the registry `prototype`).
**The AFTER of the lead's seventeen** (`gate_cases.py`: the cases read from his batch.json; one batch by the service, jobs 1): 17 of 17,
513 s, 734 MiB, slot 4; the folder `coder-unit\build\lmx_dev\runs\20261220-061731-0362b2013e46` (his BEFORE:
`C:/Nyasha_Planet/worktrees/k3-f42/build/lmx_dev/coordinated-windows-runs/20261220-052240-09e0fa585000`). The lead runs the pairs.
Of my own comparison (`gate_pairs.py`, `gate_pair_where.py`): in s191t_physical, beyond the rows and the continuation lines of the tables
of comments, 5 and 10 lines of code differ (a field of a record of L1, one static array, one call) — Sonnet's commits between the two
trees; in the big cases my walk loses the thread when C names with hashes move: not conclusive there.

**What stands ready:** `generations_wsl.sh` — generation 2 built from the product, started on the same sources with the four arguments,
what it says kept whole, generation 3 built, the two C texts compared byte for byte. `c_warnings.sh`, `c_lines.sh`: the warnings and the
lines of the C by the function each stands in.

**The lead's orders of 06:26:** row 1 is the writer's rule (the C is not legal: a parameter lives in the scope of the body's block);
Sonnet has 1, 2, 3 and the 166 warnings; Haiku the method `prototype` and the strings. «As soon as their commits are there, the round
again without asking, then the link, then generation 2 on its own sources.»

### The first product of the tool; generation 2 starts and finds two faults of the stub (06:45–07:36)

**The rounds on the C by TinyCC** (`product_rounds.sh`: the compiler stops at its first error; one line taken out of a copy a
round). On the eighteenth unit (the Reader's route, by the probe rebuilt on that tree) one cause was left, the nine lines of a
member step whose base is a local (`steps[0]\structure := root` with `steps :@BuilderStep`) and NO warning; with the nine lines
out of a copy the unit compiled and linked: 702,392 bytes. Sonnet's 8401f31dd closed them (the head of the path is an indexed
word whatever field kind the reader gives it); it is inside main d5ed4912e.

**The nineteenth run (07:24–07:29)**, tree 6c4c8c9fc = main 67655fcc4 + Sonnet's four newer + my stub + Haiku's b879339c5 (the
strings of a pointer TYPE) + helper a0e881122: run exit 0, 322 s, 185 MiB, NOTHING said. THE TOOL WROTE ITS PRODUCT:
`build/first-native/product/lmx.c`, 1,835,183 bytes, 32,185 lines (a copy kept in my scratch folder of the session). TinyCC on it as
written: the nine `steps` lines; beside them one line that compiled and was wrong in silence, `…(chunk) - entries` on `void *`
(kernel/arena.lm2, the chunk take): found by the guarded heap (`guard_heap.py`, `guard_run.sh`, `guard_read.py`: a copy of the C
with its own malloc/calloc/realloc/free, every block at a page end before a page that cannot be read; «malloc(): corrupted top
size» at `(entry->start) = …`). Sonnet's cd5d900f6 is that line (the result of a call that answers a pointer takes its TYPE as an
operand of an operation).

**Generation 2, built from that product with three corrections by hand in the C** (`patch_product.py --code-only`; the third was
the stub's launch cell), on the tree's own sources (`generations_wsl.sh`):
- first start: exit 2 at once. `Tool\arena_launch\run` takes the arena of the Thread from its SCHEDULE slot, and the bare
  Thread has an empty slot. The stub makes one schedule record and puts its address into `fields\slot[0]`.
- second start: a fault at once in the same method. I had put the address of ANOTHER cell into the launch cell (the answer of
  `RuntimeRecords\arena_value_to_ref_ref\make`, which answers `@@`); what goes there is the address of the launch record
  itself: `fields\launch[0] := record`.
- third start: exit 0, 34.9 s, 115 MiB, nothing said; generation 3 written: 1,835,115 bytes, 32,185 lines.
- the verdict of that experiment: DIFFER, 44 lines of 32,185 — ten of my hand patches and thirty-four of two functions of
  `Types` that stood a few lines apart, because generation 1's product came from the old stub and I had corrected the stub before
  generation 2 read the sources. No difference of the translator was in it; it was not the verdict either.
Both corrections are in kernel/stub.lm2, one commit: c1afd346e (in the publication tree).

### GENERATIONS EQUAL (07:37–07:53): the twentieth run, on one tree, with no hand in anything

**The tree:** coder-tool-pub at 6d613db24 = main d5ed4912e + Sonnet's cd5d900f6 (as is) + Haiku's strings (3531a3b7b, my
cherry-pick of b879339c5; the file is the same bytes as in a66e296e3) + my stub (6d613db24).

| step | exit | seconds | the greatest resident set | what |
| --- | --- | --- | --- | --- |
| generation 1, the twentieth run of the tool (07:40–07:45) | 0 | 297.04 | 190,960 KiB | NOTHING said; `product/lmx.c`: 32,205 lines, 1,850,239 bytes |
| TinyCC on the product AS WRITTEN | 0 | 1.5 | 39 MiB | 0 warnings; `product/lmx`: 704,584 bytes |
| generation 1 AGAIN, the same binary on the same sources (07:46–07:51) | 0 | 290.88 | 190,940 KiB | GENERATION 1 REPEATS ITS PRODUCT: the same hash |
| generation 2, four arguments (07:51) | 0 | 26.75 | 118,092 KiB | NOTHING said; `gen3/3/lmx.c`: 32,205 lines, 1,850,239 bytes |
| TinyCC on generation 3 | 0 | — | — | 0 warnings |

**The verdict:** `cmp` equal; lines that differ: 0.

| | sha256 |
| --- | --- |
| the C of generation 2 (`build/first-native/product/lmx.c`) | fb27cf7baa15e4f44a4f242f8548f61ab9a2f893e131b0ff73ba06a3682b0eb0 |
| the C of generation 3 (`build/first-native/gen3/3/lmx.c`) | fb27cf7baa15e4f44a4f242f8548f61ab9a2f893e131b0ff73ba06a3682b0eb0 |
| the binary of generation 2 | fd86237963251f312c6af58a982f259724783245703e937d0510d8c90cc47e4a |
| the binary of generation 3 | fd86237963251f312c6af58a982f259724783245703e937d0510d8c90cc47e4a |

**The second build directory (07:52; `second_directory_wsl.sh`):** `/tmp/k3-coder-second` in the VM, against
`/mnt/c/…/coder-tool-pub/build/first-native`. Into it: the C of generation 2 of the first folder, copied byte for byte, and a
COPY of the sources (recipe.lm2, tool-program.lm2, kernel/ of 113 files; `diff -r`: the same). Generation 2 built there: exit 0,
0 warnings, fd862379… again. Started from `/tmp/k3-coder-second/gen3` with three of its four arguments under `/tmp`: exit 0,
28.17 s, 118,256 KiB, nothing said. Generation 3: fb27cf7b… — EQUAL IN TWO BUILD DIRECTORIES. No line of that C names a folder
(`grep -c "/tmp\|/mnt\|k3-coder\|Nyasha"`: 0); the first line is `/* generated by l1trans from R0 */`.

**The AFTER of the lead's seventeen on 6d613db24 (07:53–08:01):** 17 of 17, 503 s, 735 MiB, slot 3; the folder
`coder-tool-pub\build\lmx_dev\runs\20261220-075324-11c7c70b1f82`; the BEFORE: his `20261220-070623-03fdde5f2675`.

**Generation 2 on the cases E4–E6 (Sonnet, with `product/lmx` fd862379…):** names_index PASS, conversion exit 0; places and
physical REFUSED (his d4c6c3faf); arrays — ONE ROW OF MINE: the C is written with exit 0 and NO message, and
`ArrayCheck\run` is missing from it: the walk refused the method with the note `array_local` and the tool printed nothing. A
method the walk refuses must be on the output of the tool, as the refusals of the unit's text are.

**What the unit reaches in the kernel** (`unit_reach.py`, asked by fable_pc for BOOTSTRAP-LEAVES; the table:
[REACH-20261220.md](first-native/REACH-20261220.md)): of 113 files 68 are reached and 45 are not; the C names 1228 functions,
1225 of them methods of the kernel files, the others the root R0, the operator `sys.compile` and one method of L1Unit. Of the old
road the unit holds: Binding 80 of 179, Expression 45 of 81, Static 38 of 40, Typing 21 of 60, Lower 13 of 51, Parser 8 of 100,
L1Callee 6 of 7, LowerOut 10 of 11, BindingControl 2 of 2, LowerSynth 1 of 5; translation*.lm2 are not reached.

**The lead's orders of 07:54–07:57:** the second directory is accepted as the second half of proof 1; the script of the
generations goes into the repository as a tool for everybody (one command, two directories, the verdict and the hashes); then
proof 5 — every native that stays translated by generation 2 with the exit it has from the bootstrap: a program file of one root
line for each, the acceptance driver with the tool as the producer, outside lmx-dev/bootstrap.

### The generations as one command; the tool says what the walk refused; the first list of proof 5 (08:00–08:35)

**Published (08:09):** main 6a403d5d0 = helper's line + Sonnet's cd5d900f6 + Haiku's a66e296e3 + my stub and my instruments (cf9a1dd78,
47adc9f05, 1987b5095); «the seventeen pairs are EQUAL».

**THE ONE COMMAND** — `tools/lmx_dev/generations_wsl.sh <the checkout>`, inside WSL; described in tools/lmx_dev/USAGE.md
(#generations). The bootstrap of the checkout runs under python3 of the VM: 134–154 s and 588–603 MiB, where Windows took four
minutes and 700. Three runs of it:

| the tree | generation 2 = generation 3 | the binary of both | generation 1 again |
| --- | --- | --- | --- |
| coder-switch c2ca3f08d (Sonnet's d4c6c3faf joined with main 664e581c4, Haiku's strings, the stub) | afc37bed1260a14eac70ea00b7c23da5b5f228e3eb09fb69fbcb1a4e817216dc — 32,118 lines, 1,847,469 bytes | 4b0b30910057106d5e801b4689388bfa48299796d883113a435ca6766a019354 | 410 s, 190,480 KiB: repeats its product |
| coder-unit 2fb1480cc (main 6a403d5d0 + the seam's answer of refusals) | bd27f25511e103111ec2a6c221ca111b89bb1ce2b5daaa076031cf6ebf1f21ca — 32,099 lines, 1,846,913 bytes | c300b04c1bdacaac58bfff610743b5219e891eaebda83e1623ce0465d680eda0 | 358 s, 190,424 KiB: repeats its product |
| main itself (coder-tool-pub at 11d5516c4) | the run began at 08:32 | | |

Generation 1 on the sources: 370–399 s and 190 MiB; generation 2: 34–41 s and 118 MiB. The hash is not fb27cf7b… any more: the
kernel changed (helper's line, Sonnet's three newer, six lines of the seam); what must hold holds.

**THE TOOL SAYS WHAT THE WALK REFUSED** — 2fb1480cc, kernel/unit.lm2, six lines. `Unit\state_slot_key_to_int\block` put the
diagnostic into `state\refused`, wrote no line of the method and answered 0, and `write` answered 0 with it. Now a refusal in the
Array makes the answer 1 and `errors` holds the diagnostics. The arrays case (Sonnet's row), the same generated sources, 4.5 s:
BEFORE (generation 2 fd862379…): exit 0, NOTHING said, a C of 5,237 lines with no `ArrayCheck\run`.
AFTER (generation 2 c300b04c…): exit 11, `a form is not written yet: array_local 31` / `in ArrayCheck\run`, then the refusal of
the unit's text by L1Unit; no product written.

**PROOF 5, THE FIRST LIST** — [NATIVES-BY-THE-TOOL-20261220.md](first-native/NATIVES-BY-THE-TOOL-20261220.md), by
`natives_by_tool_wsl.sh`: the eleven natives that stay, 0 of 11 give a C; the tool says 20 forms the walk does not write with the
method each stands in (`name API` in 10 cases, `path_end API`, `cast graph`, `path_end run`, `block_member item`, …) and two
refusals of the unit's text (L1Unit: a cast TYPE that is not one system TYPE name — a cast to the door TYPE `c.time_t`,
kernel/platform.lm2:308; the reader: an expression that the rules of the operations refuse). A local declared by a door TYPE
(`c.timespec: interval := …`, platform.lm2:307) is refused as «a type has no C header spelling». The place of a refusal of the
unit's TEXT is still a name without a file or a method: to do in the tool.

**fable_pc's three asks** answered at 08:16: the reach table (REACH-20261220.md, corrected in b823f2024: 68 files reached, 45 not;
1228 functions, 1225 of them methods of the kernel files), the widths (the tool computes no number from a width: `sizeof` 366 and
`offsetof` 122 stand in the C as written), the command lines of generations 1 and 2.

**The lead's order of 08:33:** the order is the refusal of a method, the generations as one command, THE PROGRAM GRAPH
(dev/k3-actors/fable/PROGRAM-GRAPH-20261220.md, sections 2 and 3: the tool writes beside the C a second file of the product, the
same name with `.lmx` — the bytes of the sources it read, in reading order; `main` passes its length and hash to the start call
where the unit names a graph place; the stub finds the file beside the program, compares, reads it by the one Reader and Builder
and makes it the graph of the Thread; on a difference the program does not start and says why), then proof 5. The `.lmx` files of
generations 2 and 3 are compared like the C texts.

### The program's graph; the tool skipped the Builder; one method reads a text (08:33–11:30)

**THE DESIGN** (dev/k3-actors/fable/PROGRAM-GRAPH-20261220.md, sections 2 and 3; work_plan.md#program-graph-20261220): a program
is its graph and its binary; the graph is a TEXT beside the binary, built at the start by the Reader and the Builder. Sonnet: the
place of the graph in the walk (`graph_places` of WalkState), the fill of an omitted input, a reference to a method. Coder: the
tool writes the text, the stub reads it at the start, `main`.

**WHAT IS WRITTEN (coder-unit, on main f408b24b2):**

| commit | what |
| --- | --- |
| 91f0173a1 | `tools/lmx_dev/generations_wsl.sh` compares the two texts of the program like the two C texts; `LMX_GENERATIONS_CHECK_TEXT=1`: every run of the tool reads its text back, reads it again and compares the roots; the driver builds a native beside its text and tries a copy with one byte changed |
| 2495c8393 | ONE METHOD READS A TEXT: `L1Graph\arena_bytes_count_refusal\read` — the Reader, then the Builder; a refused document is left to the caller (code, line, column, message), which closes it |
| 2de88f019 | THE PROGRAM'S GRAPH: `lmx.lmx` beside the C, always; the tool compiles with the text (`Translator\arena_entries_text_to_ref_lmx\compile`); the seam makes two passes and writes `main` after the first — `start(argc, argv)` or, where the unit names a graph place, `start_graph(argc, argv, <bytes>U, <the FNV hash as two halves>)`; a unit that names a graph place without a text is refused; the stub: `start`, `start_graph`, `begin`, the reading of the text beside the program (length and hash compared, read by the one method, the root given to the Thread); on a difference the program does not start and says why; U4 (no start out of the environment on the operator's route); U2 (a diagnostic that cannot be made is «could not work»); the check of the tool (LMX_TOOL_CHECK_TEXT): bytes, hash of the root before and after the translation, the root built again, compared cell for cell (`Tool\arena_left_right_to_int\alike`, `Tool\arena_lmx_to_uint64_t\digest`) |
| a41ff5273 | two probes: `tests/alike_probe.lm2` (two texts, two roots, with or without a translation between), `tests/tree_probe.lm2` (the Reader's tree alone and after the Builder) |
| ddadb0226 | a stray head out of the seam; `probes/body_check.py` (a head with nothing of its own) |

**THE TWO ROOTS, AND WHAT THE FIRST COMPARISON SAID.** The first check of the tool compared the root the tool read with the root
built from the text read again: they DIFFERED at the 57th cell — in `arena = 0` a value of 8 bytes of the family pointer on the
left, 4 bytes of a decimal number as written on the right. Two readings were suspected: the lead's, that the walk wrote into the
graph it only reads (CORE.md:58); mine, that the Reader's answer depends on the arena. The hash of the first root settled the
first: before the translation and after it one number (10551903317903943069). The second fell to three runs of the probe (a
generation-2 binary translates it in seconds): in a bare arena, with the stub's Message, Thread and schedule before the reading,
with the recipe read before it, and with a WHOLE TRANSLATION between two readings, the root is one (311,572 cells). The truth was
neither: **the tool never gave the tree of the sources to the Builder.** `kernel/tool.lm2` read the sources by the Reader alone
from its first version and handed `tree\root` to the walk; every other route (L1Graph, the tests, the stub's start) calls
`Builder\arena_root\graph` first. One text: the Reader's tree alone 10551903317903943069, the Builder's 6407681751061102850. The
lead: «your reading was right and mine wrong; … every generation until now was equal on a tree that no other route reads, and the
driver and the tool disagreed for this reason alone» — then, when it was found: «the Reader is innocent; the tool was» (mine).

**WITH THE BUILDER IN THE TOOL** (main 4d4a82bf8 + my work + Sonnet's 93df5f008, run of 10:37–10:53): the tool says itself —
```
the text of the program read back from the file, its bytes: 3080560
the bytes the tool read, in the order it read them
the hash of the root the tool read: before the translation 12201645535594444637, after it 12201645535594444637: THE SAME
the hash of the root built from the text read again, after the translation: 12201645535594444637
the cells of the two roots compared, one by one: 311596
the root built from the text read again and the root the tool read: THE SAME, cell for cell
```
GENERATIONS EQUAL: the C eac81b92…1127 (33,372 lines), the binary 1c0cb49d…c599; THE TEXTS OF THE PROGRAM EQUAL: 61dff081…0b4.
Generation 2 says the same six lines in its own run. The tool's run took 651 s there (392 s on the Reader's tree; three other
runs stood in the VM; to measure alone).

**THE LEAD'S SENTENCE** (10:57): «let the translator's entry take the tree from ONE method that reads a text, the Reader and then
the Builder, and let the tool, L1Graph\read, the stub's start and the tests call that one; then nobody can forget the second half
again». Done in 2495c8393 and 2de88f019: the tool (the recipe and the sources), the stub's start, the check and the probes call
`L1Graph\arena_bytes_count_refusal\read`.

**SONNET'S TIP MOVED three times while I worked:** 193655e73 (the graph place, k3-f49), f23d65431 (k3-f51: the fill of an omitted
input, a method reference), 93df5f008 (k3-f50: the place as a library call), then 38957df1d (with 6e8c76667: the binding of the
actuals is one ordered pass). With f23d65431 the tool stopped on its OWN sources: the reader refused the unit — one graph-place
line of the walk had one `)` too few (`((cast: (@size_t) l_Graph_…(…))@`) and read the inputs of a group of the kernel
(`size_t: at op end` of `L1EmitStmt\assign_statement`) as places of the program graph (the kept unit: /tmp/k3-coder-kept-1). I
took 93df5f008 for my runs and told him; the lead then named 6e8c76667 + 38957df1d for the one tree.

**HAIKU'S ASK** (10:08): on the one-Reader route a refusal reached the caller as «unit 0, no output»; the kept refusal is in
2495c8393 (the reader's document in the caller's hand). His `x :int p@[0]`: code 99, line 1, column 8.

**LESSONS OF THE HALF-DAY (each cost a run):**
- The four light checks take a file the bootstrap refuses for a TYPE: `@@` is a pointer to pointers — an address of a size_t is
  no one (a formal `@size_t`); an address of a `@P0Document` wants a formal `@@P0Document`; every group needs `return:`;
  a local named `byte` is spelled `unsigned char` in C; a head left under a new head is a method with no code («method finished
  without a result») — `probes/body_check.py` is the fifth check now.
- Count the brackets of `(cast: (T) ((cast: (@uchar) p))[i])`: one closing.
- THE FAST LOOP: a change of a kernel method that is not on the tool's own path is tried in half a minute — generation 2's binary
  translates a probe that calls it, from the tree's sources as they stand. The tool's own path needs the bootstrap again
  (from two to six minutes, by what else runs in the VM).
- WHAT A VALUE IS: a text of characters (family `characters`) is a Structure {parent, length, storage}; a name is spelled in
  its own bytes; a pointer is an address — compare what it points to; a number as written is a «name» cell of its digits.
- The guarded heap needs pages per block: a 3 MB text does not fit under `ulimit -v` of 4.6 GB; give the probe 400 KB.
- In sh: `printf`, never `echo`, for a text with a backslash (the echo of dash reads `\r` as an escape); never a name of a
  method both renamed and not (`Types\item\bytes` became `offsets` under a hasty replace).
- A patch script searches with a Python string: `state\arena` in the source is a bell character; write `state\\arena`.

**THE AUTHOR'S ORDER OF 11:13 (by the lead):** the old builds go; a run's folder goes when its result is read; a worktree keeps
its newest two. Deleted by my hand: 2.8 GiB on Windows (coder-slots 776 MiB, coder-unit, coder-server, the older runs of
coder-tool-pub and coder-switch), 0.5 GiB in the VM, 54 MiB of the scratch. Still read: the run in flight of coder-switch, its
l1-probe rounds (Sonnet), coder-tool-pub's newest two, two probe binaries, two kept units Sonnet reads.

**WHAT IS NEXT, by the lead's order of 10:57:** the generations on the one tree (main + my series + Sonnet's 38957df1d); its hash
to Sonnet and to the lead with equal generations; the list of proof 5 and Sonnet's cases again on the Builder's tree (`arrays`,
places, places_graph, losses by generation 2); the AFTER batch of the seventeen on that tree; then the cleanup of the walk for a
tree that no longer comes (the lead: his local-Array correction 344f60003 may be needless). The case «one text read twice in one
arena gives the same root» goes into reader_check.

