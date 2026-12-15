# D-110 census, section 1 — what exactly the old Windows frontend cannot translate

Census worker (helper), 5 Dec 2026. Read-only: no stage file modified by the census itself; the only
stage writes were sweep side effects, listed in «Stage hygiene» at the end. All sweeps run against the
frozen stage `C:\Nyasha_Planet\LMX\build2\opus-lw\stage-win-s5-15` (also `/mnt/c/Nyasha_Planet/LMX/build2/opus-lw/stage-win-s5-15`
from WSL). Scratch logs: `%TEMP%\d110-sweep\` (Windows), `/tmp/d110-sweep/` in Git Bash.

## (a) Which copy of tools/lmxtool_methods.lm2 is ACTIVE on Windows

Overlay order for an s5 run — `dev/leaf_writer/opus/l1/start_pf_s5.sh:86-87` (the `overlay_tree.py` call):

1. `dev/leaf_writer/opus/l1/tree1c` (the base tree, copied whole);
2. `dev/leaf_writer/sonnet/l1_3`, `dev/leaf_writer/helper/l1_3`, `dev/leaf_writer/haiku/l1_3`;
3. `dev/pointer_forms/<e>` for e = sonnet, helper, haiku (`src`, then `tools` — start_pf_s5.sh:51);
4. `dev/pointer_forms/<e>/s5` for e = sonnet, helper, haiku (start_pf_s5.sh:56-58);
5. `LW_EXTRA_OVERLAY` — **linux only**: it defaults to `dev/linux_bootstrap/sonnet/astra_port` when
   `LW_HOST == linux` and to nothing otherwise (start_pf_s5.sh:63; the same rule in
   `dev/leaf_writer/opus/l1/make_wt_tree.sh:40-41`). Later layers overwrite earlier ones byte for byte
   (overlay_tree.py:49-50).

Holders of `tools/lmxtool_methods.lm2` at HEAD (`git ls-tree -r HEAD --name-only | grep lmxtool_methods`):

- `dev/leaf_writer/opus/l1/tree1c/tools/lmxtool_methods.lm2` — **the only chain-layer holder**;
- `dev/linux_bootstrap/sonnet/astra_port/tools/lmxtool_methods.lm2` — linux-only (see above);
- `dev/structural_call/sonnet/s3/selfbuild/tools/lmxtool_methods.lm2` — not an input of this chain;
- `seed/base/tools/lmxtool_methods.lm2`, `selfbuild/tools/lmxtool_methods.lm2` — not overlay inputs.

The overlay log of the failed run, `build2/opus-lw/win-s5-15-overlay.out`, has **no** line for
`tools/lmxtool_methods.lm2` (grep rc=1): no layer laid it down, so the stage's copy is tree1c's base
copy. The run's recorded facts (same file): `HEAD 967480b64696f8437cf9258760c09ac6cbf35b04`,
`PF: dev/pointer_forms/sonnet/src dev/pointer_forms/sonnet/tools`,
`S5: dev/pointer_forms/sonnet/s5 dev/pointer_forms/helper/s5 dev/pointer_forms/haiku/s5`, `EXTRA:`
(empty), `FE0 C:/Nyasha_Planet/LMX/build2/seed-build/seed-b929b387027f/opus-seed-feh01/l2trans.exe`.

**The ACTIVE copy** = `dev/leaf_writer/opus/l1/tree1c/tools/lmxtool_methods.lm2`:
sha256 `e5b6265e24c4f4b0c19d4e75c78230d83bd9edeb59e4393d0146087d2b0e07a6`, **1854 lines** — byte-identical
(same hash) to the HEAD blob, to `build2/opus-lw/tree-src-win-s5-15/tools/lmxtool_methods.lm2`, to
`build2/opus-lw/stage-win-s5-15/tools/lmxtool_methods.lm2`, and to `selfbuild/tools/lmxtool_methods.lm2`.

## (b) Which commit introduced line 1233

The line (stage copy; the same text at `dev/leaf_writer/opus/l1/tree1c/tools/lmxtool_methods.lm2:1233`):

```
1232    if: img != 0 && len[0] > 64U
1233        pe := exe_pe_offset(img, len[0])
1234        if: pe != 0U
1235            img[pe + 8U] := (cast: (char) (img[pe + 8U] + 1))
1236            img[pe + 88U] := (cast: (char) (img[pe + 88U] + 1))
```

Column 9 = the atom `pe`. The local: line 1199 `    size_t: pe 0U`. The called method:
`tools/build.lm2:672` `fn: exe_pe_offset (char@: data; size_t: image_length) size_t` (a part of the same
translation). So the construct is: a `size_t` local assigned from a `size_t`-returning method, then used
as a **variable offset** into `img[...]` (1235-1236).

The refusal, from the real build-self step (`build2/opus-lw/stage-win-s5-15/opus-win-s5-15-tool01/lmxtool-methods.L2.log:1`):

```
l2trans error: C:/Nyasha_Planet/LMX/build2/opus-lw/stage-win-s5-15/tools/lmxtool_methods.lm2:1233:9: a reference where a number is asked
l2trans detail: atom=pe 0
```

`build2/opus-lw/win-s5-15-build.out`: `build-self exit 1 | exit 1 at 06:51:40` — the run started 06:50:51
and died inside the lmxtool-methods L2 step (the exact build argv is `opus-win-s5-15-tool01/record.txt:1`:
`l2trans.exe 0 entry 0 -- --library --machine tool_main --header …lmxtool_methods.h.lm1
…tools/lmxtool_methods.lm2 …31 tool parts… …src/l2src/convert.lm2 …src/l2src/primitive.lm2 …lmxtool_methods.lm1`).

History (`git log --follow`, `git log -S`):

- **d95defc53** — helper, 2026-12-05 00:51:45 -0300, «[helper] D-105: the argument parsing of graph-check
  takes the value 4 of the expected exit (decision K15) in both generations of the tool and in a new
  carrier». Added `dev/leaf_writer/opus/l1/tree1c/tools/lmxtool_methods.lm2` as a **C099 copy** of
  `selfbuild/tools/lmxtool_methods.lm2` (1854 insertions; rename-tracked from
  `tree1c/tools/l2/lmxtool.lm2`). This is the commit that put the construct into the Windows overlay.
- **3f4d3b265** — opus, 2026-12-02 13:57:41 -0300, «[opus] Linux bootstrap delivery of 2 Dec applied
  (Astra) …». First entry of the construct into git: `exe_pe_offset`, the `pe` local and the
  `img[pe + 8U]`/`img[pe + 88U]` writes entered `selfbuild/tools/lmxtool_methods.lm2` there (12
  insertions), and `exe_pe_offset` entered `selfbuild/tools/build.lm2:672`.

Why no earlier Windows build met it: the last good Windows build, coder-ptrfix01 (4 Dec 13:37), carried
the OLD tool text — its stage copy
`build2/opus-lw/stage-coder-ptrfix01/tools/lmxtool_methods.lm2` = sha256 `11721d040c401ce4…` = the **base
stage** `build2/opus-s3/stage-s3-01/tools/lmxtool_methods.lm2`, which has no `exe_pe_offset` at all.
Before 5 Dec the overlay tree held no `tools/lmxtool_methods.lm2`, and the build took the file from the
base stage (the overlay_tree.py:61-66 rule). win-s5-15 (5 Dec 06:50) was the first overlay run at a HEAD
that contains d95defc53.

## (c) The sweep

**Routes.** The build translates a kernel module as `fe --library --machine <each export> [--header]
l2src/STEM.lm2 l2src/convert.lm2 l2src/primitive.lm2 l2src/STEM.lm1` (`bld_machine_module_parts`,
stage `tools/build.lm2:1093-1134`) and a tool program as `--library --machine tool_main --header …`
(record.txt:1). The census first ran the light form `--check-only <file> l2src/convert.lm2
l2src/primitive.lm2` over every `src/l2src/*.lm2` (this is exactly the parts set the build passes a
machine module), and `--check-only` over `tools/*.lm2` with growing part closures. Both frontend routes
were exercised where noted. Frontends measured (sha256 prefixes of `l2trans.exe`):

| frontend | sha256 prefix | built | role |
|---|---|---|---|
| win seed seed-b929b387027f feh01 (the attempts' FE0_OVERRIDE) | 6a09994d92d98bb6 | 5 Dec 06:47 | «old» for this census; its frontend texts = the seed base = stage-s3-01's (`seed/base/inputs.sha256` lists the same blobs: l2_frontend_core ac68036c…, l2_frontend_emit 5993d9aa…) |
| stage-seed-d1-20261204 feh01 | cc9c827e5ff02242 | 4 Dec 06:08 | the reference FE0 of coder-ptrfix01 |
| stage-linux-str10 feh01 (WSL) | — (mtime 4 Dec 04:00) | 4 Dec | str11's reference |
| stage-linux-str11 feh01 (WSL) | 1cb0db0c7fd81361 | 5 Dec | the newest accepted generation |

### c.1 src/l2src — per-file --check-only census (77 files; parts = convert.lm2 + primitive.lm2)

71 files pass (`l2_eternal_driver: 42 checks, 0 roots`). 6 refuse, first refusal each (faithful-route
verdict from c.2 in the last column):

| file | line | refusal | detail | faithful route |
|---|---|---|---|---|
| src/l2src/l2_graph_emit.lm2 | 3387:5 | by-value long local not yet implemented | frame=long | **passes** — artifact |
| src/l2src/l2_graph_tool.lm2 | 916:48 | an index is not of an integer kind | — | **passes** — artifact |
| src/l2src/lmx_graph.lm2 | 1464:5 | by-value ullong local not yet implemented | frame=ullong | refuses earlier, at 591:9 (genuine, see c.2) |
| src/l2src/lmx_graph_run.lm2 | 4179:5 | by-value ullong local not yet implemented | frame=ullong | refuses at 3055:1 on the unit name — census-context artifact, see below |
| src/l2src/lmx_walk_values.lm2 | 1122:5 | by-value ullong local not yet implemented | frame=ullong | **passes** — artifact |
| src/l2src/p0_parser.lm2 | 818:33 | an index is not of an integer kind | — | **passes** — artifact |

**Route check — these six rows are artifacts of the --check-only route, not generation gaps:**

- The 2-Dec base stage texts that the old frontend **built** already contain the same constructs:
  `stage-s3-01/src/l2src/p0_parser.lm2:803` = `if: (source[(scan\prefix_offset + 1U)] = '(')` — the same
  index form as the "refusing" 818; `stage-s3-01/src/l2src/lmx_graph.lm2` holds 5 by-value
  `ullong:`/`long:` locals.
- The same six refusals fire identically on seed-d1 (cc9c827e), str10 and str11 (1cb0db0c) frontends —
  e.g. lmx_graph:1464 refused by all four; p0_parser:818 and l2_graph_emit:3387 refused by str11 too.
- The 4-Dec build **translated** `lmx_graph_run.lm2` (text d1235413…, same `ullong: magnitude 0U` locals
  at 4179/5236) with the reused cc9c827e frontend at 13:38 (`coder-ptrfix01/quick-plan.log`: «1 changed
  producer inputs … lmx_graph_run.lm2», stage `lmx_graph_run.lm1` mtime 12-04 13:38), while the same
  binary refuses that very text under --check-only today.

### c.2 src/l2src — the faithful machine-module route

`bash` run per module: `l2trans.exe 0 entry 0 -- --library --machine <all exports from
tools/build.lm2's names arrays> l2src/STEM.lm2 l2src/convert.lm2 l2src/primitive.lm2 /tmp/…lm1`
(no `--header`: its output path is fixed inside the stage; the body analysis is the same).

| module | exports | result |
|---|---|---|
| lmx_graph | graph_names, 174 | **refuses**: `l2src/lmx_graph.lm2:591:9: unknown method`, detail `frame=int_converter` |
| lmx_graph_run | graph_run_names, 121 | **refuses**: `l2src/lmx_graph_run.lm2:3055:1: a machine function reads a name of its unit: it has no unit` (detail `frame=fn`) — reproduced three times: relative path, absolute path, with `--header /tmp/…`; the argv is the build's own (the 121 `graph_run_names[i]` entries of tools/build.lm2, the build passes 121). The rule is static in the old generation (stage-s3-01 `l2_frontend_core.lm2:12519`: a machine function with the dynamic marker is refused). The fn at 3055 (`lmx_graph_number_from_group`) is NEW text — introduced by **a789cf655** (Mikhail Kravchenko, 2026-12-03 18:38:08 -0300, «Tokenize expression signs and normalize grouped values»); the base stage's lmx_graph_run has no such fn, and the accepted linux-str11 build translates the byte-identical text. Flagged genuine; the exact trigger of the frontend's dynamic marker in this fn is the one point this census did not decompose |
| lmx_walk_values | walk_value_names, 202 | **passes** (its check-only row 1122 is an artifact) |
| l2_graph_emit | graph_emit_names, 4 | **passes** (3387 artifact) |
| p0_parser | parser_names, 31 | **passes** (818 artifact) |
| l2_graph_tool | lm_graph_main, lm_graph_run_file | **passes** with `--header /tmp/…` (its check-only row 916 is an artifact) |

The lmx_graph refusal is genuine new text: line 590
`    c.LmxConvertEntry: int_converter (cast: (c.LmxConvertEntry) entry)` — a typed-callable local (the
comment at 591 says the frontend lowers an assignment to a function-pointer local as a call) — introduced
by **a180d7425** (sonnet, 2026-12-02 15:58:37 -0300, «[sonnet] Plan 29.12 step 4c into s5 (on 4b, for
a4b): the read of a pointer is the target read in any context …»). The base stage's lmx_graph has no such
construct. The linux-str11 build translates the same text fine in this route (the accepted str11 stage
holds the byte-identical lmx_graph, hash 05ad618cb3ad9d19…), so this is a real old-generation gap.

### c.3 tools — per-file census

- Source-clean under minimal parts (no closure needed): docs_json, docs_matcher, docs_text, graph_trans,
  l2trans, lmxtool, os_native_path, sha256, winargs — 9 files.
- Source-clean under the program's real 33-part closure (the lmxtool-methods part list): build.lm2,
  docs_body.lm2.
- Source-clean under the common docs closure (28 sibling parts; the refusal lands only in a PART —
  replay.lm2:37 `os_mkdir`, the os-block wall below): docs_check, docs_check_fences, docs_pairs,
  docs_render, docs_semantics, docs_unicode, unicode_lower, migrate, docs_check_grammar,
  docs_check_opening, docs_check_parser, docs_equal, docs_grammar, docs_inventory — 14 files.
- **The os:-block rule** (why per-file translation of a parts-file dead-ends): the OS-ABSTRACTION fns
  live in `os:` / `win:` / `posix:` predef blocks of the program root (`os_native` at
  tools/os_native_path.lm2:8 and :22, `os_mkdir` at tools/lmxtool_methods.lm2:246 and :685,
  `os_path_dirname` at tools/os_paths.lm2:145, `os_path_kind` at tools/os_filesystem.lm2:79 and :208,
  `os_run` at tools/lmxtool_methods.lm2:99 and :584, `os_env_set_stage` in astra's copies). The block is
  processed only when the file is the translation ROOT; as a part its fns do not register. Measured:
  `os_file_open.lm2` as source refuses 28:32 `unknown method os_native` even with os_native_path.lm2 in
  the parts; `docs_check_links.lm2` refuses 38:13 on `os_path_dirname` with os_paths.lm2 in the parts;
  `lmxtool_methods.lm2` as a PART refuses at 104:24 `unknown method win_cmdline` (its own os: block
  inactive). So the faithful unit for tools is the PROGRAM (root + parts), not the file.
- Files whose isolation is blocked by that rule (their per-file rows are artifacts of the census method,
  not refusals): os_file_open, os_filesystem, os_paths, os_windows_paths, replay, suite, text, lmxchild,
  docs_check_eol (319 `os_run`), docs_check_links (38 `os_path_dirname`), docs_control (13
  `os_mkdir`/`os_path_kind`) — 11 files. Their build-route status is the program route's (c.4).

### c.4 The build-faithful tools result

The only program whose exact build argv this stage records is lmxtool-methods (record.txt:1). Its
translation: **refuses at tools/lmxtool_methods.lm2:1233:9** (§b). The next blocker in the same argv is a
**composition gap of the Windows tree**, not a frontend property:

- `tools/suite.lm2:1408` (tree1c's copy) calls `file_copy_executable(exe, working)`;
- the win tree's `tools/replay.lm2` — the file that defines it at HEAD — is the OLD seed/base text
  (blob dfbc9c26c77eebab…, `grep -c "fn: file_copy_executable"` = 0): no overlay layer carries
  tools/replay.lm2, so the stage took it from the base stage (stage-s3-01's copy);
- HEAD's `selfbuild/tools/replay.lm2` and astra's copy (blob 438d13d17a20…) have the fn at :59; it
  entered selfbuild in 3f4d3b265 (2 Dec 13:57, Astra delivery);
- the caller entered tree1c's suite in **72f887cf2** (helper, 2026-12-05 00:04:18 -0300, «[helper] The
  acceptance tools: field 11 of a graph-check row gets the value 4 (decision K15) … (D-104)»);
- the linux chain receives the new replay via the astra_port overlay (laid last); the Windows chain
  (LW_EXTRA_OVERLAY empty) cannot. suite.lm2 is a part of the lmxtool-methods translation
  (record.txt:1, a[o+12]), so the real build would hit suite.lm2:1408 `unknown method` right after the
  pe line is dealt with. This refusal is generation-independent (a missing definition in the tree).

### c.5 New-frontend controls

- `linux-str11 feh01` on the win copy of tools/lmxtool_methods.lm2 (check-only, the same 31-tool-parts
  closure): refuses **identically** — `:1233:9: a reference where a number is asked`, `atom=pe 31`.
  The pe construct is refused by the newest accepted generation too.
- Faithful route on the same file with str11's feh01 (`--library --machine tool_main --header /tmp/…`
  and the same 31 parts): refuses **identically** — `:1233:9: a reference where a number is asked`,
  `atom=pe 0`. The pe construct is refused by the newest accepted generation in the build's own route.

## (d) Counts and earliest commits by refusal text

Genuine, build-route blockers (what the next win-s5 attempt with this FE0 will actually stop on):

1. **«a reference where a number is asked»** — tools/lmxtool_methods.lm2:1233:9 (atom `pe`). Earliest
   commit of the construct: 3f4d3b265 (2 Dec 13:57, opus, Astra delivery, into selfbuild); entered the
   ACTIVE tree copy in d95defc53 (5 Dec 00:51, helper, D-105 carrier). Also refused by the newest
   (linux-str11) frontend. — 1 file.
2. **«unknown method»** (typed-callable local) — src/l2src/lmx_graph.lm2:591:9 (frame `int_converter`)
   in the faithful machine route. Introduced by a180d7425 (2 Dec 15:58, sonnet, plan 29.12 step 4c).
   — 1 file.
2b. **«a machine function reads a name of its unit: it has no unit»** — src/l2src/lmx_graph_run.lm2:3055:1
   in the faithful machine route (the build's own 121-name argv). The fn is new text of a789cf655
   (3 Dec 18:38, «Tokenize expression signs and normalize grouped values»); accepted by the linux-str11
   build on the identical text. — 1 file.
3. **«unknown method file_copy_executable»** — tools/suite.lm2:1408:9, a composition gap: caller added
   by 72f887cf2 (5 Dec 00:04, helper, D-104/K15); the definition exists only in selfbuild/astra replay
   since 3f4d3b265 (2 Dec), and the win tree receives no layer that carries it. Hits every tools program
   whose parts include suite.lm2 (lmxtool-methods does). Generation-independent. — affects the program
   set, 1 carrier file (tools/replay.lm2 stale in the tree).

Check-only-route-only rows (artifacts — the constructs exist in texts the same frontend generation built;
see c.1; do NOT count as blockers without a faithful-route confirmation):

4. «by-value long local not yet implemented» — l2_graph_emit.lm2:3387 (`long: size 0`, f918f8f165,
   3 Dec 23:51, «Translate an addressed Graph body to L1 …»). — 1 file; passes the faithful route.
5. «by-value ullong local not yet implemented» — lmx_graph.lm2:1464 (061b0f2891, 1 Dec 07:01, sonnet
   s5 base copies), lmx_graph_run.lm2:4179 (b6e198df42, 3 Dec 10:36, «[codex] Transfer verified lmx-link
   handling to common s5»), lmx_walk_values.lm2:1122 (3d0f145d3e, 1 Dec 09:35, haiku s5 base). — 3 files;
   lmx_walk_values passes the faithful route, lmx_graph and lmx_graph_run refuse there at earlier, new
   constructs (rows 2 and 2b).
6. «an index is not of an integer kind» — l2_graph_tool.lm2:916 (061b0f2891), p0_parser.lm2:818
   (d1b77c9a77, 1 Dec 06:21, «[sonnet] Pointer forms: base copy of p0_parser.lm2 …»). — 2 files; both
   pass the faithful route.

Raw sweep tables: `%TEMP%\d110-sweep\old_b.tsv` (l2src, 54 rows), `min_tools.tsv` (36 rows),
`iter2_tools.tsv` (3 rows), `docs_closure.tsv` (8 rows), `docs_closure2.tsv` (9 rows),
`faithful.tsv` (machine-route rows), `logs/` (one log per run).

## Stage hygiene

The sweeps ran `--check-only` (writes nothing) with cwd = the stage's `src`. Three files appeared in the
stage from the census work, none of them from the stage itself: `src/old_a.tsv`, `src/old_b.tsv`
(a first worker launch with relative paths — removed), and `src/l2_driver_launch.err` (an empty file the
frontend creates in its cwd; removed after the last sweep process exited). No `.lm1`/`.log` was written
into the stage; all faithful-route outputs went to `/tmp` (WSL) or `%TEMP%`.
