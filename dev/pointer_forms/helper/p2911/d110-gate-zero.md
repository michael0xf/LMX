# D-110 gate-zero — the pe construct on the TRUE build route (request CODER-HELPER-CORPUS-MIGRATION-20261204-13)

Verification worker (helper), 5 Dec 2026. Read-only on all stages: every run wrote only to
`/tmp/d110-gate-zero/` (WSL). No build, no commit, no machine lock; direct `l2trans.exe` translations only.
Host: WSL via `wsl.exe -e bash -c`. Frontend of every run:
`/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15/opus-linux-s5-15-feh01/l2trans.exe`
(sha256 `6ace9408138748dfa5101369d1ad67f4f01b944589ae2d3fcf079e84476adbcf`), cwd = the stage's `src`.

## Verdict (three lines)

1. The pe construct (`pe := exe_pe_offset(img, len[0])`, `img[pe + 8U] := …`) **does NOT refuse on the true
   build route**: the str11/s5-15 unit translated cleanly by the line-generation frontend (run 1, PASS; the
   accepted builds themselves passed the byte-identical inputs — s5-15 tool01 record, all steps
   `kind 0 exit 0`). The census's «genuine, build-route blocker #1» (d110-census-receipt.md §d item 1) is
   **overturned**: the refusal is a composition gap of the Windows tree — its `tools/build.lm2` does not
   define `exe_pe_offset` (run 4 reproduces the win refusal verbatim; run 3 with the definition present
   passes).
2. `L2_OS_TARGET=win` on the true route refuses **earlier than the pe construct, on other text**:
   `lmxtool_methods.lm2:100:99: assignment value has incompatible type, atom=stage` — the K27b
   `os_env_set_stage` win body (new 5-Dec text absent from every win-reachable layer) binds its
   `const: (char@: stage)` into the non-const `char@: s` parameter of `os_native`
   (tools/os_native_path.lm2:8). It is the only const-into-`os_native` call site in the unit.
3. The os-block placement: the pe construct is **TOP-LEVEL code** (inside `fn: test_evidence`), **not**
   inside the `os:` block. `os:` spans :11–:841 (win :12–:465, default :466–:840, `end: os` :841) of the
   active copy; `test_evidence` begins at :1203. `exe_pe_offset` (tools/build.lm2:674–:690) is likewise
   top-level; tools/build.lm2 has no `os:` block at all.

## 1. The true route, established from the receipts (not guessed)

Two independent retained receipts agree, and the active generation's own source agrees with both:

- **str11 tool01 record**: `/opt/apps/LMX/build2/opus-lw/stage-linux-str11/opus-linux-str11-tool01/record.txt`
  (first `$` block): `l2trans.exe 0 entry 0 -- --library --machine tool_main --header
  <stage>/src/l2src/lmxtool_methods.h.lm1` then **33 tool files** (root `tools/lmxtool_methods.lm2`, parts
  `text winargs sha256 replay build suite os_native_path os_file_open os_filesystem os_paths
  os_windows_paths unicode_lower docs_json docs_grammar docs_matcher docs_text docs_semantics docs_pairs
  docs_unicode docs_body docs_render docs_inventory docs_equal docs_control docs_check_grammar
  docs_check_opening docs_check_fences docs_check_eol docs_check_parser docs_check_links docs_check
  migrate` — all `.lm2` under `<stage>/tools/`), then `<stage>/src/l2src/convert.lm2`,
  `<stage>/src/l2src/primitive.lm2`, output `<stage>/src/l2src/lmxtool_methods.lm1`; `kind 0 exit 0`.
- **s5-15 tool01 record**: `/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15/opus-linux-s5-15-tool01/record.txt`
  — the same 35-file unit, the same input hashes (`e72d03ef…` lmxtool_methods, `a8caefa8…` build.lm2),
  `kind 0 exit 0` (record.txt:39), run under the refreshed seed frontend (exe `1cb0db0c…`, the str11
  generation).
- **The active generation**: `tools/build.lm2` `fn: bld_self` (:4565) builds exactly this argv —
  `--library` :4597, `--machine` `tool_main` :4598-4599, `--header` :4600-4601, the 33-file list
  :4602-4636, `convert.lm2`/`primitive.lm2` :4639-4640, output :4641, and
  `bld_step_t(rec, a, o + 42, src, …)` :4638 (stage build.lm2, astra text `a8caefa8…`) — cwd **`src`**.
  The `fe 0 entry 0 --` prefix comes from `bld_frontend_launch` (tools/build.lm2:115).

