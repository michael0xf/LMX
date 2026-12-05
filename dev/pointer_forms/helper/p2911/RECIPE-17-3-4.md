# RECIPE 17.3 / 17.4 (Linux fingerprint refresh; fixed point), with the 17.6/17.5 brief

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**. Read-only recipe task: nothing was
executed, edited or built; the WSL checks were `ls`/`cat`/`cmp`/`sha256sum` reads only. Machine facts verified on WSL
(`/opt/apps/LMX`, `git log -1` = `72f887cf2`):

- `stage-linux-s5-12` is complete: `start 00:10:20 … LW-BUILT 00:28:12` (`build2/opus-lw/linux-s5-12-build.out`),
  per-phase minutes 0.9 / 3.5 / 8.8 / 4.0 / 0.6; selftests `SUITE 20 rows, 0 failures`
  (`linux-s5-12-selftests.out`); `rt01` and `rt02` `driver.c` byte-equal, `driver.o` = `3e5435a0bfde8d1c923a…`
  in both, `driver-observe.o` = `e5218bcd2aaba5e993c8…`, `feh01 l2trans.exe` = `a4c639b6…`, `graph02` =
  `329a36cc…` (`lw_build.sh:132-140` prints these lines; they are in the build.out).
- `build2/opus-lw/tree-src-linux-s5-12/` exists (NEW-FILES.txt, inputs.sha256, src, tests, tools); its
  `inputs.sha256` is byte-identical to the stage's (both sha `2093d3a5dda44c48…`, 1942 rows).
- `build2/opus-s3/stage-s3-01` and `build2/opus-s2/stage-s2k04` do NOT exist on WSL (verified; the probe stage
  `build2/linux-probe/p3/stage` is gone too).
- Current `seed/linux/MANIFEST.tsv`: 349 rows = base 260 + c 5 + headers 84; `base/HELD.txt` 165 rows; no
  `rt0/`, no `PRODUCTS.tsv` (as designed, `seed/README.md:41-48`).
- The previous linux seed build took 1 min 31 s (`seed-build/seed-linux-07ca67a80e5d`: logs 12:37:21 → DONE
  12:38:52); gcc = `/usr/bin/gcc` (Ubuntu 11.4.0).

## (а) The exact refresh command(s) on WSL

### What exists at HEAD `72f887cf2` — and why neither branch runs as-is

The build order says `bash tools/seed_refresh.sh LABEL` (`to_fable2_fast_build.md:79` and `:265`). On WSL that
wraps `seed_tool.py refresh` (`tools/seed_refresh.sh:16-18`); `LMX_SEED_TARGET` is not even needed — TARGET
auto-detects `linux` from `uname` (`tools/build_from_seed.sh:30-38`) and `SEED` becomes `seed/linux`
(`tools/seed_tool.py:29-31`). But `refresh` is the **win-shape** branch and needs **three** stages
(`seed_tool.py:143-148`): the accepted stage (default `build2/opus-lw/stage-<label>`, `:144`), the base stage
(default `build2/opus-s3/stage-s3-01`, `:145`, `BASE_LABEL` `:62`) and the RT0 stage (default
`build2/opus-s2/stage-s2k04`, `:65-66`, `:146`). The last two do not exist on WSL → `SEED-REFRESH-REFUSED`
(`:147-148`). The flags cannot rescue it:

- `--base-stage build2/seed-build/seed-linux-07ca67a80e5d/base-stage` (the fingerprint's assembled base-stage)
  is refused: `refresh` digest-checks **every** input of the base stage before its held/skip branches
  (`:194-197`), and the assembled base-stage lacks the overlay-held files by construction — `assemble_base`
  copies held files only when git also holds them unchanged (`seed_tool.py:303-311`); verified absent:
  `base-stage/src/l2src/lmx_graph.lm2`, `…/lmx_graph_run.lm2`.
- `--rt0-stage` has no possible value on WSL: `refresh` reads `<rt0-stage>/opus-s2k04-rt02/driver.c`
  (`:171`, label pinned at `:66`) — nothing on WSL has that layout. And an `rt0/` in the linux seed would be
  wrong in principle: the linux seed's RT0 is its own runtime (`seed/README.md:41-43`;
  `build_from_seed.sh:73-75` — `HAVE_RT0` only if `seed/linux/rt0/` exists), and a win-generation runtime
  against the target's headers is exactly the mismatch the linux seed exists to avoid
  (`seed/README.md:43-48`; commit `e2bdb0bef`).

