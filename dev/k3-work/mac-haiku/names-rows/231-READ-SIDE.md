# 231: names in backquotes, the read side (mac-haiku, 28 December 2026)

Checked:
- Declaration side. `member` (unit.lm2:2452) asks `Unit\state_name_to_int\declares` (unit.lm2:2086-2099). That predicate answers 0 for `x y` (sign table, word list, `Builder\arena_head_status_to_ref_lmx\classify`), so the Frame `` `x y`: 9 `` becomes a method. The fix is the rule U1 (a name in backquotes declares its own Frame): literal-statement/apply_231_names.py.txt. Alone it changes only the refusal words: names_space and book_g0164_01a become REFUSED, exit 11, "a method that the unit calls is not written in it". So the read side must change too.
- The refusal words come from translator.lm2:220 (group `compiled`, translator.lm2:150). The list of called but not written names is UnitCheck (unit_check.lm2:10): the call of `l_..._x_y_..._<hash>` comes from the path read, which writes a call of the name as a method.
- Not the cause for a plain read: walk.lm2:29440-29446 (`indexed`) is the square suffix `[..]` of a path step; walk.lm2:29003-29026 is the step through a pointer model (`@`, is_group by holds_method).
- Open: where the walk decides a plain read `Names\`x y`` (a field of a Structure, no pointer) and writes the call. Next check: print the decision for `Names\x` (green) and `Names\`x y`` side by side at that place (opus, 28 December).

Rows for 231: names-rows/ROWS-231.tsv (names_space 9, book_g0164_01a 9, pair_xy_beside_x_y 34, do_it_method 5, names_store 5).
Round 5 (U1 and W2 on base 229): literal rows 5 of 5 PASS, names_plain PASS; names_space and book_g0164_01a REFUSED (exit 11); pair_xy_beside_x_y TCC "invalid operands" (a field read as a method's address in arithmetic); do_it_method REFUSED (exit 15, a call whose group of arguments is ambiguous; the call form with a group in backquotes is not checked).
