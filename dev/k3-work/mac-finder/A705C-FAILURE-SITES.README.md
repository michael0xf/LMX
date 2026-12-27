# Failure-flag sites in build/mac-haiku/a705c/kernel (all 102 .lm2 files)

Read-only scan by mac-finder for mac-haiku. Tables: `A705C-FAILURE-SITES.tsv` (all sites) and `A705C-FAILURE-SITES-CONST2.tsv` (constant `2` returns and assignments). Script: `/private/tmp/claude-501/s/794817755843/scratchpad/scan_a705c.py`.

## What counts as a site
- `return: 1` and `return: 2` written as constants (comment-only lines skipped; `return: 1 << row` is not a site): 3522 (`return: 1` 2260, `return: 2` 1262).
- `failed` / `refused` / `faulted` / `*fail*` / `*refus*` / `*fault*` assigned a non-zero constant or expression: 162 (75 constant, 87 expression).
- `return: <failure variable>`: 32.
Total 3716.

## Refusal check
The parent block is the nearest previous line with smaller indentation, plus its children. A site is excluded from the question if that block contains `state\form`, `state_form_to_int\note` or `state_rule_to_int\refuse`: 37 sites. The other 3679 are the list asked for.

## Mechanism (heuristic, first match wins)
- в: owning condition calls `state_table_to_int\more`.
- г: owning condition calls `\index(`.
- а: owning condition (or the statement) calls `LowerOut\` / `text_` writers.
- б: allocation or pointer source: `Memory\`, `address_size_to_ref\wider`, `no_memory`, `\new(`, `\make(`, `_to_ref_lmx\`, `address\`.
- Otherwise the variables in the condition are followed back to their last assignment in the same file (up to 400 lines, depth 2), and the same test is applied.
- Still unmatched: д-нуль (bare `x = 0` / `x != 0` with no traced origin), д-вызов (test of a call result, callee not traced), д-ветка (labels such as `pair:`, `check:`), д-иное.

Totals over all 3716 sites: а 1422, д-вызов 743, б 571, д-нуль 453, д-иное 295, д-ветка 214, г 16, в 2.

## Constant 2 without a write in the owning block
1262 constant-2 returns. 341 have no LowerOut, Memory, `:=`, `:@`, `add(` or `put(` in their owning block before them: д-вызов 68, а 84, д-нуль 59, д-иное 38, б 89, г 3. (в): none.

## Known limits
- Indentation-based block detection; nothing was compiled or run.
- Precedence puts г before а, so 4 text-write sites with an index test (walk.lm2 12633, 19863, 23905, 25084) show as г though they also write text.
- Variable tracing only looks back in the same file.
- Not every site was read by hand; a sample of 25 of the д-bucket was checked by eye.
