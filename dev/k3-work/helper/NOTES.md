
## The Reader's profile (21 December, the first numbers) — WITHDRAWN
The probe checked only `document = 0`, but a refused document is not 0: the old unit (1,274,604 bytes, the former-line source) is refused — code 99, line 18, column 55, "form not written yet: a dereference glued before a bracket or a colon" — so the 1000 rounds measured the first 17 lines. The numbers below are void; the honest run follows.
The probe: kernel-3/tests/reader_probe.lm2 (ReaderProbe\run) — reads dev/leaf_writer/sonnet/l1_4/step1/src/l2src/l2_frontend_lower.lm2 (1,274,604 bytes) and builds its graph N times. 1000 reads in ~1 s wall: **about 1 ms per read** — the native Reader is far from the 5.9 s figure (that number is not the kernel's Reader on this file). The instrument: the ptrace rbp-chain sampler (10 ms), 68 chains / 128 samples over the 1000-read run — thin, the shape only.
Inclusive (of the whole run): Reader\read 75.8; inside it: Reader\state\line 68.8, Reader\state\run\first_indent_stop_end 60.2 (the line scanner), Reader\state\at_stop\element 35.2 and Reader\state\stop\elements 35.2 (the element scanner), Reader\state\list\close 18.8, Reader\state\level_first\enter 16.4 / reach 15.6, Reader\state\at_stop\quoted 15.6. The Names service: address_record\bind 13.3, name_index find/put ~5 — the interning is about a sixth of the read. Records make ~11.
Own time: spread thin, no dominator — Text_value_is_sign 6.2, Scan_text_end_index_start\find_phys 6.2, Arena chunk_take 5.5, Parser_text_byte_count_index 4.7, Text_value_is_word_byte 3.9 — the character classifiers carry the scan.
No repeated walk or search stands out in this run; the time is the byte scan itself and the interning. The instrument and the probe sit in dev/k3-work/helper (the probe) and ~/.lmx-helper (the sampler, k3-reader-profile.sh).

## The Reader's and the Builder's honest profile (21 December, opus's order)
The text: every file of lmx-dev/kernel-3/kernel in the order of their names, then tool-program.lm2, joined — **2,987,673 bytes** (the tool's own order, tool.lm2). The probe: kernel-3/tests/reader_probe.lm2 (ReaderProbe\run), reads by Platform\path_out_count\read with LMX_PROBE_FILE / LMX_PROBE_OLD absolute paths (TestFile is tests-only and left the kernel-only closure), checks `document\code = 0` and counts the cells of the root (the Builder's walk mirrored), the clock Clock\size_t\now() ms. The old unit's diagnostic: refused, code 99, at 18:55, "a dereference glued before a bracket or a colon".
The reading: three readings all code 0 — 26,976 ms the three = **~9.0 s per reading** (~3.0 s per MB); the cells of each root = **148,111**, identical across the three (every Structure the Builder's walk visits, root included). Reader phase wall 228 s including twenty densifier readings. The Builder: three builds **2,013 / 1,713 / 1,741 ms** (~1.8 s, a fifth of a read+build round).
The reader table (21,010 samples, ptrace chains): inclusive — first_indent_stop_end 79.7, line 74.3, element 61.7, elements 60.9, run 60.2, read 49.1, Names bind 28.6, Records write 19.4. Own — spread thin, no dominator: records' zeroed aligned write 6.2, Names_name_index_address_find 4.7, arena chunk_take 4.4, is_word_byte 3.9, is_sign 3.8, arena allocate 3.6 — a wide even scan.
The build-only table (4,009 samples, chains through Builder\arena_root\graph, renormalized): inclusive — Names slot lookup 33.0, address lookup 29.5, the literal analysis 28.7, settle 23.4, the Literal group 9–19. Own — name_index_address_find 13.0, the Builder walk itself 8.5, Types family sha 7.2, address lookup 5.5, row_find 5.4, type_of 5.1: the Names machinery is the build's main cost.
The instrument: ~/.lmx-helper (k3-reader-profile.sh — the in-VM bootstrap translate, the pinned tcc, a timeout on every step; k3-walkprof-chains.py takes a chain filter now; k3-gate-wait.sh), the gate detached by setsid inside the VM. The translate goes in the VM without the service: `python3 -B lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-3/kernel <file> --entry … --data-model lp64 --target-os linux -o …` (the service route hangs the Windows python called from WSL). The run folder is deleted once its results are read.

## The counts on the reader run (21 December, opus's order, the C-level instrument)
IMPORTANT FRAMING (opus): the probe binary was translated by generation 1 (the Python bootstrap), whose call shape is lm_seed / lm_prepare / lm_init / invoke — that machinery inflates every LMX call into 3–8 C calls. Generation 2's own C calls one C function per method; the same tool run on the kernel takes 343 s as bootstrap C and 30 s as generation 2's C. The counts measure the call machinery of the binary that goes away; the generation-2 Reader number is measured separately (see below).
The instrument (opus's way — the LMX sources untouched): a script patches the CLEAN probe.c in C, inserting `lmx_counts[i]++;` after the `{` of every generated function signature (`static … l_<name>_<hash>(…){`) — 5,610 functions; an array of counters and atexit print of the 60 largest to stderr. TinyCC builds it in a second. The LMX-level counter attempt (`c.lmx_counter_bump`) is refused by the bootstrap: "needs an explicit bootstrap ABI description" — kept in ~/.lmx-helper/k3-counters-patch.py, superseded, never shared.
Linearity (one reading per text): first third 1.02 MB → 2.7 s, 51,890 cells; two thirds 2.08 MB → 5.5 s, 102,056 cells; whole 2.99 MB → 8.2 s, 148,111 cells. Linear in bytes and cells; the constant ≈ 2.7 µs/byte; no walk repeats the whole text.
Counts (nine readings = 26,889,057 bytes, 1,332,999 cells): Text_value (classifier block) 90,499,068 = 3.37/byte; Types_arena_to_ref_lmx (descriptor lookup block) 60,496,101 = 2.25/byte; is_line_break 34.7M = 1.29; Records_value_type_of 30.7M = 1.14; Types_item 29.3M = 1.09; Names hash 23.3M = 0.87; Types_arena_to_ref_lmx_characters 21.9M = 0.81; _structure 21.3M = 0.79; Arena chunk_take 20.5M = 0.76; Arena allocate 20.4M = 0.76; Memory fill 16.6M = 0.62. The 60 printed functions sum to 1,728,287,541 = 64.3 counted calls per byte.
Callers (7,768 chain samples, coarse): Text_value ← is_line_break 36 / is_word_byte 32 / is_horizontal_space 14 / is_sign 9 / is_decimal_digit 5 — the classifier block is the shared path of the char tests. is_line_break ← Scan_text_find_phys 93% (the line scanner calls it per character). Types_arena_to_ref_lmx ← its own converters (characters 56 / pointer 25 / structure 13 / meta 6). Records_value_type_of ← the probe's printer walk ~50% (my probe's own cells walk), Operations_sign 11, Names put_spelling 10, Types family 7. Types_item ← item_bytes 91%.
One sentence: on the generation-1 binary the reader pays ~3.4 classifier and ~2.3 descriptor activations per byte, each a 3–8 function chain — the call machinery of that binary, not the scan itself. The gate: ~/.lmx-helper/k3-counts2.sh (the fixer of callers: k3-callers2.py — chains.out, deduped stems, the first frame of a different method).

## The Reader as generation 2 sees it (21 December, opus's order)
The same reader_probe.lm2 translated by the tool (generation 2, coder's lmx-gen2-main05cb, sha 96e3cb5c…) in coder's tree (checkout of main 6c509391d + coder's files) through coder's fast loop (natives_by_tool_wsl.sh, case reader_probe.lm2:ReaderProbe\run, recipe components: kernel test). The tool exits 0, says NOTHING, writes a C of 17,636 lines / 764 KB / 1,347 static functions — but the C calls l_Clock_size_t_now… 6× with no definition, and Platform\uint64_t\read (the c.clock_gettime door, platform.lm2:288-294) is absent entirely: a silent omission. Both dropped methods live in TYPE-word blocks (`size_t: now:`, `uint64_t: read:`); every defined Platform method sits in a non-type-word block. Reported to coder; the finding is his. The measurement uses a shimmed COPY of that C (the two bodies repeated by hand, the product untouched); TinyCC then builds it clean.
The numbers, text = coder's tree's big/kernel_all.lm2 = 3,090,124 bytes (the kernel grew since the gen-1 honest run: cells of the root now 153,008 ×3 identical, was 148,111 on the older main):
- the reader: three readings, 4,384 ms the three = **~1.46 s per reading** (~0.47 µs per byte; generation 1 was ~9 s — about 6× faster);
- the build: 206 / 199 / 189 ms (~0.2 s; generation 1 was ~1.8 s — about 9× faster);
- the old unit refuses as before (code 99 at 18:55);
- the reader phase peak 220,728 KiB ≈ 215 MiB wall 26.1 s (the densifier of the sampler inflates both), the builder phase peak 79,844 KiB ≈ 78 MiB wall 35.9 s (~23 read+build rounds).
Conclusion for opus's bar: 1.46 s is near 1 s but not under it; the cost that remains is the scan itself plus the ordinary call depth of generation 2 (one C function per method). Nothing of the generation-1 call machinery remains to repair in the Reader; the counts table above measures what that machinery cost, not what the kernel costs.
The artifacts for coder (the tool case, the product C, the shimmed copy and both runs): /tmp/k3-coder-helper-gen2/ — coder reads it, then it goes.

## The form gate (proof 6, opus's order, 21 December)
The gate: dev/k3-work/helper/kernel-3/tests/form_gate.lm2 (commit ce0f7a2af), translated by the Python bootstrap, built by pinned tcc, one file per run (LMX_GATE_FILE + LMX_GATE_BANNED). It reads the file, looks for the refused forms of instruction 0.8 in the TREE the parser built, prints "row N" + the path of names per finding, exits 0 clean / 1 findings / 2 when the reader refuses the file (reported apart).
The run: 113 files of kernel + tool-program.lm2 + recipe.lm2 — 110 clean, 5 findings, all inherent tree ambiguities (3 method heads named `call:` — calls.lm2:40, post.lm2:783, walk.lm2:1803; 2 accepted `:@`+group initializers — names.lm2:227, platform.lm2:259). Rows 3/4/5/6: zero in the kernel. The refused spellings the reader refuses itself (char@:, int[]:, size_t[3]:, :[limit]char, []([2 3])int:, one :[1U]char) never reach the tree; `empty :[0]int` and `line :[64]char # fixed:` fire strict row 6 (left unescaped per opus); near_forms.lm2 refuses at line 1 as a file (`***`).
The tree vocabulary that made the rules (dumps in /tmp/k3-formgate/dumps, kept until opus says done): `char@` in a cast's TYPE group parses as a frame named var@ holding the word; `@T` in a type parses as a frame named @; the multi-name formal `@T: a b` holds its names as atoms (recursively — the prepass of data hunts them); `x@` expression derefs and cast type constructors are the same var@ shape, so only the cast's first slot is searched. The path of a finding = the DFS chain of names written at the pop.
THE BOOTSTRAP BUG (repro fg_shadow_prog.lm2 + fg_shadow_shad.lm2, sent to coder): a method that shadows the block's formals reads garbage instead of the arguments (out 137851664 / in 4223310 in the smallest repro; −67448 constant delta once; exit-0 crashes once). Fixed in the gate by using the block formals directly. Smaller subset note: a method head inside a method body is refused ("vertical call actuals", completion.py:283).

## The gate reworked by the lead's ruling, 21 December (helper)

The five findings of 20 December were ruled: the tree tells them apart. The reworked gate
(form_gate.lm2, shared as 2b05fc184) reads:

- Row 2, the `:@` declaration: the value group holds two cells or more AND the first cell is a word
  of the system types (int char byte size_t ulong uint ulonglong longlong long short float double
  ldouble void), with or without @. The kernel's two findings were one-cell groups — `(bytes + i *
  width)` is one `+` frame, `(cast: (@) slot)` is one `cast` frame — so they pass. `p :@ (int @x)`
  still fires. The old cast rule (var@ anywhere in the cast) is gone; the new cast rule reads the
  cast's OWN type group: the prefix forms hold plain atoms (@, @@, @char, size_t) or the frame named
  @ around the base; the refused forms are the frame named var@ around the base (char@) or a cell
  whose letters carry a bracket (int[). The bare @ atom is not a decoration (`(@@)` is the valid
  pointer to pointer: the first false positive of the rework was 599 kernel casts, the trailing-@
  test fired on @@).
- Row 1, `call` with three arguments: a launch holds actuals, a method named call holds statements.
  The gate scans the frame's cells: a declaration (kind 14), an assignment (:=), or a control frame
  (if else while until return break continue) makes it a body and it does not fire.
- Row 6: a limit written as a NUMBER, no `# fixed:` escape. The axes check already fires only on the
  size family (number) and passes absent_size; named extents cannot reach the tree — the reader
  refuses `:[limit]` as not written yet. The near_forms lines `line :[64]char`, `empty :[0]int`,
  `one :[1U]char` are number extents and FIRE under the ruling — the accepted file predates the
  no-escape ruling and needs the lead's word (its `***` block does not read today anyway).

The battery stands in dev/k3-work/helper/kernel-3/tests/fg_probes (36 per-line probes) and the tree
dump tool beside it (fg_dump.lm2); both kept in dev now — the earlier copies in /tmp died with the
VM's cleanup. The shapes behind the rules, from the dumps: `p :@ (int @x)` = value slots [:@, group],
group cells [int, @-frame]; `bytes + 1` parses as ONE `+` frame; `x := data\count` is a := frame over
a \ frame; the method named call holds if/return frames; `table :[4]int` parses to a k4 RECORD (the
axes path), not a k14 with a bracketed type word.

The kernel run: 115 files, 115 clean, 0 findings. The battery: every refused probe fires its row,
every clean probe passes, 10 reader refusals reported apart. The one command:
`sh tools/lmx_dev/form_gate_wsl.sh <checkout>` (shared as 20cb89948) — builds the gate once, runs the
whole tree and the battery, one table, verdict.txt, exit 0 clean / 1 wrong / 2 a failed step; tested
on the WSL clone at 20cb89948: 129 clean, 10 refused, 23 expected fires, 0 wrong. The gate source
moves to lmx-dev/kernel-3/tests/ when the lead promotes it — the command already prefers that path.

The reader-refused list went to dev/k3-work/haiku/READER-AFTER-SWITCH.md. The gen-2 run of the
shadow repro (fg_shadow_*) waits for the tool's bridges: build/ and build2/ hold no generations in
the clone yet (coder's plan of today says bridges 1, 3 and 4 are down); if generation 2 reads the
garbage too, it goes to Sonnet at once.
