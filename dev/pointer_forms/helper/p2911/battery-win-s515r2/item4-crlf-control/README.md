# battery-win-s515r2, item 4 — the resume_escaped_crlf control: the cause of the Windows PASS / Linux FAIL

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
FACTS ONLY. Raw logs and the byte-inspection scripts:
`build2\coder-probes\win-battery-logs\d96\` (untracked): `crlf-win\`
(the three legs through the WIN stage tools), `crlf-linux\` (the same
three legs through the LINUX s5-17 stage tools), `crlf-lfcopy\` (the
CR-stripped copy control), `s517-suite\` (the battery-s517 case stdouts
copied from `/home/mtk/bats517/item1/suite/`), `inspect_bytes.py`,
`dt_text_sim.py`.

## The three legs and their argv (the suite runner read first)

The suite (`dev/leaf_writer/opus/l1/tree1c/tools/suite.lm2`, the tracked
source of lmxtool; win tool01 `017d246e…`, s5-17 linux tool `e3be3490…`)
builds each case's argv at `parser_case`: `words[0] := "p0"`,
`words[1] := source`, then the case's `parts` property is split on spaces
(`parser_split_words`, room 3) and appended after a literal `"parts"`.
`tests/parser/current/expectations.json` has THREE rows for this fixture
(parts 488/504/505 of the suite dir), so the PARTS legs are:

```
graph_trans-prod.exe 0 entry 0 -- p0 <REPO>\tests\parser\current\resume_escaped_crlf.lmx parts bytes deep
graph_trans-prod.exe 0 entry 0 -- p0 <REPO>\tests\parser\current\resume_escaped_crlf.lmx parts each:offsets:11 waits deep
graph_trans-prod.exe 0 entry 0 -- p0 <REPO>\tests\parser\current\resume_escaped_crlf.lmx parts each:offsets:12 waits deep
```

(the `graph` property would set `words[0] := "check"` instead — not used
by these rows). The stdout is then read through `parser_output` =
`dt_text(raw)` + a cut at the `l2_eternal_driver:` line, and compared in
`parser_text_check` against the golden `stdout_file` after the SAME
`dt_text`, with `expected_count = actual_count` REQUIRED before the
memcmp. `dt_text` (seed/c/lmxtool.c line 52050) maps EVERY byte 13 (CR) to
LF and swallows a following LF — on BOTH sides, content CR included.

## The premise check — the checkout line endings are NOT the difference

- `git config core.autocrlf`: `false` on Windows (worktree AND global);
  `false` on Linux (/opt/apps/LMX AND global).
- `git check-attr -a -- tests/parser/current/resume_escaped_crlf.lmx`:
  `text: unset`, `eol: lf` — on BOTH hosts.
- The fixture bytes are IDENTICAL on both hosts, 16 bytes, sha256
  `9e7b6968cc369481d1d20e80e4e0e6c16ddf4edf88f91753ad5207ccf6b06f06` in
  both checkouts; first 32 (all 16) bytes, hex, identical:

```
000000  7a 3a 20 30 0a 71 3a 20 22 61 5c 0d 0a 62 22 0a   z: 0.q: "a\..b".
```

  i.e. `z: 0\nq: "a\<CR><LF>b"\n` — the file's line ends are LF; the one
  CR is CONTENT (the escaped CR inside the quoted atom), which is the
  fixture's whole point (the wait for a CR). There is nothing for an
  LF-normalising copy to change: the WSL clone copy is byte-identical to
  the Windows worktree copy and to the battery corpus copy
  (`build2\coder-probes\win-battery-corpus`, `diff -q` clean).
- The goldens are byte-identical on both hosts too:
  `resume_escaped_crlf.parts-bytes.deep.out` 194 bytes sha256
  `8201b97a…`, `resume_escaped_crlf.parts-each-offsets.waits-deep.out`
  314 bytes sha256 `2caecf1c…`. Their own layout (repr of the 194-byte
  golden): SIX lines ending CRLF, the atom line carrying the content CR
  as `a\` CR **CR** LF before `b""` (7 CRs = 6 line ends + 1 content),
  and the PARTS line ending with a bare LF.
- SO: "make the line endings LF (or copy from WSL) and re-run" is a NO-OP
  on this fixture, and the refusals cannot "return" through it — the win
  legs were run against exactly those bytes and PASS (below).

## The direct legs — identical argv, outputs differing ONLY in line endings

Ran the three argv above through the WIN stage tools
(`stage-win-s5-15-r2` graph02 `a198b95e…`) and the LINUX s5-17 stage
tools (`ef79a15c…`), corpus/clone bytes as verified. Every leg exits 0 on
both hosts, stderr empty. Raw stdout:

- Windows (`crlf-win\`): 234 / 356 / 356 bytes, sha256 `14014ef9…` /
  `94252323…` / `94252323…` — every line ends CRLF; the atom region is
  ` atom ""a\` CR CR LF `b""` CR LF — BYTE-IDENTICAL to the golden plus
  the trailing `l2_eternal_driver: 42 checks, 0 roots` line. These are
  exactly the bytes the battery's own suite kept for cases
  488/504/505 (`item1-suite\488\stdout` sha256 `14014ef9…`, `504`,
  `505` = `94252323…`) — the same print, same verdict.
- Linux (`crlf-linux\`): 226 / 343 / 343 bytes, sha256 `94637ec0…` /
  `4c733b38…` / `4c733b38…` — every line ends LF; the atom region is
  ` atom ""a\` CR LF `b""` LF. These are byte-identical to what the
  battery-s517 suite kept (`/home/mtk/bats517/item1/suite/488/stdout`
  sha256 `94637ec0…`, `504`, `505` = `4c733b38…` — copied to
  `d96\s517-suite\`): the s517 legs PRINTED THE CORRECT TREE AND PARTS
  LINE and still recorded FAIL.
- The two hosts' stdout differ in NOTHING but the line endings and the
  driver tail (diff of `crlf-linux\bytes-deep.stdout` vs
  `crlf-win\bytes-deep.stdout`: 8 lines, each `<`-side ending `$`,
  each `>`-side ending `^M$`; the atom line `atom ""a\^M` vs
  `atom ""a\^M^M`). The PARSED ANSWERS agree (`PARTS parts 16 need-more
  16 readings 1 equal 1 moves 5` on both; the WAIT blocks agree).

## Why one host PASSes and the other FAILs (reproduced mechanically)

`dt_text` collapses `CR LF` → one LF, on BOTH sides of the comparison.
The content CR sits immediately before the line end, so:

- LINUX tool print: `a\` CR LF → `a\` LF — the content CR and the line
  end fuse into ONE LF. Cut+normalised actual = **187** bytes; the
  golden's own normalisation keeps TWO (`a\` CR CR LF → LF LF) =
  **188**. `expected_count = actual_count` FAILS → `parser_text_check`
  returns −1 → the case FAILS. Reproduced:
  `dt_text_sim.py` gives `linux-direct bytes-deep cutnorm=187
  golden-norm=188 equal=False` (first diff at 128:
  `atom ""a\␊b""` vs `atom ""a\␊␊b""`), and the SAME for the s517
  suite-kept stdouts (`s517 suite 488 … equal=False`, 504, 505) — the
  s517 FAIL is exactly this.
- WINDOWS tool print: `a\` CR CR LF stays `a\` CR CR LF (content CR +
  its CRLF line end), which equals the golden BYTES exactly, so the
  normalisations agree at **188 / 305 / 305** and all three cases PASS.
  Reproduced: `win-direct` and `win suite 488/504/505` all `equal=True`.

So the verdict difference is: **the Windows PE tool writes its stdout
with CRLF line endings (text-mode newline translation in the built
binary; a direct shell redirect produces it — no parent involved), and
the golden was itself written with CRLF line ends; the suite's own
`dt_text` normalisation then makes the CRLF print byte-equal to the
golden while the LF print loses one byte at the content CR.** Not the
parser (the trees and PARTS lines agree), not the PARTS-leg argv
(identical construction on both hosts — one suite source, same
expectations.json: the s517-vs-win `report.tsv` diff is only the three
passed flags), not the checkout line endings (bytes identical,
`core.autocrlf=false` + `eol=lf` on both hosts).

## The CR-stripped copy (the literal "make the line endings LF" control)

`tr -d '\r'` on the fixture (`crlf-lfcopy\`, 15 bytes,
`z: 0\nq: "a\<LF>b"\n`) and the `parts bytes deep` leg through the WIN
tools: the leg runs (`p0 …` exit 0 at the process level) but its print is
a DIFFERENT answer — `PARTS parts 15 need-more 15 readings 1 equal 1
moves 5` (16→15: the parser no longer waits for a CR that is not there)
— and its driver block prints `FAIL [exit] … l2_eternal_driver: exit 2,
expected 0 · 1 failed of 42`. The CR-stripped copy is NOT this fixture
(the golden requires the content CR); the control records that stripping
the CR changes the parse, and is not a route to the golden either way.

## State

Nothing adjusted anywhere; no fixture edit; the six known Windows
refusals and the three green resume_escaped_crlf rows of battery item 1
stand as recorded. For coder, the one-line form: the three
resume_escaped_crlf legs are a GOLDEN/STDOUT-LINE-ENDING fact — the win
tool prints CRLF and matches the CRLF golden; the linux tool prints LF
and loses one byte at the content CR under `dt_text`; both parse
identically.
