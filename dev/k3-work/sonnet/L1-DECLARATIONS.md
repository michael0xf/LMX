# The declarations in the L1 of a selected Structure (sys.translate)

sonnet, 23 December 2026, on opus's order («narrowing the declarations to what S needs is a piece of its own, after 2a,
before 2c; the page on it says what L1Unit asks of them»). The code: `unit.lm2`, the group `declarations_text_to_int`.

## What L1Unit asks of the declarations

Read from `l1_emit_header.lm2` and `l1_headers.lm2`:

- **every word of a TYPE that a kept item names is declared in the unit** (the closed set of the system words and the
  unit's own `struct:`, `fnptr:` and alias names); the check runs after all items are registered, so order is free;
- a `struct:` item gives both the forward declaration and the definition; definitions are ordered by their by-value
  dependencies, and a cycle by value is refused.

So a subset is a lawful unit if it is closed over the words its kept items name. Nothing new is asked of L1Unit.

## What is kept

For a selected Structure only (a whole program is translated as before):

- a `struct:` or `fnptr:` block stays where its name stands as a whole word in the methods of the unit, in an item that
  stays in any case (the prototype lines among them), or in a block that stays: repeated until nothing more stays;
- every other item stays: `include:`, `os:`, the atomic `prototype:` group, `scalar:`, `tls:`, the prototype lines of the
  program's methods.

The filter is by name in the text. A comment inside a kept block can keep one block more than needed; it can never
drop a block that is named.

## Numbers

One source (an Array of two, `return: xs[0]`):

| | whole | narrowed |
| --- | --- | --- |
| L1 | 1488 lines, 37 594 bytes | 633 lines, 18 595 bytes |
| `struct:` | 90 | 10 |

A lawful call is printed by L1Unit, so it pays for the size: 0, 1 and 10 calls take 1.38 s, 1.66-1.84 s and 5.25 s of
user time, about 0.39 s a call. Before the narrowing it was about 1.25 s a call against a start of 3.1 s, measured
under another load: as a share of the program's own start, 0.4 then and 0.28 now. Memory does not grow with the calls
(113 MiB). A refused call prints nothing and did not change.

## Not narrowed

- the `tls:` block still defines data of the running program in a second unit (a unit compiled apart would define it
  twice);
- the prototype lines of the program's methods: they are what S calls;
- `include:` and `os:` lines.

The guard: `translate_asked` asks that the L1 of a lawful source declare no `struct: P0Document`.