`refresh-probe` is the branch shaped for the linux target (no `rt0/`, no `PRODUCTS.tsv`, the stage itself is the
base-stage material — `seed_tool.py:354-363`, `seed/README.md:41-48`; the recorded invocation of 4 Dec,
`e2bdb0bef`: `LMX_SEED_TARGET=linux refresh-probe build2/linux-probe/p3/stage 02 astra-port-p3`). But its pick
names are the **probe** names `opus-lnx-feh<suffix>`, `opus-lnx-rt<suffix>`, `opus-lnx-tool<suffix>`
(`seed_tool.py:367-369`; made by `dev/linux_bootstrap/sonnet/lnx_phase_again.sh:22-29`), while the full build
names `opus-linux-s5-12-feh01/-rt01/-tool01` (`lw_build.sh:105,119,131-139`) → `SEED-REFRESH-REFUSED: missing`
(`:371-374`). The old probe stage no longer exists on WSL, so there is nothing to re-run it against.

### The exact commands

**Route A — works at HEAD, no code change.** A view of the accepted stage under the probe naming (symlinks in
`build2/`, which the tool itself never writes; `seed_tool.py:14` — «`refresh` rewrites seed/ and only seed/»):

```bash
cd /opt/apps/LMX && git pull --ff-only
git status --short seed            # must be empty: the refresh rewrites seed/linux wholesale
V=build2/opus-lw/view-linux-s5-12; mkdir -p "$V"; cd "$V"
for n in headers src tests tools inputs.sha256 inputs.list; do ln -s ../stage-linux-s5-12/$n .; done
ln -s ../stage-linux-s5-12/opus-linux-s5-12-feh01  opus-lnx-feh01
ln -s ../stage-linux-s5-12/opus-linux-s5-12-rt01   opus-lnx-rt01
ln -s ../stage-linux-s5-12/opus-linux-s5-12-tool01 opus-lnx-tool01
cd /opt/apps/LMX
LMX_SEED_TARGET=linux python3 -I -B tools/seed_tool.py refresh-probe build2/opus-lw/view-linux-s5-12 01 linux-s5-12
LMX_SEED_TARGET=linux python3 -I -B tools/seed_tool.py verify
```

Step authorities: `refresh-probe` refuses only on `TARGET=win` (`:364-365`); it reads the five C files from the
pick (`:367-375`), the transitive quoted-`#include` closure against `stage/headers` (`:376-378`, closure walk
`:127-140`), `inputs.sha256` at the stage root (`:385`), `inputs.list` (`:416`), `src/**` + `headers/**`
extras (`:404-414`); HELD comes from `overlay_held(tracked_files(), EXTRA_OVERLAY_ROOTS['linux'])` (`:383`),
the extra root `dev/linux_bootstrap/sonnet/astra_port` (`:35-37`), the same overlay `start_pf_s5.sh` lays on
Linux (`start_pf_s5.sh:63`). Stored files must match the stage's `inputs.sha256` (`:399-400`) — they do, the
stage was verified at build time (`lw_build.sh:90`; `verify stage exit 0` in `linux-s5-12-build.out`); held
files are deliberately not digest-checked (`:389-391`, `e2bdb0bef`). The MANIFEST `source` column resolves the
symlinks to the real stage paths (`rel_to_root`, `:86-90`), so provenance stays clean.

**Route B — the proper one, a small extension decided by coder** (recorded, not done here): let
`refresh-probe` take the full-build naming — pick `opus-<label>-feh01/…` from the LABEL argument instead of
`opus-lnx-<suffix>` (`seed_tool.py:367-369`). Then the whole recipe is one line:

