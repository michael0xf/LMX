# Where the walk or a writer can lose something without saying so (fable_pc, 20 December 2026)

Asked by Opus. The rule: what is written in the source is either written out or refused with a note; nothing third.
A reading of the code, no run and no repair. The lines are of main at 43a9af9d8, files of `lmx-dev/kernel-3/kernel`.

**What I read, and what I did not.** Read whole: in `walk.lm2` the statements (819-1100), the dispatch of a cell
(1301-1340, 2584-2640), the call and its actuals (2947-3330), the lookup of a name (59-180), the count of the inputs
(755-818, 2491-2515); in `unit.lm2` the main loop (36-135), the loop over the reached methods (267-460), what a method
is (826-905), the writing of one method (1040-1260); `unit_declarations.lm2` and `unit_text.lm2` whole; in the writers
the choice of the functions (`l1_emit_fn.lm2:340-520`) and the places that say of themselves that they pass something
over. **Not read line by line:** the TYPE rules and the paths of `walk.lm2` (the other 2400 lines), `l1_emit_expr.lm2`
(1597), `l1_emit_stmt.lm2` (991), `l1_emit_decl.lm2` (758), `l1_emit_header.lm2`. So the table is a first list, not a
proof that nothing else is lost. Every row marked «to confirm» is a reading of mine that its owner should check.

## The walk and the unit (Sonnet)

