# group-literal (232): a group written in code as the source of `copy` and `merge`

`m :@ (merge(@Leaf, (value :int 2)))`: 52 places of the patterns and comparisons; `position :@ (copy((value :int 0)))`: one, the library of operations
(dev/k3-work/mac-finder/COPY-OF-GROUP.tsv). Both roads refuse them in 231.

Rule (fable_pc, 29 December 2026, from the author's words of 24 and 25 December, «это только кадр», and the guide :673):
1. A group written in code as an expression is computed at EVERY run: by the written text a Structure of the frame is made, with records of its own. The text in the graph does not change. A computed
   field (`value :int n + 1`) is computed at that run, and its value stands in the record of the new Structure.
2. `copy` stays shallow and `merge` deep; their source is the Structure just made, so two runs of `copy((value :int 0))` give two Structures with two records.
3. It lives as everything made in the frame does: it goes with the frame unless its address is published.
4. A written group handed to a pointer input gives the address of the graph's record today (walk.lm2, «a written group for a pointer input is data»): a saving that is lawful only where no difference
   can be seen (every field constant, the receiver neither writes through the pointer nor keeps it). Not changed in 232; the count of the places where it can be seen is asked of mac-finder.

## The form of the code

`python3 apply.py KERNEL`, over 231 (c2409cf9d) + import-inside + copy-empty.
- `Printer\arena_place\written_group`: the one question of both roads: a group in brackets of records, literals, declarations and such groups; one field alone is a group where it is named.
- `Arrays\group_source_to_ref_lmx\fresh`: the Structure of this run by the written one, no parent (a parent would make merge copy the whole method), a record of its own for each field;
  `Arrays\group_at_cell_to_int\placed`: the record of a computed field under the name of its declaration.
- The translator writes it in lines before the statement, as an Array literal with computed elements: each value once, in the order written. The interpreter: `state_slot_to_int\source_value`.
- Refused with words by the translator: a group where C decides whether it is computed (`a && …`, a branch of `choose` or of `?:`, the condition of `while`): take it into a place first (the interpreter
  computes it when it is reached). `?:` was unknown to the kernel's question (`state_slot_guarded_to_int\within`), so a branch not taken was computed silently: this part mends it, for an Array literal with
  a call inside too, which 231 had by the same cause; a computed field whose TYPE is no system TYPE or a
  pointer to one; a computed field of a group inside a written group.
- The TYPE of a merge whose first source is a written group is `lmx`.
- Not here: a group handed to a pointer input (the rule's point 4); a bare name in a group without a field name, `copy((a b))`.

The count for point 4 (mac-finder, ed3dad70c, dev/k3-work/mac-finder/GROUP-TO-POINTER-INPUT.tsv): 270 groups written as an actual, 111 of them at an input that is or may be a pointer; by the text alone 15 are
decided (2 constant and only read; 13 with a computed field, the receiver not decided), 96 are not, and no receiver that writes or keeps was found for certain. To be counted by the translator
itself, which knows the TYPE of the input and the kind of the group (walk.lm2, `given_data`): a debug line over the table and the libraries, after 232.

Judge: two runs in a loop give two addresses and two records; `sys.toLmx` of the method prints the text as it was after the run; a computed field in two Threads does not interfere; the 53 places
green on both roads. The sentence for the book is written by fable_pc when the part is green.
(The state below is of the first version, 117c5d8e3; the version with `?:` and the refusal of an inner computed field by the interpreter is being proven.)

State (29 December, 01:40, macOS): three generations equal, C c87ecc8347e53450, 48, pointers clean. Own rows 5 of 5, with their twins in the interpreter; 43 of mac-haiku's 46 (dev/k3-work/mac-haiku/
group-literal), 19 of 19 of import-inside and copy-empty. The three red ones are no fault of this part: literal_threads_two and its letter count 5000 turns as time (without a written group, and in 231, the
same: about 145 answers of 400 by then), group_two_threads asks the same rightly; literal_merge_char_letter calls c.strlen of a path, which the interpreter refuses without a group too, group_text_field asks
the text. Neighbours: being asked.
