# For docs/spec/L1_spec_en.md, beside `prototype:` (from mac, 23 December 2026, opus's order; for the lead or mac-opus to merge)

## Constant tables of the file: `const:`

A top-level `const:` may hold constant tables. A table is an Array of a record of the unit's declarations with its rows
written in brackets; each row is a group of cells in the order of the record's fields:

```lmx
const:
    numbers :[]Row [[1 0] [2 0] [3 0]]
```

A cell is a number, a text (`"…"`, printed as a C string literal), the name of a function of the unit, or `0`. Any other cell is refused by name (exit 15, «a const
table cell is a number, a text, a function name or 0»). The table is written in C99 after the prototypes and before the
functions, as `static const Row numbers[3] = {{1, 0}, {2, 0}, {3, 0}};`. No code runs for it at a start.

A step `\` of L1 is a pointer step, so a field of a row is read through the row's address: `(@numbers[index])\number`.