```bash
LMX_SEED_TARGET=linux python3 -I -B tools/seed_tool.py refresh-probe build2/opus-lw/stage-linux-s5-12 01 linux-s5-12
```

(argument order stage, suffix, label — `seed_tool.py:447-450`; `tools/seed_refresh.sh:5,13-14` remains the
win-route wrapper and gains nothing for linux).

### Which parts come from the fingerprint's base-stage if the base stage did not change

**None.** The refresh never reads a seed build's `base-stage`; the target's base always comes from the stage
given on the command line (`seed_tool.py:385` `inputs = base_rows(stage)`; docstring `:358-363` — «The stage
itself is also the material of the target's own base stage»). What carries over when the inputs are unchanged
is only the *result set*: `base/` stores exactly the input files that git does not hold unchanged and the
overlay does not hold (`:388-402`), so with an identical `inputs.sha256` the stored byte set equals today's
`seed/linux/base/` (260 rows) and only MANIFEST's `source`/`label` columns move (`astra-port-p3`/`02` →
`linux-s5-12`/`01`). Today the inputs HAVE moved (1942 rows, new digests, strings-1 and the whole line since
the probe), so the refresh re-derives `base/` from `stage-linux-s5-12`. The fingerprint's assembled
`base-stage` is only a **consumer** of `seed/linux` (`assemble_base`, `seed_tool.py:289-327`): after the
refresh the manifest hash changes, so the next `build_from_seed.sh` makes a NEW folder
`build2/seed-build/seed-linux-<new12hex>` (`build_from_seed.sh:48`; the old folder is reused only while its
`DONE` holds the same hash, `:54-57`).

### Where it writes

`/opt/apps/LMX/seed/linux/` only: `SEED = seed/<target>` (`seed_tool.py:29-31`); it first removes
`c/`, `headers/`, `rt0/`, `base/` there (`:422-424` — `rt0/` does not exist in `seed/linux`), then writes the
plan and `MANIFEST.tsv` (`:425-432`); «Nothing under build2/ is written, moved or deleted by this file»
(docstring `:14`).

## (б) What changes in seed/linux per the script's logic

| target | content | authority |
| --- | --- | --- |
| `c/` | 5 generated C files: `l2trans.c`, `backend.c`, `l2_libc.c` (feh01), `driver.c` (rt01), `lmxtool.c` (tool01) | `seed_tool.py:367-375` |
| `headers/` | the transitive quoted-`#include` closure of those five against `stage/headers` (84 rows today; moves with the generation) | `:376-378`, `:127-140` |
| `base/` | `inputs.sha256` as-is (`:403`), `inputs.list` only if it differs from the derived list (`:416-419`), stored inputs = not held by the overlay and not unchanged in git (`:388-402`), generated extras `src/**/*.h.lm1` + `headers/*` (not `lmx_unit_*`, not inputs) (`:404-414`), `EXTRAS.sha256` (`:415`), `HELD.txt` re-counted (`:420-421`; 165 rows today) | `:379-421` |
| `MANIFEST.tsv` | rewritten whole; columns path / sha256 / bytes / source / label | `:426-432` |

Deleted first: `c/`, `headers/`, `rt0/`, `base/` (`:422-424`). Not touched: `seed/README.md`, the win seed
(`seed/base`, `seed/c`, `seed/headers`) — verify even skips the other target's folder (`:276-277`).

**PRODUCTS.tsv: does not appear.** The probe branch writes none by design — «no RT0 stage and no products on
another target» (`:379`), `seed/README.md:41-43` — so `compare` no-ops (`:330-334`). `PRODUCTS.tsv` is written
only by the `refresh` branch (`:179-188`), which is the win shape and unusable here. If coder extends the linux
refresh to accepted products, the rows would be the PRODUCTS list of `seed_tool.py:50-58` taken from
`stage-linux-s5-12`: feh01 `l2_libc.o`, `l2trans.o`, `l1trans.exe`, `l2trans.exe`, `launch.txt`; rt02
`driver.o`, `driver-observe.o`; **no rt0 row** (no s2k04 pairing on this target). One caveat to decide then:
`pe_normalized` is a no-op for non-PE bytes (`:73-83`), so on ELF the compare would demand *exact* equality of
the executables — no link-time tolerance exists for ELF in the tool today. Until that decision, the byte check
is the explicit pair list of (г).

