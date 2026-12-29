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

- `merge`, every field a record of the graph (a constant): the source is the address of the written Structure (Walk `state_owner_text_to_int\graph_node`, as for a pointer input); merge copies deep, so the
  result shares nothing with the text.
- `copy`, or a field whose cell is a declaration (its value is computed): a fresh Structure by the written one, as an instance of a Model is made (arrays.lm2 `instance_owner_to_ref_lmx\bare` and
  `arena_instance_to_int\named`), a declaration's cell becoming a fresh record of its TYPE; then each computed value is stored into its record, in the order written, once.
- The TYPE of the result: as today, that of the first source that supplies something; for `merge((x :int 1), @S)` that is the written group, so the place is `:@` or `:lmx`.
- The interpreter does the same by the same methods of `Arrays`.
- Not here: a group handed to a pointer input (the rule's point 4).

The count for point 4 (mac-finder, ed3dad70c, dev/k3-work/mac-finder/GROUP-TO-POINTER-INPUT.tsv): 270 groups written as an actual, 111 of them at an input that is or may be a pointer; by the text alone 15 are
decided (2 constant and only read; 13 with a computed field, the receiver not decided), 96 are not, and no receiver that writes or keeps was found for certain. To be counted by the translator
itself, which knows the TYPE of the input and the kind of the group (walk.lm2, `given_data`): a debug line over the table and the libraries, after 232.

Judge: two runs in a loop give two addresses and two records; `sys.toLmx` of the method prints the text as it was after the run; a computed field in two Threads does not interfere; the 53 places
green on both roads. The sentence for the book is written by fable_pc when the part is green.
State: the rule and three programs; no code yet.
