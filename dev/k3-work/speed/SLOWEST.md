# The slowest things of the project (speed; the circle of 25 December: measure, take the slowest, mend, measure again)

Ordered by what I think is lost in a day. «—» is not measured yet; a figure from a loaded machine says so.

| # | thing | time | paid how often, by whom | count of work | state |
| --- | --- | --- | --- | --- | --- |
| 1 | the acceptance of a tool (796 rows) | about an hour (lead's figure, not mine) | each new kernel, the lead; parts of it each share, everybody | rows: translate + TinyCC + run each | split not measured yet |
| 2 | one translation of the kernel | about 23 s quiet (tool 208) | 4 in every generations check; every agent, many times | 38 M entries of the walk over 450 k cells | searches being mended, see below |
| 3 | the interpreter on the lexer and the big parser rows | over 10 min, no answer (5 rows) | the second count | — | to measure |
| 4 | the site's search index and other tools everybody waits for | about 15 min (lead's figure) | at each publication | — | to measure |
| 5 | translation of an ordinary small program | — | every user's build | — | goal under 1.5 s; to measure |
| 6 | the collector at endturn | — | every turn of every Thread | — | to measure |
| 0 | **the start of any program today** (208 to 212): it reads the kernel's text | 3.7 s and about 130 MB (helper, 24 December); quiet figure to come | every run of anybody, every one of the 796 rows of the acceptance | Reader and Builder over the kernel's text | fifth's slice 2; with its own text it will be about 2.3 ms (mine) |

## Inside one translation (inclusive shares of samples, tool 211, in204c)

| place | share | count of work | state |
| --- | ---: | --- | --- |
| `supplied`, «under this root?» | not measured apart | 8.64 M entries, 0.63 M with a set per statement (13.8 times fewer) | built, in proof |
| `holder_name level` | 5.3 % | a name looked for level by level | next look |
| `slot_limit headed` | 3.9 % | 3.07 M entries over 38 k cells | third of Opus's three |
| `Names intern` | 3.9 % | asked at every look at an import operand, among others | to count |
| `holder_at import_cell`, `exposed` | 1.4 %, 1.0 % | 1.1 M entries over 88 operands | coder builds F's level list over it |
| a system TYPE by its spelling | 4.4 % | letters of 36 names compared | being rebuilt |

## Scripts that are slow (not sped up: Python and shell are written anew in LMX, plan item 19)

The author, 25 December (relayed by opus): only LMX is made faster. This list says which script is worth rewriting first.

| script | time | paid |
| --- | --- | --- |
| tools/build_site_index.py --refresh-search-index | 804 s (opus, on Windows beside a full WSL) | each change of the site, 2-3 a day; the author waits for the mirrors |
| docs/core_catalog/tools/validate_reading_pages.py | 528 s (the same; 71 topics, 134 373 anchors) | the same |
