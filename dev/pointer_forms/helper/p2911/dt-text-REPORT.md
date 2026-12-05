# dt-text REPORT (helper, 5 Dec 2026) — the К35 patch and the honest sim result

Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## The patch

- `patches/dt-text.patch` — the diff of `selfbuild/tools/docs_text.lm2` (the `dt_text` fn,
  :77): the CR branch becomes the К35 rule — a line ending = CR LF or a single LF → LF; a LONE
  CR = content (the CR byte stays). NOT applied. The full modified file in scratch:
  `/tmp/dtext/src/tools/docs_text.lm2`. `l2_check`: **ok docs_text** (rc 0, feh01 s5-15).

## The sim BEFORE the patch — the expectation from the rule FAILS

The sim v3 (`build2\coder-probes\dt-text-sim-v3.py`; the goldens =
`tests\parser\current\resume_escaped_crlf.parts-*.out` — the true expectations, not the linux
outputs my first sim v2 wrongly used; that v2 error is recorded here as the correction):

| leg | raw | fixed act | golden fixed | equal |
| --- | --- | --- | --- | --- |
| linux-direct bytes-deep | 226 | 187 | 188 | **False** |
| linux-direct off11 | 343 | 304 | 305 | **False** |
| linux-direct off12 | 343 | 304 | 305 | **False** |
| win-direct bytes-deep | 234 | 188 | 188 | True |
| win-direct off11 | 356 | 305 | 305 | True |
| win-direct off12 | 356 | 305 | 305 | True |

The expectation «188/305/305 на Linux, как на Windows» is NOT met: the Linux legs stay ONE
BYTE SHORT under the fixed rule. The delta is beyond the line endings: the Linux tool's
stdout bytes differ from the Windows bytes by a content byte (a target-dependent OUTPUT fact —
the same class as the crlf-legs PASS-on-Windows fact recorded earlier). The old rule showed
the same 1-byte gap (187/304/304), so the rule change does not create or fix it.

## The users inventory (dt_text/dt_lines)

- `selfbuild/tools/suite.lm2` :1669, :1708 — the parser-suite case compare (the fix target).
- `docs_check_grammar.lm2` :162/:408/:415, `docs_check_opening.lm2` :14,
  `docs_control.lm2` :188, `docs_render.lm2` :163/:224, `docs_semantics.lm2` — the book/docs
  tools: their inputs = the tracked LF-only texts (check_docs enforces LF); the lone-CR change
  is behavior-neutral there.
- No other users (the wide sets and the controls do not call dt_text directly).

## The outcome

The К35 rule is implemented as the patch; the sim shows the three resume_escaped_crlf legs
STAY red on Linux under it (187/304/304 vs the golden 188/305/305 — one content byte
short). The legs are a target-dependent OUTPUT fact (recorded earlier: the Windows legs pass
byte-for-byte). Per your standing instruction the expectation failure is shown, not fitted.
Your call: apply the К35 patch as the rule with the legs remaining a recorded target fact, or
hold the patch until the Linux output delta is explained.
