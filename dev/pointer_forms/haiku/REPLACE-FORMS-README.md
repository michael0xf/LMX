# REPLACE-FORMS: the phase-B mass replacement, dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B preparation (Opus). The rules are the table in
`DESIGN-POINTER-FORMS.md` section 3, under `dev/pointer_forms/opus/`. The script is `replace_forms.py`
in this folder. The results are in `REPLACE-FORMS-REPORT.md`, `REPLACE-FORMS-FLAGGED.tsv` and
`REPLACE-FORMS-TYPES.tsv`. Nothing in the tracked tree was changed: the script works on a dry copy in
`build2/haiku-pf-dry/`, which `.gitignore` covers (`/build2/`).

## 1. The rules

The script applies nine rules, one row of the design table each. R4 and R8 are results; results sit in
`fn:`/`sub:` heads, which are held by scope, so they are never applied in this run.

| rule | from | change |
|---|---|---|
| R1 | postfix declaration | `T@: name v` -> `@T: name v`; `T@@: name v` -> `@@T: name v` |
| R2 | postfix cast | `(cast: (T@) x)` -> `(cast: (@T) x)`; also `(cast: (const: T@) x)` inside a cast |
| R3 | sizeof | `sizeof(T@)` -> `sizeof(@T)` (after A1) |
| R4 | postfix result | `T@` -> `@T` (after A1; heads only, held) |
| R5 | prefix, value follows | `@: name T v` -> `@T: name v` (T concrete) |
| R6 | prefix, statement end | `@: name T` -> `@T: name` (T concrete) |
| R7 | formal | `(@: p T)` -> `(@T: p)` (T concrete) |
| R8 | result | `@: T` -> `@T` (heads only, held) |
| R9 | void | `@: name void v` -> `@: name v` |

Kept, as the design says: `@: name Role` and `@: name value`. The script keeps them without a change.

A rule changes a line only when the type word it names is on the concrete list (section 4). Otherwise the
line is a flag (section 5) and is not changed. Changes are made to a fixpoint on each code span: a
conversion can make the next form convertible (`@: p void c.LmxArena 0` gives R9, then R5, and the
second run finds nothing).

## 2. Masking and scope

- Strings (`"..."`) and comments (`#` to the end of the line) are never changed. A comment line is skipped.
- Scope: the 8683 tracked `.lm2` and `.lm3` files of `main` (the commit recorded in the report). Excluded:
  - `docs/` (documents; the specification examples go through their registrars);
  - `tests/doc_examples/`, `tests/spec_revision_examples/`, `tests/draft_examples/` (derived from `docs/`,
    through their registrars; `tests/doc_examples/README.md` says so);
  - `steps/handoff/` (frozen hand-over snapshots; a change would falsify their checksums);
  - paths with `history` in the name (67 files).
- `.lm1` files are not in the scope (phase D). Documents are not in the scope.
- Held, not changed: `fn:`/`sub:` head lines (their formals and results), and `c.array` lines (decided
  after the inventory).

## 3. Scope decisions to confirm

- `dev/` is in scope as L2 text. Its copies (`dev/leaf_writer`, `dev/l2src_sandbox`) changed 80611 and
  3160 lines. If Opus wants only the kernel, the tests and the tools, the per-folder table in the report
  gives the counts for each folder.
- Heads are held. They hold 53457 lines with about 111875 withdrawn-looking forms (the formals and the
  results). Phase C refuses these forms, so a head rule (R4, R7, R8 inside heads) must be decided before
  phase C. This run does not decide it.

## 4. The lists (concrete type words)

A word is concrete when it is one of these; the file `REPLACE-FORMS-TYPES.tsv` names the source of each:

- the 33 profile rows of `selfbuild/src/l2src/primitive.lm2` (`None` and `void` excluded);
- the type words the kernel L2 sources (`selfbuild/src/*.lm2`) write in a postfix position: 187 words,
  both bare (`LmxArena`) and with the C prefix (`c.LmP0Node`), checked by eye in the run;
- the struct names of the kernel headers (`l1src/*.h`, `l2src/*.h.lm1`, 22 names) and their `c.` forms.

Role words, kept: `value`, `Model`, `Resource`. The first is the design's `@: name value`; the other two are
the requirement names of TYPE_DECLARATION_FORMS section 3 (`@: model Model`, `@: resource Resource`).

## 5. Flags (not changed; a person decides)

Each flag is grouped by its word in `REPLACE-FORMS-FLAGGED.tsv`; the report's section 3 gives the counts.

| reason | why not changed |
|---|---|
| 2-argument cast `(cast: (@: T) x)` | the table names the postfix cast, not this form (inventory B counts it as withdrawn) |
| postfix with three `@` | not in the table |
| double prefix `@@: T` with a type | not in the table |
| triple prefix `@@@:` | not in the table |
| type before the name `@: T name` | not in the table (TYPE_DECLARATION_FORMS names it as a tail that needs migration) |
| capitalised name first `@: Name word` | the name could be a type or a role (the design: decided by a list, never guessed) |
| capitalised word after the name | type or role, not on the list |
| `c.X` word not on the list | the list has no such type |
| postfix type not on the list | the list has no such type |
| postfix in another context | not in a declaration, cast or sizeof |

## 6. Kept by rule (not changed, not flagged)

- a role word after the name (`Model`, `Resource`, `value`);
- a value expression after the name: a call, a path (`\`) or an index (`[`): `@: add5 makeAdder(5)`;
- a lowercase word after the name: `@: p q` is a value. This is the inventory-B rule, and it is the one
  decision that most needs confirming. The report's section 4 lists the words kept (`raw`, `place`, `b`, `p`,
  `first`, `field`, ...). A lowercase user type would be kept wrongly; phase C would then refuse it, so the
  error is visible, not silent;
- an untyped reference `@: name` or `@@: name`.

## 7. Idempotence

The run applies the rules to its own output: the second run changes 0 lines in 0 files (report section 8).
The self-test (`--selftest`) has 28 fixtures: each rule, the fixpoint case, the flags, the held lines, and
the check that the output of each fixture changes nothing when run again.

## 8. How to run

```
python -I dev/pointer_forms/haiku/replace_forms.py --selftest
python -I dev/pointer_forms/haiku/replace_forms.py            # writes build2/haiku-pf-dry, the reports here, build2/haiku-pf-lines.tsv
```

The script reads the tracked files of `main` through `git cat-file`; the working tree does not change its
result. Writes go only to `build2/haiku-pf-dry` (refused if it is inside the repository but not in
`build2/`), to `dev/pointer_forms/` and to `build2/haiku-pf-lines.tsv`.

## 9. Not done here

- No build. The byte-equality check of the kernel's generated C and of the prints comes after phase A,
  when the tools accept the new forms.
- R4 and R8 (results) and the head rule: held by scope, see section 3.
- The dry copy and the full per-line list stay in `build2/` (not versioned); the reports here are the
  versioned output.
