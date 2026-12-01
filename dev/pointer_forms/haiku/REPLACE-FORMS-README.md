# REPLACE-FORMS: the phase-B mass replacement, dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus), with Opus's decisions 0 to 4 (section 3) and the
mechanical pass to derive the type list from the declarations (section 4).
Files here: `replace_forms.py` (the script), `REPLACE-FORMS-REPORT.md` (counts, samples, checks, the remaining
capitalised words in its section 10), `REPLACE-FORMS-FLAGGED.tsv` (every flag, grouped by word),
`REPLACE-FORMS-TYPES.tsv` (every concrete type word, with the source of each).
The rules are the table in `DESIGN-POINTER-FORMS.md` section 3 (`dev/pointer_forms/opus/`), plus the decisions.
Nothing in the tracked tree is changed: the script works on a dry copy in `build2/haiku-pf-dry/`, which
`.gitignore` covers (`/build2/`).

## 1. The rules

A line changes only when every type word it names is on the concrete list (section 4). Any other word is a flag
(section 5) and is not changed. Changes are made to a fixpoint on each code span, so a conversion can make the next
form convertible (`@: p void c.LmxArena 0` gives R9, then R5). The second run finds nothing.

| rule | change | counts (lines; applications) | from |
|---|---|---:|---|
| R1 | `T@: name v` -> `@T: name v`; `T@@: name v` -> `@@T: name v` | 20536; 27986 | design row 1 |
| R2 | `(cast: (T@) x)` -> `(cast: (@T) x)`; also `(const: T@)` inside a cast | 16227; 17971 | design row 2 |
| R2b | `(cast: (@: T) x)` -> `(cast: (@T) x)`; `(@: void)` -> `(@)`; `(@@: T)` -> `(@@T)` | 937; 1178 | decision 1 |
| R3 | `sizeof(T@)` -> `sizeof(@T)` (after A1) | 263; 264 | design row 3 |
| R4 | result `T@` -> `@T` at paren depth 0 of a `fn:`/`sub:` head (after A1) | 695; 695 | design row 4; decision 3 |
| R5 | `@: name T v` -> `@T: name v` (a value follows) | 1908; 1908 | design row 5 |
| R6 | `@: name T` -> `@T: name` (statement end) | 101; 101 | design row 6 |
| R7 | formal `(@: p T)` -> `(@T: p)` (inside a group; `)` or `;` follows) | 648; 1168 | design row 7; decision 3 |
| R8 | result `@: T` -> `@T` at paren depth 0 of a head (`@: void` -> `@`) | 401; 401 | design row 8; decision 1 |
| R9 | `@: name void v` -> `@: name v` | 1614; 1684 | design row 9 |
| R10 | no grouped base: `(T)@@: n` -> `@@T: n`; `(T)[]: n` -> `[]T: n`; `@(T)` -> `@T`; `[](T)` -> `[]T`; `@(void)` -> `@` | 27; 27 | decision 0 |
| R11 | a group holding a type and a name: `@(T n)` -> `@T: n`; `[](T n)` -> `[]T: n` | 70; 77 | decision 0 |

R10 and R11 implement the author's order that there is no grouped form after a prefix. A group is kept only when it
holds a rank or depth (digits or arithmetic: `[](2)`, `[](1 + 1)`), a size word (`N`, `sizes`, from
TYPE_DECLARATION_FORMS section 6), or a path (`@(A\x)`, the address of a value).

## 2. Scope

- In scope: the 3653 tracked `.lm2` and `.lm3` files of `main` (the commit is in the report), including the
  `fn:`/`sub:` heads (decision 3). Only the `fn:`/`sub:` keyword and the names are outside the rewriting.
- Excluded:
  - `dev/` (decision 4; no live overlay folder exists in the tracked tree, and the script refuses to run if one
    appears);
  - `docs/` (documents; the specification examples go through their registrars);
  - `tests/doc_examples/`, `tests/spec_revision_examples/`, `tests/draft_examples/` (derived from `docs/`, through
    their registrars);
  - `steps/handoff/` (frozen hand-over snapshots; a change would falsify their checksums);
  - paths with `history` in the name (67 files).
- Held, not changed: the `c.array` lines (21 lines; decided after the inventory, per Fable 3). The only held form.
- `.lm1` files are not in scope (phase D).

## 3. The decisions and how each is implemented

- 0. No grouped base: R10 and R11; the catch-all flag reports every other group after a prefix (71 occurrences).
- 1. Two-argument casts and results are withdrawn: R2b and R8 convert the type words on the list; the rest stay
  flagged (16 casts, 12 results).
- 2. Lowercase words after a name are values and stay (180 kept). A capitalised word on the list is a type and
  converts; a capitalised word off the list stays flagged (244 after the name, 132 as a name first).
- 3. Heads are in scope: R4, R7 and R8 apply in them (6448 head lines changed).
- 4. `dev/` is out.

## 4. The lists (concrete type words), derived from the declarations

`REPLACE-FORMS-TYPES.tsv` names the source of each word. The four sources, all read from `main` by the script:

1. the 33 profile rows of `selfbuild/src/l2src/primitive.lm2` (`None` and `void` excluded);
2. the kernel's C struct names: the `struct: NAME` forms of the L1 headers (`l1src/*.h`, `l2src/*.h.lm1`, for
   example `LmxArena`) and the C `typedef struct` names, with their `c.` forms;
