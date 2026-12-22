# Helper: state and results (22 December 2026)

## Fused atoms in the parser-set reference (check of 22 Dec)

Run `m44`: `reader_check` with a diagnostic in my copy (not shared) that prints, for each record whose source holds `@`, its answer
(0 equal, 1 not written, 2 wrong, 3 operations not compared). Result of the 1081 records of `tests/parser-set-reference.txt`:

| answer | records with `@` in the source | of them with a fused atom in the expectation |
| --- | ---: | ---: |
| 0 equal | 31 | 4 |
| 1 not written | 6 | 4 |
| 3 operations, not compared | 27 | 21 |
| 2 wrong | 0 | 0 |

Verdict on the question: yes, four records with a fused atom are counted EQUAL today. The equality is textual: `reader_check`
takes the reference as the truth and returns 0 where the Reader's dump is the same text, so the former parser's carrier is
reproduced on both sides and nothing reports it. The four:

- rec 210 `tests/parser/current/t233_a29_square_base_ref.lmx`, source `p :[T]@`: expectation `atom "]@"` behind `Square`.
- rec 284 `tests/parser/current/prefix_type_exact_heads.lmx`: `atom "@@"` and `atom "]`Exact Model`"`.
- rec 293 `tests/parser/current/prefix_type_reference_arrays.lmx`: `atom "]@"`, `atom "]@@@"` behind `Square`.
- rec 294 `tests/parser/current/prefix_type_literal_count_lowering.lmx`: `atom ":@int"` (the TYPE glued to its colon; fifth's
  section 7 changes this shape, so it waits for that change to reach main).

The 21 records answered 3 are never compared (they hold `@x`, `@@y`, `@y`: the sixteen atoms of section 8 of the fable page), and
the 4 answered 1 are not written yet. So the uncompared count (170) is the place to look: the 170 is not a pass, it is an
unchecked remainder.

Diagnostic copy: `dev/k3-work/helper/run/reader_check-diag.lm2` (out of the shared folder). Parser: `run/fused_check.py`.

## parser_random (22 Dec)

- Counter 23 (m39) → 11 (m40) → 0 (m42). m42: random binary signs off (until the binary unit), depth dot and backslash
  after an atom off, a comma segment with a backslash glued, `?` not written outside family 8.
- m43 (PASS): the list of valid forms the generator does not write yet is at the head of the file and printed at each run:
  binary signs spaced, unary sign adjoined, `a ? b : c`, path after an atom, `.(d)op`, index after a call.
- The three unit flags `binary_unit`, `depth_unit`, `atom_path_unit` in `source_generation` are 0 until their builders exist.
- Next: the binary unit: a random expression of the documented signs, spaced, whose expected graph the generator builds from the
  priority table of `html/LMX_grammar.en.md` (not from the kernel's Operations); then `? :`, paths, `.(d)op`. The same builder
  is the oracle for the 170.

## Open question for the lead (22 Dec): the table of priorities

- `html/LMX_grammar.en.md` 3.2 says only «Built-ins retain their established relative precedence»; no document holds numbers.
- `html/LMX_semantics.en.md` has examples: `2 * 3 ** 2` = 18, `2 ** 3 * 4` = 32, `(-2) ** 2` = 4, `1 + (v := 2) + 3` = 6.
- The only numeric table is code: `lmx-dev/kernel-3/kernel/operations.lm2` lines 105-119 (`?:` 15, `||` 20, `&&` 30, `|` 40, `^` 50, `&` 60, `**` 131, ...).
- Needed: which document is the source of the numbers, so the builder takes them as data and never calls `Operations`.

## Parser_random: the translator refusal (22 Dec)

- m45 and m46: refused by the tool (exit 15) at a flag declared as `name :size_t 0U` inside `one_source` (`binary_unit` accepted,
  `atom_path_unit` refused, renamed `path_after_atom_unit` refused too). The state of the generator declares its flags as members
  of the `@size_t:` block, as `depth_next` does: m47 runs that form.

## The lists in LMX, walked by the check (22 Dec)

- `kernel-3/tests/not-compared.lm2`: the records the check does not compare (CORE 0.7). Two tables, `set` and `stream`, each with
  `columns` and `rows`; a row is one group `(…)`, its first value the record's number as text. Both are empty now.
- `kernel-3/tests/not-written.lm2`: the forms the Reader answers with code 99, one row per form (its message and its sentence). A 99
  whose form is not in the table is red. The check prints the records under each form.
- `reader_check.lm2` reads these files with `Reader\arena_source_count\read` and walks the graph: root, section, table, `rows`, the
  groups, the first value. The line scanners are gone. A walk that stops prints `list walk stops at stage N` (the stage numbers are in
  the source). An empty `rows:` body means no row.
- Two faults found on the way and fixed in the check (not in any expectation): the message of a 99 was read after the arena that holds
  it was released; a row written as a bare line is a field of its own, so the walk reads one group per row.
- A refusal expectation is compared by its code and place (the line end of the expectation is not part of the place); the stream
  and the own cases follow the set's rule.
- The references: `parser-set-reference.txt` (main already holds the 21 texts of the oracle), `parser-stream-reference.txt` (14
  records of the oracle), `reader-own-reference.txt` (3 records of the oracle). Candidates are full copies of main plus those texts.
