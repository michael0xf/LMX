# C4: the s3a machine cases under the template design, a plan (15 December 2026)

Author: sonnet. Basis: tests/s3a_machine.lm2 and tests/s3a-machine-reference.txt on 99bc0c709 (23 cases: m01-m10 mode 0, m11 and n1-n6 mode 1, p1-p3 mode 2, g1 mode 3, t1 mode 4, t2 mode 5), the failure
map class C4 (13 failing: m01-m09, p1, g1, t1, t2), the pins of Astra relayed by Opus (R3), and the printer slice (k3-print @ a4fce4a78: a template TYPE is written as its head, `[n]int`).
Nothing here is run. The plan has to be confirmed in three places (section 4) before the code is written.

## 1. What each failing case pins now

The old pin (12 December): the template has a system name `[n0]int` and a "counters Structure" whose fields are the counter words (`fields 1: n`). Since redisign 5 there is no counter name and no counters
Structure: `Types template_name` of a TYPE with a template is THE HEAD STRUCTURE AS WRITTEN (Builder arena_head_status_template_to_ref_lmx keeps the complete written type expression in a one-slot holder),
and a display spelling never serves as identity. Astra's pins (R3): keep apart the descriptor ADDRESS, the source HEAD identity and COMPATIBILITY; different addresses never prove a mismatch, the same spelling
never proves equality; the same graph gives the same recipe with the same bindings, but not equal TypeRefs and not equal results of separate calls; each execution has its own local descriptor.

| Case | Source (run part) | Old expected | New pin |
| --- | --- | --- | --- |
| m01 | `[2]@(n)int: v` | name [2]@(n0)int / fields 1: n | name `[2]@(n)int`, head same, reread, bound words |
| m02 | `[n]int: v` | name [n0]int / fields 1: n | name `[n]int`, head same, reread, bound words |
| m03 | `[n]@int: v` | name [n0]@int | name `[n]@int`, ... |
| m04 | `[n]@(a)int: v` | name [n0]@(n1)int / fields 2: n, a | name `[n]@(a)int`, ... (two bound words) |
| m05 | `[n]@[b]int: v` | name [n0]@[n1]int | name `[n]@[b]int`, ... |
| m06 | `@(a)[](b)int: v` | name @(n0)[](n1)int | name `@(a)[](b)int`, ... |
| m07 | `[5][n]int: v` | name [5][n0]int / fields 2 (garbage) | name `[5][n]int`, literals kept, ... |
| m08 | `[](arr)int: v` | name [](n0)int / fields 1: arr | name `[](arr)int`, ... |
| m09 | `[](n)int: v` | name [](n0)int | name `[](n)int`, ... |
| p1 | `[a]@(b)int: x` and `[n]@(m)int: y` | one type | **different types** (two recipes, two descriptors; the new rule) |
| g1 | `[n]int: v` mode 3 | marker [n0]int: product 1 unknown 1 | marker `[n]int`: product 1 unknown 1 (the marker and the product are unchanged) |
| t1 | mode 4 on `[](n)int: v`, `n` renamed `arr` in the live graph | name [](n0)int / fields 1: arr | name `[](arr)int` (the live graph is the description) |
| t2 | mode 5 on `[n]@(a)int: v`, `n` renamed `b` | name [n0]@(n1)int / fields 2: b, a | name `[b]@(a)int` |

Unchanged and green: m10 (`[2]@(3)int`: no template, `name none`), m11 and n1-n6 (plain internal names), p2 (different) and p3 (`[](2)int` and `[][]int`: one type).

## 2. The mode 0 line set (proposal)

The `fields` line is removed (it read the first slot of every part as a counter word: `check error 14` for a part that is a word or a literal square, the garbage for the rest). In its place, for modes 0, 4 and 5:

- `name <text>`: Printer arena_head text of template_name (done by the printer slice);
- `head same <1|0>`: template_name is the very head Structure of the declaration (the same node, not a copy), which the Builder promises; 1 expected for every case;
- `reread <1|0>`: the canonical text parsed again as the head of a Frame, built and printed again, is the same text (the fixed point of print and read, literals, `[]` and `@` included);
- `bound <n>`: how many words of the head's squares and groups Binding holds a row for in the same walk (the same bindings; n counts the counter words: 1 for `[n]int`, 2 for `[n]@(a)int`, 0 for `[2]@(3)int`).

## 3. New cases (Astra's ADD list)

- `[a + 1]int` (an expression extent with an operator): name, head same, reread, bound 1.
- the same spelling under two owners: two Structures each with `run: [n]int: v`; their descriptors are different (different TypeRef addresses) and their recipes are equal (same canonical text); mode 2 prints `different types` and a new
  line `same recipe 1`.
- repeated execution: the template classify called twice on the same head gives two descriptors (`different types`) with the same recipe (`same recipe 1`), the satisfies comparison after evaluation (when it exists) is the
  one that equates them; this case waits for `satisfies` if Typing has no such call yet.

## 4. Open points to confirm before the code

1. The exact meaning of "the same nodes and bindings" and of "re-read": the plan reads the first as `head same` plus `bound`, the second as the print-read-print fixed point. If Astra means something stricter (the bindings rows of the
   re-read head equal those of the source), the test needs a second walk over the re-read graph.
2. The new line set replaces the old reference texts of m01-m09, t1, t2 completely; the reference is regenerated from the actual output after review, the old `n0`, `fields` and slot bytes never appear again.
3. `Typing same` (typing.lm2 730-735) is boolean and must never return 2 (Opus relayed it); I have not looked at that code in this plan, and it is not a part of the s3a cases unless a case reaches it.

## 5. Size, dependencies

