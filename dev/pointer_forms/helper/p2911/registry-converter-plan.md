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

## The B probes (the record machinery at the machine level; verbatim answers)

- Own arrays: `[]char: buf [...]` in a machine module -> `unsupported own array declaration` (frame=`[]char`). NOT a value here.
- An own `struct:` in a machine module WITHOUT `--header` -> `a machine module declares a named Structure: it has no graph to hold it`. WITH `--header` (the lmxtool_methods form) the struct is taken and printed to the unit's header.
- B2 by value `(Line: l)` -> `unknown type` (frame=Line). `(Line@: l)` and `(@Line: l)` -> `unknown type` (frame=@).
- The WORKING typed form for the unit's own record = the c.-prefixed pointer: `(c.Line@: l)` parses (the gate moved to the machine name); the result form `fn: ... c.Line@` parses. The records live in the unit's own `--header` registry file, reached by the unit's `predef` — the same route as every c.* type of the kernel (c.LmP0Text@ and the rest).
- B1 (a local record with a DATA initializer), B3 (the chain field `@: Line next` inside the struct — the registry form the converted headers already carry), B4 (the frame vs the arena) — the next iteration of the probe pair (the files: build2/coder-probes/line-probe/b_probe.lm2, mm_probe.lm2, line_probe.h.lm1; the scratch src build2/coder-probes/b-probe/src/ holds the unit's own header for the predef).

Question 2 answered by the probe: in a machine module the line is NOT the value layer's
record and NOT `[]char` — it is the converter's own record.

## The C probes (the graph route; the stage graph tool, run FILE 1 ENTRY; no builds)

- C1: a method-LOCAL record is refused TODAY in every form — typed `Line: t` and dynamic `t: (offset: 3; length: 5)`, with and without an initializer: answer 3 (the probe files c_probe.lm2, min_c1*.lm2). The flat int local works; the ROOT records work. THE GAP: local records.
- C2: the root-record chains: the pointer-field assignments `LineA
ext := LineB` and `:= @LineB` answer 4 (the value the place does not admit); the read of a root field from another record's method needs the direct body form (the nested `body:` I first wrote refuses 3 — the working methods carry the statements directly, as the accepted rows do). The chain end-to-end = not yet green; the next iteration.
- C3: `length("abc")` = 3, rc 0 (min3.lm2); `slice`/`range`/`concat` calls on literals EXECUTE (rc 0) but the result into an int place does not land (Seen stays at the sentinel) — the same value-delivery refusal family my strings map records (length reads only literal expressions, not places; the element read of a literal refuses 11; two literals compare — refusal 3).
- C4/C5: **THE DUMP IS THE PRINT CHANNEL — PROVEN**: a multi-line text literal (the raw series) inside a record runs rc 0 and the AFTER dump prints the text verbatim (c5b.lm2: the header's struct lines as data, two occurrences = the BEFORE and the AFTER). The host-wrapper form the review named = PROVEN at the print end: the launcher composes the converter's records + the header's text as ONE literal + the call; the unit's text lands in the printed dump.

The decision inputs: C1 (the local records) and the C3 value-delivery = the named gaps; C4/C5 = proven; C2 = the pointer admission open (4).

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
