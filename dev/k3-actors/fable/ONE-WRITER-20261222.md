# One writer of a graph as text (fable_pc, 22 December 2026)

Ordered by Opus, for after the first build. The kernel has two writers of a graph as text, `kernel/printer.lm2`
(1,404 lines) and `kernel/writer.lm2` (1,240 lines, `sys.toLmx`). This page says who calls the Printer today and
for what, which of those uses are the Writer's by the documents, what of the Printer is no writing at all, and the
order of slices to one writer. **Paper: I read the callers in `lmx-dev/kernel-3` on main 3f2bc42e7 by grep and by
the lines around each call; I ran nothing.** Counts are a script's over `*.lm2`.

## 1. What the documents give

One writer, and no second language for a person:

- «`sys.toLmx(@S)` receives a reference to the named Structure S and writes its current clean graph … The text
  preserves enough information to reconstruct the graph» (`html/LMX_semantics.en.md` :2830-2832).
- «Ordinary source files, in-memory Message text and `toLmx` output use the same grammar rules» (:2843).
- «Inspection presents the requested permitted graph through `toLmx`» (:3134).
- A step's observation «uses the same `toLmx`, not a second debugger-state language» (:3183).
- «A diagnostic dump that loses null slots or unnamed cycles is not accepted as this codec merely because its text
  is readable» (`docs/spec/kernel-implementation.en.md` :1219-1220).

So a text of a graph that the kernel shows to a person is `toLmx`'s as much as a text that is read back. No sentence
gives the kernel a second writer.

## 2. The Printer is five things in one file

| Part | Lines of `printer.lm2` | What it is | Used outside the file |
| --- | --- | --- | --- |
| A. The kinds of a cell | `field` (:30-49), `arena_place\field` (:1225-1277), `arena_place\operator`, `\callable`, `arena_place_square`, `arena_type\callable`, `arena_list_*` (:1278-1404) | a question about a cell: atom, literal, skip, comment, record, group, square, mark, frame, declaration, composite | `arena_place\field` 264 times, the sixteen names of `field` 475 times; `walk.lm2` alone 152 and 245 |
| B. A word's comparison | `arena_name_word\equals` (:1349), `arena_name\composite` (:1333) | whether a name is a given word; whether a name is a Structure of parts | `equals` 132 times in 12 files (`walk` 52, `static` 20, `writer`, `unit_declarations` 9 each); `composite` 38 times |
| C. The spellers of a value | `arena_type_address\string` … `state_number_base\radix` (:630-1132), `arena_value_name\matches`, `source_width\read`, `arena_wrapper\assigned`, `arena_value\head` | the text of a literal, a record, a character, a number, a string, a comment | `writer.lm2` («A record, a literal, a TYPE and a comment are written by the spellers of kernel/printer.lm2», its head); `numbers.lm2`, `l1_emit_*`, `walk.lm2` (`matches`), `operand.lm2`, three tests |
| D. The page | `state\run`, `state\space`, `state_word\write`, `state_bytes_count\write`, `state_column\newline` (:105-260) | the buffer of the text and its column | `writer.lm2` 68 times; `tests/syntax_check.lm2` 5 |
| E. The writer of a form | `arena_structure\text` (:50), `arena_head\text` (:77), the jobs and the flags (:11-29, :260-630) | **the second writer**: lines, short forms, brackets | 9 + 2 calls, section 3 |

A and B are no writing at all. C and D are the lower half of the ONE writer already: the Writer stands on them. Only
E is a second writer, and it is the smallest of the five by its callers.

## 3. Who calls the second writer (part E)

