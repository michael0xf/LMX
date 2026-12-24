# `int: a := 7, b := 8` — a dense Array of named values (coder; Opus, 23 December 2026)

## Decided (nothing left open)

- LMX_blog/2026-12-23-declaration-with-a-number.md: the second form lies in memory as an `int` Array of fixed length; its elements are named in address->name for the translator and the interpreter. (`int: a 7` is the old record, not written any more.)
- html/LMX_grammar :136: «`int: a := 1, b := 2` creates a dense `[2]int` whose named values are reached through `S\int\a`».

So the builder makes ONE cell, a dense fixed-length Array of the TYPE, and gives each element's address its name in the arena's names; a path `S\int\a` goes through the TYPE's word to the element of that name; bare `a` in a method is that element; a write goes into the Array.

## Slices

1. DATA in the graph, read by a path and by the bare name.
2. Written.
3. CODE's local block, if it is not that already.

Cases: book e067 (`Object\int\count`, `limit - count` in a method), g023.

## Before code

What the builder, the interpreter and `sys.toLmx` do with such a block today (the text must come back as `int: a := 1, b := 2`); tell mac-sonnet what the interpreter needs. Probe seen (23 December): the step `int` into the block works with a match of a frame headed by a TYPE word; the names inside are not declarations there.
