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

The first Windows point (coder, 5 Dec): the r2 products recorded LITERALLY (the comparison
classes per tools/seed_tool.py: an .exe carries the link timestamp). The r2/r3 fixed-point pair
is NOT built now (do not build for every trivial thing) -- a pair later, if needed. The L1 texts
are NOT host-independent: the os-blocks select at translation per target, so an L1 comparison
with linux-s5-17 modulo identifiers is NOT an acceptance criterion (informational only).
The practical acceptance of r2: selftests 20/0, the parser suite 556/nine, p0_same, the D-96
fixture on the hosted route (eternal-runs / Says hello); the Windows wide set -- separate,
after the build.
## The ready launch (if step 1 passes its command)

    FE0_OVERRIDE=C:/Nyasha_Planet/LMX/build2/seed-build/seed-b929b387027f/opus-seed-feh01/l2trans.exe \
      LW_SKIP_PARTS=1 bash dev/leaf_writer/opus/l1/start_pf_s5.sh win-s5-15-r2

(the third form; the unified tree = HEAD; T1/RT0/base = s3-01 per the fingerprint's target).
The step-1 command (the sub-question):

    cd <stage-win-s5-15>/src (the s3-01 base headers beside) — or scratch:
    <seed-b929b387027f feh01>/l2trans.exe 0 entry 0 -- --library --machine tool_main \
      --header out.h.lm1 <the 33 tool files from the str11 record> \
      l2src/convert.lm2 l2src/primitive.lm2 out.lm1   (cwd with the s3-01 headers)
