# D-110 frontend sweep — every on-disk feh01 generation against the HEAD sources of stage-win-s5-15

Sweep worker (helper), 5 Dec 2026. Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.
Companion of `d110-census-receipt.md` (section 1) and `d110-gate-zero.md` (the composition
verdict). Receipts: `d110-frontend-sweep.tsv` (fleet + corrected-route rows) and
`d110-frontend-sweep-probe.tsv` (the construct probe). Every row is backed by a kept log:
`/home/mtk/batsweep/<sha8>/<unit>.log` (`<sha8>` = the first 8 hex of the frontend's
`l2trans.exe` sha256; `gens.tsv` in /home/mtk/batsweep maps sha16 -> stage label -> exe path ->
exe mtime; `inventory.tsv` holds the full 262-directory census with duplicates).

## Question (coder, D-110 step 2)

Test EVERY Windows-usable frontend generation on disk, in the FAITHFUL build route (not
--check-only), against the HEAD sources of `stage-win-s5-15` — to find one that translates the
machine units ENTIRELY (it would become the FE0 of a direct win-s5-15 build, no R1/R2 needed).

## Universe

262 `*-feh01` directories hold a `l2trans` binary: 23 WSL-tree stages
(`/opt/apps/LMX/build2/opus-lw/stage-*`), 180 Windows-tree stages (`build2/opus-lw/stage-*`),
45 codex-chain generations (`build2/codex_fix250generationchain01/...`), 14 seed frontends
(`build2/seed-build/*/opus-seed-feh01`); 8 directories hold no binary (NOBIN). Deduplicating by
the exe sha256 leaves **157 unique generations** (17 ELF + 140 Windows PE). ELF binaries run on
Linux; PE binaries run on Windows through WSL interop — both hosts exercised. The hashes the
coder named are exe sha256 prefixes: 1cb0db0c = stage-linux-str11; 6ace9408 = stage-linux-s5-15
(= stage-linux-s5-15-g2, one generation; also the frontend the running linux-s5-16/s5-17 builds
carry); cc9c827e = stage-coder-ptrfix01 (= stage-seed-d1-20261204, one generation); ca1a9f21 =
stage-s5-pointer-formal-abi-v2-20261204-051134; ca583e18 = stage-s5-held-nested-call-20261204-044131;
a0ca6d1d = stage-seed-c1-20261204; 6a09994d = seed-build/seed-b929b387027f (the win attempts' FE0,
the 2 December generation). Dates below are exe mtimes (UTC).

## Route (faithful)

`<fe> 0 entry 0 -- --library --machine <every export of the module's names array> [--header
<scratch>/<unit>.h.lm1] <root and parts> <stage>/src/l2src/convert.lm2 <stage>/src/l2src/primitive.lm2
<scratch>/<unit>.lm1`, cwd = the stage's `src`. Name arrays and the 33-file tools grouping come
from the win stage's own `tools/build.lm2` (bld_machine_module_parts :1093, bld_self :4454 —
extracted verbatim into `/home/mtk/batsweep/machines/`). Units (12): lmx_graph (174 names),
lmx_graph_run (121), p0_parser (31), l2_graph_build (2), l2_graph_emit (4, no --header),
l2_graph_tool (2), lmx_walk_values (202), l1_backend_text (74), l1_backend_state_helpers (52),
l1_backend_emit (53), lmxtool_methods (tool_main + the 33-file program closure), lmx_fixed (the
same closure with the stage's stale `tools/build.lm2` / `tools/replay.lm2` replaced by the
selfbuild carriers that define `exe_pe_offset` :672 and `file_copy_executable` :59 — the two
composition gaps gate-zero proved; the root text stays the stage's HEAD copy). The `--machine`
list is the build's own full argv, not only the first export. Outputs and headers went to
scratch (`/home/mtk/batsweep/<sha8>/out`, `C:/Users/mtkra/AppData/Local/Temp/d110sweep/<sha8>`);
the stage kept zero writes (checked before and after; see hygiene).

Tiers: FULL (every named generation + redone era rows): all 12 units regardless of refusals.
FAST (all others): ten l2src units then lmx_fixed, stopping at the first non-PASS (a REMAINING
row marks the skip). Every FAST job that passes everything also gets the faithful tools row.

## The two route corrections the sweep had to make (both proven by bisection)

1. **The tools row's composition gap** (gate-zero): the stage's `tools/build.lm2` (laid from the
   s5 overlay, `90c23ad7…`) defines no `exe_pe_offset`, so the faithful tools row refuses at
   `lmxtool_methods.lm2:1233:9` (atom=pe) for EVERY generation that reaches it — recorded as
   such. `lmx_fixed` closes it (selfbuild `bbdf8c7c…` build.lm2 + `438d13d1…` replay.lm2).
2. **The kernel rows' stale predef headers**: exe 66df41d9 (the s5-14 generation, byte-equal to
   seed-linux-028106ae1162) translated the byte-identical `lmx_graph.lm2` / `lmx_graph_run.lm2`
   with the identical 174/121-name argv in the accepted str11 build's kernel phases
   (`opus-linux-str11-rt01/record.txt:241`, logs `42 checks, 0 roots`) yet refused them from the
   win stage's cwd. Bisection (`/home/mtk/batsweep/bisect/`): PASS with cwd = str11's `src` (with
   either tree's sources), REFUSED with cwd = the win stage's `src` — the two trees' `src/l2src`
   `.lm2` are byte-identical, but the win stage ships 2-December-era **predef headers**
   (`l2src/*.h.lm1`, `l1src/p0.h.lm1` — read CWD-relative, strace-proven) that its failed build
   never regenerated; the frontend admits the kernel units against stale prototypes and refuses
   (`lmx_graph:591:9 unknown method`, `lmx_graph_run:3055:1` / `l2_graph_build:1022:1` «a machine
   function reads a name of its unit: it has no unit» — the latter regardless of
   `L2_STAGE_ROOT`). The `rows_corrected.tsv` rows re-run the three refused kernel units with
   cwd = the str11 stage's `src` (the fully-built same-generation tree; mirrored to the Windows
   side for the PE frontends), sources still the win stage's HEAD files.

