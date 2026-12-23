# The path of a single declaration: three replacements for the site (texts, 23 December 2026)

PREPARED, NOT APPLIED: `opus` reads and publishes. Each old text occurs exactly once in its file.

The 21 replacements about an input left out, which stood here, are WITHDRAWN and were never applied. The author, 23 December: an initial value that the
method does not read is not computed, his book stays as it is, only the translator is mended (`LMX_blog/2026-12-23-unused-initial-value-is-not-called.md`).
They are in the git history of this file (9bce738fe).

## Replacements

### Semantics 7.2.1, the path of a single declaration (S 3.5, 13.1.1)

`html/LMX_semantics.en.md:887`

```text
- | `Model\(1)int\x` | Read 8 from `x` in the second occurrence of `int`. |
+ | `Model\(1)x` | Read 8 from the second occurrence of `x`. |
```

`html/LMX_semantics.ru.md:887`

```text
- | `Model\(1)int\x` | Прочитать 8 из поля `x` во втором вхождении `int`. |
+ | `Model\(1)x` | Прочитать 8 из второго вхождения `x`. |
```

### Guide 4.1, the path of a single declaration

`html/LMX_semantics_guide.en.md:461`

```text
- `Model\(0)int\x` reads 5, and `Model\(1)int\x` reads 8.
+ `Model\(0)x` reads 5, and `Model\(1)x` reads 8.
```

`html/LMX_semantics_guide.ru.md:461`

```text
- `Model\(0)int\x` читает 5, а `Model\(1)int\x` — 8.
+ `Model\(0)x` читает 5, а `Model\(1)x` — 8.
```

### Guide 4.6, the example `CodeGraph`: the path of a single declaration

`html/LMX_semantics_guide.en.md:598`

```text
- return: CodeGraph\run\(0)int\local
+ return: CodeGraph\run\(0)local
```

`html/LMX_semantics_guide.ru.md:598`

```text
- return: CodeGraph\run\(0)int\local
+ return: CodeGraph\run\(0)local
```

## The three paths of a single declaration

Added by the ruling of `opus`: S:272 has no intermediate `int` field. In `CodeGraph` the cell `local := 9` is a Structure named `:=`, so `(0)local` is the declaration `local :int 5`.
This is by reading (`walk.lm2:1633`, `occurrence`; `tests/occurrences.lm2:17-22` has `S\(0)x` and `S\(1)x` of single declarations); no test has a declaration and an
assignment of one name in a CODE that a path reads.
