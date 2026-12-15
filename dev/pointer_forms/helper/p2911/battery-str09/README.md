# battery-str09 — items 1–6 on the linux-str09 stage (WSL)

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**.
Light single runs by DIRECT calls only — no machine.lock.d (the g3 fixed point and
its wide run held the lock throughout), no builds, no commits. Work dir
`/home/mtk/bat9/`; receipts here per item.

Stage binaries (sha256 of the producer/tool/frontend at run time):

| stage | file | sha256 |
| --- | --- | --- |
| str09 graph | `stage-linux-str09/opus-linux-str09-graph02/graph_trans-prod.exe` | `37dc1b5f352a…` |
| str09 tool | `stage-linux-str09/opus-linux-str09-tool01/lmxtool-tool.exe` | `394325e83617…` |
| str09 fe | `stage-linux-str09/opus-linux-str09-feh01/l2trans.exe` | `a5af482ae8bd…` |
| s5-14 graph | `stage-linux-s5-14/opus-linux-s5-14-graph02/graph_trans-prod.exe` | `f66f5e455c3a…` |
| s5-14 tool | `stage-linux-s5-14/opus-linux-s5-14-tool01/lmxtool-tool.exe` | `1d98e52e6b03…` |
| s5-14 fe | `stage-linux-s5-14/opus-linux-s5-14-feh01/l2trans.exe` | `66df41d9ef38…` |

Corpus: the `str08-battery/repo` snapshot, with `expectations.json` and
`quotes_field_and_nested.lmx` re-synced from `/mnt/c/.../tests/parser/current/`
first — both were ALREADY byte-identical (the s5-14 acceptance had synced the
same source; `item1/resync-expectations.before.diff` is empty). The str09 build
completed mid-battery (02:40–~03:00; graph02 appeared after build-rt02); every
run above used the finished stage. rt01 = rt02 driver.o both `108136b3ed4c…`.

## Per item — one line each; the details in the item files

1. **parser-suite** (`item1/`): 556 cases, 17 failed = the nine known refusals +
   the EIGHT red rows of the block-text move, six files (`quotes_block_n3/n4/n80`,
   `string_mark_block`, `blank_08a_blank_inside_block_text`, `parts_constructs`
   ×3 rows). The by-name byte comparison against the s5-14 answers
   (`cmp.cases.tsv`, `cmp.diff.txt`): 556/556 orders agree; exactly 8 case
   rows differ in any byte, and ALL of them are rows whose source holds a `=`
   block text — the atom now carries the fences (S1/S2) and the block MIX
   numbers move 6→10 and 21→25 (S3, exactly the plan's derived numbers). Every
   quoted tree is byte-identical to s5-14. The moved set is WIDER than the
   brief's four rows by exactly two files (`blank_08a`, `parts_constructs` ×3
   rows) — both hold block text in their pinned dumps; the move is the same
   fence-in-atom rule, not a new behavior. These eight rows are red pending
   the record migration (records pin only after the run, per the project rule).
2. **p0 F nodes delivery matrix** (`item2/matrix.tsv`): the three block
   fixtures; whole parse vs every delivery (chunk, offsets:3,4,<mid-file>,
   each:offsets, bytes, each:bytes, lines) plus the A4 `check parts` build.
   **EQUAL 21, DIFF 0** — `readings N equal N` on every delivery; the whole
   parse equals every delivery on all three fixtures (П2 holds). Method note:
   battery-str07's fixed `offsets:3,4,80` lies OUTSIDE the 45/50-byte n3/n4
   files (the tool refuses those offsets); the matrix uses in-file offsets per
   file (`matrix_nodes.py`), n80 keeps 3,4,428.
3. **p0_same s5-14 → str09** (`item3/p0_same.log`): **SAME 1461, DIFFERENT 18**
   (comparison total 1479 = 493 files × 3 legs, the same total as the s5-14
   acceptance). The 18 DIFFERENT rows are exactly six files × three legs:
   `quotes_block_n3/n4/n80`, `string_mark_block`, `blank_08a_blank_inside_block_text`,
   `parts_constructs` — the same six files item 1 moved. Every exit pair is
   `0 0` (both graphs accept; the trees differ by the fenced atoms). No quoted
   or non-block file differs on any leg.
4. **emitted C of the block fixtures** (`item4/`): the emitted L1 value rows
   (`lmx_graph_word(l2_g, …)`) are **NOT byte-equal**, exactly as the atom rule
   predicts — s5-14 emits the body only (n3 `"line one\n==\n====\n====="` 22U,
   n4 25U, n80 253U), str09 emits the WHOLE literal with fences (n3
   `"===\nline one\n==\n====\n=====\n==="` 30U, n4 35U, n80 415U; forced
   identical). The builder stores the atom as written (S7); the kernel decodes
   the value at run (S10). **The emitted C (`p.c`) does not exist on EITHER
   stage**: the L1-text printer (`l2_graph_emit.lm2`, not in the strings-2
   delta) writes the value bytes raw, so `l1trans` refuses `parse error 19:
   unescaped newline in string literal` on both stages for every multi-line
   block value — the route reached a multi-line value for the first time in
   this battery. The fences never reach a compiled value because no compiled
   value exists on either stage for these fixtures; the same refusal caps
   item 5's block probes. Details: `value-comparison.tsv` (+ `.hex.txt`),
   `logs/`, `item4/README.md`.
