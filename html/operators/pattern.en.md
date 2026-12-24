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
### We found a digit. Did we find a number?

A search for digits in `7x` finds the seven. A [repeat count](result.en.md#operator-error) needs a stronger test. The match must cover the whole input.

- `pattern.find` searches for the first match.
- `pattern.matches` checks the entire source.
- `pattern.wholeMatch` returns the match inside a [`Maybe`](maybe.en.md#operator-absence) when the pattern covers the entire source.

The [Python documentation](https://docs.python.org/3/library/re.html#re.fullmatch) gives the condition for `fullmatch` as “If the whole string matches”. Compare search and full matching on the same inputs.

```python
import re

for text in ("7x", "7", "x"):
    found = re.search("[0-9]+", text)
    whole = re.fullmatch("[0-9]+", text)
    print(text, bool(found), bool(whole))
```

The results are `True False` for `7x`, `True True` for `7` and `False False` for `x`. The [boundary rules](../LMX_semantics.en.md#pattern-boundary-predicates) cover two more cases, the start and the end of the string. See [patterns and parsing](../reading/patterns-parsing.en.md#reading-content) for the next step from recognising a fragment to parsing a structure.

[All operator groups](../operators.en.md)
