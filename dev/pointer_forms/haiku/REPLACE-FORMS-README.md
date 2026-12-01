# REPLACE-FORMS: the phase-B mass replacement, dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus), with Opus's decisions 0 to 4 (section 3 below).
The rules are the table in `DESIGN-POINTER-FORMS.md` section 3 (`dev/pointer_forms/opus/`), plus the
decisions, each marked in the rule table.
Files here: `replace_forms.py` (the script), `REPLACE-FORMS-REPORT.md` (counts, samples, checks),
`REPLACE-FORMS-FLAGGED.tsv` (every flag, grouped by word), `REPLACE-FORMS-TYPES.tsv` (the concrete type words
and the source of each one).
Nothing in the tracked tree is changed: the script works on a dry copy in `build2/haiku-pf-dry/`, which
`.gitignore` covers (`/build2/`).

## 1. The rules

A line changes only when every type word it names is on the concrete list (section 4). Any other word is a
flag (section 5) and is not changed. Changes are made to a fixpoint on each code span: a conversion can make
the next form convertible (`@: p void c.LmxArena 0` gives R9, then R5). The second run finds nothing.

| rule | change | from |
|---|---|---|
| R1 | `T@: name v` -> `@T: name v`; `T@@: name v` -> `@@T: name v` | design row 1 |
| R2 | `(cast: (T@) x)` -> `(cast: (@T) x)`; also `(const: T@)` inside a cast | design row 2 |
| R2b | `(cast: (@: T) x)` -> `(cast: (@T) x)`; `(@: void)` -> `(@)`; `(@@: T)` -> `(@@T)` | Opus decision 1 |
| R3 | `sizeof(T@)` -> `sizeof(@T)` (after A1) | design row 3 |
| R4 | result `T@` -> `@T` at paren depth 0 of a `fn:`/`sub:` head (after A1) | design row 4; decision 3 |
| R5 | `@: name T v` -> `@T: name v` (a value follows) | design row 5 |
| R6 | `@: name T` -> `@T: name` (statement end) | design row 6 |
| R7 | formal `(@: p T)` -> `(@T: p)` (inside a group, `)` or `;` follows) | design row 7; decision 3 |
| R8 | result `@: T` -> `@T` at paren depth 0 of a head (`@: void` -> `@`) | design row 8; decision 1 |
| R9 | `@: name void v` -> `@: name v` | design row 9 |
| R10 | no grouped base: `(T)@@: n` -> `@@T: n`; `(T)[]: n` -> `[]T: n`; `@(T)` -> `@T`; `[](T)` -> `[]T`; `@(void)` -> `@` | decision 0 |
| R11 | a group holding a type and a name: `@(T n)` -> `@T: n`; `[](T n)` -> `[]T: n` | decision 0 |

R10 and R11 are the author's order that there is no grouped form after a prefix: a group is kept only when it
holds a rank or depth (digits or arithmetic, `[](2)`, `[](1 + 1)`), a size word (`N`, `sizes` from
TYPE_DECLARATION_FORMS section 6), or a path (`@(A\x)`, an address of a value).

## 2. Scope

- In scope: the 3653 tracked `.lm2` and `.lm3` files of `main` (the commit is in the report), including the
  `fn:`/`sub:` heads (decision 3). Only the `fn:`/`sub:` keyword and the function names are outside the
  rewriting: no rule matches them.
- Excluded:
  - `dev/` (decision 4: out; no live overlay folder exists in the tracked tree, and the script refuses to run
    if one appears);
  - `docs/` (documents; the specification examples go through their registrars);
  - `tests/doc_examples/`, `tests/spec_revision_examples/`, `tests/draft_examples/` (derived from `docs/`, through
    their registrars; `tests/doc_examples/README.md` says so);
  - `steps/handoff/` (frozen hand-over snapshots; a change would falsify their checksums);
  - paths with `history` in the name (67 files).
- Held, not changed: the `c.array` lines (21 lines; decided after the inventory, per Fable 3). This is the only
  held construct.
- `.lm1` files are not in scope (phase D).

## 3. The decisions and how each is implemented

- 0. No grouped base: R10 and R11, and the catch-all flag: any other group after a prefix is flagged (71
  occurrences, 20 words, listed in the flags file).
- 1. Two-argument casts and results are withdrawn: R2b and R8. Unlisted two-argument casts (words not on the
  list) stay flagged (21 occurrences).