5. **the twelve S14 controls + the coder additions** (`item5/`): probes in
   `strings2-cases/str2_*` (17 + 2 contrast/length extras), three routes each on
   the str09 stage. **The decoded value `hello` (D-96) is NOT observed on any
   route available here** — the routes refuse these program shapes identically
   for the PLAIN literal control (`entry_puts_hello` through the same
   invocation: interp `run answered 3`, native `R0 was stopped: its turn
   failed`), so the refusals are route properties (the interpreted root's C
   door, D-81 territory), not strings-2 answers; a kernel-only root program
   (`length` probe, `route-controls/kernel-only-root/`) runs clean (42 checks,
   0 roots), pinpointing the door as the blocker. The strings-specific
   observations that DID land: (a) the multi-line block values refuse the emit
   at l1trans error 19 on both routes (item 4); (b) the emitted word rows carry
   the atoms with fences and correct lengths (`summary.tsv` last column);
   (c) `str2_unterminated` refuses at build `4 at 1:8: unterminated python-like
   string literal` — `build answered 2` in all three routes, as pinned;
   (d) `str2_name_contract` (O4) refuses at `build answered 2` with no
   diagnostic text — recorded AS-IS; (e) **the fence4 fixture's native
   `graph: emit answered 5` is its `return: 0` shape, NOT the strings** —
   demonstrated by the pair `route-controls/fence4_{plain,valued}_return*`
   (identical program, plain `return` emits+compiles, `return: 0` answers 5)
   and by s5-14 answering the same 5 on the same fixture (`item6/logs/*/s514`).
   D-96 stays open pending a route that reaches the print (the Windows harness
   pass).
6. **the nine `entry_puts_triple_*`** (`item6/`): pwsh is NOT available on WSL,
   so the harness rows were NOT run; the direct-tool equivalents are recorded
   (one `graph-check` per fixture, three routes, 27 runs; logs in `item6/logs/`).
   All nine BUILD on the interp route (`run answered 3` = built and ran to the
   route's door answer, the same answer the plain control gives) and all nine
   EMIT their single-line values; the emitted word rows carry the whole atoms
   as written (lead `'''"x'''` 8U, lead_sq `"""'x"""` 8U, seven/seven_sq 15U —
   `item6/logs/*/native_p.lm1`). **The NEW harness rows** for the four
   rewritten fixtures (the working tree's rows are stale — they still say
   `'"hello`, `"'hello`, `"""x`, `'''x` while the fixtures now decode to
   `"x`, `'x`, `x`, `x` per the one series rule):
   - `entry_puts_triple_lead.lm2` → `Says = @('"x')` (value `'"x`, N=3 single quotes)
   - `entry_puts_triple_lead_sq.lm2` → `Says = @("'x")` (value `'x`, N=3 double quotes)
   - `entry_puts_triple_seven.lm2` → `Says = @('x')` (N=7 both sides)
   - `entry_puts_triple_seven_sq.lm2` → `Says = @('x')` (N=7 both sides)
   All four keep `Expect = 'eternal-runs'; Exit = 0; Entry = 7; Args = @('0')`
   only after the Windows harness pass records their real behavior — the rows
   need that pass; this battery supplies the observed values, not the pins.
   `entry_puts_triple_fence4` (the D-96 fixture): native `graph: emit answered 5`
   on str09 AND s5-14 — the `return: 0` shape (item 5 finding (e)), not strings.

## The divergences AS-IS (the whole battery)

1. The moved parser-suite set is seven red rows, not four — `blank_08a` and
   `parts_constructs` (×3) move by the same fence-in-atom rule (item 1).
2. The emitted L1 word rows carry the fences (the atom), and the L1-text
   printer's raw newline breaks `l1trans` (error 19) for EVERY multi-line
   value on BOTH stages — no emitted C exists for the block fixtures on
   either stage (item 4). This also caps the block half of item 5.
3. The decoded values are not observable on the three routes this battery can
   reach: the interpreted root refuses the C door (the plain control refuses
   identically), and the emitted images' driver refuses the same shapes; the
   only clean interp run is a kernel-only program with no print (item 5).
4. The fence4 fixture's `emit answered 5` is the root `return: 0` shape —
   identical on s5-14; D-96's emit half was a shape misattribution (item 5/6).

Nothing else moved: 548 of 556 suite cases byte-identical, 1461/1479 p0_same
rows identical, 21/21 delivery-matrix rows equal.
