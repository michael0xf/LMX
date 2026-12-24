# walk165: the place's name at a refusal (helper, 23 December 2026)

The refusals of `:=` (the statement, and the group `(a n) := (b 6)`) and of the Arrays name the place as the source writes it, through one
function, `Walk\state_place_name_to_ref_lmx\of(state slot)`: an atom gives its own name, a path of names gives its written text (`S\link`),
anything else gives 0 (no name). Seven refusals call it: six of the Arrays and of the group (`state_array_list_to_int`, `state_array_text_to_int`
twice, `state_many_size_text_to_int` three times), and the statement `:=` route. The leftover of the declaration `p :@int 0` (the literal `0`) is
no longer copied into the message.

- `walk165-place-names.patch`: against `walk.join165.lm2` (the join165 working copy with the two lines the lead laid in, which the patch replaces).
  Applied to that copy it gives the file tested below, byte for byte.
- Tested file: `walk.join165-path.lm2`, sha256 `f822dfc136f988562345f048513f793712720f421b9aed9d29d449639e1e1c22`.
- Proof (`proof-table.tsv`, the tree of join165 with the file, its own generations): generations equal (products 2 and 3 byte for byte, tool sha
  `6dd72ca0d519c223…`); acceptance 4 of 4 PASS: `refused_rows_b` (main as it stands), `refused_rows_b_all` (the same with every differing row
  named), `refused_rows_f` (the group text `a`), `refused_rows_g`.
- Why the earlier three lines were wrong for paths: for `S\link`, `Names\arena_slot\lookup` returns the operator's name `\`, so the message said
  `the TYPE of the place \`. The helper tests the cell first.

Follow-ups, not in this patch (separate run each): the helper does not unwrap a one-element group as the node loop does; its comment says "not left
in state\wanted" while the next line assigns it; the 16-line spelling loop is in the helper and in the node method of `state_data_to_ref_lmx`.
