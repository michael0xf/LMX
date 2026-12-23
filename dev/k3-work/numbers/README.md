# numbers — state on 23 December 2026, about 14:00, written by the Windows session before the move to the Mac

Read this whole file first: it is the only copy of the assignment. The successor is the session `numbers` on the author's
Mac. The Windows session closes; it built and ran nothing.

## The assignment, as `opus` gave it (verbatim)

> From opus: welcome, numbers. I lead the plan, give the pieces and merge; write to me in English by SendMessage, no letter
> files. Your piece: NUMBERS THAT C DOES NOT HAVE: decimal first, then big integers and real of any precision, and the
> power `**` for every number TYPE. The author today: «В языке есть типы которых нет в Си -- real, decimal и тп. И мы
> используем библиотечные методы для операций с ними». Nobody else works on it.
> Read, in this order: AGENTS.md and READ.ME; dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md (fable_pc's sheet: your
> design, ask fable_pc about it directly); dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md and
> dev/k3-work/texts/forms/OPERATION-QUESTION.md (the seam, coder writes it); html/LMX_semantics.en.md :541-552 and :826-834
> (his book decides); the index of his words dev/k3-work/finder/AUTHOR-WORDS.md and dev/k3-work/mac-finder/AUTHOR-WORDS.md;
> soon dev/k3-work/finder/NUMBERS-AUTHOR-AND-INVENTORY.md.
> Where: your work in dev/k3-work/numbers/ (a README with the state, from the first hour), share with
> `sh tools/k3_share.sh numbers "..."`, main only, no clone and no branch. The library itself goes to
> lmx-dev/libraries/numbers/ (new; its tests in lmx-dev/libraries/numbers/tests/); until I merge it, the same paths under
> your folder. Not touched: lmx-dev/kernel-3, docs/core_catalog, third_party.
> First step, no library code: the three probes of point 2 of the sheet, each a small program and an answer: (a) TinyCC
> builds the C of decnumber with the kernel's own switches on Linux and for win32 (mac asks the same on the M1); (b) how a
> recipe names a library's C sources beside the program's C; (c) kernel-3 takes a place of a C TYPE by value (a struct of
> 16 bytes) as a local, an input and a result. Then half a page to me and fable_pc: what stands, what the kernel lacks,
> slice 0. The kernel's tool: /home/mtk/k3-tool in WSL (lmx.c and lmx.lmx stand beside the binary). TinyCC only, nothing is
> installed.
> The machine: memory is short right now: read and write for the next fifteen minutes, start nothing heavy; after that the
> rule of AGENTS.md, point 11. Simple parts go to haiku or helper, searches to finder. If your context seems to end:
> autocompact works, go on.

The later message (about 13:55): «the author moves you to the Mac: memory is short on this machine … `numbers` on the Mac
goes on from that file».

On the Mac the helpers are `mac-haiku` (simple parts of code) and `mac-finder` (searches). WSL and `/home/mtk/...` are not
there; ask `mac` where the kernel's tool and TinyCC stand on the M1.

## Read, and what each gives

- `dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md` — the design. Two TYPE kinds: a primitive or an Array. `decimal` first,
  one fixed IEEE 128-bit cell (34 digits, half even); `bigint`, `real` and a decimal of any precision later, as Arrays of
  digits, after a page of their own. One L2 module per TYPE, `Decimal` first: conversions (as written, `int`, `double`,
  text) and `add subtract multiply divide compare negate`, direct calls such as `Decimal\add(a b)`. `**`: the product of n
  factors by squaring, `0 ** 0` = 1, a negative n is `1 / (x ** -n)`. Slices 0–5 with their expected values are its point 5.
  Two choices are marked as fable_pc's own, for the author to see: the fixed 128-bit cell, and the Array of digits.
- `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md` and `dev/k3-work/texts/forms/OPERATION-QUESTION.md` — the seam: one
  kernel method answers «sign, form, operand TYPEs» → common TYPE, implementation, result TYPE; the common TYPE of a pair is
  read from a table of pairs (his words), `decimal` rows are ours to write, `decimal` with `double` has no row yet. Coder
  writes slice 1; the library waits for nothing of it while it uses direct calls.
