# Groups 4 and 6–15 of NOT-WRITTEN-226-AFTER: does the book ask for the form?

Source: programs and sentences from dev/k3-work/astra-web/books/STATEMENTS.tsv (program → rule → section and sentence). Shortest program by line count among the group's programs. Refusal words of 226 from cmp226 (translator, interpreter). Share list: scratchpad shares227.txt. Written by finder, 27 December 2026.

## Group 4: F017 — a call of what is not one method of the program

Shortest program: `s0476/01b.lm2` (6 lines)

```
Probe:
    return: int
    run:
        i :int 2
        i(5)
        return: i
```

Book sentence (`s0476_1`, html/LMX_semantics.en.md:478, from STATEMENTS):
> In CODE `i := 5` writes an existing place, while call syntax requires a callable target.

Verdict: Refusal is RIGHT on both roads. Translator: "the name is no method and no place that holds one i". Interpreter: "a call of what is not one method … not interpreted yet" — the words are a missing-form message, the refusal itself is right.

Share of 227 touching it: none (library share covers undeclared names, not an int place)

## Group 6: F129 — a call of a method reached through a path

Shortest program: `s2933/01a.lm2` (9 lines)

```
Library:
    const: limit :int 9
Stored:
    import: @Library
Probe:
    return: int
    run:
        import: @Library
        return: limit
```

Book sentence (`s2933_1`, html/LMX_semantics.en.md:2935, from STATEMENTS):
> An `import` record may be stored in DATA, but it acts only when reached by the consumer.

Verdict: FORM OWED. The program writes `import: @Library` in CODE of the consumer and expects 9; the sentence says it acts when the consumer reaches it. Translator refuses the import in CODE of a method (form not written); interpreter refuses "a call of what is not one method". Both roads should answer 9.

Share of 227 touching it: none

## Group 7: F027 — a path that names no one value

Shortest program: `s3320/02a.lm2` (6 lines)

```
Probe:
    return: int
    run:
        text :[]char "Row:\n    a :int 1\n    b :int 2"
        doc :@ sys.fromLmx(text)
        return: length(doc\Row)
```

Book sentence (`s3320_2`, html/LMX_semantics.en.md:3333, from STATEMENTS):
> EOF closes the final ordinary block; blank physical lines are used only where full block closure is intended.

Verdict: FORM OWED on the interpreter road. The sentence supports expected 2 (text ends without a blank line, the block closes, two fields). Translator answers 2 (right). Interpreter: "a path that names no one value … not interpreted yet" on `length(doc\Row)` through a pointer from sys.fromLmx.

Share of 227 touching it: none (writerview does not touch sys.fromLmx paths)

## Group 8: F059 — a value that is no number

Shortest program: `g0144/03b.lm2` (6 lines)

```
S1: 3 +
S2: 5
Probe:
    return: int
    run:
        return: 1 + S1
```

Book sentence (`g0144_3`, html/LMX_grammar.en.md:146, from STATEMENTS):
> The graph builder likewise refuses only what prevents it from grouping expressions and writing finished primitive values.

Verdict: Refusal is RIGHT: S1 is `3 +` with no right operand, so grouping fails. Translator: "the operation has no right operand +" — right. Interpreter refuses with "a value that is no number is not interpreted yet" — refused, wording is a missing-form message.

Share of 227 touching it: none (decpow touches ** of decimal, not a dangling +)

## Group 9: F154 — a statement that is a literal

Shortest program: `g0164/01a.lm2` (7 lines)

```
Names:
    `x`: 4
    `x y`: 9
Probe:
    return: int
    run:
        return: Names\`x y`
