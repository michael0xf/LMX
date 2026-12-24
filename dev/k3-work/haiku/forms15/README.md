# forms15: simple cases for the forms of the books (haiku, 24 December 2026)

Request of coder: one program per form, with `run` and the expected result, as an acceptance row; the kernel is not changed.
Each form is cited by its line in both editions: `LMX_semantics.en.md` and `LMX_semantics.ru.md` (the Russian line numbers equal the
English ones, except where given after «ru»); the grammar is `LMX_grammar.en.md` and `LMX_grammar.ru.md`.

Run: the shared translator at c3282ae20 (`lmx.build` beside it), TinyCC for Linux, driver `tools/lmx_dev/acceptance_by_tool_wsl.sh`
on a copy of the commit c3282ae20 with these programs in `lmx-dev/kernel-3/tests/`. Table: `forms15.tsv`.

| case | form | book | expected | actual |
| --- | --- | --- | ---: | --- |
| `form1a_list_call_declaration` | (1) a call among the elements of a list in a declaration: `values :[3]int [1 FormBump\bump(@calls) 3]` | semantics 1951 (ru 1951): the expressions of the initializer elements are evaluated once, from left to right | 0 | PASS (0) |
| `form1b_list_call_assignment` | (1) the same in an assignment: `values := [1 FormBump\bump(@calls) 3]` | semantics 1951 (ru 1951) | 0 | PASS (0) |
| `form2_e099` (coder's `e099.lm2`, unchanged) | (2) a group returned by a call and assigned to a group of locals: `(a b c) := ArrayCopyProbe\run()` | semantics 1857–1874 (ru 1857–1874): the example, `ArrayCopyProbe\run()` returns the group `(8 99 99)` (1874); the group assignment: 2304–2321 | 0 | REFUSED 15: `a form is not written yet: group_of_many 99 in ArrayCopyProbe\run` |
| `form4_e074` (coder's `e074.lm2`, unchanged) | (4) `nil` in an operator: `if: left = nil`, an omitted side receives `nil` | semantics 585–609 (ru 586–609): 6.2 (586, ru 586), the operator `operators:` (593), `if: left = nil` (598), an omitted side receives `nil` (609); the missing side of operator notation receives `nil` afresh: 3533 (ru 3534) | 0 | REFUSED 15: `a form is not written yet: name nil in operators\acceleration` |
| `form5_structure_place` | (5) `x :S`, a user Structure as the TYPE of a place (the probe `KStrArr`) | grammar 136 and 850 (ru 136, 850): an ordinary user Structure does not declare variables of its own type; `Model: ...` declares a Structure, not variables of its type | 11 (refusal, as the book admits no such declaration) | REFUSED 15: `a form is not written yet: a place of the TYPE of a Structure x in FormStructPlace\run` |

Notes:
- Where the word `nil` is in the books: `LMX_semantics.en.md` lines 598, 609, 1163, 2056, 2690, 3533; `LMX_semantics.ru.md` lines 598, 609, 1163, 2056, 2691, 3534; the grammar has none.
- Form (5): the book admits no declaration `x :S` (the single declaration takes its TYPE from a type variable or a computed expression, grammar
  4.1 at 850); the translator answers 15 («not written yet»), not 11. Which code the row takes is for the author to decide; I put the book's 11.
- Forms (2) and (4): the rows `group_return_not_written` and `nil_not_written` in `dev/k3-work/examples/` expect 15 until the form is written;
  this table expects 0, the value the book gives.
- Driver outputs in WSL: `/tmp/k3-coder-haiku-forms15-090322`.
