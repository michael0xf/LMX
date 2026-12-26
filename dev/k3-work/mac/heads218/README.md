# The block below a line of several heads belongs to the innermost head (mac, 25 December 2026, over 218; opus and fable_pc)

`apply.py KERNELFOLDER` (reader.lm2, layout.lm2; the two whole files are also here). Tests and the three reference files in `kernel-3/tests`, rows in `ACCEPTANCE-ROWS.tsv`.

THE RULE (LMX_grammar :310, :461-480): a line of several heads (`a: b:`) keeps every head open at ONE level — the next deeper line, one level below the line, is the innermost head's. Before, each head counted one deeper, so the block went silently beside the second head (`independent: Part:` left Part empty).
- A declaration is no head: `Point: x :int 1` + a block stays `a: b` — the block beside it, inside `Point`.
- A marker still counts the inner head deeper (`r: twice:` / `. ---` completes `twice`), and the anonymous Structure it opens is then the one Structure, not wrapped by a second (grammar :472-479: was `((3))`, is `(3)`). Only where the marker completed a head of the same line; `a: x` and a marker are as before.

REFERENCES changed only where a line has two heads, each named: parser-set-reference.txt `levels_hand_short_in_short_deeper`, `levels_hand_nested_inline_deeper`, `levels_semi_{0df493fc,1266e939,1c20f625,2fde58f0,4121fe3c,4375f3e3,4a5a9d3e,5a1ddf16,60842ad5,6310795e,79d20589,a758b6b6,b70e02ad,d9d7ea3d,e97202f9,f0e7685b}` (18); parser-stream-reference.txt `chain`, `chain_empty`, `wrap_inner`; reader-own-reference.txt `semi_line_skip_two_nested`, `semi_line_skip_then_field_nested`.

IN THE SOURCES (counted by mac-finder): kernel-3, src, tests, docs/com.mtk.map and html have no line that lived by the old reading; docs/spec has 16, all `immutable: Money:` / `independent: …:`, written for the new one.

PROOF (macOS): generations equal; the C and text of main by the two tools the same; the whole table 1017 of 1017; own_judge: own 664, whole 253, own not PASS 0.