So the answers to the brief's open questions: lmxtool_methods is translated as the ROOT of ONE unit that
**includes tools/build.lm2 as a part** (the callee is in the same translation), and the unit list is the
33-file program closure, not a 121-export machine module (those are the `src/l2src` kernel modules via
`bld_machine_module_parts`, tools/build.lm2:1184).

## 2. The four runs

Every run = the exact unit of §1 with the s5-15 feh01 frontend, cwd
`/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15/src`, outputs to `/tmp/d110-gate-zero/runN/` (the only
route deviation: the output and `--header` paths — the stage's own output paths were not touched; the
`--header` input was pre-seeded with a copy of the stage's current header
`faf03ced769286df42b6d41cf3d6ae43141eda90f66c560a5774eda2af88f984`). Source sets per run:

| run | root lmxtool_methods.lm2 | build.lm2 part | L2_OS_TARGET |
|---|---|---|---|
| 1 | stage = astra text `e72d03ef…` (1870 lines, pe at **:1246**) | stage = astra `a8caefa8…` (defines `exe_pe_offset` :674) | unset |
| 2 | stage = astra text `e72d03ef…` | stage = astra `a8caefa8…` | `win` |
| 3 | tree1c `e5b6265e…` (1854 lines, pe at **:1233**; the win tree's copy) | stage = astra `a8caefa8…` (callee present) | `win` |
| 4 | tree1c `e5b6265e…` | s5 layer `90c23ad7…` = `dev/pointer_forms/sonnet/s5/tools/build.lm2` (the win stage's actual build.lm2; **no `exe_pe_offset`**) | `win` |

Command shape (run 1 shown; runs 2-4 identical except the named source(s), the env prefix and the output
dir — full literal argvs are reproducible from §1's file list):

```
cd /opt/apps/LMX/build2/opus-lw/stage-linux-s5-15/src
/opt/apps/LMX/build2/opus-lw/stage-linux-s5-15/opus-linux-s5-15-feh01/l2trans.exe 0 entry 0 -- \
  --library --machine tool_main --header /tmp/d110-gate-zero/run1/lmxtool_methods.h.lm1 \
  <33 tool files of §1> <src>/l2src/convert.lm2 <src>/l2src/primitive.lm2 \
  /tmp/d110-gate-zero/run1/lmxtool_methods.lm1
```

### Run 1 — TRUE route, line frontend, no target override: **PASS**

stdout: `l2_eternal_driver: 42 checks, 0 roots` — stderr empty — outputs written:
`lmxtool_methods.lm1` 2 972 974 bytes, `lmxtool_methods.h.lm1` 861 bytes. The pe construct at :1246
translated. (Output hashes differ from the stage record's `2571b670…`/`fe23336c…` by design: the unit
identifier hashes the unit path (K27) and these outputs carry `/tmp/…` paths.)

### Run 2 — same + `L2_OS_TARGET=win`: **REFUSES, but not on the pe construct**

```
FAIL [exit] the launch's exit code is the expected one: R0's exit letter, or its success
l2_eternal_driver: exit 1, expected 0
l2_eternal_driver: 1 failed of 42
l2trans error: /opt/apps/LMX/build2/opus-lw/stage-linux-s5-15/tools/lmxtool_methods.lm2:100:99: assignment value has incompatible type
l2trans detail: atom=stage
```

Line 100 is the **K27b win body** (astra-only text, laid by the astra overlay that Windows never receives;
entered HEAD in c0ab5d5a6, 5 Dec):

```
97:        fn: os_env_set_stage (const: (char@: stage)) int
98:            if: stage = 0
99:                return: 0
100:            return: (cast: (int) (c.SetEnvironmentVariableW(os_native("L2_STAGE_ROOT"), os_native(stage)) != 0))
```

`os_native`'s contract (tools/os_native_path.lm2:8 win, :22 default) takes `char@: s` — **non-const**;
binding the `const` local `stage` into an L2-level call refuses. The default body (`c.setenv(…, stage, 1)`,
:592) binds into a C call only, so the same text passes with the default target (run 1). Column 99 = the
atom `stage` inside the second `os_native(…)` (verified by `cut -c95-110` on the line). This refusal is at
:100 — **before** :1246, so run 2 says nothing about the pe construct under the win target; run 3 answers
that.

### Run 3 — win-tree root text (:1233) + callee present + `L2_OS_TARGET=win`: **PASS**

stdout: `l2_eternal_driver: 42 checks, 0 roots` — stderr empty. The pe construct at **:1233** (the exact
win-tree copy, `e5b6265e…`) translated under the win target once `exe_pe_offset` is in the unit. This
directly answers gate-zero item 2: **the construct does not refuse with `L2_OS_TARGET=win`** on the
line-generation frontend.

### Run 4 — the win tree's own composition (:1233 root + s5-layer build.lm2 without the callee) + `L2_OS_TARGET=win`: **REFUSES — the win build's refusal, verbatim**

```
FAIL [exit] the launch's exit code is the expected one: R0's exit letter, or its success
l2_eternal_driver: exit 1, expected 0
l2_eternal_driver: 1 failed of 42
l2trans error: /mnt/c/Nyasha_Planet/LMX/dev/leaf_writer/opus/l1/tree1c/tools/lmxtool_methods.lm2:1233:9: a reference where a number is asked
l2trans detail: atom=pe 0
```

Identical to the real win build's `lmxtool-methods.L2.log:1-2`
(`…\stage-win-s5-15\tools\lmxtool_methods.lm2:1233:9: a reference where a number is asked` /
`atom=pe 0`) — same line:column, same refusal text, same detail — reproduced on the LINE-generation
frontend with no target differences involved. Runs 3 vs 4 isolate the single cause: the presence of
`exe_pe_offset` in the unit.

## 3. Why the earlier reproductions refused while the true route passes

- The **real win-s5-15 build** (its refusal:
  `build2/opus-lw/stage-win-s5-15/opus-win-s5-15-tool01/lmxtool-methods.L2.log:1-2`:
  `…/tools/lmxtool_methods.lm2:1233:9: a reference where a number is asked` / `atom=pe 0`) translated the
  win stage's unit: root = tree1c's copy (`e5b6265e…`, pe at :1233) **and `tools/build.lm2` =
  `dev/pointer_forms/sonnet/s5/tools/build.lm2`** (`90c23ad7…`, the s5 overlay layer wins the stage by
  overlay order; it has **zero** occurrences of `exe_pe_offset` — so does tree1c's own `be87a7e2…`, and so
  does every win-reachable layer; the definition exists at HEAD **only** in
  `dev/linux_bootstrap/sonnet/astra_port/tools/build.lm2` (:674) and `selfbuild/tools/build.lm2` — the
  astra overlay is linux-only by `dev/leaf_writer/opus/l1/start_pf_s5.sh:61-63`).
  With the callee missing from the unit, `exe_pe_offset(img, len[0])` does not resolve to a method; the
  assignment's value side is a reference and the frontend refuses at the destination atom `pe`
  (`:1233:9`, col 9 = the first letter of `pe`). It is the same class of composition gap the census itself
  records as its item 3 (`file_copy_executable` / stale replay.lm2) — not a frontend-generation gap.
- The **census's c.5 controls** («refused identically by the newest str11 frontend, also in the faithful
  route») ran against the **win stage's files** — the same stale build.lm2 — so they inherited the same
  missing-callee composition. The d110-census-receipt.md §d item 1 classification («genuine, build-route
  blocker … also refused by the newest (linux-str11) frontend») should be corrected to a composition
  blocker like its item 3.
- The earlier **single-file / per-file sweeps** (census §c.1, §c.3) used `--check-only` with partial part
  closures; the census already marks them artifacts (os-block fns register only when the file is the
  root). No new information about the pe construct comes from them.

## 4. What L2_OS_TARGET=win changes for THIS unit (the route difference)

It selects the `win:` bodies of the two os: blocks in the unit (`lmxtool_methods.lm2` :11-:841,
`os_native_path.lm2` :7-:21) — nothing else; the pe construct and `exe_pe_offset` are outside any os:
block and translate under both targets (runs 1 and 3). On the true (astra) text the win target stops at
the K27b const binding (:100:99). In the win tree's actual text (:1233 tree1c copy) there is no
`os_env_set_stage` at all, so the win target reaches the pe construct — where the tree's missing
`exe_pe_offset` refuses it (run 4). After both are fixed, no other const-into-`os_native` site exists in
the unit (all other call sites pass non-const locals or literals: :44, :45, :114, :115, :134, :136, :138,
:142, :256, :373).

## 5. Run artifacts

`/tmp/d110-gate-zero/run{1,2,3,4}/` — `stdout.txt`, `stderr.txt`, and for the passing runs the `.lm1` /
`.h.lm1` outputs. This receipt: `dev/pointer_forms/helper/p2911/d110-gate-zero.md`.