3. the kernel L2 sources (`selfbuild/src/*.lm2`): the postfix type positions (`T@`), the declaration heads with a
   `c.X` type (`c.LmxArena: a`), and the `c.sizeof(c.X)` arguments;
4. the declaration heads of every in-scope L2 source: `T: name` and `T@: name` (the head is followed by a name), with
   `T` capitalised or `c.X` with a capital after the `c.`. These are the types the sources declare (for example
   `MainLetter: m`). Excluded: the role words; a head followed by `.` (a C call in colon syntax, `c.fprintf: c.stderr`);
   lowercase heads (`got:`, `class:`, `count:` are fields, keywords or table columns); and `Name: (...)`, which is a
   constructor call, not a declaration (the head needs a name after the colon).

Role words, kept after a name: `value`, `Model`, `Resource` (TYPE_DECLARATION_FORMS section 3). `Model` and `Resource`
count as types inside a group, a cast or a result (R10, R2b, R8), because the norm writes `@Model:`.

The list has 452 lines in `REPLACE-FORMS-TYPES.tsv` (header and roles included). One example of how a probe adds a
type: `c.CloseHandle` is declared once in a probe file (`steps/witnesses/.../door_probe.lm2`), and it is a function in
the kernel; its calls `c.CloseHandle(...)` stay values (a call is kept), so the risk is small, but it is a question.

## 5. Flags (not changed; a person decides)

Counts by class from the report's section 3 (the run on the current `main`).

| reason | occurrences | what decides it |
|---|---:|---|
| double prefix `@@: T` with a type | 538 | a rule for `@@: T name` (not in the table; `@@: void` is most of them) |
| type before the name `@: T name` | 341 | a rule for `@: T name` -> `@T: name` (not in the table; TYPE_DECLARATION_FORMS names it as a tail that needs migration) |
| capitalised word after the name, not on the list | 244 | type or role (for example `Hw`, `ZeroX`, `Any`, `RefHolder`) |
| capitalised name first (`@: Name word`) | 132 | type or role (for example `Hw`, `Hc`, `Hv`) |
| group after or before a prefix, not on the list | 63 | a type to add, or a value (for example `c.L2TestAllocVTable av`, `Inner`) |
| postfix type not on the list | 51 | a Structure or C type to add (its declaration is outside the sources) |
| `c.X` word not on the list | 50 | the C type to add, or not a type (for example `c.LmxScalarType9`, `c.void`) |
| triple prefix `@@@:` | 40 | a rule for three `@` (not in the table) |
| 2-argument cast, word not on the list | 16 | a type to add (for example `c.LmxScalarType9`) |
| result `@: W` in a head, word not on the list | 12 | a type to add, or not a type |
| postfix in another context | 1 | the context |

The capitalised words that remain are the real questions. Report section 10 lists them with their counts and the
reasons, for example `Hw` (65), `ZeroX` (39), `c.LmxScalarType9` (23), `Any` (20), `Point` (20), `RefHolder` (17),
`FullRead` (17), `c.L2TestAllocVTable` (14), `c.LmP0Text` (14), `RefBox` (13), `Hc` (12).

## 6. Kept by rule (not changed, not flagged)

- an untyped reference `@: name` or `@@: name` (3225);
- a value expression after the name: a call, a path or an index (972);
- a lowercase word after the name, a value (180);
- a role word (`Model`, `Resource`, `value`; 108);
- rank or depth digits in a group (6); size words (4).

## 7. Checks

- Idempotence: the second run changes 0 lines in 0 files (report section 8).
- Self-test: 50 fixtures; each rule, the fixpoint case, the head cases, the flags, the kept forms, and each
  fixture's output checked again (`--selftest`).
- Group check on the converted copy: every prefix group left in code is a flagged word, a path, a rank or a size.
- Declaration-head derivation: checked by the sources of the added words (section 4): the C functions written in
  colon syntax (`c.fprintf`, `c.fputs`, `c.puts`, `c.setvbuf`), the keyword `c.struct` and the lowercase C types were
  found in call or keyword position and excluded.
- Inventory B: its prefix-group rows (`other/ptr-group-noncount-decl`, 2 rows; `arr/bare-colon-type-decl`, 1 row) are
  non-count groups, withdrawn under R10 and R11. The inventory counts are not regenerated.

## 8. How to run

```
python -I dev/pointer_forms/haiku/replace_forms.py --selftest
python -I dev/pointer_forms/haiku/replace_forms.py      # rebuilds build2/haiku-pf-dry and writes the reports here
```

The script reads the tracked files of `main` through `git cat-file`; the working tree does not change its result.
Writes go only to `build2/haiku-pf-dry` (removed and rebuilt each run; refused if it is elsewhere), to
`dev/pointer_forms/` and to `build2/haiku-pf-lines.tsv` (every changed and flagged line, not versioned).

## 9. Not done here

- No build. The byte-equality check of the generated C and of the prints comes after phase A, when the tools accept
  the new forms.
- The flags need the person's decisions (sections 5 and report section 10). Each decision that adds a word to the list
  is a rerun. The two rule questions (`@@: T name`, `@: T name`) are for Opus.
- The published tree (after L1.3 and phase A are merged into selfbuild) is the real input; this run is on `main`.