## Results (the short form)

- **No generation translates the win-s5-15 tree AS IT SHIPS** — every faithful run stops on a
  tree-composition refusal (the tools row at :1233:9 for every frontend; the kernel rows at
  :591/:3055/:1022 under the stage's stale predef headers). This is the direct answer to the
  FE0 question: the blocker is the TREE (exactly gate-zero's verdict), not any frontend.
- **Against a prepared tree (fresh predef headers + the two selfbuild carriers), every
  generation from 2 Dec onward that was fully tested translates everything.** The
  composition-closed tools unit (`lmx_fixed`) **passes on all 14 fully-tested generations** (6 ELF + 8 win) —
  the 2-Dec seed (6a09994d, 45 s), the 3-Dec sol-expression generations (95bce964, ae1d4f06,
  c6dfec53, 102-108 s), all four named 4-Dec PE generations (cc9c827e, ca583e18, ca1a9f21,
  a0ca6d1d, 102-119 s), and every 5-Dec ELF (s5-14 family, str10, str11, s5-15, 65-107 s).
  The corrected-route kernel rows pass 41 of 42 (the one exception: held-nested-call ca583e18,
  lmx_graph_run — exit rc 1 after 28 s with a GENUINELY EMPTY log (0 bytes, corrected-lmx_graph_run.log; the TSV row rc=1 secs=28; the README earlier misread it as rc=28) — one reproducible silent frontend failure to note).
  The generations between 3 Dec 23:15 and 4 Dec 04:41 were tested only by the probe (their
  fleet runs stopped at the poisoned kernel rows before reaching the tools rows) — their
  faithful tools row remains untested; their probe rows pass.
- **Generation classes in the fleet** (157 generations): ~106 November/early-December gens
  refuse at `p0_parser` or `lmx_graph` admission (December-era source forms); the 2-Dec seed
  (6a09994d), the 3-Dec sol-expression generations and every 4-5 Dec generation pass 9 of 12
  fleet rows, stopping only on the three route artifacts and the faithful tools composition
  row; under the corrected route the same generations pass the kernel units (see above).

## The construct question (coder: which commit added expression-in-index support)

None — **no commit ever needed to add it**. The minimal probe (`/home/mtk/batsweep/probe.lm2`,
a self-contained mirror of lmxtool_methods.lm2:1199-1236: a `size_t` local assigned from a
`size_t`-returning method, then `img[pe + 8U] := (cast: (char) (img[pe + 8U] + 1))` and the
`+88U` twin) translates on **every generation tested** — see
`d110-frontend-sweep-probe.tsv`: PASS on the 2-Dec seed (6a09994d), the 3-Dec sol-expression
generations, every 4-Dec and 5-Dec generation, ELF and PE, and the November-era a2a. The census's
«genuine blocker #1» and the kernel rows join gate-zero's composition class. (Informational: the
index-kind admission machinery dates to the L1.1 era, commits bcfbe90cd / 8b3d702c1, and codex
6d4ad9384 touched it; the construct's SOURCES entry was 3f4d3b265, 2 Dec, selfbuild; d95defc53,
5 Dec, carried it into the win tree.)

## Hygiene

No stage file was written by the sweep: `find stage-win-s5-15 -newermt` is empty before and
after; the corrected runs only read `/opt/.../stage-linux-str11/src`. All outputs, headers and
logs live in `/home/mtk/batsweep/` and `C:/Users/mtkra/AppData/Local/Temp/d110sweep/`. The
scratch mirror of the fully-built tree (`d110sweep/win_union_src`) is a copy of str11's `src`
on the Windows side for PE interop cwd. No commits, no machine lock, at most two translations
concurrently (two brief bisection/probe runs excepted). The shared pipeline (linux-s5-16,
linux-s5-17 builds) ran concurrently on the machine; no build step was touched.

## Receipt layout

- `d110-frontend-sweep.tsv` — fleet rows (`tier` = FULL/FAST) + corrected-route rows
  (`tier` = corrected). Columns: frontend, generation (sha16), tier-or-route, host, unit, rc,
  secs, result, detail (first refusal, first two l2trans lines). Deduplicated: the last run of a
  (frontend, route, unit) supersedes; stale REMAINING markers of redone frontends dropped.
- `d110-frontend-sweep-probe.tsv` — the probe verdict per generation (last run wins).
- `/home/mtk/batsweep/` — per-generation logs (`<sha8>/<unit>.log`), `gens.tsv`, `inventory.tsv`,
  `inventory_dupes.tsv` (97 collapsed duplicates), `machines/` (the extracted name arrays and the
  tools part list), `bisect/` (the bisection logs and traces), `probe/`.
