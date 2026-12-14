# Local declarations and explicit initialization

**Working revision · 14 December 2026.** This task follows the [latest author decisions](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md). The date in its filename records its origin; the previous proposal remains in Git history. Requirements and expected observations below are not a runtime receipt for the repaired implementation. See the [migration report](../MIGRATION_2026-12-14_DRAFTS.ru.md) for checks actually performed.

## Written form

A single local is declared `i :int`; initialization can be supplied by a later ordinary assignment or by `i :int findValue()`. The call runs when its value is demanded under the declaration contract. A supplied actual suppresses the default. No source for a required use is an error, not an implicit zero.

```lmx
Example:
    return: int
    run:
        i :int
        i := findValue()
        return: i
```

The example assumes an admitted `findValue` method in lexical scope. An ordinary nested `Struct:` does not declare a Struct-typed local. Use a typed pointer or `lmx` for structural values. If `T :lmx` supplies a type descriptor, `i :T value` declares with that computed type.

## Grouped declarations

`int: a b c := 1` groups as a, b and `(c := 1)`: only c has that initializer. Existing local groups of two or more variables remain groups. A ready `int: a := 1, b := 2` is dense `[2]int`; values are contiguous and names use the shared address-to-name table. A computed group obtains its concrete type and storage in the activation, anew on each execution. Explicit actuals suppress their corresponding defaults.

Published graph storage uses single fields so `Object\i` reaches i directly. A retained group has an intermediate type field, for example `Object\int\a`. Repeated groups and repeated single fields are legal and use explicit `(n)name` where ambiguous.

## Graph and frame

The source graph contains the declaration and its ready terminal primitive or deferred computation. A source declaration without a value has no ready payload. Filling a local frame place does not publish into that source record. For an explicitly writable graph field, write `i :int 0` in its published model.

Closed built-in primitive expressions are folded by the graph builder. Variable-dependent expressions and user calls are not. Their lexical bindings belong to the activation where they are evaluated; equal source text does not make independently bound expressions the same type computation.

## Arguments and binding

Own formals and locals have their own activation places. Lexically free names can bind active outer places; the two cases must not be confused. Typed `context` permits caller-chain lookup, while an unmarked declaration follows lexical binding. An own value has no automatic copy-back. `required` checks reached requirements under the common call contract.

A consumer that accepts a declaration in DATA or CODE role receives the appropriate preserved form and controls its evaluation. This creates no new physical parent, hidden constructor or namespace snapshot. See [declaration arguments](LMX_Fable_TZ_Declaration_Arguments_and_Import_v2_2026-11-20.md) and [assignment](assignment_is_not_declaration.en.md).

The repaired source requires new parser/translator/runtime receipts. Old outputs remain evidence for their original inputs only.
