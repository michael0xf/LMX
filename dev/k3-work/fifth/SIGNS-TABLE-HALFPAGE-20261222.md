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

**What the Reader walks** (fable_pc, 23 Dec; no `independent`, no giving of a reference). `signs` stands under the module's `immutable:`. In the Thread whose program it is,
`Operations table` reads the rows from that Thread's graph, once for a reading; `row(name)` and every caller stay, no text is split. A child is given a COPY of the rows, made
in the child's arena at its making, as the named cell `signs` of the root the maker gives: the ordinary merge, which copies («One merge copies the complete used graph with
required references»; LMX_semantics :2424 for a reference inside the copy). Nothing is read between arenas, nothing is checked, the collector meets nothing foreign. The
copy is the closure's one map, original to copy, pointed at a branch and an arena. Sharing the rows by reference is an optimisation and waits.

- The entry (`serve` of the parser's service and of the interpreter's) takes `signs` from its own root by the ordinary lookup by name and passes it as an input;
  `lm0_graph` stays 0 in a child, so a stray read ends aloud.
- `Operations table` takes the rows as an input whose default is a call of a method of `Operations` that returns the rows through a local (one comment line says the local
  stands for a form not written yet). `Reader arena_source_count read` gains the input, defaulted for other callers; `ParserService` `start`, `serve`, `answer`, `reply`;
  the interpreter's `serve`, `answer`, `run`; `Reader sound` asks its state's own list.
- **The default must never run in a child:** a kept check of the acceptance, a script over the product's C that follows from each child entry every function taking
  `lm0_graph` and every default call; expected compiled graph reads from a child's entry: none.
- **The imprint** is a property of the product: the part the C reads, the rows in it by the closure, then the text where the recipe names none.

**Proof.** `tests/signs_table.lm2` (on main: each of the 48 signs asked by `row(name)`), generations equal, the seed reproducing, `reader_check` and `parser_random`
unchanged, the form gate clean, all cases, and the forced run's line for a case that reads `signs` (to fable_pc).

**Refused forms met on the way:** `@(Module\Data\rows)` as a default (exit 15, the flat route; since taken by sonnet's path forms) and `return: @(rows)` (exit 11; since
mended by coder, 693c863d3).

**The builder's `independent` cut** is held (`held-independent/`), lands later as its own step (fable_pc's form A): one graph, always cut; the translator asks «who holds
this» through one method (`parent` where not 0, else a holder found in one descent), every climb goes through it except the name lookups upward, which stop at parent 0.
`graph_place` stays as it is until then.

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

## What a part promises (fable_pc, 23 Dec; the two former «gaps» are not gaps)

