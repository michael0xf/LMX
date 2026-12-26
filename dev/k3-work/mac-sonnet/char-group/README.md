# char-group (mac-sonnet, 26 December 2026): for opus, 224. A written text as the value of a member of a group under `[]char:` / `[5]char:`

`python3 -I apply.py KERNELFOLDER` over opus's join224 (1c7256c40). walk.lm2 only.

`[]char: from := "ACGT"` was written to C as a bare text (`KernelLmx * from = "ACGT"`): 0 instead of 4, or C that does not build. A written text takes
the road of a declaration now (`array_local` with the cell of the text), so the Array gets its own length.

Checked over join224 on the Mac: the row char_group_text (vertical and one-line forms, two names, `[5]char:`, length and elements) exit 0, and seven
single programs exit 0; generations not run by me. The interpreter still refuses the form («a statement of this form is not interpreted yet»): 225.