| # | File:line | What is lost | When | Right or defect |
| --- | --- | --- | --- | --- |
| W1 | `walk.lm2:3075-3120` | an actual with no label that stands AFTER a labelled one: the first loop stops at the first label, the second looks only at labelled ones | `f(a, n := 1, b)` | defect: `b` is neither written nor refused. The rule (the lead pointed me to it): "Argument names are optional as long as arguments follow declaration order. Once an argument breaks that order, all remaining arguments in the call must be named." (`html/LMX_semantics.en.md:1127`). So after a label that names the NEXT input a plain actual is bound to the input after it; after a label that breaks the order it is refused |
| W2 | `walk.lm2:3089-3120` | a labelled actual whose input an earlier unlabelled actual has taken already (the loop starts at `supplied`) | `f(1, a := 2)` where `a` is the first input | defect |
| W3 | `walk.lm2:3111-3118` | of two actuals with one label the first: `found` is overwritten | `f(n := 1, n := 2)` | defect; the first expression and its effects are not written. "duplicate supply to one position … is an error" (`html/LMX_semantics.en.md:1131`) |
| W16 | `walk.lm2:2491-2515` (`labelled`), `:3075-3088` | a pair `name := value` whose name is no input of the group, or is declared more than once there, is «not labelled» and is written as a plain actual, an assignment in the caller | `f(zz := 5)` where `f` has no input `zz` | defect: "An unknown name, duplicate supply to one position or an extra argument is an error." (`html/LMX_semantics.en.md:1131`). I first took it for an ordinary expression; the sentence says otherwise |
| W17 | `walk.lm2:3075-3088` | more plain actuals than the group has inputs: all are written, the walk counts none | `f(1, 2, 3)` for two inputs | defect by the same sentence (`:1131`): the walk leaves it to the C compiler |
| W4 | `walk.lm2:3152-3170` (`initial`) | the declared value of an omitted input where it is no literal: only a record and a pair `a := v` are read, a cell of the kind `declaration` (`x :T expression`) falls to `'0'` | a call that omits an input declared `count :size_t f(y)` or `p :@T @q` | defect, to confirm: `before` (:764) counts such a cell as an input |
| W5 | `walk.lm2:3152-3170`, `:782-784` | `required`: an omitted input under `required:` is counted and gets `0` as any other; no line of the walk reads the word (it stands only in two word lists, :689, :1148) | a call that omits a required input | defect: "The translator resolves names, applies modifiers and checks known requirements" (`kernel-implementation.en.md:147`) |
| W6 | `walk.lm2:3157-3168` | where the Printer gives no text for the record of an input (`source_text = 0`), `'0'` is written: «no text» and «the value 0» are one answer | memory short in `Lower\arena_slot_to_lmx\item` | defect, small: should be 2 |
| W7 | `walk.lm2:3222-3250` | a method of a module that is called from another module gets `0` for every hidden place of its module, with no note | a callee that reads or writes a place of its own module through the hidden formal | defect: the product stops at a null pointer; the comment says so and no diagnostic does |
| W8 | `walk.lm2:3232` | the places of an owner past the 64th (`while: index < 64U`) | an owner with more than 64 places | defect, small: no note at the bound |
| W9 | `walk.lm2:845-866` | the value of the root code where its last cell is an operation: `return: ` is put only before a cell whose name begins with a letter, `\` or `_`; any other last cell is written as a statement and `return: 0` follows | a program whose last line is `Check\run() != 0`, `a + b`, a call of a door | defect: the exit value becomes 0. "The root's last evaluated expression supplies the file's exit value" (`html/LMX_semantics.en.md`, #root-reference-boundary) |
| W10 | `walk.lm2:924-925` | in the root code a Frame named `import` or `os` writes nothing | a program file whose root holds `os:` with statements, or an `import:` of a source | `include` and `end`: right. `os` with code and `import`: defect, no note |
| W11 | `walk.lm2:882-884` | in the root code a record that is an Array of characters writes nothing («the comments of a file») | a bare string as a line of the root | to confirm: a comment has a kind of its own (`Printer\field\comment`, :900); what else is such a record |
| W12 | `walk.lm2:2969-2977` | in the root code any call of a method `current` of a group `ref_lmx` is written as `thread`, and its actuals are not written; the module is not compared | another module with a group `ref_lmx` | defect, small |
| W13 | `walk.lm2:2978-3001` | the cast of a call's result before a step or in pointer arithmetic, where the `return:` of the callee's group is not a run of `@` over a word: `result_head` stays 0, no note | a result TYPE such as `[]T` or `@(N)T` used as an operand | to confirm: TinyCC takes arithmetic on `void *` in steps of one byte without a word |
| W14 | `walk.lm2:785-795` | a block of the DATA whose head `classify` could not tell (`status != 0`, no `@`) declares no inputs: its names are not counted, no note | a block headed by a TYPE the Builder does not know | to confirm |
| W15 | `walk.lm2:3270-3276`, `:3293-3297` | `constant` answers 0 for «no constant» and for «no cell» or «no memory» alike | memory short, or the stack of 64 TYPE cells full | defect, small |
| U1 | `unit.lm2:1226-1262` (`selected`) | under `*` every method of a group named `layout`, `tls` or `run`, in any module, is left out of the unit by its name; `block` (:1204) then writes nothing and notes nothing | `Scan\layout`, a group with methods (`scan.lm2:738`), once a call reaches it | defect: the same hole as the one repaired in 2fb1480cc. `unit_declarations.lm2:3` says such a Structure «is a group, whatever its name, and is left alone», so neither side writes it |
| U2 | `unit.lm2:1190-1191`, `:912-926` | the answer of `Unit\state_to_int\refuse` is not read; where the diagnostic cannot be made, the Array of the refusals stays empty, `block` answers 0 (:1210) and the loop (:96-99) sees no refusal | memory short while a refusal is recorded | defect, small: a product with a hole |
| U3 | `unit.lm2:884-903`, `unit_declarations.lm2:186-204`, `walk.lm2:1141-1154`, `l1_emit_fn.lm2:388-404` | four rules say what a method is. The unit: a declaration, a record that is no literal, or a Frame of `if else while until return break continue os`. The declarations: an unnamed cell, a word of control, or a name with `\`. The walk: any Frame that is no operation, word, TYPE or door. The writer of C: a Structure with a `return` child | a method whose body is only calls of one word and assignments, with no `return` | to confirm: the walk calls it, the unit may not write it |
| U4 | `unit.lm2:277` | the methods the unit starts from are read from the environment (`LMX_FLAT_START`) | a tool started with the variable set | not a loss; the product must not depend on the environment (the lead, 19 December, on the target) |
| U5 | `unit.lm2:96-99`, `:1192-1203` | with `state\stub` set a refused method stands in the unit as a function that stops | the shadow's test | right where only the test sets it; nobody else may |
| T1 | `unit_text.lm2:88-183`, `:221-222` | the DATA of a group is written again from the Printer's TEXT by five patterns. The children of an `import:` block are written by no branch | `import: @A` in a group | right for `import: @layout`, whose records the declarations print; any other import is lost with no note |
| T2 | `unit_text.lm2:264-274` | for the hidden formals (`pointers != 0`) a line of the owner's DATA that is neither `name :TYPE` nor a known block writes nothing | a place of an owner under a modifier on one line, `required: x :int` | defect: the walk counts that place (`walk.lm2:782-784`) and passes it, the header does not hold it |
| T3 | `unit_text.lm2:36-48` | `lines` puts the indent before every line of a method's text and leaves out an empty line | a literal that the Printer writes over several lines | to confirm that no literal is printed so |
| D1 | `unit_declarations.lm2:20-21`, `:78-79`, `:114-115`, `:144-145` | a cell of a registry or of the root that is no Structure is passed over | a scalar place written inside `layout:` | to confirm: «a registry holds records only», and nothing says so to the author of the source |
| D2 | `unit_declarations.lm2:63`, `:69` | every field of a layout record is written `name :T 0`, whatever value it declares | a field of a layout record with a value | to confirm; a struct of C holds no value, so by the rule a value there is refused |
| D3 | `unit_declarations.lm2:106-135`, `:138-160` | of an `os:` block at the root of a module only the `include` items of the chosen branch are read; the registries are looked for at the root only | a `layout`, `tls` or `prototype` registry inside a branch of `os:` | defect where one exists; none in `platform.lm2:5-13` |

## The writers of C (Haiku)

| # | File:line | What is lost | When | Right or defect |
| --- | --- | --- | --- | --- |
| X1 | `l1_emit_expr.lm2:936-941` | `sys\bindNatives(arena)` is written `((void)0)`; its actual is not evaluated | any source that calls it | defect by the rule: a call written in the source is replaced by nothing («the bootstrap's words») |
| X2 | `l1_emit_expr.lm2:1345` | a cell with a disabled name inside an expression writes nothing | a disabled Structure among the operands | right, if that is the disabled Structure of the grammar; to confirm that nothing else gets such a name |
| X3 | `l1_emit_decl.lm2:7-8` | «A field's initializer is not written» | a struct field with a value | the same as D2 |
| X4 | `l1_emit_fn.lm2:343`, `:355-362` | below the top level an unnamed child is passed over while the functions are looked for | a statement or a value | right: it is no function |
| X5 | `l1_path.lm2:35-40` and each `refusal\refuse` | the rule of a refusal is kept only where `refused_rule` is given; a text function answers 0 for a refusal and for memory short alike | a caller that passes no record | every call I searched passes `refused_rule` on its line; the hidden places of W7 are the other way to lose it |

## Three things that are of the design, not of a line

1. **A count on two sides.** The actuals of a call are counted by the walk from the graph (`before`, `hidden`), the
   formals of the header by `unit_text.lm2` from a text. W8, T2 and U3 are the same fault: two rules for one thing.
   Where they differ the C compiler sometimes says it and sometimes not.
2. **A default in place of «not found».** W4, W5, W6, W7 and W9 each write `0` where the source wrote something else
   or nothing. A reader of the C cannot tell that `0` from a written one.
3. **Equal generations do not see any of these**, as you said. What sees them is a case per row: a source that holds
   the form, and the expected text or the expected refusal.

## The answers

**The lead (20 December).** The three points of design are decided: one method answers the inputs of a method from
the graph, for the call and for the header; «not found» is a refusal, never a default; every row gets a case. W1 to W5
and W7 are repaired as one ordered pass over the actuals.

**Haiku, the writers** ([WRITERS-SILENT](../haiku/WRITERS-SILENT-20261220.md), ba8d9247d).

- X1 is a defect. The callers are `kernel/types.lm2:302` and `:1270`. I searched `docs/spec` and `html` for the
  name: no document holds `sys.bindNatives`; it is an operator of the Python bootstrap (`lmx-dev/bootstrap/compiler.py:1758`,
  `semantic.py:736`: «a no-op where no graph of references is lowered»). **For the lead:** by the rule the two calls
  leave `types.lm2` and the writer refuses the name. Writing `((void)(arena))`, as Haiku plans, keeps a third form.
  **Decided so by the lead**, after one look at the bootstrap.
- X2 is right: only a Structure disabled by `#` gets the name (`l1_graph.lm2:4-5`, `reader.lm2:954`).
- X3 is a defect in waiting: no record of `layout.lm2` holds a value today; a field with a value is to be refused.
- New, `l1_emit_expr.lm2:1460-1466`: a wrapper of one child that is no Structure stops the unwrapping and is taken
  for the value.