A product that carries the part of its graph and never reads its text has that graph and no other: a reach past the paths (the Thread's root, `parent`) gets true answers
about the graph that exists. There is nothing to detect and nothing to refuse, and no static rule is owed. The part is «та же самая часть которая необходима для старта
бинарника» (the author, 21 December); the rest of a graph stands up from the text by fromLmx: «обычную программу поднимает уже работающее ядро через fromLmx», the commands
are used «в ядре только для запуска самого бинарника ядра».

- `running_imprint` leaves the table (the plain row `running` checks the same program with the text).
- `climbed_parent_imprint` is the row of the tool's general case («принимает готовый LMX граф … и создает LMX код который уже строит точную копию исходного графа»): known red
  until the recipe line can name a Structure (`ClimbedParent\Outer`), which then goes straight to the writer; the test keeps the compare of
  `probe/imprint-root-20261223.patch`. One condition: a path and a file name do not share one field told apart by a guess. When: Opus's order, not before the interpreter.
- The ROOT line is withdrawn: a test program's whole graph is the whole kernel's, 325,628 cells, a 15 MB class that did not translate in 600 s (a finding for Opus, no row's
  condition).
- A non-null pointer that names no Structure (`name :@char "abc"`) brings its target (fable_pc's ruling B, mended 23 December): a copy of the dense Array it looks into
  or of the record it names, the pointer aimed at the copy. What it refers to is asked in one place, `GraphTransfer arena_address_object_offset_to_int referred`, by the
  part and by the copier. Refused still: a target the graph's arena does not hold, an Array of pointers or Structures, a pointer to a pointer. Cases
  `pointer_part`, `pointer_part_imprint`, `graph_part`.

## `independent`: the cut is written, and the translator cannot yet live with it (fifth, 23 Dec)

The builder's cut is in `held-independent/` with its README. A name above is refused from inside, as the rule says. But the walk (117 uses of `parent`) and the unit (30) climb
it to find who HOLDS a Structure, so a method or a data group under `independent` no longer translates at all (with main's tool, which does not cut, all three controls
translate). `graph_place` by holders is one of these climbs, not the whole. Ways: (A) sort every climb into holding and naming, with a way to a cut Structure's holder (the
walk's own descent, or a search from the program root; no back-link exists); (B) the translator's graph keeps `parent` as the holding link and its name lookup stops at an
`independent` block, the cut made in the graph that runs (the product's builder and the imprint).

## Stopped before the table lands: the Reader cannot take its table from the program graph as things start today (fifth, 23 Dec)

The 48 rows are written and translate; `Operations table` reading them does not. The new tool says (after the mend below): «a method that reads the program graph is
called where no call of it is recorded», `in immutable\Stub\start\run`: the stub's start reads the program's TEXT with the Reader, so the Reader would read its table from
the graph it is about to build. Source held: `probe/operations-table-20261223.lm2.held`.
- **Two forms not written, found on the way:** an input default that reads the graph, `@(Operations\signs)`, left out by a caller of another module (the translator fails
  with no word); a default that calls a method, left out likewise (exit 15, `input_source_named`). Inside one module both work.
- **Silent failure mended** (`unit.lm2`): the three refusals of the graph pointer made after the walk were answered as «memory is short» (exit 10, nothing printed);
  each now says its sentence and the method.
- **D, to be decided:** the graph must exist before the text is read, as the page's «the part, then the text»: (1) every product carries its part, `imprint:` in the recipe or
  not; (2) `main` builds the part first and declares the graph pointer it then hands to `start`, as R0 declares its own; a child keeps passing its copy as an input. Without
  (1) and (2) the table stays built by calls.

## The table stands for the main Thread; the children wait on GraphTransfer (fifth, 23 Dec, ~03:50)

main 4b944d58a, NOT to merge. By translation: 23 of 24 cases (rows as data, explicit rows to the Reader, both services' children given a copy). fable_pc's rulings: a direct
Reader call in a Thread not given the rows aborts rightly (`tests/parser_service` changes, not the kernel); the copy of the rows made by `Operations` leaves, the general copy
is used. That one cannot: `graph_transfer.lm2` `context_value` copies `parent(old)` and with it every Structure above, and `context_source find` scans all pairs; a
two-row group did not finish in 120 s (run). Filed to Opus: a copy of a branch cut at its root.
**graph_part's copier and GraphTransfer** (fable_pc's line 6): the closure copier takes one arena and tells a Structure by that arena's TYPE, so called across arenas it
copies nothing; GraphTransfer takes two arenas. One of the two being the other with one arena is a later step.

## WHAT THE TABLE WAITS FOR (fable_pc: it waits whole; nothing of it enters the common kernel, whose Reader and services build it by calls and pass)

Either of:
1. **A copy of a branch between arenas** by the site's sentence (html/LMX_semantics.en.md:2422, 14.3.3): «Merge copies the complete used graph, including required
   references and lexical chains to a zero parent. … Required copied ancestors do not become extra visible result fields.» Today `graph_transfer.lm2:344-349` copies
   `old\parent` as a VALUE, so each ancestor comes with all its cells. fable_pc's reading: an ancestor is copied as a link of the chain, as the closure of `graph_part` does
   inside one arena; the one copier to keep is that rule with GraphTransfer's two arenas and TYPE localisation. Who writes it and when is Opus's.
2. **The `independent` cut** after the walk's climbs are sorted (form A): the rows are then `independent: immutable`, a child is given the reference and nothing is copied
   (:2428-2431). The longer road, not needed if 1 comes first.

Then: `probe/`-free, the files of 4b944d58a without the private copier; `tests/parser_service` changed once, with the children's road.
