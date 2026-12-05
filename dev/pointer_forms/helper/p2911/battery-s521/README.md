# battery-s521 — items 1–5 on the linux-s5-21 stage (WSL)

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**.
Light single runs by DIRECT calls only — no machine.lock.d, no builds, no
commits, no wide set. Work dir `/home/mtk/bats521/`; receipts here per item
(text only), runner scripts in `scripts/`; raw logs (case dirs, row dumps,
program logs) stay in `/home/mtk/bats521/` and are referenced. Reference
stage: `stage-linux-s5-17`.

Stage: `/opt/apps/LMX/build2/opus-lw/stage-linux-s5-21` (subnames
`opus-linux-s5-21-*`), the author's package of 5 Dec applied (`required`
asks an explicit actual of the current call). sha256 of the set used:

| stage | file | sha256 |
| --- | --- | --- |
| s5-21 graph | `stage-linux-s5-21/opus-linux-s5-21-graph02/graph_trans-prod.exe` | `01cf066a607b6fe2…` |
| s5-21 tool | `opus-linux-s5-21-tool01/lmxtool-tool.exe` | `b2edc47c9b71f0c0…` |
| s5-21 frontend | `opus-linux-s5-21-feh01/l2trans.exe` | `a1cd2bad81b60c86…` |
| s5-17 graph (item 2 reference) | `stage-linux-s5-17/opus-linux-s5-17-graph02/graph_trans-prod.exe` | `ef79a15c896af331…` |

Corpus: a `cp -a` of `bats517/repo` first — the byte-verify against the
current worktree then FAILED (`dynamic_binding/` had moved: 2 files added,
4 changed), so `tests/parser/current` was REPLACED from the worktree and
verified: **byte-identical, 858 files** — both verifies are receipts here
(`repo-sync-before.txt`, `repo-sync-after.txt`). gcc 11.4.0, WSL2. The
s5-21 build itself ran
with the wide parts skipped (`chain-linux-s5-21-parts.out`: «parts skipped
(LW_SKIP_PARTS)»), so items 3–5 are the first runs of these rows on this
stage.

## Per item — one line each; the details in the item READMEs

1. **parser-suite** (`item1/`): `PARSER-SUITE 556 cases, 9 failed` — exactly
   the nine known Linux refusals (the six t236/prefix at entries 247, 259,
   260, 286, 289, 294 + the three `resume_escaped_crlf` legs at 488, 504,
   505). AGREE.
2. **p0_same** (`item2/`): s5-21 vs s5-17 over the whole corpus —
   **`SAME 1479, DIFFERENT 0`** — ALL SAME (493 files × 3 legs); the two
   graph producers are different binaries (`01cf066a…` vs `ef79a15c…`) and
   P0 still answers word for word the same. AGREE.
3. **the ten package-changed graph tests** (`item3/`, wide-row route =
   `rows_set.py` graph-check on the stage's own fixtures and binaries, the
   a4-wide pins): **2 AGREE, 8 DIVERGE** — every call that omits an actual
   now refuses at the call (answer 5, or 3 for the structural `Data\Code()`
   launch) where the stage's `.expected` files still expect the old reading
   (autofill/default/connected acceptance, refusal 3 for no-place-anywhere,
   seen 12345678, seen 9). The triples in `item3/README.md`.
4. **frame_read control** (`item4/`, the set of 5 Dec, EXPECTED.tsv as the
   package wrote it): **35 of 107 as expected** — all 35 `*_ready_frame`
   rows answer `exit 42`; ALL 72 `*_novalue_frame` / `*_novalue_admitted_frame`
   rows answer **`run 4`** (a refusal) where the package's EXPECTED.tsv
   expects `exit 42` (`#uninit-zero-payload` / Fable 7.6 admission).
5. **required_actual** (`item5/`): proposed runner = the direct graph run per
   observation (`run UNIT 1 ENTRY`) + the Observed dump; interp mode (no
   builds, so native/forced were not run). **6 of 16 match their pending
   expectation, 10 diverge — but ALL 16 answer refusal 5 with
   `Observed\entered` 0**, including the positive cases with explicit
   actuals and the required-free `ordinary_lexical_retained`: the entry
   launch itself refuses on this stage (diagnostic probes in
   `item5/probes/`; the same probe refuses 5 on s5-17 too).

## The divergences / flags AS-IS (the whole battery)

- Item 3: 8 rows diverge (triples in `item3/README.md`).
- Item 4: 72 rows differ (`run 4` vs `exit 42`).
- Item 5: 10 of 16 diverge; in addition ALL 16 sit under one launch-level
  refusal (5, entered 0) — the per-case mechanisms were never reached.
  Items marked "as expected" in `item5/summary.tsv` match only
  outcome+entered, not the mechanism the pending note describes.

Nothing was written into the stage; the item 5 runner lives only in
`scripts/` and `/home/mtk/bats521/scripts/`.