- Five texts that are written without standing in the source, each judged: none is a defect. The suffix `U` and
  `.0` follow the TYPE of the literal, and `[0]` is the dereference of C (the lead). `0` for a zero pointer is the
  `0` the source wrote for a pointer place (`l1_emit_expr.lm2:627-633`). `void` at `l1_emit_decl.lm2:334-336` is the
  empty parameter list of C, not a result TYPE (I read the lines); the L1 specification has the sentence for both:
  "without `return:` the result is `void`, and an empty list" (`docs/spec/L1_spec_en.md:479`).
- Haiku read 7 of the 60 loops of these files by pattern. The bodies are still to be read; I do it when the chain of
  repairs is on main.

**Sonnet, the walk and the unit** (letter of 20 December; the repairs are Sonnet's commit 6e8c76667 with
`tests/losses.lm2`, not read by me yet).

- Confirmed by the line and repaired: W1, W2, W3, W16, W17 (one ordered pass over the actuals; any `name := value`
  actual is a label).
- Confirmed, to be repaired next, each as a refusal and never a default: W4, W5, W6, W7, W8, W9, W10, W12, W13, W14,
  W15, U1, U2, U3, T1, T2, D3. For U1: the unit selects by what a registry IS, not by its name.
- Agreed as no loss: U4, U5.
- Not confirmed without a case: W11 (on the Reader's tree a comment has its own kind, so the exception for a record
  that is an Array of characters served the tree of the parser service; to check again on the tool's tree), T3 (Sonnet
  knows no literal that the Printer writes over several lines), D1, D2.
