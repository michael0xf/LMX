# The slowest things of the project (speed; the circle of 25 December: measure, take the slowest, mend, measure again)

Ordered by what I think is lost in a day. «—» is not measured yet; a figure from a loaded machine says so.

| # | thing | time | paid how often, by whom | count of work | state |
| --- | --- | --- | --- | --- | --- |
| 1 | translation of an ordinary small program | the long way 12.3-17.8 s user (quiet, tool 213, ten rows by lot); **the short way (LMX_CASE_WAY=short, what the acceptance runs) 2.1-4.3 s, 3.1-7.7 loaded**; TinyCC 0.1 s | every user's build; every row of the acceptance | short way: 2.3 of ~3.5 s (loaded) is the tool reading its own graph lmx.lmx at its start | falls with THE START (the tool's graph by commands) |
| 2 | one translation of the kernel | 22.2 s user quiet (213; 212 23.2, 208 28.3; least of three), peak 379 MB | 4 in every generations check; every agent | 38 M entries of the walk over 450 k cells (211) | searches being mended |
| 3 | the start of any program today (208 to 213): it reads the kernel's text | 1.2-1.7 s user with the run, 142 MB (quiet window, 25 Dec, tool 213, ten rows) | every run of anybody, every row of the acceptance | Reader and Builder over the kernel's text | fifth's slice 2; with its own text about 2.3 ms |
| 4 | the acceptance of a tool (898 rows) | about an hour (lead's figure) | each new kernel | rows 1 and 3 are its cost | falls with them |
| 5 | the interpreter on the lexer and the big parser rows | **still slow**: parser_random 1312 s user, 1.26 GB, answer 0; lexer and parser_set over 300 s (killed; with LMX_KERNEL_TEST_ROOT set). The 2-11 s of my earlier line were runs that had ended early with 1: wrong, withdrawn | the second count | parser_random, first minute: 27 % rereading method code after machine-code calls, 11 % linear table search | fable_pc's design: a method's code read anew at the turn's end, the levels compared by address |
| 6 | the collector at endturn | — | every turn of every Thread | — | to measure |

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

## Evening of 25 December (217)

| place | time | what it is |
| --- | --- | --- |
| the tool's start | ~7 s loaded (2.3 s idle), 160 MB; every translation pays it, and every program that reads the kernel's graph | reading the letters 65 %, making the graph 26 %, rest 10 %; names look-up and binding ~45 % of it; 10 % C library (memset of new records: first touch of memory) |
| `family_types` interpreted | 12 s | 105 M of 120 M name asks by `state_group_label_marker_to_int`: the group's tree walked again for every label |
| book_e120, e121 interpreted | ~6 s | ~97 % is the program's start |
| a step of an interpreted loop | 35 µs | small questions about what a cell means (speed/interp/TURN.md); fable_pc's conditions stand |

## 26 December: a script that calls C (kernel 221)

The docs check in LM3 built a method's list of outer names anew at almost every call: after each C call through a door
the lists were dropped. With `aged` in their place (`speed/aged/apply.py`): lists built 170 631 -> 37. A clock on this
machine is no judge (one kernel gave 312 to 470 s in one hour): count, or take instructions.
A runner of `tools/lm3` takes its kernel from the TOOL, not from `LM3_SOURCES`.

**2 January 2027, for the circle after the base (fable_pc, measured by helper).** The head of a name sought through the levels, `state_name_to_ref_lmx\modeled`: 5.1 % of the interpreter's own work in `label_loops_interpreted` (TinyCC, callgrind, inclusive). If it is built: what is found is kept by the interpreter, by the step and the place of the method, not in the graph, and with a check for a text written on. [Page](../fifth/static/PAGE-72-3-E.md)
