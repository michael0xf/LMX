# Bare-`@` fields with a written value, and the steps through them (mac-finder, 27 Dec 2026)

Asked by mac-opus for fable_pc's decision on WALK-NOTES-20261222.md, «## 57» (the step through a bare `@` place).
Search only; no file outside this folder was changed.

## What is counted

- **Field**: a DATA declaration `name :@ <value>` (the type written as bare `:@`, followed by a space) where the value is
  of a known form: `@Name`, `@Name[...]`, `@(path)`, `copy(@X)`, `merge(@...)`.
- **Excluded**: a TYPE written (`left :@X @X`, regex needs whitespace after `:@`); a declaration with no value (`p :@`);
  a CODE local, i.e. a line under a `code:` label or under a method group (a group with a direct `return:` child),
  including method inputs (see caveats).
- **Step**: `\<field>\<member>` (read), `\<field>\<member> :=` (write), `\<field>\<member>(` (call). A field read without a
  further step (`\<field>` alone) is not counted.
- **Reassignment**: `\<field> :=`, the whole field assigned again.
- **Scope of the steps**: a step counts only in the same file as its declaration (the field's structure is in that file
  in every case found). Steps in other files that use the same field name are listed separately
  (NAME-ONLY-STEPS-OTHER-FILES.tsv) and are not counted: the names `value`, `state`, `count` match everywhere.
- Scanned: `lmx-dev/kernel-3/tests`, `lmx-dev/kernel-3/programs` (1); `docs/spec/patterns` incl. `src`, files
  `.lm1 .lm2 .lm3 .lmx`, `LMX_Receivers.lmx` excluded (2); `lmx-dev/kernel-3/kernel`, `tools/astra_mcp/native`,
  `docs/com.mtk.map/lmx_commander/native` (3); `html/*.en.md`, fenced blocks only (4).
  Markdown files in `docs/spec/patterns` (429 `.md`) are not scanned.

## Sums by place

| place | DATA fields, written value | with a same-file step | steps (read / write / call) | distinct step sites | reassigned `\field :=` (same file) |
| --- | ---: | ---: | --- | ---: | ---: |
| 1. acceptance (`kernel-3/tests`, `programs`) | 44 | 9 | 4 / 5 / 0 | 9 | 1 |
| 2. libraries (`docs/spec/patterns`) | 501 | 2 | 2 / 0 / 0 | 1 | 0 |
| 3. kernel (`kernel`, `astra_mcp/native`, `lmx_commander/native`) | 0 | 0 | 0 / 0 / 0 | 0 | 0 |
| 4. book examples (`html/*.en.md`) | 5 | 2 | 1 / 1 / 0 | 2 | 0 |
| **total** | **550** | **13** | **7 / 6 / 0** | **12** | **1** |

Notes on the total:
- 13 declarations have a same-file step. The two `kind` declarations in `080_type_object.lm3` (lines 5 and 7) share one
  step site (line 12), so 12 distinct step sites.
- Calls through a field: 0 found in any place.
- Whole-field reassignment: 1 site, `lmx-dev/kernel-3/tests/bare_at_store.lm2:15`
  (`SharedPair\left := @OtherValue`; the field is declared at line 11).

Name-only upper bound (not counted): 328 of the 550 declarations share a name with a step or a reassignment in some
other file (6513 step rows, see NAME-ONLY-STEPS-OTHER-FILES.tsv; 324 declarations with a `\name :=` elsewhere). The
bulk is names such as `value`, `state`, `count`; this figure says nothing about whether those steps reach these fields.

By value form (all 550 / with a same-file step): `@(path)` 513 / 0; `@Name` 32 / 13; `merge(@...)` 4 / 0; `copy(@X)` 1 / 0;
`@Name[...]` 0 (the 13 `@Name[...]` seen earlier were all CODE locals).

## Files in this folder

- `FIELDS.tsv`: one row per declaration (550): place, file, line, field, value form, same-file steps by kind,
  name-only steps, reassignments, declaration text.
- `STEPS.tsv`: the answer table, one row per same-file step: declaration file:line, step file:line, read/write/call, member.
- `REASSIGN-SAME-FILE.tsv`: the one whole-field reassignment.
- `NAME-ONLY-STEPS-OTHER-FILES.tsv`: name-only steps, not counted.
- `scan_bare_fields.py`, `scan_steps.py`: the scripts; run `python3 dev/k3-work/mac-finder/bare-field-steps/scan_steps.py` from the repo root.

## Caveats

- CODE detection is by indentation and the `code:` label or a `return:` child (a method). A declaration of a method's
  input with a value would be excluded as CODE; I found no such case in the scanned places, but it was not checked
  one by one.
- `@(path)` values name a method or a structure; a call through such a field would be `field(...)` with no path, which
  the step rule does not count. Only path steps (`…\field\member`) are counted.
- Matching is by name within a file; a second declaration of the same name in one file gets the same steps.
- Lines beginning with `#` are skipped as comments.
