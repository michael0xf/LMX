# Registry converter plan — the record tree (design §Step 4, fifth edition)

helper, 5 Dec 2026 — the proposal under the four conditions of
`dev/pointer_forms/coder/p2911/step4-converter-REVIEW.md` section 4. NO code until the ok.

## The shape: one machine module, two records, the sections as DATA

One machine module of the tool (`l2trans --library --machine <name> …` — the Step 1
registry-unit route, not a letter-entry program). Inside it, the tree in the math.lm2
style: same-type records with the same DATA and one-line methods; the reader and the
writer are two records; every section of the header is a named record.

```
HeaderReader:                      # reads one header's text into the section records
    text: line                     # a LINE = text with a length (the section 3 condition)
    forms: …                       # the five form records, DATA the same shape
    next:                          # one-line method: the next line's classification
    section: …
HeaderWriter:                      # emits the registry unit's text from the records
    out: …
    define: … fnptr: … layout: … prototype: …   # the section writers, one line each
```

A line is NOT a pointer into a buffer: the reader carries the text with its length (the
value layer's line), each handler receives one line, and the writer builds the output by
the existing text builder — no strlen into a buffer, no pointer arithmetic, no addresses
of locals, no casts in the authored lines. The only C-like points stay at the leaf
boundary of the machine module's own text primitives.

## The existing kernel facilities (named; nothing new is C-like)

1. **Lines with lengths**: the value layer's text — `length(v)` over the value records,
   the sequence receivers of the spec §18 (`slice`, `range`, `concat`, `compress`) for
   taking the line's head to a space and the rest — the same operations the strings
   batteries exercised on the graph route.
2. **Sections**: the five forms map to the five section records; the section heads are
   the receiver calls the Step 1 unit already prints (`sys\c\define:` / `sys\c\fn:` /
   `sys\c\layout:` / `sys\c\prototype:`), each a named record whose DATA = the section's
   lines in the written order.
3. **A text builder**: the tool layer's txt family (`txt_cat`, `txt_ndup`, `txt_path` —
   tools/build.lm2, tools/replay.lm2) — the length-carrying concatenation the emitted
   headers already use; the writer composes the unit's text from the section records
   with it.
4. **The tree model**: docs/core_catalog/bindings/math.lm2 — the group records with the
   typed fields and one-line methods (`sqrt:` / `return: c.lmx_cephes_sqrt(x)`); the
   converter's records take the same shape.

## The route and the verification

`l2trans --library --machine <name> --header <twin> <unit> convert primitive` → the twin;
the control per header of the batch: the C header byte-equal to today's
(`cmp <twin> <input .h.lm1>`), as in Step 1. The first batch = lmx_arena_blocks (the
input = seed/linux/base/src/l2src/lmx_arena_blocks.h.lm1), then the batch order of
l1-constants-plan. The enum: form stays unimplemented: the converter stops and names the
header.

## What I ask the review to confirm

- The txt family is the intended text builder (or the pointer to the one you mean).
- The reader's line type: the value layer's line record — or the tool layer's
  length-plus-text pair the txt family carries.
- The composition receivers stay OUT of the converter (it is a plain machine module; no
  DATA copy needed).
