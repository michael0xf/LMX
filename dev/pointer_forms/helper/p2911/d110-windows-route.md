# D-110: the real Windows build route — where the fresh predef headers come from

helper, 5 Dec 2026 — a note, no code. Request ID CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## The problem stated

In a real win-s5-15-r2 run the tool T1 = the win fingerprint's seed tool — a 2-Dec-generation
translation. Its `decls_write_all` prints the 2-Dec texts of the 49 hand-written headers into
the stage, and the kernel units (HEAD) predef them and READ the newer contents (the group
fields, ctor codes 6–9 — the census measured the kernel refusals against exactly these stale
headers). The kernel FE0 (any generation) then translates against stale declarations. Where do
the FRESH predef headers come from before the kernel lines?

## The answer: route (a) — the HEAD tool first, entirely with existing steps

The chain of start_pf_s5.sh / lw_build.sh already runs the phases in the order that solves
this, PROVIDED the tools unit translates against the stale headers:

1. T1 (the 2-Dec seed tool) translates the TOOLS unit (the 33 tool files + convert/primitive;
   bld_self). The tools unit's predef needs = its OWN tool headers + p0.h — the sweep's fleet
   rows show the tools row PASSING for the 2-Dec and 4-Dec generations on the prepared tree;
   the open sub-question is only whether it also passes against the STALE 49 (the sweep's
   prepared tree had fresh headers available). ONE COMMAND decides:
   the tools-unit translation with the win seed's FE0 (6a09994d, PE via WSL interop) with the
   base-stage (s3-01) headers — the stale 49 — in the cwd. If it passes, route (a) is clear.
2. The stage's tool01 = the HEAD tool — ITS `decls_write_all` prints the FRESH 49 into the
   stage (the same mechanism that on Linux writes the stage headers «the runtime phase after»).
3. build-self (the HEAD tool + FE0) and the runtime phases translate the kernel against the
   FRESH headers. No new code: every step is lw_build.sh's existing phases; the unification
   commit already delivered the unified tree (the ten carriers + the current predef headers).

The one NEW-code candidate — only if step 1 REFUSES: the tools unit gains a predef of a
kernel header whose 2-Dec text lacks something it reads. Then the minimal fix = the missing
declaration goes into the 2-Dec text via... no — that edits the frozen seed. The honest
fallback = route (b) (the win fingerprint refresh by cross-translation, L2_OS_TARGET=win —
NEW CODE: the cross-translation driver script; the translator machinery exists per
cross_target_probe.sh). State it as the fallback, do not build it before step 1 fails.

## What to compare after the first Windows line build

No Windows fixed point exists, so the first acceptance = CREATE the pair: win-s5-15-r2 and
win-s5-15-r3 (the same unified tree, two stage directories, FE0 = r2's frontend for r3) —
`fixed_point_cmp.sh` TWELVE EQUAL = the first Windows fixed point. Additionally against Linux:
the L1 texts of the kernel units (the .lm1 in the stage src) compared with linux-s5-17's modulo
the path identifiers (c_modulo_cmp.sh) — the L1 level is host-independent by construction; the
C level differs (the os-blocks) and is NOT compared across hosts. Plus the usual: selftests
20/0, the parser suite 556/nine, the wide 665 vs linux-s5-17 (the verdicts are host-independent
— the runs go through the same interpreter machinery... the wide runs on WSL against the win
stage's Graph? NO — the win Graph is a PE: the wide runs through WSL interop or stays a Windows
side run; the practical acceptance = the selftests + the suites on Windows + the fixed-point
pair).

## The ready launch (if step 1 passes its command)

    FE0_OVERRIDE=C:/Nyasha_Planet/LMX/build2/seed-build/seed-b929b387027f/opus-seed-feh01/l2trans.exe \
      LW_SKIP_PARTS=1 bash dev/leaf_writer/opus/l1/start_pf_s5.sh win-s5-15-r2

(the third form; the unified tree = HEAD; T1/RT0/base = s3-01 per the fingerprint's target).
The step-1 command (the sub-question):

    cd <stage-win-s5-15>/src (the s3-01 base headers beside) — or scratch:
    <seed-b929b387027f feh01>/l2trans.exe 0 entry 0 -- --library --machine tool_main \
      --header out.h.lm1 <the 33 tool files from the str11 record> \
      l2src/convert.lm2 l2src/primitive.lm2 out.lm1   (cwd with the s3-01 headers)
