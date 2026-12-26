# Phrases next to the changed partial examples (for mac-opus)

Scope: all 272 places of the change (changes.tsv; html, docs/spec, provenance, the copies in tests/doc_examples), the words «в скобках», «группа», «in parentheses», «a group» within three lines or in the paragraph of a changed line (phrases.py).

## Result

- No Russian or English phrase with these words stands next to a changed example.
- The one match is `docs/spec/validation/grouping_review_20261124.json:11`, the word «parentheses» in a grouping note that does not speak of partial: not proposed for change.

## The English half-phrases, whole (current text; for mac-opus to add the period and the link to 6.1.3)

### docs/spec/LMX_semantics.en.md:4378–4385 (the changed line is 4384)

```text
Computed defaults are not executed when an adapter is built, when a signature is
reflected, when `satisfies` is checked or when an unused branch is prepared, and
they are not turned into eager snapshots. If the original F does not read an
optional field, the common wrapper does not read it either merely to form a vector. The origin of a default is kept: its lexical references, `\`, the actual DATA and
access to the other places of the same target activation; copying the text of the
initializer into a new DATA is not enough. Required case: F has inputs `x` and `y`,
the default of `y` depends on `x`; `partial(F, prefix := [5])` with `y` omitted uses
the accepted `x = 5` and the original meaning of the default.
```

### html/LMX_semantics.en.md:2833–2833 (the changed line is 2833)

```text
Partial application supplies some arguments in advance. Suppose the default for `y` in `F(x, y)` depends on `x`. After `partial(F, prefix := [5])` the public signature lists only `y`, while the target activation retains `x` with the value `5`. Local factory fields of the same name do not affect the calculation.
```

### html/textbook/textbook.ru.md:1158–1171 (the changed lines are 1165 and 1166)

There is no English sentence next to the example. The block before it is the heading «Как из одного умножения получить две функции» and the code, shown whole:

```text
### Как из одного умножения получить две функции

```lmx
    Angles:
        return: int
        compare:
            throws: copy(@LibraryFailures)
            angle90 :@AngleInput partial(@(ScaledAngle\compute), prefix := [90])
            angle120 :@AngleInput partial(@(ScaledAngle\compute), prefix := [120])
            first :int angle90(1)
            third :int angle90(3)
            full :int angle120(3)
            return: full - third = first
```
```
