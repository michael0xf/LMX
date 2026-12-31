# K4 corpus migration — prepared (helper, 4 December 2026, Request CODER-HELPER-CORPUS-MIGRATION-20261204-13)

Side copies: `dev/pointer_forms/helper/p2911/migration-k4/selfbuild/tests/graph/` — 37 programs.
Patch: `migration-k4/migration-k4.patch` — 37 files with hunks vs HEAD `de971b4a8`, git-style.
NOT applied to the working tree: the v3 place-spec patch is pending coder's commit; this patch
touches only `selfbuild/tests/graph/` (disjoint from v3) and applies cleanly after it.

## What is in the patch

- **35 description anchors** — one `# Migration (K4, coder 4 Dec 2026): …` line inserted after
  the leading description block; the old description lines are kept (the Проведение rule).
  Classes per the K4 table and WIDE-38-REVIEW: выбор цели 17 (отказ 3, :1583/:1598/:1588),
  раскрытие актуала 4 (отказ допуска 4, :1599/:1601/:1588), форма печати 11 (values unchanged,
  print regenerated), whole_empty (refusals 5/4 at `zero\data` lines, :628/:1206/:1587,
  removed-builtins), construction_shape_controls (:1579/:1587/:1601, #colon-declares),
  declaration_site_overlap (answer 2, plan 29.11 step 1).
- **2 rewrites**:
  - `declared_model_missing.lm3` — rewritten into coder's verbatim form
    `@FactModel: held @FactValue`; the anchor quotes book :774 and :1588 (п. 5).
  - `declsel_b10direct.lm3` — the fncall line becomes `call(@(Self\code))` (parent(Self\code) = Self,
    migration note :1310, C14 :1634); the fncall description lines are replaced by the migration
    anchor; the author's quoted question (lines 1–2) is kept. **FLAG**: no `call(@…)` form exists
    anywhere in the corpus yet — the exact spelling is confirmed on the candidate build's row
    (translate or refuse) before acceptance.

## What waits for the candidate build (linux-s5-05)

- The `.expected` regeneration for the 11 печать programs and the refusal verdicts of the
  refusing classes — coder's Проведение line puts the expectation updates on the build.
- The declsel_g01 print (success by :1599; old refusal expectation held the removed W/E rule).

## Acceptance

Coder, per the K4 table (LMX_blog/q/coder-self-answers-20261204.md:90–99). The description
anchors quote the same file:line bases as the table.