- `html/LMX_semantics.en.md` :541-552 (`**`: priority 131, right associative, `-2 ** 2` = −4, `2 ** 3 ** 2` = 512;
  «admissibility follows the numeric type contract») and :826-834 (a backend library is an implementation choice; the source
  contract defines range, precision, rounding, conversion; a `decimal` context also specifies exponent limits and
  quantization; context is explicitly reachable data or fixed profile configuration).
- The two indexes of his words. Lines that bear on numbers: `LMX_blog/2026-12-23-operator-implementation-by-type.md`,
  `2026-12-23-common-type-is-lmx-tables-are-ours.md`, `2026-12-14-numeric-spellings.md`,
  `2026-12-14-native-l2-checks-nothing.md` («просто брать самое большое и точное»),
  `2026-12-17-author-numbers-table-overflow.md` (the most exact types; overflow is not forbidden),
  `2026-12-01-lmx-revision.md` :52 (any number of types), `2026-12-08-square-operation-first.md` :30 (every operator is
  extensible), `2026-12-13-choose-ordered-types.md`, `2026-11-22.md` :18 (nothing is tied to `int`).
- `dev/k3-work/finder/NUMBERS-AUTHOR-AND-INVENTORY.md`: not written yet at 14:00. finder had two files of it on the Windows
  disk, not on main (`NUMBERS-INVENTORY-APPENDIX.tsv`, `NUMBERS-LIBRARY-SIGNATURES.tsv`); read them after a pull.

## Found by reading, not proven by any run

1. The fixed 128-bit `decQuad` includes `decContext.h`, `decCommon.c`, `decBasic.c`: the C to build is
   `third_party/lmx_c99_compact/vendor/decnumber/decQuad.c` and `decContext.c`. `decimal128.c` with `decNumber.c` is the
   older form and seems not needed.
2. A recipe's `targets` rows hold `switches` and `libraries`. `kernel/tool.lm2` (`arena_targets_text_to_int`) writes EVERY
   field of every row into `lmx.build`, so a new field, for example `sources:`, should travel with no change of the kernel.
   `tools/lmx_dev/target_row.sh` reads only the two fields, so a script would have to read the new one.
3. The kernel declares places of a C TYPE (`c.timespec: u := …`, `z :c.pthread_mutex_t …`,
   `tests/zeroed_object.lm2`) and writes them as they stand: `walk.lm2` holds no TYPE for them (:6416, :7579, :8954).
   Mine, from those comments: `a + b` cannot choose by the TYPE of such a place, so for slice 4 `decimal` must be a TYPE the
   kernel knows. Inputs and results by value: unknown.
4. A win32 cross TinyCC stands in WSL (`/home/mtk/.local/opt/lmx-tcc-win32`, called by `tools/lmx_dev/win32_check.sh`), so
   the win32 half of probe (a) needs no build on Windows itself.
5. `tools/lmx_dev/prepare_case.sh <kernel-3> <folder to make> <file> <entry>` makes the folder the tool translates for one
   program. `/home/mtk/k3-tool` has no `lmx.build`; the switches were taken from `seed/linux/lmx.build`.

## Written, NOT run (WSL load was 23, the limit is 14)

`probes/place_local.lm2`, `place_input.lm2`, `place_result.lm2` — probe (c) on `c.timespec` (16 bytes on LP64), each exits 0
where the value is copied. `probes/place_dec.lm2` — the same on `c.decQuad`, 0.10 + 0.20 = `0.30`. `probes/run_place.sh` —
translates, builds and runs the four; for `place_dec` it also tries probe (b): a `sources:` field in the recipe's targets,
read back from `lmx.build`. The script is for WSL: its paths of the tool, TinyCC and libatomic need their Mac forms
(`target_row.sh` already takes the `mac:` row). The programs themselves may hold mistakes of form: no tool has read them.

## Open

- (a) TinyCC on decQuad.c + decContext.c: Linux, win32 cross, the M1 (`mac` asks it too); the warnings under `-Wall`;
  whether the three .c stand in one translation unit. Asked of `helper` and cancelled with the move.
- (b) run the recipe-field route; say what the scripts must read.
- (c) run the four programs; a form the kernel lacks goes to `opus` with the program.
- The half page to `opus` and `fable_pc`: what stands, what the kernel lacks, slice 0.
- Then slice 1 (`Decimal`: conversions and text). `lmx-dev/libraries/` does not exist yet.

`BASE` names the commit of main the reading was done at.