- The order Sonnet follows by the lead: the refusals of W4, W5, W7; the order in which actuals are evaluated; the
  inputs of a method by one method (T2, W8, U3); the small rows; each with a case in `tests/losses.lm2`.

## The second reading (20 December, evening)

The walk is Sonnet's working copy, `dev/k3-work/sonnet/kernel-3/kernel/walk.lm2` (4081 lines, BASE f7a2a6595); the
writers are those of main. The copy changes while Sonnet works (its lines moved by a dozen during my reading), so
the walk is cited by the names of its methods, not by lines.

**Read whole:** the TYPE rules of the walk (`type` to `conditional`), `typed` and the text of operations (`infix`,
`prefix`, `suffix`), the new pass over the actuals with the fill of an omitted input (`emit`, `bind_write`,
`initial`), the hidden actuals (`hidden`), the graph place and the text of a path (`graph_place`, `path`); in `l1_emit_stmt.lm2` the dispatch of a statement, the assignment, the call and the
block (346-392, 514-575, 705-800, 906-991). **By pattern only** (every plain `return: 0`, `continue` and `break`
with its two lines before): the rest of the walk (the statements and `array_local`, the lookups from `step` to
`advance`, the text from `word` to `called`) and `l1_emit_expr.lm2`.
**Not read:** `l1_emit_decl.lm2`, `l1_emit_header.lm2`. So the writers of expressions and declarations are still
open, and I say so rather than call them clean.

| # | File:line | What is lost | When | Right or defect |
| --- | --- | --- | --- | --- |
| S1 | walk, `word` (the branch `seen = 2`), `typed`, `door_inside` | «no TYPE» has two causes that the walk cannot tell apart: the TYPE is the adapter's (a word of C), or the walk could not tell the TYPE of a declaration (`find` answers 2 for both). `typed` refuses an expression with no TYPE unless a door, or such a variable, stands anywhere inside it; then it is written as it stands, whatever rule another part of it breaks | `x@ := c.f()` where the left side is no place; an index that is no integer beside a door; a variable declared with a TYPE word the Builder does not know | defect: the two causes need two answers. The C compiler catches most, not all |
| S2 | walk, `initial` | the declared value of an omitted input is written by `node` in the state of the CALLER: a name in it is looked up from the call, not from the declaration | a group with `a :int 1` and `b :int a + 1`, called from another group with `b` omitted | to confirm: "the expressions are evaluated once in their original context" (`html/LMX_semantics.en.md:1944`). With the fill read from the graph (the author, 20 December) this goes away for a ready value; it stays for a value that is a computation |
| S3 | walk, `initial` (three `put(text '0')`) | an input that declares no value is written `0` in three places | any omitted input with no declared value | the same row as W4: by the lead's rule a default is a refusal; by the author's word of today the fill reads the place of the graph, and what an empty place gives is the rule of `uninit`, not `0` |
| S4 | walk, `constant`; `kernel/lower.lm2:105-124` | the number of a group of literal places is written by inference, with no `const` in the source | every `Module\group\name` of the kernel | covered by my answer to the lead (PROGRAM-GRAPH, section 4): the groups get `const:`, the inference goes |