- 2. Lowercase words after a name stay values (180 kept; the report's section 4 lists them). Capitalised words
  not on the list stay flagged (682 occurrences, 94 words; the list is the question for the person).
- 3. Heads are in scope: R4 and R8 apply there, and R1 and R7 apply to the formals (6291 head lines changed).
- 4. `dev/` is out; `dev/l2src_sandbox` is out with it.

## 4. The lists (concrete type words)

`REPLACE-FORMS-TYPES.tsv` names the source of each word. The words are:

- the 33 profile rows of `selfbuild/src/l2src/primitive.lm2` (`None` and `void` excluded);
- the type words the kernel L2 sources (`selfbuild/src/*.lm2`) write in a postfix position (187 words, bare and
  with the `c.` prefix; read by eye in the run, all type names);
- the struct names of the kernel headers (`l1src/*.h`, `l2src/*.h.lm1`, 22 names) and their `c.` forms.

Role words, kept after a name: `value`, `Model`, `Resource` (TYPE_DECLARATION_FORMS section 3). `Model` and
`Resource` count as types inside a group, a cast or a result (R10, R2b, R8), because the norm writes `@Model:`.

## 5. Flags (not changed; a person decides)

Counts from the report's section 3 (the run is on the current `main`).

| reason | occurrences | what the person decides |
|---|---:|---|
| postfix type not on the list | 775 | the word is a Structure or a C type to add to the list, or not a type |
| capitalised word after the name, not on the list | 682 | type or role (for example `Point`, `Holder`, `R`, `E`, `Box`) |
| double prefix `@@: T` with a type | 538 | the rule for `@@: T` (not in the table; `void` is 295 of them) |
| type before the name `@: T name` | 311 | the tail form is withdrawn (TYPE_DECLARATION_FORMS names it); confirm R-rule |
| capitalised name first `@: Name word` | 162 | type or role (for example `Hw`, `Hc`) |
| `c.X` word not on the list | 90 | add the C type to the list, or not a type |
| group after or before a prefix, not on the list | 71 | a type to add, or a value (for example `Inner`, `withZero`, `c.L2TestAllocVTable av`) |
| triple prefix `@@@:` | 40 | rule for three `@` (not in the table) |
| 2-argument cast, word not on the list | 21 | type to add, or not a type |
| result `@: W` in a head, word not on the list | 14 | type to add, or not a type |
| postfix in another context | 1 | the context |

## 6. Kept by rule (not changed, not flagged)

- an untyped reference `@: name` or `@@: name` (3225);
- a value expression after the name: a call, a path or an index (972);
- a lowercase word after the name, a value (180);
- a role word (`Model`, `Resource`, `value`; 108);
- rank or depth digits in a group (6), size words (4).

## 7. Checks

- Idempotence: the second run changes 0 lines in 0 files (report section 8).
- Self-test: 50 fixtures; each rule, the fixpoint case, the head cases, the flags, the kept forms, and each
  fixture's output checked again (`--selftest`).
- Group check on the converted copy: every prefix group left in code is a flagged word (type-like contents on
  the list are converted; a path, a rank and a size are kept). The check reads the copy in `build2/`.
- Inventory B: its prefix-group rows (`other/ptr-group-noncount-decl` 2 rows, `arr/bare-colon-type-decl` 1 row)
  are non-count groups, withdrawn under R10 and R11. The inventory counts are not regenerated in this step.

## 8. How to run

```
python -I dev/pointer_forms/haiku/replace_forms.py --selftest
python -I dev/pointer_forms/haiku/replace_forms.py      # rebuilds build2/haiku-pf-dry, writes the reports here
```

The script reads the tracked files of `main` through `git cat-file`; the working tree does not change its
result. Writes go only to `build2/haiku-pf-dry` (removed and rebuilt each run; refused if it is elsewhere), to
`dev/pointer_forms/` and to `build2/haiku-pf-lines.tsv` (every changed and flagged line, not versioned).

## 9. Not done here

- No build. The byte-equality check of the generated C and of the prints comes after phase A, when the
  tools accept the new forms.
- The flags need the person's decisions (section 5). Each decision that adds a word to the list is a rerun.
- The published tree (after L1.3 and phase A are merged into selfbuild) is the real input; this run is on
  `main` as it is now.