## (в) The commit route

**The route: commit in the WSL clone, push, then `git pull --ff-only` on Windows.**

```bash
# WSL, /opt/apps/LMX, after verify and the (г) check build:
git status --short seed                      # only seed/linux/* changed
git add seed
git -c user.name=helper commit -m "[helper] the linux fingerprint refreshed from the accepted linux-s5-12 ..."
git push
# Windows checkout:
git pull --ff-only
```

Authorities: the refresh writes only `seed/` (`seed_tool.py:14`); `seed/linux` is tracked in git and the WSL
clone is a full checkout holding it; the rule «the C snapshot is in git, nothing else from build2/» is
`seed/README.md:3-5` and `AGENT_RULES.md` (#build2-and-seed); the build order itself puts «коммит `seed/`»
right after refresh + check (`to_fable2_fast_build.md:265-266`); commits carry the executor name
(commit-signing rule); the author reads the main checkout after pushes with ff-only pulls. Transferring the
directory to Windows would carry the same bytes and would not literally put `build2/` content into git — but
it is not the route: it desynchronizes the two checkouts (bytes produced from the WSL tree would be committed
on top of the Windows tree's state, which currently holds unrelated uncommitted dev changes) and breaks the
one-producer order — the acceptance producer since 4 Dec is the WSL clone (`to_fable2_fast_build.md:240-260`).

## (г) The verification build of the fingerprint

```bash
cd /opt/apps/LMX && bash tools/build_from_seed.sh --label linux-s5-12-check
```

- TARGET auto-detects `linux` → `SD=seed/linux` (`build_from_seed.sh:30-38`, `:40`; POSIX flags `:42`); refuses
  without `MANIFEST.tsv` (`:44`) and first **verifies the seed against its MANIFEST** (`:47`, `seed_tool.py:260-286`).
- Output `build2/seed-build/linux-s5-12-check` (`:48-50`); an existing folder without `DONE` is refused, never
  deleted (`:58`); a folder whose `DONE` holds the current manifest hash is reused (`:54-57`).
- **Lock: yes** — it takes the common `machine.lock.d` unless `LMX_SEED_LOCK_HELD=1` (`:64-70`, path `:64`);
  exit 4 when another producer holds it. Run it when the acceptance runs are finished.
- **Time: about 1.5 minutes** on WSL — measured 1 min 31 s on the previous linux seed build (12:37:21 →
  12:38:52), matching `WSL-BUILD.md:19` and `:33` («about 1.5 min»; the win seed's ~4 min is
  `seed/README.md:52`). Steps: nine gcc runs + two links (`:96-114`), base assembly (`:116`), compare
  (`:117`), `seed.env` + `DONE` (`:119-128`).
- **What it compares:** `seed_tool.py compare` reads the seed's `PRODUCTS.tsv` (`:330-335`). The linux seed has
  none at HEAD → it prints «no PRODUCTS.tsv for the linux seed: nothing accepted to compare with»
  (`:332-334`), records that in `products-compare.txt`, exit 0 — **the tool compares nothing for linux today**.
  The byte check against the accepted stage is therefore an explicit pair list — exactly the list a
  PRODUCTS.tsv would carry (`seed_tool.py:50-58`):

| stage-linux-s5-12 | linux-s5-12-check | expected |
| --- | --- | --- |
| `opus-linux-s5-12-feh01/l2_libc.o` | `opus-seed-feh01/l2_libc.o` | EQUAL |
| `opus-linux-s5-12-feh01/l2trans.o` | `opus-seed-feh01/l2trans.o` | EQUAL |
| `opus-linux-s5-12-feh01/l1trans.exe` | `opus-seed-feh01/l1trans.exe` | EQUAL |
| `opus-linux-s5-12-feh01/l2trans.exe` | `opus-seed-feh01/l2trans.exe` | EQUAL |
| `opus-linux-s5-12-feh01/launch.txt` | `opus-seed-feh01/launch.txt` | EQUAL (fixed text «0 entry 0 --», `build_from_seed.sh:112`) |
| `opus-linux-s5-12-rt02/driver.o` | `opus-seed-rt02/driver.o` | EQUAL |
| `opus-linux-s5-12-rt02/driver-observe.o` | `opus-seed-rt02/driver-observe.o` | EQUAL |

  All seven byte-equal: same C, same `/usr/bin/gcc`, same flags (the recipe's POSIX line is Astra's,
  `WSL-BUILD.md:71`; it matches the seed script's `-O2 -fstrict-aliasing` / `-O2 -fno-strict-aliasing` +
  HOSTED lines, `build_from_seed.sh:100-109`; the addendum measured byte-identical runtime objects on Linux,
  `WSL-BUILD.md:72`; the win seed demonstrates the same equality, `seed/README.md:62-64`). The two executables
  are ELF — no PE link-time stamp, `pe_normalized` returns the bytes unchanged (`seed_tool.py:73-83`) — so
  byte equality is expected, with no normalization excuse. Any DIFFERS stops the acceptance: the fingerprint
  would not reproduce the accepted build.
- Premise already verified on the accepted stage: rt01 = rt02 (`driver.c` byte-equal; `driver.o` both
  `3e5435a0bfde8d1c923a…`), so the refresh's own rt01≠rt02 guard (`:160-162`, win branch) never fires here.

## 17.4 — the fixed point

Coder's draft: `lw_build.sh linux-s5-12-g2 build2/opus-lw/tree-src-linux-s5-12 linux-s5-12`.

- **Tree path exists** on WSL: `/opt/apps/LMX/build2/opus-lw/tree-src-linux-s5-12` — it is the tree
  `start_pf_s5.sh` laid for linux-s5-12 (`TREE=$O/tree-src-$L`, `start_pf_s5.sh:23`, overlay `:86-87`), and its
  `inputs.sha256` is byte-identical to the accepted stage's.
- **REF mode confirmed**: the third argument is `REF` (`lw_build.sh:18`); with REF, lw_build sets
  `FE0=$R/build2/opus-lw/stage-$REF/opus-$REF-feh01/l2trans.exe` (`:58-60`) — the accepted build's frontend —
  and asks `quick_s5.py` for the plan (`:96-103`); `start_pf_s5.sh` passes a reference the same way
  (`:100-103`). BASE / T1 / RT0 / B are missing on WSL and fall back to the seed build (`:78-82`, seed_load
  `:67-76`, `build_from_seed.sh` via `LW_SEED_ENV`/`--env` `:71-72`) — which is why **17.3 strictly precedes
  17.4**: «базовая стадия и её заголовки должны быть поколения линии к моменту второй сборки»
  (`to_fable2_fast_build.md:265-267`).
- **Recorded divergence in the draft (rule, expected, observed).** The g2 tree is *identical* to the
  reference's, so `quick_s5.py` computes zero changed producer inputs (`production`, `quick_s5.py:97-101`) →
  `full = ∅` (`:150-158`) → plan `quick reuse reuse reuse` (`:209`), and `lw_build.sh` **copies** the
  reference's products into the fresh stage (`checked_copy`, `:186-192`) and exits `LW-QUICK-BUILT`
  (`:114-129`). The build order says exactly this is **not** a second generation: «Короткая сборка,
  переиспользующая производителей своей базы (`plan: quick reuse reuse reuse`), вторым поколением не является»
  (`to_fable2_fast_build.md:270-271`). As written, the draft reproduces nothing. The full-chain variant that
  makes G2 a real second generation is the no-reference call with the accepted frontend forced as FE0 (full
  mode, `lw_build.sh:95`; FE0 from `LW_FE0`, `:33`; the override variable shown at `start_pf_s5.sh:97`):

  ```bash
  cd /opt/apps/LMX
  LW_FE0=$PWD/build2/opus-lw/stage-linux-s5-12/opus-linux-s5-12-feh01/l2trans.exe \
    bash dev/leaf_writer/opus/l1/lw_build.sh linux-s5-12-g2 build2/opus-lw/tree-src-linux-s5-12
  ```

  This rebuilds all five phases with the accepted FE0 (build-self `:104-105`, rt01 `:131`, feh01 `:133`,
  rt02 `:135` with the rt01-equality check `:136-138`, graph `:139`). Decision between the draft and this
  variant belongs to coder; the byte comparison below is meaningful only for the variant that rebuilds.
- **Time and lock:** ≈ 18 minutes (linux-s5-12 measured 00:10:20 → 00:28:12; per-phase 0.9 / 3.5 / 8.8 / 4.0 /
  0.6 min); takes `machine.lock.d` (`lw_build.sh:43-45`); the seed build inside runs with
  `LMX_SEED_LOCK_HELD=1` (`:72`) and reuses the 17.3-check folder when its `DONE` hash matches.
- **Byte-comparison list** (candidates read from what the stages hold; the generated `.c`/`.lm1` texts are NOT
  candidates — they carry the stage-path identifiers `L2S<16 hex>` that differ between stage paths and do not
  reach the objects, `WSL-BUILD.md:72-74`). Pairs `stage-linux-s5-12` ↔ `stage-linux-s5-12-g2`:

  - feh01: `l2trans.o`, `l2_libc.o`, `l1trans.exe`, `l2trans.exe`, `launch.txt`
  - tool01: `lmxtool.o`, `lmxtool-tool.exe` (the tool — `to_fable2_fast_build.md:269`)
  - rt01 and rt02: `driver.o`, `driver-observe.o` in each; within G2, rt02 must equal rt01 (`lw_build.sh:136-138`)
  - graph02: `graph_trans-prod.exe` (the product list of `quick_s5.py:159-164` is the same inventory)

  Twelve pairs; on ELF there is no link-time tolerance (`seed_tool.py:73-83` is a no-op for non-PE), so all
  twelve must be byte-equal for the fixed point to hold.
- **Comparison script sketch** (by the `manifest_diff.py` pattern — two fixed name lists, per-pair verdict,
  non-zero exit on any difference; `manifest_diff.py` itself diffs two stages' `inputs.sha256` by name,
  `manifest_diff.py:14-21,44-57` — here the manifests are equal by construction, the products are the subject):

  ```bash
  #!/bin/bash
  # fixed_point_cmp.sh STAGE_A STAGE_B  (helper, Request CODER-HELPER-CORPUS-MIGRATION-20261204-13)
  set -u; A=$1; B=$2; L=linux-s5-12; rc=0
  pairs=(
    "opus-$L-feh01/l2trans.o                opus-$L-g2-feh01/l2trans.o"
    "opus-$L-feh01/l2_libc.o                opus-$L-g2-feh01/l2_libc.o"
    "opus-$L-feh01/l1trans.exe              opus-$L-g2-feh01/l1trans.exe"
    "opus-$L-feh01/l2trans.exe              opus-$L-g2-feh01/l2trans.exe"
    "opus-$L-feh01/launch.txt               opus-$L-g2-feh01/launch.txt"
    "opus-$L-tool01/lmxtool.o               opus-$L-g2-tool01/lmxtool.o"
    "opus-$L-tool01/lmxtool-tool.exe        opus-$L-g2-tool01/lmxtool-tool.exe"
    "opus-$L-rt01/driver.o                  opus-$L-g2-rt01/driver.o"
    "opus-$L-rt01/driver-observe.o          opus-$L-g2-rt01/driver-observe.o"
    "opus-$L-rt02/driver.o                  opus-$L-g2-rt02/driver.o"
    "opus-$L-rt02/driver-observe.o          opus-$L-g2-rt02/driver-observe.o"
    "opus-$L-graph02/graph_trans-prod.exe   opus-$L-g2-graph02/graph_trans-prod.exe"
  )
  for line in "${pairs[@]}"; do set -- $line
    if cmp -s "$A/$1" "$B/$2"; then echo "EQUAL    $2"
    else echo "DIFFERS  $2  $(sha256sum "$A/$1" | cut -c1-12) vs $(sha256sum "$B/$2" | cut -c1-12)"; rc=1; fi
  done
  exit $rc
  ```

## 17.6 / 17.5 brief — what full_acceptance.sh composes

`full_acceptance.sh` (the «один вход» of the coder's queue items 17.2–17.6) would, on WSL in one pass: pull
`--ff-only` and pin HEAD; run the full build of that HEAD through `start_pf_s5.sh` without a reference and with
the fingerprint's frontend as FE0 (the K18 rule — `FE0_OVERRIDE=… LW_SKIP_PARTS=1`, `wsl_s5_full.sh:14-17`),
covering the five stages and the kernel self-tests (SUITE 20 rows); run the wide set apart through
`wsl_wide_run.sh` (the four parts and their counts, replacing the LW_SKIP_PARTS placeholder,
`wsl_wide_run.sh:2-13`); run the nine control sets, the parser suite (exactly the nine known refusals),
`p0_same` against the previous full build by name, and bounds on the stage's Graph — today
`run_controls_all.sh` is still Windows-rooted (`R=C:/Nyasha_Planet/LMX`, `run_controls_all.sh:10`), so the WSL
composition keeps the helper's per-set recipes until that root is made portable; then the fingerprint refresh
(17.3: `refresh-probe` of the new stage into `seed/linux` + `verify`) with its check build
(`build_from_seed.sh --label LABEL-check`, ~1.5 min, `machine.lock.d`) and the `seed/` commit (в); then the
fixed point (17.4) with its twelve-pair byte comparison; and it closes with the witness
`steps/witnesses/<step>-<date>/README.md` of hashes and receipts and the accepted-build line in
`steps/current.md` — the authoritative order is `to_fable2_fast_build.md:262-282` (build → controls → refresh
→ fixed point → witness, the refresh strictly before the fixed point, `:265-267`); 17.5 is the witness-and-record
half of the same item (the README, `steps/current.md`, and the D-decisions the runs open or close).

# 17.5 AMENDMENT (coder, 5 Dec 2026, after the first real run): the seed COMMIT goes by TRANSFER to the
# Windows machine, not by push from the clone (no credential helper on WSL -- the push hangs): the hung push is
# killed, the commit is carried as a bundle (`git bundle create seed-commit.bundle main`), on Windows
# `git fetch seed-commit.bundle main` + `git cherry-pick -n FETCH_HEAD` + `tools/check_docs.py` + `git commit`.
# Also: tools/check_docs.py in the WSL clone does not run (it reads the author's source snapshot via a
# Windows-machine path -- "Source changed"); the docs check runs on Windows after the pull.
# First real run (linux-s5-14): refresh 303 files, PRODUCTS.tsv 7 rows; check build -- all seven products EQUAL
# byte-for-byte (ELF included); base 1942 inputs, 290 left to the overlay; the commit on Windows = 48b04d00a.

# 17.5 AMENDMENT 2 (coder, 5 Dec 2026, 08:05): the transfer by bundle above is CANCELLED by the author's rule of that
# day (verbatim): «всегда все постоянно синхронизируйте -- на все делайте pull commit push! ветка только main». The WSL
# clone pushes itself now: its credential helper is the credential manager of the Windows host
# (`/mnt/c/Git/mingw64/bin/git-credential-manager-core.exe`; `git push --dry-run` reached GitHub). The seed commit is
# made and pushed in the clone and pulled on Windows like every other change. Last use of the bundle: the seed of
# linux-str11 (707f9e932 in the clone, 2a4491cc5 on Windows). The docs check does not run in the clone yet (the tool
# reads the author's source snapshot by a Windows path) -- it runs on Windows after the pull until the tool is made
# host-independent.