Rows of the first reading that the working copy has repaired, as I read it: W1 to W3, W16, W17 (`bind_write`, with
the notes `actual_label_unknown`, `actual_after_label`, `actual_extra`, `actual_twice`), W5 (`required_input`), W6
(memory answers 2), W4 for a declaration cell, W7 (a caller outside the module passes the address of a local that
holds the declared value), W8 (no bound of 64).

**The statement writer is clean by what I read.** Every refusal of `l1_emit_stmt.lm2` goes through
`refusal\refuse`, which sets `failed` (`:92-103`), and every text function that answers 0 sets `failed` at its
caller; a statement that matches no form is refused (`not_a_statement`, `:794-795`).

## Mix in the base code (the author's rule of 20 December)

The author: «Mix будет надстройкой которая цепляется к узлам и к позиции внутри атома … надо четко отличать базовую
функциональность от надстроек». For each place: does the base read a cell and leave it alone, or does it carry the
logic of Mix?

| # | Where | What the base does | Verdict |
| --- | --- | --- | --- |
| M1 | walk: `advance`, the loop of `bind_write`, `declaration` and `initial` (each tests `Printer\field\string_mark`) | a mark inside a string stands as a cell of its OWN after the literal, in the same list as the actuals or the cells of a declaration; every base consumer of that list has to pass it over, in four places today | the superstructure leaks into the base: a consumer that forgets the skip counts a mark as an actual. By the author's sentence the mark belongs on the atom (a position inside it), not beside it in the list. For the lead: this is the Reader's choice of where a mark is kept, and it is the one place where Mix shapes base code |
| M2 | walk `statement` and `type` (`statement_mark`, `operand_mark`, `operand_string_mark`) | a mark that stands as a statement or as an operand is refused with a note | right: the base reads the kind of the cell and stops |
| M3 | `l1_emit_expr.lm2:1345` | a disabled Structure writes nothing | right; it is the `#` of the grammar, not Mix |
| M4 | the Reader: eleven refusals «form not written yet» that are Mix (Haiku's list, `dev/k3-work/haiku/P0-FALLBACK-FORMS.md`) | the base refuses them and the syntax checker gives them to P0 | right for the base. But it holds P0: by section 2 of BOOTSTRAP-LEAVES the old parser leaves before the accepted build, and a page with Mix then has no checker until the superstructure exists. For the lead to weigh |

## The declaration writer and the header writer (read 20 December, evening)

Read by groups and by every plain exit: `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` (782 lines, 90 refusals) and
`l1_emit_header.lm2` (371 lines, 35 refusals), at main 3e8a3128a. I ran nothing.

- The plain `return: 0` exits are of three kinds only: a job that succeeded, a buffer that had room, and the answer
  «no» of a classifier (`modifier\kind`, `code_child\check`, `dependency`). I found no place where a cell is passed
  over without being written or refused. In `signature\write` a child of DATA is either `return`, or a parameter
  written by `declaration\write`, or a method (`code_child\check` != 0) that `l1_emit_fn.lm2` stacks.
- The header's passes each take the items of one head (`include`, `type`, `struct`, `enum`, …). An item of another
  head is the affair of `L1Headers\check\item`, which `parts\check` calls first for every item; I did not read
  `L1Headers`.

**D1 (mine). One classifier decides by a list of words.** `code_child\holds` (l1_emit_decl.lm2, under
`code_child`) answers whether a group named by a TYPE word (`size_t:` in clock.lm2:7, `uint64_t:` in Platform) is a
group of methods or a typed block of declarations. It says «methods» when a child Structure other than `return`
holds a declaration or a Frame named `if else while until return break continue os`. Its own comment: «the word
alone does not tell».

- The case it can miss: a group named by a TYPE word whose method holds only assignments and calls, with no
  declaration and none of those words. The answer is then «typed block», and the method is written as a declaration
  or refused; which of the two I did not trace.
- The introduction has both forms on one page: `int: last := 0, total := 0` and `case:` / `int:` / `white:` with
  `return: 255`. So the split is the language's own, and the Builder already makes it for the clean graph. The
  writer should ask the same rule, not keep a second one made of statement words.
