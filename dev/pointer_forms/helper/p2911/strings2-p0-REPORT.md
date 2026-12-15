# strings-2, the P0 stage: the implementation report

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13. Date: 4 Dec 2026. Executor: helper.
File: `dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2` (the active copy). Diff receipt:
`dev/pointer_forms/helper/p2911/strings2-cases/p0_parser.strings2-p0.diff` (130 lines, four hunks).

## S1. The fence scan's event fill — done

`lm_p0_fence_scan_run`, the matched `LM_P0_FENCE_BLOCK_STRING` branch.

- `p0_parser.lm2:2081` `event\text := (source + scan\line_start)` (was `source + scan\content_start`).
- `p0_parser.lm2:2082` `event\text_length := ((scan\scan_start + scan\fence_count) - scan\line_start)`
  (was `scan\content_end - scan\content_start`). At the matched branch `scan_start` is the closer
  line's first byte and the matcher requires exactly `fence_count` equals signs there, so the length
  names the opener's first `=` through the closer's last `=` — the whole literal. Per П1 the opener
  line is skipped whole, so its trailing spaces/tabs and its newline stand inside the atom; the
  closer's trailing spaces/tabs stay outside (layout).
- Comment `:2072–2077` states the rule at the site.
- `scan\content_start`/`content_end` are still written (`:2039–2040`, `:2083` analogues) but now have
  NO reader in the file (verified by grep: the only reader was the old event fill). Left in place as
  the body-span scratch of the scan record — dropping them is the coder's small cleanup (plan S3
  leaves it open).

## S2. The two node routes — one line changed, streaming route verified verbatim

- Streaming node `p0_parser.lm2:5950` `p0_node\span\length := event\text_length` — UNCHANGED; with S1
  it names the atom length (tight). `span\offset := event\offset` `:5949` stays the opener's first
  byte. Atom data/length take `event\text`/`event\text_length` verbatim (`:5945–5946`).
- Field-loop node — the П2 change, `p0_parser.lm2:4385`:
  `p0_node\span\length := block_event\text_length` (was `(next_offset - i)`, which included the break
  after the closer). The node takes `block_event\text`/`text_length` verbatim (`:4376–4377`), so
  `span\length` now equals `as\atom\length` in BOTH routes — one route, one rule. Comment `:4381–4384`.
  `span\offset := (offset + i)` `:4384`-area stays the opener's first byte (`i` is the fence line
  start). `i := next_offset` `:4403` still advances past the whole block — untouched.
- Consumer check (plan O3): no parser reader depends on the block atom's `span\length`. The lazy-text
  registration uses `as\atom\length` (now equal to `span\length` in both routes); `:7329` reads a
  FRAME node's span, not an atom's; `:2276` is segments. The L1 emitter reads `span\offset` only (S6's
  business, not this stage).
- Third consumer of the BLOCK_STRING event, recorded: the disabled-block scanner
  (`LM_P0_DISABLED_SUB_FENCE`, `p0_parser.lm2:6223/:6230`) also fills the event through the same
  `lm_p0_fence_scan_run` and stores it verbatim into the DISABLED node (`:5959–5966` area, its own
  `event\text_length` span). With S1 its stored atom becomes the whole literal too — the same one
  rule, no code change needed; noted for the coder's review.

## S3. The MIX mark windows + the body-span helper — done

- Location note: `dev/pointer_forms/sonnet/src/l2src/p0_text.lm2` does NOT exist — that path is the
  sandbox layout (`dev/l2src_sandbox/p0_text.lm2`); the active copy is the single merged
  `p0_parser.lm2`, where the text algorithms live (they run through the machine ABI, `c.`-prefixed).
  The helper therefore sits in the active copy beside the mark scan it serves.
- New helper `p0_parser.lm2:2737–2789` `sub: lm_p0_block_atom_body_span (const: (char@: data);
  size_t: byte_count; size_t@: body_start; size_t@: body_end)`: leading run of `=` (that is N, the
  3-bound checked defensively), skip the spaces/tabs after the run (П1 — they are inside the atom),
  skip the fence line's break (`c.lm_p0_line_break_width_at`) → `body_start`; trailing run of `=`
  backward (must equal the opener's run), step back over the break before it (LF, or CR LF as two
  bytes) → `body_end`; a body with no byte (`===` LF `===`, including the shared-break case) answers
  the empty span; bytes that name no block literal answer the empty span too. Computed from the atom
  bytes alone — no `LmP0StreamEvent` record change, no `p0.h.lm1` change.
- Both mark-window calls now read the window from the helper, `atom_start` stays `0` over the whole
  atom so `atom_char` counts from the atom's first byte (the opener's first `=` — the quoted raw
  series' rule):
  - field loop `p0_parser.lm2:4394` (helper) + `:4395` (`lm_p0_scan_string_marks(..., mark_body_start,
    mark_body_end, 0U, (field_line + 1U), 1U)`);
  - streaming `p0_parser.lm2:5974` (helper) + `:5975` (same shape over `event\text`).
