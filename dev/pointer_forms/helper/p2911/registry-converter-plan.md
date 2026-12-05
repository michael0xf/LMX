# Registry converter plan — the record tree on proved facts (sixth edition)

helper, 5 Dec 2026 — the plan rewritten on the probe receipts per the review (the four
conditions of step4-converter-REVIEW.md section 4; the route = a tool method). NO code
until the ok.

## The probes' receipts (facility, level, probe, result)

| facility | level | probe / evidence | result |
|---|---|---|---|
| the language's `[]char` with `length()` and `buf[i]` | machine module (l2trans) | `build2/coder-probes/line-probe/line_probe.lm2`; l2trans error `4:5: unsupported own array declaration` (frame=`[]char`) | **refused — not a value at this level; not the line** |
| the tool-layer txt family (`txt_ndup`, `txt_cat`; selfbuild/tools/text.lm2) | the tool layer, THE LEAF only | build.lm2's 313 uses; the family's own text (NUL-terminated `char@` by strlen/memcpy/malloc) | the accepted leaf builder; never above the leaf |
| one leaf reads the whole file into ONE buffer and returns its length | the leaf | the prototype's read loop (registry_converter.lm2: c.fread into srcbuf, srclen accumulated; the route build2/coder-probes/prog-build.sh) | works; the only pointer lives inside this leaf |
| the converter's own line record {text, offset, length} | the converter's records | this plan; integer indexes only above the leaf | the line |

Question 2 answered by the probe: in a machine module the line is NOT the value layer's
record and NOT `[]char` — it is the converter's own record.

## The route

The converter is a machine module CALLED BY A METHOD OF THE TOOL — a command like the
others: `lmxtool 0 entry 0 -- registry-convert IN.h.lm1 OUT.lm2`. The tool-method line to
add is one dispatch row in lmxtool_methods.lm2 beside the existing commands. `--header`
stays Step 1's registry-unit route: it runs AFTER the conversion to print the twin from
the produced unit; the control per header = Step 1's (unit → twin → l1trans → C, the C
header byte-equal to today's — step1/wsl-stage-probe.sh as the model).

## The tree (every method takes records of the matching type; one line each)

```
Text:                              # the whole input buffer as the leaf read it
    char@: bytes                   # the one buffer of the leaf read
    size_t: size                   # its length
Line:                              # a line over one Text: integer indexes, never a pointer
    Text: text
    size_t: offset
    size_t: length
    trimmed: …                     # a Line without the outer spaces
    head: …                        # the first k bytes as a Line
    is: …                          # does the line begin with this text
    kind: …                        # which of the five forms, by the head
DefineRow: …                      # key/value, the define.value rows
FnptrRecord: …                    # name, the formals line, the return
LayoutRecord: …                   # name, the field lines in the written order
PrototypeRecord: …                # the fn: lines in the written order
Sections:                         # the five in the input's order; DATA = the lines/items
    DefineRow: [] …
    …
HeaderReader:                      # Text -> Sections, walking Lines by index
HeaderWriter:                      # Sections -> the unit's text, by the txt family at the leaf
```

Beside each record the facility it rests on: Text on the leaf read (probe 3); Line on
integer indexing over Text (probe 1 shows the language gives no shorter form here); the
writer on the txt family at the leaf (probe 2). The enum: form stays unimplemented: the
converter stops and names the header.