| The call | What the text is for | Whose by the documents |
| --- | --- | --- |
| `walk_text.lm2:23`, `WalkText\arena_slot_to_lmx\item`: «the text of an item of the graph as toLmx writes it». Called 16 times: `walk.lm2` 10 (:1508, :1726, :1965, :2202, :2289, :2550, :5387, :5409, :5423, :6224), `unit_declarations.lm2` 3, `walk_text.lm2` 3 | **text that is read back**: a record, a literal or a declaration written into the L1 text of a unit | the Writer's |
| the same text, then `WalkText\arena_text_to_size_t\value_start` over it (`walk.lm2` :1516, :2207, :2300, :2553, :6227; `walk_text.lm2` :225) | **a question about a cell answered by scanning printed text**: where the value of a declaration starts; `valueless` (:2553) decides «this declaration has no value» by the text's end | no writer's: a question of the graph (part A) |
| `walk_text.lm2:123`, `arena_slot_array_to_int\array` | **a question**: «the head of an Array … its text starts with `[`» | no writer's: the first part of the composite name is a square |
| `unit.lm2:1028`, `Unit\state_holder_to_ref_lmx\printed` (called at :876, :903) | **text that is read back**: the DATA of a group, the line `D\|module\|group\|text` of the unit | the Writer's |
| `unit.lm2` :414, :1321, :1406 | **text for a person**: the statement or the expression a note of the walk speaks of, 300 or 400 bytes, breaks written `~` | the Writer's (:3134, :3183) |
| `tests/printer.lm2` :360, :386, `PrinterCheck\arena_text\made`, from which 13 other test files take their texts by my grep (the file's own head says 22); `tests/p0_right_tail.lm2:225`, `probe_records.lm2:198`, `reader_probe.lm2:60` | text for a person and text compared with an expected text | the Writer's; `tests/printer.lm2` itself says «No text of sys\toLmx is expected here … toLmx writes the base grammar, by the writer of kernel/writer.lm2» and its name is the old one |
| `arena_head\text`: `tests/graph_dump.lm2:738`, `tests/reference_text.lm2:53` | the text of a head made of parts, for the dump | the Writer's speller of a head |

Two things follow.

**The fault that hides is the second row, not the first.** Where the walk writes a text and nobody decides by it, a
wrong text is caught by the Reader of L1. Where the walk DECIDES by scanning the text it has just printed, a change
of the writer changes a decision silently. Those six scans are the places to end first.

**The Printer's text of an operation is not read by anyone.** The lead's fact: the Printer writes an operation as
`+: a b`. The 16 calls of `item` are given a record, a literal or a declaration, never an operation, which is why
the faults were hidden: the wrong part of that writer is exactly the part with no reader.

## 4. What should stand apart under a name of its own

Names are the lead's; I give what each thing IS, so that the name says it.

1. **The kinds of a cell** (part A): what a cell of the graph is. It is the reader of the graph that every consumer
   uses: the walk, the Builder, the Writer, the graph tool, the dump. It belongs beside the records and the names,
   not under a writer. Some 740 sites.
2. **A name's questions** (part B): `equals` and `composite` are questions about a name and belong with the names
   (`names.lm2`). 170 sites.
3. **The spellers and the page** (parts C and D) are the Writer's lower half. They may stay a file of their own, named
   for what they spell; the Writer imports them. `numbers.lm2` and `l1_emit_*` use single spellers of a number, which
   is right: one speller of a value for every text.
4. **Part E leaves.**

## 5. The order of slices

Each slice is one commit, proved by equal generations and the acceptance; where the C of generation 2 must stay the
same byte for byte, the slice says so, and that is its strongest proof.

| Slice | What | Proof |
| --- | --- | --- |
| 1 | Parts A and B move under their own names; no line of logic changes. A script renames the 900 sites | generations equal; the C of generation 2 differs from the former only in the names of functions; acceptance unchanged |
| 2 | The six scans of printed text become questions of the graph: «has this declaration a value» from its cells, «where the value starts» from the cell of the value, «the head is an Array» from the first part of the composite name | **the C of generation 2 is the same byte for byte**: the decisions are the same, only their source changes. A difference is a finding: a place where the text and the graph disagreed |
| 3 | The three texts for a person in `unit.lm2` come from the Writer | the acceptance; the notes of `walk_check` that carry `\|S\|text` are rewritten once, by rule |
| 4 | `WalkText\arena_slot_to_lmx\item` comes from the Writer, one kind of item at a time: literals, then records, then declarations, then Arrays | the C of generation 2 byte for byte where both writers spell the item by the same speller (part C); a difference names the item and is decided by the base grammar |
| 5 | `Unit\state_holder_to_ref_lmx\printed`, the D lines of a unit, comes from the Writer | generations equal; the reading of a D line takes the Writer's text |
| 6 | `PrinterCheck\arena_text\made` and the four test callers take the Writer's text; expected texts are rewritten by a script from the sources | the acceptance; every rewritten expectation reads back by `tests/pair.lm2`'s rule |
| 7 | Part E is deleted: `arena_structure\text`, `arena_head\text` as a writer, the jobs and the flags; `tests/printer.lm2` takes the name of what it proves | generations equal; nothing names the deleted groups; the form gate |

Slice 2 stands before 4 on purpose: once no decision reads a printed text, changing the writer of that text cannot
change what is compiled, only what is written.

## 6. What I could not settle by reading

1. **Can the Writer write one item alone?** `item` binds the cell's name to a one-cell Structure and prints that.
   The Writer's entry is `Writer\arena_structure\text(arena structure)` and its role `document` writes cells one by a
   line. Whether a one-cell document of a record gives exactly `name :TYPE value` on one line is to be run, not read.
2. **The Writer refuses; the Printer never does.** Two refusals of the Writer are known (`tests/printer.lm2`: a mark
   of Mix outside a string, and an atom that keeps the quotes of a string with a mark inside). A note for a person
   must not lose its statement to them. Slice 3 needs the rule for it: the Writer writes what it can and says where
   it stopped, or the note says «no text in the base grammar» as `tool.lm2:669` does today. That is the Mix slice's
   to close, not a reason to keep a second writer.
3. **One line.** The texts for a person are cut to 300 and 400 bytes with breaks written `~`; that cutting is the
   caller's and stays.
4. Whether `+: a b` reads back as another graph I did not check; I took it as the lead's fact. By the grammar a sign
   with a colon right after it heads a Frame (`html/LMX_grammar.en.md` §5.7, «`op:` is the ordinary head form»), so
   the difference, where there is one, is in what the Builder does with the Frame, and `tests/pair.lm2` would name it.

## 7. Slice 2 against today's sources (evening, after Coder's page)

Coder's page `dev/k3-work/coder/ONE-WRITER-TODAY-20261222.md` (bbdb9d36e) puts slice 2 first and the rename last;
both agreed. One correction to the question. At the five places of `walk.lm2` (:2303, :3170, :3288, :3562, :7663
on bbdb9d36e) the item scanned is a **record**, and a record has no value cell: its TYPE and its value are in it.
So the question is not «which cell is the value», and `item` (part E) is not its answer. The Printer's own `record`
(`printer.lm2` :603-611) already writes a record by three methods of part C, and those are the three questions:

- has it a value: `Printer\arena_value_to_int\written`;
- the text of its TYPE: `Printer\state_value\type` over `Printer\arena_value\head`;
- the text of its value: `Printer\state_value\declared`, and for an Array record one element at a time.

**D**: each becomes a method that gives the text of that one part, called by the Printer's `record` too, so the
bytes are the same by construction. A cell of the kind `declaration` and the pair `a := 1` do have a value cell;
there the cell is found from the cells and the byte proof tells whether it written alone equals the slice of the
line. One difference to expect: `value_start` (`walk_text.lm2` :105-112) takes the first space after the colon as
the end of the TYPE, so a TYPE whose text holds a space is cut inside the TYPE today; the graph's answer is then
the right one.

**Corrected by Coder's slice (d57298136, read in `dev/k3-work/coder`, not run by me).** «The item is a record at the
five places» was wrong for two of them: the held TYPE and the header of a formal are `declaration` cells 620 and
3,498 times in the kernel (Coder's count). Their parts are what the Printer's `declaration` writes, still by the
jobs of part E, which is right until slice 4. Coder's proof: the parts compared with the old slices 4,118 times,
equal; C of the kernel by the old and the new tool byte for byte; twelve named cases. Generations were not run.
Asked of Coder before the merge: the part is named, not numbered (0 to 5 today).

## 8. The last slice, «rename» (23 December, Coder's script before it runs)

Coder's plan: after part E `kernel/printer.lm2` holds no writer of forms; its questions about a cell go to
`Graph\…`, about a name to `Names\…`, the rest becomes `kernel/speller.lm2`, `Speller\…`, `PrinterState` →
`SpellerPage`. Read on main's kernel overlaid with Coder's files; nothing run by me.

Rule used (D, mine): a question stands in the module of the thing it is asked about only when several modules ask
it; a question with one asker stands with its asker. Otherwise `Graph` begins to call Builder, Text, Scan and Types
for one caller's private question.

Right: `Speller`, `SpellerPage`, `Graph\field`, `Graph\arena_place\field` (it is `Graph\cell_asked\fill` already),
`Names\arena_name\composite`, `Names\arena_name_word\equals`.

Wrong, by the count of askers:
- the `callable` family (`arena_place\callable`, `arena_type\callable`, `arena_name\callable`) has no asker in the
  kernel after part E; one use, `tests/form_gate.lm2:685`. It goes to the gate, or leaves with the gate's check.
- `arena_wrapper\assigned`: three uses, all in `writer.lm2`; a question of the form to write → `Writer\…`.
- `arena_place\operator` (builder.lm2:782) and `arena_place_square\square` (builder.lm2:516): one asker, Builder.
- `arena_value\head` takes a record, not a cell, and several ask it → `Records\arena_value\head`, beside
  `Records\value\type_of`.

The script's blanket `'the printer' → 'the speller'` ran over every line: it changed two strings the test
`parser_random` prints (:57, :3367), so «no line of logic changes» was untrue, and it wrote the speller where the
Writer or Graph's field is meant (reader.lm2:371, builder.lm2:1117, layout.lm2:400, parser_random.lm2:3305). Asked:
drop it, list every sentence in FIXES, refuse where a listed sentence is absent.

Known and not blocking: the test `printer` / `PrinterCheck` and its files name a module that is gone (own step);
the generated html lists follow at the publishers' run; the script's check of what is left reads only `*.lm2`.

Proof asked with the share: C of generation 2 equal but for the renamed identifiers, generations 2 and 3 equal,
`pair`, `writer_marks` (163 / 0 / 0), `form_gate`, `printer`.
