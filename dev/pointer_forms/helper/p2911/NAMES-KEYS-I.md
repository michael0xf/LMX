# NAMES-KEYS -- section I: backquoted identifiers as P0 atoms (migration size)

Request CODER-HELPER-S2-NAMES-KEYS-20261204-S2. helper, 4 December 2026. For the coder: step 4 of
projects/graph-input.md #names-rollout needs the migration size over the actual sources.

Method (atom level, never raw-text grep): every .lmx/.lm3/.lm2 source in the assigned scope
was run through the p0 mode of the coder-ptrfix01 probe tool
(`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe 0 entry 0 -- p0 FILE`)
and the printed TREE was parsed. A counted NAME is

- an atom whose printed content begins and ends with a backquote (`atom "`+`"`) -- the exact
  token as printed, backquotes included;
- a backquote pair inside a frame head after string literals are stripped
  (`frame head="`k1`"`, `frame head="a[`->`]"`) -- declaration names, MIX keys and index keys.

A backquote inside a string literal is NOT a name: strings print with their own quotes first
(`atom ""has `tick` inside""`), so the begin/end rule and the string-strip rule exclude them;
leftovers are tallied separately as OTHER and are not in the table below.
Usage sites written without backquotes print without them (`x + y` -> `atom "+"`) and are
therefore not in this inventory either: the table is exactly the backquoted spellings.
In particular the bare operator atoms of section F (`atom "->"`, `atom "::"` written without
backquotes) are a DIFFERENT population and stay in section F's counts.

## (a) Per-directory counters

| row | scanned | files with names | refused | refused with names | atom occ | head occ | OTHER occ | OTHER files | string-bq occ | string-bq files |
|---|---|---|---|---|---|---|---|---|---|---|
| s5-sonnet-src | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 4 |
| s5-sonnet-tools | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 117 | 1 |
| s5-sonnet-tests | 63 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| s5-helper-src | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| s5-haiku-src | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| astra-port-src-tools | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 123 | 3 |
| l13-sonnet-src-tools | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 123 | 2 |
| l13-sonnet-tests | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| l13-helper-src | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| l13-haiku-src-tests | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 1 |
| tree1c-src | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 2 |
| tree1c-tests | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| selfbuild-src | 76 | 2 | 0 | 0 | 4 | 0 | 27 | 1 | 18 | 6 |
| selfbuild-tests-dyn | 205 | 4 | 0 | 0 | 1 | 4 | 0 | 0 | 0 | 0 |
| selfbuild-tests-graph | 820 | 19 | 2 | 0 | 48 | 19 | 0 | 0 | 0 | 0 |
| selfbuild-tests-other | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tests-lmx | 916 | 42 | 160 | 0 | 104 | 8 | 0 | 0 | 0 | 0 |
| tests-lm3(extra) | 1187 | 21 | 15 | 0 | 25 | 18 | 0 | 0 | 0 | 0 |
| tests-lm2(extra) | 86 | 1 | 0 | 0 | 16 | 0 | 0 | 0 | 0 | 0 |
| probes-p2911 | 258 | 28 | 10 | 0 | 41 | 8 | 54 | 2 | 266 | 11 |
| docs-examples | 184 | 72 | 4 | 0 | 120 | 4 | 0 | 0 | 0 | 0 |
| patterns-lmx | 134 | 7 | 0 | 0 | 24 | 22 | 10 | 2 | 0 | 0 |
| patterns-lm3(extra) | 337 | 7 | 4 | 0 | 10 | 6 | 0 | 0 | 0 | 0 |
| patterns-lm2(extra) | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **total** | **4414** | **204** | **195** | **0** | **394** | **89** | **91** | **5** | **677** | **30** |

Names counted: 94 distinct, 483 occurrences (394 in atoms, 89 in heads). OTHER = printed
atoms/heads with a backquote that is not a name token; string-bq = backquotes inside string
literals (prose; per-file columns in scan_names_atoms.tsv, never counted as names).

## (b) The migration-size table: every distinct backquoted name

Sorted by occurrence count descending. Names are shown BARE (the exact byte content including
the backquotes; every name contains backquotes, so a code fence would be ambiguous -- the
machine-exact column lives in names-cases/names_by_name.tsv). `kind` is OPERATOR when the
content between the backquotes has no alphanumeric character (operation metadata such as +,
->, [], ::), and KEY/WORD otherwise (field keys, names, word-like tokens). rows column:
`files/occ` per scope row (see (a) for the row names).

