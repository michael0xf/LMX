# Text patterns

[All operator groups](../operators.en.md)

Group: `pattern`.

A `Pattern` describes which elements to accept and what to keep from the match. Combine sequences, alternatives and repetitions, then decide whether to [find a fragment or match the entire string](#operator-match).

## Standard methods

### Pattern composition

| Method | Form | Action |
| --- | --- | --- |
| `pattern.ahead` | `ahead(pattern)` | Check a Pattern ahead while retaining the current position. |
| `pattern.atomic` | `atomic(pattern)` | Commit to the first selected result of the inner Pattern. |
| `pattern.behind` | `behind(pattern)` | Check a Pattern before the current position. |
| `pattern.capture` | `capture(name, pattern)` | Retain the matched fragment under the specified name. |
| `pattern.choice` | `choice(patterns)` | Select a matching alternative in the specified order. |
| `pattern.notAhead` | `notAhead(pattern)` | Check that no match exists ahead while retaining the current position. |
| `pattern.notBehind` | `notBehind(pattern)` | Check that no match exists before the current position. |
| `pattern.repeated` | `repeated(pattern, minimum, maximum, order)` | Repeat a Pattern within the specified repetition bounds. Defaults: `minimum` — `0`, `maximum` — `unbounded`, `order` — `extendFirst`. |
| `pattern.then` (Pattern) | `then(patterns)` | Combine Patterns into a sequential match. `patterns` supplies one sequence of patterns. |

### Pattern repetition counts

| Method | Form | Action |
| --- | --- | --- |
| `pattern.atLeast` | `atLeast(left, right)` | Specify a minimum Pattern repetition count. |
| `pattern.atMost` | `atMost(left, right)` | Specify a maximum Pattern repetition count. |
| `pattern.optional` | `optional(left)` | Build a Pattern allowing zero or one match. Expression form: `left optional`. |
| `pattern.times` | `times(left, right)` | Specify an exact Pattern repetition count. |

### Match search and results

| Method | Form | Action |
| --- | --- | --- |
| `pattern.captureSpans` | `captureSpans(result, name)` | Obtain spans of all captures with the specified name. |
| `pattern.captureValue` | `captureValue(result, name)` | Obtain Maybe containing the value of the last capture with the specified name. |
| `pattern.captureValues` | `captureValues(result, name)` | Obtain values of all captures with the specified name. |
| `pattern.contains` | `contains(source, pattern)` | Check whether the source contains a match. |
| `pattern.eachMatch` | `eachMatch(source, pattern)` | Obtain successive matches in the source. |
| `pattern.find` | `find(source, pattern)` | Find the first matching occurrence. |
| `pattern.hasPrefix` | `hasPrefix(source, pattern)` | Check for a match at the source's beginning. |
| `pattern.hasSuffix` | `hasSuffix(source, pattern)` | Check for a match at the source's end. |
| `pattern.lastCapture` | `lastCapture(result, name)` | Obtain Maybe containing the span of the last capture with the specified name. |
| `pattern.matchAt` | `matchAt(source, pattern, position)` | Find a match beginning at the specified position. |
| `pattern.matchedSpan` | `matchedSpan(result)` | Obtain the full match's span. |
| `pattern.matchedValue` | `matchedValue(result)` | Obtain the value of the full matched fragment. |
| `pattern.matches` | `matches(source, pattern)` | Check whether the Pattern matches the whole source. |
| `pattern.replace` | `replace(source, pattern, replacement)` | Create a source with matching occurrences replaced. |
| `pattern.replaceFirst` | `replaceFirst(source, pattern, replacement)` | Create a source with the first match replaced. |
| `pattern.split` | `split(source, pattern)` | Split the source at Pattern matches. |
| `pattern.wholeMatch` | `wholeMatch(source, pattern)` | Return Maybe containing a match covering the whole source. |

### Primitive patterns

| Method | Form | Action |
| --- | --- | --- |
| `pattern.boundaryOf` | `boundaryOf(predicate)` | Check a source boundary using the supplied predicate. |
| `pattern.element` | `element(value)` | Build a Pattern for one whole typed element. |
| `pattern.literal` | `literal(value)` | Build a Pattern for a literal sequence of source elements. |
| `pattern.noneOf` | `noneOf(values)` | Match one element outside the specified set. |
| `pattern.oneOf` | `oneOf(values)` | Match one element from the specified set. |
| `pattern.sameAs` | `sameAs(name)` | Match content against a previous named capture. |
| `pattern.satisfy` | `satisfy(predicate)` | Match an element accepted by the predicate. |
| `pattern.within` | `within(first, last, order)` | Match an element within an inclusive value range. Defaults: `order` — `0`. |

### Array sources

| Method | Form | Action |
| --- | --- | --- |
| `pattern.arrayView` | `arrayView(items)` | Prepare a finite typed Array as a Pattern source. |

### Text sources

| Method | Form | Action |
| --- | --- | --- |
| `pattern.byteText` | `byteText(source)` | Prepare a source under the byte-text profile. |
| `pattern.utf8Text` | `utf8Text(source)` | Prepare a source under the UTF-8 text profile. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-match"></a>
## Selecting a branch with Pattern

| Method | Action |
| --- | --- |
| `match` | Select a branch under the chosen Pattern family's contract. |

[Branch selection](../LMX_semantics.en.md#branches)

<a id="operator-match"></a>
### Finding a fragment and checking the whole string

The string `7x` contains a digit. Can we use it as a [retry count](result.en.md#operator-error)? The digits must occupy the entire string.

“If the whole string matches the regular expression pattern, return a corresponding `Match`.” [Python reference, re.fullmatch](https://docs.python.org/3/library/re.html#re.fullmatch)

An unsigned decimal number requires one or more digits. `oneOf` gives the set of allowed characters. The second argument to `repeated` sets the minimum number of repetitions. In the `byteText` profile each ASCII digit occupies one byte.

```lmx
source :@ pattern.byteText("7x")
digit :@ pattern.oneOf("0123456789")
digits :@ pattern.repeated(digit 1)
first :@ pattern.find(source digits)
whole :int pattern.matches(source digits)
```

The first match in `first` covers `7`. The remaining letter `x` makes `whole` equal to 0. Remove the letter and `whole` becomes 1. Leave only the letter and the search also finds no match.

![The first two strings both contain a 7. Only the second matches in full.](../figures/pattern-match.en.svg)

For the bounds of a full match, `pattern.wholeMatch` returns the match in a [Maybe](maybe.en.md#operator-absence). Use [boundary predicates](../LMX_semantics.en.md#pattern-boundary-predicates) to check only the beginning or end of the string. Compare [search](../reading/patterns-parsing.en.md#reading-example-patterns-parsing-search) and [whole-string matching](../reading/patterns-parsing.en.md#reading-example-patterns-parsing-whole) in the article on parsing.

[All operator groups](../operators.en.md)