- The helper is a `sub:` (no return value): the route only ever sees a matched fence's atom, and the
  plan's failure answer is the empty span, so no refusal path and no diagnostic inventing was needed.

## S4 — verified, no change

`lm_p0_skip_fence_block_unchecked` (`:1185–1236`) stores nothing (skip-only; its one caller
`lm_p0_mark_skip_protected` `:1739` uses it to jump fenced blocks inside a MIX mark's document). The
field loop's raw-comment skip (`:4371–4373` now) and the RAW_COMMENT branch of the fence scan fill no
event (the fill is guarded by the BLOCK_STRING kind). D-99 territory untouched.

## S5 — verified, no change

`lm_p0_scan_quoted` `:3526`, `lm_p0_scan_python_string` `:3505`, the atom fills `:2852–2853` and
`:5059–5060` (whole token with quotes, `span\offset` at the first byte), `lm_p0_scan_quoted_atom_marks`
`:2795` (body window `start + open_length .. end_index - open_length`, `atom_start = start` — the
rule my block windows now mirror), and the two thin wrappers `:2109`/`:2126` (signature-identical
before and after S1). No quoted site edited.

## П1 control

- Fixture `dev/pointer_forms/helper/p2911/strings2-cases/p0_block_tail.lmx`, exact bytes
  (`cat -A`): `doc:$` / `===   $` (three trailing spaces) / `alpha {m: 1} beta$` / `{) {z}$` /
  `===^I $` (tab then space) / `end: doc$`. Fences at column 0, tail whitespace on both fence lines.
- Before-receipt (the OLD str07 binary, p0 mode):
  `dev/pointer_forms/helper/p2911/strings2-cases/p0_block_tail.old-p0.before.txt` — the old parser
  ACCEPTS the tail whitespace on both fence lines and stores the body-only atom
  `alpha {m: 1} beta\n{) {z}` with MIX at 6 and MIX at 21. This is the baseline only; the NEW
  behavior (the whole-literal atom `===   \nalpha {m: 1} beta\n{) {z}\n===`, marks shifted by the
  fence run + the tail spaces + the break) is verified on the candidate — nothing was fitted.

## Checks

- `awk '/[\x01-\x08\x0b\x0c\x0e-\x1f]/...'` on the edited `.lm2` and the fixture: empty (clean),
  after every edit.
- `check_dedent.py`: `deep dedents: 0`, after every edit.
- `l2_check.sh build2/opus-lw/stand-scratch/src dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2`:
  `ok p0_parser`. (First run caught one defect: the helper's parameter `length` is a word of the
  language — renamed to `byte_count`; second run ok.)
- One language-word defect found and fixed inside this task: `length` → `byte_count` in the helper.

## Quoted-fixture invariance (the no-accidental-break proof)

The old binary predates my source edit, so its behavior cannot move; the proof is (a) the diff: all
four hunks are block-route lines only, and (b) the old binary's p0 trees for the quoted fixtures are
byte-identical to the committed `expectations.json` `stdout_exact` records (after cutting the
`l2_eternal_driver` trailer line and normalizing the Windows CRLF), checked over 15 quoted fixtures:

- IDENTICAL (11): `string_mark_character_number`, `string_mark_c_prefix`,
  `string_mark_backslash_brace`, `quotes_n3`, `quotes_inner_n3`, `quotes_table_examples`,
  `quotes_adjacent_separate`, `quotes_backslash`, `quotes_field_and_nested`, `quotes_raw_n3`,
  `quotes_raw_n4`.
- REFUSED on str07 (3): `quotes_n4`, `quotes_n80`, `quotes_inner_n4` — this Windows str07 binary
  predates strings-1's whole-run quote reading (the committed records came from linux-str08); the
  refusals are the binary's generation, not this edit.
- DIFFERS (1): `quotes_nul` — the old binary prints the atom by a NUL walk (pre-D-103); the record
  holds the code-0 byte written by length. Again the binary's generation, not this edit.

Saved receipts: `strings2-cases/quotes_n3.old-p0.before.txt`,
`string_mark_backslash_brace.old-p0.before.txt`, `quotes_raw_n3.old-p0.before.txt`,
`string_mark_character_number.old-p0.before.txt` (quoted) and
`quotes_block_n3.old-p0.before.txt`, `string_mark_block.old-p0.before.txt` (block, old reading —
MIX 6/21 on `string_mark_block`, the numbers the plan says move to 10/25).

## Unverifiable here / deferred to the candidate

- The new behavior itself (whole-literal atoms, the moved MIX numbers, the П2 span) — the change is
  in the source for the candidate build; the old binary cannot show it. The `p0 F nodes` identity
  between the whole parse and all deliveries is the candidate's check.
- The N = 4/80 quoted rows and `quotes_nul` cannot be reproduced on this machine's str07 binary (see
  above); their candidate comparison runs against the committed records.
- The helper's location (active `p0_parser.lm2` instead of a `p0_text.lm2`) — named in S3 above; the
  mirroring of these hunks into the carrying copies (`tree1c`, `selfbuild`, the s5 overlays,
  `mirror_hunks.py` for the astra_port-shadowed set) is the pre-build step, not done here.