```

Book sentence (`g0164_1`, html/LMX_grammar.en.md:184, from STATEMENTS):
> `Names` contains three Frames with different heads. The third head is one exact name containing a space; its body contains only the atom `third`.

Verdict: FORM OWED on the translator road. Expected 9 is right: a backtick name with a space is one exact name. Translator refuses `return: Names\`x y`` as "a statement that is a literal"; interpreter answers 9 (right). One road fails (translator).

Share of 227 touching it: none

## Group 10: F226 — a step names no structure, no declared place, no TYPE word

Shortest program: `g0653/01b.lm2` (6 lines)

```
Doc:
    co {# c} unt :int 7
Probe:
    return: int
    run:
        return: Doc\count
```

Book sentence (`g0653_1`, html/LMX_grammar.en.md:667, from STATEMENTS):
> This only happens when word characters touch the mark on both sides. At a word boundary, after a space, before `(`, `[` or `:`, or after `.`, `\` or `@`, the mark remains among the fields.

Verdict: Refusal is RIGHT. `co {# c} unt` has word characters on both sides of the mark, so `count` is not a field. Both roads refuse (translator "the path is not written yet", interpreter "a path that names no one value"); wording is a missing-form message, outcome right.

Share of 227 touching it: none

## Group 11: F009 — an index of this form

Shortest program: `g1004/01a.lm2` (6 lines)

```
Probe:
    return: int
    run:
        values :[4]int [2 4 6 8]
        part :[]int values[-1:4]
        return: part[0]
```

Book sentence (`g1004_1`, html/LMX_grammar.en.md:1006, from STATEMENTS):
> A number, signed or not, is never a head.

Verdict: UNCLEAR, probably the PROGRAM misreads the book. The sentence is about heads, not about indices; expected 8 relies on `values[-1:4]` meaning the last element, and CORE_SEQUENCES_REGEX requires `0 <= begin` for slices. Translator answers 8, interpreter refuses "an index of this form". Needs a sentence on negative slice bounds before the verdict.

Share of 227 touching it: none

## Group 12: F128 — a word of the language not written (call)

Shortest program: `s0947/01a.lm2` (12 lines)

```
Arguments:
    x := 6
Step:
    x :int 3
    y :int 4
    return: int
    join:
        return: 10 * x + y
Probe:
    return: int
```

Book sentence (`s0947_1`, html/LMX_semantics.en.md:958, from STATEMENTS):
> Input declarations still come from C's actual parent; args supplies only the material used to fill them.

Verdict: FORM OWED (`call(args := …, code := …)`, a language method by name). Expected 64 fits the sentence: args fills x := 6, y stays 4. Translator: "This word of the language is not written yet. call"; interpreter: "a call of what is not one method". Plan item 34 says call and dispatch are being written.

Share of 227 touching it: none (call is not in the 227 list)

## Group 13: собран без запуска (number where refusal expected)

Shortest program: `s0296/01b.lm2` (5 lines)

```
S: int: x := 10, y := 20
Probe:
    return: int
    run:
        return: S\x
```

Book sentence (`s0296_1`, html/LMX_semantics.en.md:300, from STATEMENTS):
> The group `S: int: x := 10, y := 20` remains a named `int` field containing a dense `[2]int`.

Verdict: PROGRAM RIGHT, INTERPRETER WRONG: x is not a direct field of S, so the refusal "поле x не является прямым полем S" is the book's. The interpreter answers 10 — a silent wrong value. The translator row says "built without run" (not checked). Look at this one first.

Share of 227 touching it: none

## Group 14: F197 — a call whose lexical parent is needed

Shortest program: `s2360/01a.lm2` (13 lines)

```
A:
    Item:
        x :int 7
B:
    y :int 1
Probe:
    return: int
    run:
        n :size_t length(@B)
        sys.changeParent(@(A\Item) @B)
```

Book sentence (`s2360_1`, html/LMX_semantics.en.md:2362, from STATEMENTS):
> sys.changeParent(@Struct, @Parent) receives references to two named Structures and writes only Struct's parent header.

Verdict: FORM OWED on the translator road. Expected 1 matches the sentence (Struct = A\Item, Parent = B). Translator: "a call whose lexical parent is needed here is not written yet. A\Item"; interpreter answers 1 (right). One road fails.

Share of 227 touching it: none (moveField is a plan item 27, not in 227 shares)

## Group 15: a field with no value behind a pointer in Use\read

Shortest program: `s1414/01a.lm2` (14 lines)

```
Model:
    x :int
    y :int
Sample:
    x :int 7
Use:
    item :@Model
    return: int
    read:
        return: item\x
```

Book sentence (`s1414_1`, html/LMX_semantics.en.md:1416, from STATEMENTS):
> If Consumer reads only `x`, the check requires `x` and a compatible type.

Verdict: FORM OWED on the translator road. Expected 1 is right by the sentence (Sample has x and int). Translator refuses the read through the declared pointer `item :@Model` with no value in Use\read; the call comes through satisfies. Interpreter answers 1. One road fails. Related to plan item 5 (p :@Model).

Share of 227 touching it: none (slice1a covers p :@Model with a target; this item has none)
