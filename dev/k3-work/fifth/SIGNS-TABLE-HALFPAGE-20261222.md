# The signs' table as data of the graph (fifth, 22 December; half a page for fable_pc and Opus, before the code)

Follows `SIGNS-TABLE-DESIGN-20261222.md` and fable_pc's answers to it (ordinary LMX data, built by commands, walked by the Reader; no second generated class).
**D** is mine.

**Shape.** One group of rows of literals, one row for one sign (48), five cells: text, uses, priority, rightward, threshold. The five cells are declared at the table in LMX,
and each bit of `uses` is a named constant beside it, so that a row is checked without the walker's source.

    signs:
        ("+" 3 100 0 130)
        ("*" 1 110 0 0)

The uses cell carries the suffix bit too, so the second list of signs (`Operand suffix`) leaves and `Binding` asks the table. The walk's `kind` is not a column.

**Where.** In the module `Operations` (`kernel/operations.lm2`, component `expression`), in place of the 22 `rows(…)` calls. It stands under the module's `immutable:`.
It is part of every program that carries the kernel, as the rest of the module is.

**What the Reader walks.** (fable_pc's answer to (1), in place of my root slot.) The table is in the Thread's own graph, `independent: immutable`, and `Operations table(arena)`
reads it by the ordinary read, once for a reading; `row(name)` and every caller stay; no text is split. The stub's Thread has it in the part the commands built. A Thread
made later is GIVEN the branch at its making: the maker puts into the child's graph the original physical reference, under the same name, no copy (today
`ParserService arena_thread start` hands its child an empty graph: that line changes, and the interpreter's service the same way). One method for it, «give a child the
immutable branches of the maker that its entry reads»; its list is one branch today. Not the canonical arena's root: data does not enter a Thread by a common root
(LMX_semantics: no hidden shared R0 context; R0 is not global storage), and the table is graph data that fromLmx replaces. Numerals of a row are read as written.

**The child's shell and its graph pointer** (fable_pc's (b) and two points; read in the generated C, nothing run). A child is given the path only: a root and an `Operations`
with as many fields as the maker's, `signs` at its own number as the original `independent: immutable` reference, names bound, every other slot the ABSENCE record.
One method builds it; it takes the graph to mirror and the arena that will own the shell, and knows nothing of who the parent Thread
is: the graph is that of the Thread whose code RUNS the making (in the tool its own, not the asker host's, whose graph is empty). The parser's service and the
interpreter's call it.
(1) Today a general entry computes `lm0_graph = Calls\lexical_graph\root(lexical)`, and `lexical` is the parent of the node the body is bound to
(`Calls arena_graph_result invoke`); `ParserService start` binds `serve` to a root, so the pointer is 0. **D**: the maker makes the child's graph as a node UNDER the shell
root and binds the body to it: `lexical` is the shell root, and so is `lm0_graph`. The stub's R0 reads its Thread's graph directly and needs nothing. The node is the child's
own by its `parent` link only, not a cell of the shell root, so it takes no number a compiled path could mean.
**Two graphs, two roles:** the graph a Thread STANDS IN is the kernel's part its compiled methods are a projection of; a program's graph that the interpreter runs is DATA,
handed to it by addresses. So the interpreter's Thread is given the kernel's part as the parser's is, from the tool's own graph, never the program's root as `lm0_graph`:
its listing is not empty (it opens the signs' list, `Operations table`), and the interpreted program already reaches it as an argument (the request's list of checks).
(2) A read of a place not given ends aloud with the input and the method (`Records owner_index_method_input_to_ref`: no such field, or a skipped position); a slot holding 0
would answer null, so the shell's other slots hold the absence record, as the part of a graph does already. The completeness proof is cheap: a script over a product's C
follows from each service's entry (the parser's, the interpreter's) every function that takes `lm0_graph` and lists the field-number paths it reads; the expected set is
written down, `Operations\signs` and nothing else today, and the check runs with the acceptance, so a graph read added later is named there and not by an abort in a child.

**The imprint.** A property of the product: the tool writes the class whether the recipe has the line or not. One rule: the part the C reads, the table in it, then the
text where the recipe names none. After the text is read, Threads made from then on are given the branch of the new graph; the first part is released when no Thread made
from it lives. Nothing is put again, and one graph stands for a Thread at any moment. A smaller part for a product that reads its text is an optimisation and waits.

**Before the code, step 0.** The part cannot be made for every program today (the tool ends 14 where it is not). I force the imprint on every acceptance case and count what
refuses, by reason; and for one small case the commands, the bytes of the C and the seconds of the TinyCC build against today's. What refuses is mended first, in the imprint.

**Proof.** `tests/signs_table.lm2` (written against today's table, it passes: each of the 48 signs asked by `row(name)`), generations equal, the seed reproducing, `reader_check` and `parser_random` unchanged, the form gate clean, all cases.

**Answered.** fable_pc approves with the above; a form of `independent: immutable` that the walk or the builder does not write goes to fable_pc with its refusal, the word
is not dropped. Opus had answered «yes» to the root slot; fable_pc's «no» is taken unless Opus says otherwise.

## Later the same day (fable_pc's last word; Opus)

- **Form.** `signs` alone, inside the module, in the two-level block `independent:` / `immutable:` / `signs:`. Do not «simplify» it to `independent: immutable:` over a block:
  by the grammar that is another graph (an empty `immutable` and the block beside it; LMX_grammar :310, :458, :515). Not the whole module: an independent Structure's
  methods cannot reach names through the removed parent link (:1587), and `Operations` names other modules.
- **The cut.** The BUILDER gives the value declared under `independent` parent 0 (:242, :1550, :1585 «does not change an existing object's parent»); the written node stays and
  holds it. The imprint and fromLmx follow from it. No kernel or test source writes `independent` today, so first: generations equal, C of generation 2 byte for byte, and a
  test of the rule. **Open, asked before the code:** `walk graph_place` makes a read's field numbers by climbing `parent` to the root; at a cut branch the climb stops early
  and would emit wrong numbers without a refusal.
- **The giving** asks the branch for both qualifications and parent 0, else refuses aloud (:2431); by what they are known today (marks or written nodes) is said at the method.
- **Collector** (read, not run): it marks and walks only addresses that the arena's page index finds (`Collection state_address swept`), so a reference into another arena is
  a terminal, neither walked nor freed (:2923). No mend needed; a test of it comes with the code.
- **The author's road** (:2919-2921): «Bootstrap may construct an immutable typed Array of translation-known branch references and explicitly supply it to the root Message …
  The same ordinary Array mechanism works in any L3 Thread arena». The shells are our form of that explicit supply for reads compiled as a path from the root; an Array would
  ask the walk for another kind of read, shells ask no translator change.

## The form of the child (fable_pc's B, taken; it replaces the shells above)

- `graph_place` takes the chain of HOLDERS by which the name was resolved (`state\want_holder`), not the climb by `parent`; needed anyway, for the stub's own read. The
  other climbs (imprint, `graph_part`) are sorted into «holder chain» and «lexical chain (stops at 0)» and listed here with the code.
- The maker gives the child a root with one NAMED cell, `signs`, holding the original reference (both qualifications and parent 0 asked, else refused). `serve` takes it by
  the ordinary lookup by name and hands it down as an input; `lm0_graph` stays 0, a stray read aborts aloud. The kept listing: from every child entry, compiled graph reads NONE.
- Changes counted: `Operations table` takes the rows as an input; `Reader arena_source_count read` gains it, defaulted for every other caller; `ParserService`: `start`,
  `serve`, `answer`, `reply`; the interpreter's `serve`, `answer`, `run`; `Reader sound` asks its state's own list. No mirror method, no absent slots, no node under a root.
- Found by trial with the shared tool: a default written as a path through a module's name into a group of literals is refused (`statement_literal`, the flat route); a method
  of `Operations` that returns the rows through a local (`held :@KernelLmx @(signs)`, `return: held`; `return: @(signs)` itself is refused, no route) works as that default.

## Conditions (fable_pc), and the two refused forms

- The default must never run in a child: every call of `read` and of `table` reachable from a child's entry fills the input; the kept listing (compiled graph reads reached
  from each child entry: none) proves it. It reads the product's C, where a call that leaves the input out IS a call of the default's method, so defaults are followed.
- The method of `Operations` returns the rows through a local, and one comment line there says the local stands for a form not written yet.
- Refused form 1, `probe/refused/path_into_literals.lm2`: `given :@KernelLmx @(DfltPath\Data\rows)` → exit 15 «a form is not written yet: statement_literal» in
  `DfltPath\Data\rows` (the flat route; sonnet's step (iii) removes it).
- Refused form 2, `probe/refused/return_of_address.lm2`: `return: @(rows)` in a method of `return: @KernelLmx` → exit 11 «the conversion table has no route from the TYPE of
  the value to the TYPE of the result»; the same value through `held :@KernelLmx @(rows)` / `return: held` passes (returned addresses; coder's step, f70d5bec1).

## Step 0, done: `imprint:` forced on every case (shared tool, main; forced, a product reads NO text)

223 cases: 216 pass. All seven others (and `data_rows`) pass with the same tool and sources without the forced line.
- **The part cannot be made (tool exit 14, no reason told): 3.** `holder_field`, `pointer_field`, `pointer_field_zero` (graph fields of a Structure without methods, and
  `:@Model 0`).
- **Made, red at run: 4.** `pointer_return` (134), `walk_v3_p1_explicit` and its negative control (134): «the graph holds a skipped position where a value is read» — a
  field reached through an ADDRESS of a graph Structure is not in the part. `running` (50): walks the whole program graph. With the text read after the part, all four have
  their graph; a binary without a text keeps the first gap.
- **Cost, `data_rows`:** C 716540 → 776708 bytes (+8%), TinyCC 22 → 23 ms, the part's class 693 lines: 673 commands, 669 of them empty slots.
**So before the table:** the 3 are mended in the imprint (every product will carry the part); the gap of a field read through an address is mended or told at build.

## The three «not made»: one cause, a second one beside the closure rule (fifth)

`holder_field`, `pointer_field`, `pointer_field_zero`: a graph place `:@Model` has a TYPE whose target is the Structure `Model` itself. The class fills its TYPE
descriptions first (`held[i] := intern(… target …)`), before any Structure is made, and can name as a target only a system TYPE or a description already held. The writer
failed in its last step and said «memory is short»; it now says the reason (refusal `target`), and the tool prints it. To write it, the class must have the target Structure
before that TYPE: (a) `GraphPut` makes the empty shells of the target Structures first, then fills the TYPEs, then puts the cells into them; (b) the TYPE of such a record
is made by a command after the Structure and set on the record. Not covered by the closure rule, which chooses the part; this is the writer of its class.

## The order of the class, mend of the three «not made» (fable_pc's (a); Opus: mine)

Made first are only the Structures that a TYPE of the class names as its target, then the TYPEs (`types\fill`, which then takes the state), then today's commands. The set is
computed, not named: the writer writes the class once; where its last step meets a target it cannot name and that target is a Structure of the graph, it takes the targets of
all the held TYPEs and writes the class again with them made first. A part with no such TYPE is written once, byte for byte as before. (The widening to every Structure was
withdrawn by fable_pc: dearer, for references nobody has shown to fail.)

**fable_pc's condition 2, a VALUE that addresses a Structure later in the walk:** already served. A Structure met by a pointer, a parent or a name is made where it is met, in
no slot (`GraphPut\put_above\met`, then `put_int_type_count_name\apart`), its number is taken, its cells are written after the walk from the queue; when the walk reaches its
slot it is «met before» and only its copy goes into the slot. Only a TYPE could not use this route, because the TYPEs stood before the state. So it is one cause.

## Found when the writer's mend met real programs: the PART does not hold the target (fifth, 23 Dec)

The writer's mend works where the target is a Structure of the graph written (test `graph_tool_types`; a hand compile of its class gave a copy alike its graph). On the three
cases it did not finish: the class is written from the PART, and `GraphPart` copies Structures and cells but keeps each record's TYPE, so `@Model` still names `Model` of the
ORIGINAL graph. Made first, that Structure pulled every Structure above it in the original graph into the class (over 1 GB of memory, not finished in 5 minutes; stopped).
The writer now takes only targets that stand under its root, so these cases are refused again, by name. **What mends them is in `GraphPart`:** a copied record whose TYPE
targets a graph Structure needs that Structure in the part (whole, by the closure rule) and the TYPE interned again with the copy as its target. So the three are the first
case of the closure rule, not the writer's alone.

## The closure of the part, as written (graph_part.lm2; fable_pc's rule)

Three passes over the same set: **mark** (repeated until a pass brings nothing; each Structure once a pass) takes whole every Structure that a read ends at, that a TYPE of the
part names, that a pointer of it holds, that a cell refers to from elsewhere, or that is a name; the Structures above it hold it. **make** creates the Structures, one map
original → copy. **fill** writes their cells, each reference to the copy, a TYPE that names a Structure interned again on the copy. A cell that refers to the root makes the
part the whole graph. A Structure no parent holds is taken whole (two paths may meet it). A pointer to what is no Structure stays refused. The tool prints how many
Structures each kind brought whole. Tests: `graph_part_cases` (one reference of each kind, a skipped cell, a cycle through the root). Not yet: the real cases, the costs.

## The closure on the real cases (imprint forced; 23 Dec)

7 of 8 pass: `holder_field`, `pointer_field`, `pointer_field_zero`, `pointer_return`, `walk_v3_p1_explicit` and its control, `data_rows`; generations equal. Two faults of the
first writing, found by these runs and mended: a number literal in a whole row was refused (the part judged it by the literal family; now by the TYPE described, as the
writer does), and a copied Array kept as parent its holder in the SOURCE, so the writer climbed out and wrote the whole program (25 MB of class for two tables of literals;
37 KB after). **Costs, `data_rows`:** 673 → 694 commands, C 777131 → 779946 bytes (+0.4%); `pointer_field` 693 commands, 784946 bytes (it had no part before).
**The kernel's own part** (its recipe does name `imprint.lm2`; an earlier line here said otherwise and was wrong): unchanged by the closure, 1288 cells and 3 descriptions
as on main, the first method of its class (about 1000 of 1292 commands) identical line for line; the other commands were not compared.
**A third fault, found by that comparison and not by the eight cases:** a TYPE with nothing to retype came back as its TARGET, so every null `:@char`, `:@int` of a part
became a `char`, an `int`. Mended; `graph_part_cases` holds it (red without the mend). The cases were rerun: 7 of 8, `running` as before. **Seed:** a laid tree goes
through the present seed and then reproduces itself byte for byte (`build_from_seed.sh`; two steps first, since the seed's translator is older than the sources').

**`running` stays the one red (exit 50):** it takes the program root from its Thread (`Thread\item_to_ref_lmx\graph`) and reads under it by kernel calls, so no read is
recorded. fable_pc: the call counts as a read of the root only where it is reached BY CALLS from R0, not through a method whose reference goes to another Thread. Facts: no
kernel method calls that accessor today (two comments in walk.lm2); thread.lm2 reads the field itself (`:194`, `:802-824`); the walk keeps `call_from`/`call_to`; whether
it also reaches a method by its reference alone is not yet checked.

## Two gaps of the part, named and not mended (fable_pc, 23 Dec; closure accepted)

1. **`running`** (the red of the forced run): it obtains its Thread's root through `Thread\item_to_ref_lmx\graph`, which the translator does not see. The door rule lands
   only with the reach distinction («called from R0» against «its reference is taken»). The day a service's entry calls that method, by the form settled for the signs,
   the distinction is no longer optional. `thread.lm2` `:194` and `:802-824` read the field directly, inside the door's own module.
2. **A Structure climbed to by `parent`** from a graph reference is not seen: **not written yet**. Witness `tests/climbed_parent.lm2`: passes with the text, exit 1 where
   the binary carries only its part.

## `independent`: the cut is written, and the translator cannot yet live with it (fifth, 23 Dec)

The builder's cut is in `held-independent/` with its README. A name above is refused from inside, as the rule says. But the walk (117 uses of `parent`) and the unit (30) climb
it to find who HOLDS a Structure, so a method or a data group under `independent` no longer translates at all (with main's tool, which does not cut, all three controls
translate). `graph_place` by holders is one of these climbs, not the whole. Ways: (A) sort every climb into holding and naming, with a way to a cut Structure's holder (the
walk's own descent, or a search from the program root; no back-link exists); (B) the translator's graph keeps `parent` as the holding link and its name lookup stops at an
`independent` block, the cut made in the graph that runs (the product's builder and the imprint).