| # | name | kind | total | atom | head | rows (files/occ) |
|---|---|---|---|---|---|---|
| 1 | `->` | OPERATOR | 58 | 10 | 48 | tests-lm3(extra) 7/18, probes-p2911 2/2, patterns-lmx 6/32, patterns-lm3(extra) 1/6 |
| 2 | `:=` | OPERATOR | 51 | 51 | 0 | tests-lmx 4/4, tests-lm3(extra) 4/4, docs-examples 42/42, patterns-lm3(extra) 1/1 |
| 3 | `+` | OPERATOR | 50 | 48 | 2 | tests-lmx 4/6, tests-lm3(extra) 7/7, docs-examples 24/30, patterns-lmx 2/4, patterns-lm3(extra) 3/3 |
| 4 | `*` | OPERATOR | 29 | 29 | 0 | tests-lmx 4/6, tests-lm3(extra) 4/4, docs-examples 12/14, patterns-lmx 2/2, patterns-lm3(extra) 3/3 |
| 5 | `x` | KEY/WORD | 19 | 15 | 4 | selfbuild-tests-dyn 2/2, probes-p2911 10/17 |
| 6 | `a\b` | KEY/WORD | 18 | 14 | 4 | selfbuild-tests-graph 4/15, probes-p2911 3/3 |
| 7 | `.:` | OPERATOR | 11 | 11 | 0 | tests-lm3(extra) 2/2, docs-examples 8/8, patterns-lm3(extra) 1/1 |
| 8 | `[0]x` | KEY/WORD | 10 | 9 | 1 | selfbuild-tests-graph 4/10 |
| 9 | `[**]` | OPERATOR | 8 | 8 | 0 | docs-examples 2/8 |
| 10 | `a``b` | KEY/WORD | 8 | 8 | 0 | selfbuild-tests-graph 1/2, tests-lmx 1/1, tests-lm3(extra) 1/1, probes-p2911 4/4 |
| 11 | `=` | OPERATOR | 7 | 7 | 0 | tests-lm3(extra) 2/2, docs-examples 4/4, patterns-lm3(extra) 1/1 |
| 12 | `a b` | KEY/WORD | 7 | 6 | 1 | tests-lmx 4/4, probes-p2911 3/3 |
| 13 | `?:` | OPERATOR | 6 | 4 | 2 | docs-examples 6/6 |
| 14 | `R\Q` | KEY/WORD | 6 | 4 | 2 | selfbuild-tests-graph 1/6 |
| 15 | `a.b` | KEY/WORD | 6 | 6 | 0 | tests-lmx 4/4, probes-p2911 2/2 |
| 16 | `node` | KEY/WORD | 6 | 4 | 2 | selfbuild-tests-graph 2/2, probes-p2911 3/4 |
| 17 | `Field Bureau` | KEY/WORD | 5 | 5 | 0 | tests-lmx 5/5 |
| 18 | `manual survey` | KEY/WORD | 5 | 5 | 0 | tests-lmx 5/5 |
| 19 | `north field group` | KEY/WORD | 5 | 5 | 0 | tests-lmx 5/5 |
| 20 | `north field` | KEY/WORD | 5 | 5 | 0 | tests-lmx 5/5 |
| 21 | `receiver.statement` | KEY/WORD | 5 | 5 | 0 | tests-lmx 1/2, tests-lm2(extra) 1/3 |
| 22 | `space name` | KEY/WORD | 5 | 5 | 0 | tests-lmx 1/5 |
| 23 | `&` | OPERATOR | 4 | 4 | 0 | patterns-lmx 2/4 |
| 24 | `+=` | OPERATOR | 4 | 4 | 0 | docs-examples 4/4 |
| 25 | `Exact Model` | KEY/WORD | 4 | 1 | 3 | tests-lmx 1/4 |
| 26 | `[*]` | OPERATOR | 4 | 4 | 0 | docs-examples 4/4 |
| 27 | `` | KEY/WORD | 4 | 4 | 0 | tests-lm3(extra) 1/1, probes-p2911 3/3 |
| 28 | `east ridge` | KEY/WORD | 4 | 4 | 0 | tests-lmx 4/4 |
| 29 | `f\g` | KEY/WORD | 4 | 3 | 1 | selfbuild-tests-graph 1/4 |
| 30 | `river lowland` | KEY/WORD | 4 | 4 | 0 | tests-lmx 4/4 |
| 31 | `south field` | KEY/WORD | 4 | 4 | 0 | tests-lmx 4/4 |
| 32 | `>=` | OPERATOR | 3 | 3 | 0 | tests-lm3(extra) 2/2, patterns-lm3(extra) 1/1 |
| 33 | `@` | OPERATOR | 3 | 3 | 0 | selfbuild-tests-graph 2/3 |
| 34 | `a+b` | KEY/WORD | 3 | 3 | 0 | tests-lmx 1/1, probes-p2911 2/2 |
| 35 | `a[` | KEY/WORD | 3 | 2 | 1 | selfbuild-tests-graph 1/3 |
| 36 | `a` | KEY/WORD | 3 | 0 | 3 | selfbuild-tests-dyn 1/2, selfbuild-tests-graph 1/1 |
| 37 | `field.address-depth` | KEY/WORD | 3 | 3 | 0 | tests-lmx 3/3 |
| 38 | `field.class` | KEY/WORD | 3 | 3 | 0 | tests-lmx 3/3 |
| 39 | `field.index` | KEY/WORD | 3 | 3 | 0 | tests-lmx 3/3 |
| 40 | `int` | KEY/WORD | 3 | 0 | 3 | selfbuild-tests-graph 1/3 |
| 41 | `layout.backend` | KEY/WORD | 3 | 3 | 0 | tests-lmx 3/3 |
| 42 | `primitive.description` | KEY/WORD | 3 | 3 | 0 | selfbuild-src 1/2, selfbuild-tests-dyn 1/1 |
| 43 | `receiver.type` | KEY/WORD | 3 | 3 | 0 | tests-lmx 2/2, tests-lm2(extra) 1/1 |
| 44 | `registry.view.parity.allnone` | KEY/WORD | 3 | 3 | 0 | tests-lmx 1/1, tests-lm2(extra) 1/2 |
| 45 | `registry.view.parity.duplicateColumns` | KEY/WORD | 3 | 3 | 0 | tests-lmx 1/1, tests-lm2(extra) 1/2 |
| 46 | `registry.view.parity.keyonly` | KEY/WORD | 3 | 3 | 0 | tests-lmx 1/1, tests-lm2(extra) 1/2 |
| 47 | `registry.view.parity.lookup` | KEY/WORD | 3 | 3 | 0 | tests-lmx 1/1, tests-lm2(extra) 1/2 |
| 48 | `registry.view.parity.multi` | KEY/WORD | 3 | 3 | 0 | tests-lmx 1/1, tests-lm2(extra) 1/2 |
| 49 | `-` | OPERATOR | 2 | 2 | 0 | docs-examples 2/2 |
| 50 | `.operator` | KEY/WORD | 2 | 2 | 0 | tests-lmx 2/2 |
| 51 | `None.cell` | KEY/WORD | 2 | 2 | 0 | tests-lmx 1/2 |
| 52 | `[+]` | OPERATOR | 2 | 2 | 0 | docs-examples 2/2 |
| 53 | `[0]Box` | KEY/WORD | 2 | 0 | 2 | selfbuild-tests-graph 1/2 |
| 54 | `[0]a\b` | KEY/WORD | 2 | 2 | 0 | selfbuild-tests-graph 1/2 |
| 55 | `^` | OPERATOR | 2 | 2 | 0 | patterns-lmx 2/2 |
| 56 | `a#b` | KEY/WORD | 2 | 2 | 0 | probes-p2911 2/2 |
| 57 | `a``b\c[0]+d` | KEY/WORD | 2 | 2 | 0 | selfbuild-tests-graph 1/2 |
| 58 | `array value` | KEY/WORD | 2 | 2 | 0 | tests-lmx 1/2 |
| 59 | `c.printf` | KEY/WORD | 2 | 2 | 0 | s5-sonnet-tests 1/1, selfbuild-tests-graph 1/1 |
| 60 | `cast` | KEY/WORD | 2 | 1 | 1 | probes-p2911 1/2 |
| 61 | `context literal` | KEY/WORD | 2 | 2 | 0 | tests-lmx 1/2 |
| 62 | `field name` | KEY/WORD | 2 | 2 | 0 | tests-lmx 1/2 |
| 63 | `identity` | KEY/WORD | 2 | 1 | 1 | selfbuild-tests-graph 1/2 |
| 64 | `if` | KEY/WORD | 2 | 1 | 1 | probes-p2911 1/2 |
| 65 | `primitive.convert` | KEY/WORD | 2 | 2 | 0 | selfbuild-src 1/2 |
| 66 | `registry.view.parity.dotted` | KEY/WORD | 2 | 2 | 0 | tests-lm2(extra) 1/2 |
| 67 | `value` | KEY/WORD | 2 | 2 | 0 | selfbuild-tests-graph 1/2 |
| 68 | `|` | OPERATOR | 2 | 2 | 0 | patterns-lmx 2/2 |
| 69 | `# exact` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 70 | `0` | KEY/WORD | 1 | 1 | 0 | selfbuild-tests-graph 1/1 |
| 71 | `C` | KEY/WORD | 1 | 0 | 1 | tests-lmx 1/1 |
| 72 | `Exact Name` | KEY/WORD | 1 | 0 | 1 | tests-lmx 1/1 |
| 73 | `Kept[x]` | KEY/WORD | 1 | 0 | 1 | selfbuild-tests-graph 1/1 |
| 74 | `a(b)` | KEY/WORD | 1 | 1 | 0 | probes-p2911 1/1 |
| 75 | `a::b` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 76 | `a[b]` | KEY/WORD | 1 | 1 | 0 | probes-p2911 1/1 |
| 77 | `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 78 | `a{b}` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 79 | `b\c[0]+d` | KEY/WORD | 1 | 0 | 1 | selfbuild-tests-graph 1/1 |
| 80 | `char` | KEY/WORD | 1 | 0 | 1 | selfbuild-tests-graph 1/1 |
| 81 | `count` | KEY/WORD | 1 | 1 | 0 | selfbuild-tests-graph 1/1 |
| 82 | `description` | KEY/WORD | 1 | 1 | 0 | selfbuild-tests-graph 1/1 |
| 83 | `fn.thread-context.none` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 84 | `foo` | KEY/WORD | 1 | 1 | 0 | probes-p2911 1/1 |
| 85 | `letter` | KEY/WORD | 1 | 1 | 0 | selfbuild-tests-graph 1/1 |
| 86 | `op with (spaces)\` | KEY/WORD | 1 | 0 | 1 | tests-lmx 1/1 |
| 87 | `py.abs` | KEY/WORD | 1 | 0 | 1 | tests-lmx 1/1 |
| 88 | `registry.generic-key.smoke` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 89 | `registry.multicolumn.smoke` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 90 | `registry.none-cell.smoke` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 91 | `sample` | KEY/WORD | 1 | 1 | 0 | tests-lm3(extra) 1/1 |
| 92 | `two words` | KEY/WORD | 1 | 1 | 0 | tests-lm3(extra) 1/1 |
| 93 | `x)y` | KEY/WORD | 1 | 1 | 0 | tests-lmx 1/1 |
| 94 | `}` | OPERATOR | 1 | 1 | 0 | tests-lmx 1/1 |

OPERATOR-metadata subset: 18 distinct names, 247 occurrences. KEY/WORD subset: 76 distinct
names, 236 occurrences.

## (c) Refusals

195 of 4414 scanned files were refused by p0 (exit != 0 or timeout). The corpus keeps many
deliberate negative fixtures, so a refusal is expected there, not a scan failure. Atoms are
counted as usages only where they actually appear in the partial output. Here 0 refused
files printed a backquoted name before the refusal, so refused files contributed NOTHING to
the table; `dev/pointer_forms/helper/p2911/names-cases/refused-p0/` is empty for this run.

## (d) Active lists at the text level

Text-level scan (fine for lists), details in `names-cases/active_lists_backquotes.tsv`:

- `selfbuild/tests/full-suite.tsv`: 18 line(s) with a backquote -- all of them are `#` comment lines; no run/refuse row carries a backquote.
- `dev/pointer_forms/sonnet/s5/tests/full-suite.tsv` and `dev/leaf_writer/opus/l1/tree1c/tests/full-suite.tsv`:
  same picture -- backquotes only in comments, no row or NEEDLE carries one.
- `dev/acceptance/a4-wide/graph-full-*.tsv`: 0 lines with a backquote (4 files).
- `tests/parser/current/expectations.json` (556 entries): 7 entries carry a backquoted atom
  inside `stdout_exact` -- these are the expected-output usages (all `exit` 0); 181 further
  entries have a backquote only in their `authority` prose, which is documentation, not an
  expected atom.

## Artifacts

- `dev/pointer_forms/helper/p2911/names-cases/scan_names_atoms.py` -- the scanner (this run).
- `dev/pointer_forms/helper/p2911/names-cases/scan_names_atoms.tsv` -- per-file results.
- `dev/pointer_forms/helper/p2911/names-cases/names_by_name.tsv` -- the machine table of (b).
- `dev/pointer_forms/helper/p2911/names-cases/active_lists_backquotes.tsv` -- (d) details.
- `dev/pointer_forms/helper/p2911/names-cases/scan_names_atoms.stdout.txt` -- this run's stdout.
- `dev/pointer_forms/helper/p2911/names-cases/refused-p0/` -- p0 output of refused files with names.