Size M (the mode 0/4/5 writer of about 60 lines, the reread helper of about 40, the reference regenerated for 13 cases, 3 new cases). Depends on the printer slice (C3) being run: the name lines come from Printer arena_head text.
No dependency on D1 or on the registry. Runs: s3a_machine only (one entry, one translation).

## 6. State at 15 December 2026, evening, and the open lines

State. The plan above is accepted and published (main 82f630e35); the three points of section 4 were answered by Opus (second walk: no; frozen texts: reviewed line by line, said in the commit; Typing.same is not mine).
The code is WRITTEN, not run: tree `C:/Nyasha_Planet/worktrees/k3-c4`, commit `1bdd9d820` = the printer slice (`0321fc1ef`) + the C4 commit, on main 8cb50ef43 (before the rebase `183eafe33` on `a4fce4a78`). One batch (typing,
static, s3a_machine, printer, expression) validates both commits; they are published as two commits, printer first. In the reference every changed text is MY PREDICTION; after the run each actual line is
reviewed against the three rules (address, head identity and compatibility kept apart; the same graph gives the same recipe and not equal results; no n0, no fields, no slot bytes as a string) and only then frozen.
What the code does: modes 0, 4 and 5 print `name`, `head same`, `bound N`, `reread`; mode 2 adds `same recipe` where both descriptors have a head; two cases are added, m12 `[a + 1]int` and p4 (one spelling
twice in one run: different types, same recipe).

Open line 1: the same spelling under two owners. Two Structures, each with its own `run` that declares `[n]int: v`, must give two descriptors (different addresses) with one recipe (the same canonical text), and
`different types` must not follow from the spelling. The harness of this test collects the frames of ONE run (`body`, the first and the second frame), so it cannot show it; p4 shows only two frames of one run.
Needed: a harness mode that binds two methods of two owners in one walk (two groups, two codes) and classifies the first head of each; then `different types` and `same recipe 1`, and the owners printed.
Not started; needs a design of the mode (two sources in one entry, or one source with two probe groups).

Open line 2: repeated execution. Two classifications of ONE head give two descriptors (each makes a fresh marker and its own holder: `Builder arena_head_status_template_to_ref_lmx classify`), the same recipe, and the
comparison after the evaluation is by `satisfies`, which Typing does not have yet (`Typing.same` is boolean and is not changed here; Terra's known_relation lives beside it). The case waits for `satisfies`; until then
no test can say that the second execution is the same type as the first, and none says the opposite.

Both lines stay open until the harness mode exists and `satisfies` exists; neither blocks the batch of the printer and C4.

## 7. State at 15 December 2026, 21:45, after the printer repair

Published since section 6: the printer commit (main 891178ffe), the owner and levels of a head (4c9790f74) and the repair of the printer (f11aa0af1, from my commit a43bc232e).
The repair. The printer commit made `Printer state_value type` write the head of a TYPE with a template by `Printer arena_head text`, which runs a NEW printer state: the machine ran inside itself.
That is a cycle of six methods in the static call graph (arena_head text, state run, state_list_at_column line, state_list_at_column_flags field, state_place_colon record, state_value type), and the
bootstrap's flow analysis does not memoize a recursive walk: the entry `lower` (125 s before) did not end in 25 minutes (run 20261215-202333-6b39fd4e47d0; diagnostic with LMX_BOOTSTRAP_FLOW_DIAGNOSTICS=1: the
source stack stood in state_value type > arena_head text > state run at 30 s). The batch of the printer commit had no lowerer entries. The branch was dead (the TYPE of a record is the TYPE of a value, a concrete one;
a TYPE with a template belongs to a place, a Structure written as a head), and it is removed: nothing else changed, the call graph is again three components of one method, and the run 20261215-210911-5709956215f5
(printer, typing, static, s3a_machine, expression, lower, lower_run, lower_case) is byte-equal to the published runs, `lower` 175 s. RULE FOR EVERY SLICE: before any run compare the cyclic components of the
kernel's call graph (strongly connected components of Module\group\method calls) with those of its base, and carry the lowerer's entries in any batch whose code the lowerer reaches.
The seven `bound` mismatches of the machine (section 1, cases m01, m04, m06, m08, m09, t1, t2): Binding gave rows to the words of the SQUARES of a head and none to the words of its COUNT GROUPS (`@(n)`, `[](n)`),
against the semantics («the expressions in its head and their lexical bindings stay»; «the rank or the array of axis sizes after `[]`, the depth after `@`»). Opus's ruling A: the groups are read like the squares.
Written, translated (run 20261215-213319-99158cf71742, 9 of 9) and not yet run natively: tree `C:/Nyasha_Planet/worktrees/k3-own` @ 2c556b19d (the printer fix, head groups d90c379ba, C4 e7ebd27f7, harness fix
3c27f17c2, result classification dd7b920b5, C2 f1ec289df, alias 2c556b19d). In it: Binding pushes the group parts of a head as lists (opening head, squared 0), the same bridge and rows; Typing E21 accepts, in the group that
follows a `[]` square, also a one-axis Array of numbers (a depth group and a square stay number-only), E18/E20 read the groups; the typing reference lists one `list head` for each square and group of a head. The
contract gives the kind, the owner, the levels and (for a named signature) the alias of the TYPE of every place of a DATA, of every declaration row and of the result of a DATA, from ONE classification
(`walk_head_slot_to_int`, `walk_made_to_int told`).
Open lines of the head groups: (1) the rank group is told from the depth group only by its place among the parts of its head (Typing walk_index_to_int ranked), Binding gives the two the same rows; (2) `sizes` accepts any
one-axis Array of numeric elements, a string literal among them if `char` counts as numeric; (3) E18 of the groups is the reader of the squares applied to the group Structure (no terminal); (4) the nested-run lesson above
holds for any new call from the machine into itself.
