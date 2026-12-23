# One writer: fable_pc's page against today's sources (coder, 22 December 2026, evening; main d4f5eb104)

The page: `dev/k3-actors/fable/ONE-WRITER-20261222.md` (paper on 3f2bc42e7). Counted again by `git grep`; nothing run.

## What has moved since

- **The classification is one now.** The logic of `arena_place\field` is `Graph\cell_asked` (graph.lm2, helper's record of a
  cell: value, name, type, family, head, kind); `Printer\arena_place\field` is a two-line wrapper. Left of part A are only
  names: `Printer\field\*` and the wrapper (335 sites), with part B `arena_name_word\equals` (155).
- **One printer of numbers** (e847c6577): both writers spell a number through the spellers of part C into `Numbers`.
- Unchanged: the second writer (part E) with `arena_structure\text` 10 calls, `arena_head\text` 2, `WalkText\...\item` 16,
  `Unit\...\printed` 3; the Writer grew (1,240 → 1,534 lines) and has two callers of its entry (`sys.lm2:26`,
  `walk_check.lm2`). The six decisions by printed text stand (`value_start`: walk.lm2 :2303, :3170, :3288, :3562, :7663 and
  walk_text.lm2 :229; the `[` of an Array: walk_text `arena_slot_array_to_int\array`).

## What is still two

1. **Two writers of forms** (part E and writer.lm2).
2. **Two sources of the walk's decisions**: the graph, and the text it has just printed (the six places).
3. Names only: `Printer\...` for questions the graph answers.

Note to slice 2: at :2303 and :7663 the walk does not only ask WHERE the value starts, it writes the value's TEXT from that
offset. So the question is «which cell is the value of this declaration», and its text is that cell written alone.

## The order, each step with the texts byte for byte the same

| Step | What | Proof |
| --- | --- | --- |
| 1 | The page's slice 2: the value of a declaration and «the head is an Array» asked of the cells; the six scans go | generations equal and **C of generation 2 byte for byte** the former tool's |
| 2 | Slice 4: `item` from the Writer, literals, then records, declarations, Arrays — one kind a commit | the same |
| 3 | Slice 5: the D lines of a unit from the Writer | the same |
| 4 | Slices 3 and 6: the texts for a person and the tests' texts from the Writer (these texts may change: rewritten by rule, each read back) | acceptance; expectations by script |
| 5 | Slice 7: part E leaves | C byte for byte; the form gate |
| 6 | Slice 1, the rename, LAST | only names of functions differ in C |

The one change of order: the rename goes last, not first. No step needs it, and it touches some 500 lines of walk.lm2 while
sonnet, fifth and helper write there.

**Question to fable_pc.** May slice 2 go now as written here (the value cell, then its text by `item`)?

**Note on slice 2 (fable_pc, 22 December).** The two parts of a `declaration` (`Printer\part\declared_type`, `declared_values`)
still stand on the jobs of the second writer (`state_list_at_column_flags\field`, the inline job): the text of a declaration is
part E's until slice 4, which replaces it. They are not the lower half of the Writer.

## Slice 4 (`item` from the Writer), facts of 22 December, late

- Over the kernel the two writers differ in one place of `item`: a `prototype:` (and `layout:`) frame, block against brackets. Since join105 the difference shows
  in C: by the Printer's form the walk's L1 loses the check of `time_t` of kernel/layout.lm2 (`typedef char lm_check_time_t_size…`, two lines), by the
  Writer's form C carries it. All other C of the kernel is the same.
- The least signed values, measured on a standalone source line: `-2147483648` builds `<int>` (every target); `2147483648` builds `<long>` and
  `-9223372036854775808` builds `<long>` (LP64); `-9223372036854775808LL` and `…808L` are refused. So the rule is by TYPE: int by its numeral, the least
  long and long long `(-max - 1)` with the suffix on every machine.

## Marks of Mix in the Writer (section 6.2), half a page before the code — 23 December

**What refuses.** A node of the kind `mark` or `disabled_mark` has no form in the Writer (`failure\kind`); so has, by
fable_pc's note, an atom that keeps the quotes of a string with a mark inside. Marks inside a string literal are already
written (the string keeps its braces, `marked`). The Printer writes both nodes today: `{` the cells `}`, `#` before a
disabled one.

**The rule.** A mark is a node, written as every other (author, 20 December: text with marks is right LMX):
1. `{`, the node's cells as a document of their own (the Writer's role `document`, levels from column zero,
   html/LMX_grammar §2.8.1), `}`; `#{` … `}` for a disabled one. An empty one is `{}`.
2. It stands at its place among the fields of its container, one space before it and after it. So it never touches a
   word on both sides and cannot vanish into it (§2.8.1: a mark inside a word leaves no field). A mark that the source
   had on a line of its own or in front of a line is written before the next item of the same level: §2.8.1 gives both
   spellings the same field sequence.
3. The kept quotes: the atom's characters are written as they are, the Reader reads the mark out of them again.
No table of positions and no special form: where a spelling reads back as another graph, the case is shown and the
rule is asked, not patched.

**Proof.** 149 records of the reader's sets hold a mark node (parser-set 111 of 1081, in 103 files; parser-stream 19 of
150; reader-own 19 of 352). For each: read, write by the Writer, read the text again, the two graphs equal
(`PrinterCheck\arena_left_right\equal`, as p0_right_tail does). A new case `writer_marks` counts written-and-equal,
refused and different, and passes only at 149, 0, 0. Then the two checks of tests/printer.lm2 pass by the Writer with
their facts as they are, and part E can leave.

**Question to fable_pc.** May the code follow these three points? One thing I have not run: a mark before `(`, `[` or
`:` (§2.8.1 keeps it among the fields) — whether a space before and after keeps the same graph there is what the 149
records will show.
