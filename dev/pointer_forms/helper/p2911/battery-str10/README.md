# battery-str10 — items 1–7 on the linux-str10 stage (WSL)

helper, 5 Dec 2026. Request ID: **CODER-HELPER-CORPUS-MIGRATION-20261204-13**.
Light single runs by DIRECT calls only — no machine.lock.d, no builds, no
commits, no wide set (the lead's wide run held the lock throughout). Work dir
`/home/mtk/bat10/`; receipts here per item.

Stage binaries (sha256, first 16 hex):

| stage | file | sha256 |
| --- | --- | --- |
| str10 graph | `stage-linux-str10/opus-linux-str10-graph02/graph_trans-prod.exe` | `b505f71c4a503bdd…` |
| str10 tool | `stage-linux-str10/opus-linux-str10-tool01/lmxtool-tool.exe` | `21f47811182bc6e1…` |
| str10 fe | `stage-linux-str10/opus-linux-str10-feh01/l2trans.exe` | `ee5aa45de740d8fd…` |
| str10 l1trans | `opus-linux-str10-feh01/l1trans.exe` | `8e0f1ffc46e02950…` (same binary as str09's) |
| str10 rt | `opus-linux-str10-rt02/driver.o` | `57410db17a484505…` |
| s5-14 graph | `stage-linux-s5-14/opus-linux-s5-14-graph02/graph_trans-prod.exe` | `f66f5e455c3a00ea…` |
| s5-14 l1trans | `opus-linux-s5-14-feh01/l1trans.exe` | `6ae2c7df988e8668…` |
| s5-14 rt | `opus-linux-s5-14-rt02/driver.o` | `3e5435a0bfde8d1c…` |

gcc 11.4.0 (Ubuntu 2022.04), WSL2 kernel 6.18. The l2_libc.o is
byte-identical across both stages (`6d3ac83bde54ad23…`). Corpus: a copy of
`str08-battery/repo` at `/home/mtk/bat10/repo`, synced first with the four
UPDATED files of the Windows worktree corpus (entry 145 + the three
`parts_constructs.parts-*.out`; `item1/repo-sync-before.txt`) — the suite,
the matrix and p0_same all ran against the UPDATED corpus.

## Per item — one line each; the details in the item files

1. **parser-suite** (`item1/`): 556 cases, **13 failed** = the nine known
   refusals (byte-identical) + the FOUR block rows whose records the corpus
   update does NOT carry (`quotes_block_n3/n4/n80`, `string_mark_block` —
   still red pending their own record migration, exactly as on str09).
   The FOUR updated rows all MATCH their updated expectations byte-for-byte
   (entry 145 `blank_08a…` + `parts_constructs` ×3 = the committed fenced
   atoms and MIX 10/25). No run tree diverges from any UPDATED expectation —
   the critical stop rule is NOT triggered. Counting note (flagged): the
   task said «the six block rows now MATCH», but the corpus update carries
   four rows, and exactly four match; the six-files set's other rows were
   never part of this update. str10 vs s5-14 answers by name: 8 block rows
   differ (+2 path artifacts of this battery's repo copy, `cmp.diff.txt`);
   str10 vs str09: all 556 case stdout/stderr blobs BYTE-EQUAL after path
   normalization — the run route is unchanged.
2. **delivery matrix** (`item2/matrix.tsv`): **EQUAL 21, DIFF 0** — same as
   str09; П2 holds on all three block fixtures, in-file offsets per file.
3. **p0_same s5-14 → str10** (`item3/p0_same.log`): **SAME 1461,
   DIFFERENT 18** — the same totals and the same six files × 3 legs as the
   str09 comparison; every exit pair `0 0`.
4. **emitted route (D-106)** (`item4/`): for all ten multi-line sources ×
   both routes **parse error 19 is GONE** — p.lm1 AND p.c exist, gcc compiles
   and links, all 20 route runs complete (the only refusal left is the
   images' R0 door, the known route property). Word rows carry the atoms
   with `\n` escapes and TRUE lengths (n3 30U — the rule's number; n4 35U;
   reduction 30U; …), the C literal decodes byte-equal to the p.lm1 row and
   to str09's emitted atom. 20/20 rows `len-ok`, `lm1==c`.
5. **D-107** (`item5/`): (a) `str2_zero_byte`: the word row is now
   `lmx_graph_word(l2_g, "\"\"\"a\000b\"\"\"", 9U)` — **`\000` in the
   literal, TRUE length, gcc accepts** (str09: `"\"\"\"a", 4U`
   strlen-truncated). DELTA FLAGGED: the task expected «the TRUE length
   (5)»; the observed true atom length is **9** (the atom as written); no
   byte count of this program is 5. (b) NEW `str3c_bytes_raw.lmx` (raw SOH
   0x01 and ESC 0x1b in the body): interp clean rc 0 **len_raw 5**; the
   atom row 11U carries bytes 1 and 27 **RAW through p.lm1 and p.c** (hex
   verified); **gcc accepts the raw control bytes** with no diagnostic
   (only the routine unused-parameter warnings); the forced image runs
   CLEAN (exit 0) and prints `len_raw 5`.
6. **controls table** (`item6/summary.tsv`): the Z3 op map repeats
   identically — the nine clean interp lengths **1/2/1/5/5/4/3/3/0 rc 0**
   (len_raw, single_series, fence4, other_kind, backslash_raw, quoted_len),
   the element read answers **11**, comparisons/place-length/[]char answer
   **3**, all as on str09. All 21 controls now emit, compile and link on
   BOTH image routes (no parse error 19 anywhere). Native images stop R0
   (21/21); the FORCED images of the six clean controls run clean and print
   the real decoded lengths — **including D-96's fence4: `n=5` (value
   `hello`) observed on a compiled route for the first time in these
   batteries** (flagged; str09's receipts had no route that reached it).
7. **nine `entry_puts_triple_*`** (`item7/`): one graph-check per fixture,
   three routes, 27 runs. Identical to str09: all nine build on interp
   (`run answered 3`); all nine emit their single-line atoms on the native
   route except `entry_puts_triple_fence4` (native `emit answered 5` — the
   `return: 0` shape; its forced route emits 13U and the image stops R0);
   the emitted atom rows are byte-identical to str09's (lead 8U, lead_sq
   8U, seven/seven_sq 15U, triple/single 12U, runs 17U, long 106U). The
   s5-14 half of the fence4 pair is linked, not redone
   (`battery-str09/item6/logs/entry_puts_triple_fence4/s514/`).

## The divergences / flags AS-IS (the whole battery)

1. The suite's red set is 13, not 9: the four not-yet-migrated block rows
   (`quotes_block_n3/n4/n80`, `string_mark_block`) keep their str09 red;
   the corpus update itself (four rows) is fully green and byte-verified
   (item 1). The task's «six block rows» does not match the update's four
   rows — recorded, not fitted.
2. `str2_zero_byte`: the emitted word now carries `\000` and the TRUE
   length **9U**; the task's expected «TRUE length (5)» does not correspond
   to any byte count of the probe (atom 9, value 3) — recorded AS-IS
   (item 5a).
3. quotes_block_n3's VALUE side: the task's «the VALUE 21 bytes» — the
   emitted C literal carries the ATOM (30 bytes, verified byte-equal), the
   value decode is kernel-side; s5-14's body-only emit was 22U, and no
   route in this battery prints a 21-byte value for n3 (its fixture has no
   Observed frame). Recorded as the task's own verification demand
   fulfilled (C literal == atom bytes), the 21 noted as not produced by any
   route here (item 4).
4. NEW route observations, flagged for the author: the forced-image route
   executes the clean controls' kernel ops and prints the decoded values
   (fence4 `n=5` — D-96's number — among them), while the interp route and
   the native images refuse them at their doors (items 5b/6).

Nothing else moved: the nine refusals, the Z3 op map, the delivery matrix
21/0, p0_same 1461/18, the triple-series atoms — all identical to str09.
