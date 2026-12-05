# Text patterns

[All operator groups](../operators.en.md)

Group: `pattern`.

## Standard methods

### Pattern composition

| Method | Form | Action |
| --- | --- | --- |
| [`pattern\ahead`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L395) | `ahead(pattern)` | Check a Pattern ahead while retaining the current position. |
| [`pattern\atomic`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L269) | `atomic(pattern)` | Commit to the first selected result of the inner Pattern. |
| [`pattern\behind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L419) | `behind(pattern)` | Check a Pattern before the current position. |
| [`pattern\capture`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L310) | `capture(name, pattern)` | Retain the matched fragment under the specified name. |
| [`pattern\choice`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L44) | `choice(patterns)` | Select a matching alternative in the specified order. |
| [`pattern\notAhead`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L407) | `notAhead(pattern)` | Check that no match exists ahead while retaining the current position. |
| [`pattern\notBehind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L431) | `notBehind(pattern)` | Check that no match exists before the current position. |
| [`pattern\repeated`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L166) | `repeated(pattern, minimum, maximum, order)` | Repeat a Pattern within the specified repetition bounds. Defaults: `minimum` — `0`, `maximum` — `unbounded`, `order` — `extendFirst`. |
| [`pattern\then`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx#L31) (Pattern) | `then(patterns)` | Combine Patterns into a sequential match. `patterns` supplies one sequence of patterns. |

### Pattern repetition counts

| Method | Form | Action |
| --- | --- | --- |
| [`pattern\atLeast`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L35) | `atLeast(left, right)` | Specify a minimum Pattern repetition count. |
| [`pattern\atMost`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L39) | `atMost(left, right)` | Specify a maximum Pattern repetition count. |
| [`pattern\optional`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L53) | `optional(left)` | Build a Pattern allowing zero or one match. Expression form: `left optional`. |
| [`pattern\times`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx#L31) | `times(left, right)` | Specify an exact Pattern repetition count. |

### Match search and results

| Method | Form | Action |
| --- | --- | --- |
| [`pattern\captureSpans`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L214) | `captureSpans(result, name)` | Obtain spans of all captures with the specified name. |
| [`pattern\captureValue`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L248) | `captureValue(result, name)` | Obtain Maybe containing the value of the last capture with the specified name. |
| [`pattern\captureValues`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L261) | `captureValues(result, name)` | Obtain values of all captures with the specified name. |
| [`pattern\contains`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L148) | `contains(source, pattern)` | Check whether the source contains a match. |
| [`pattern\eachMatch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L133) | `eachMatch(source, pattern)` | Obtain successive matches in the source. |
| [`pattern\find`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L107) | `find(source, pattern)` | Find the first matching occurrence. |
| [`pattern\hasPrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L158) | `hasPrefix(source, pattern)` | Check for a match at the source's beginning. |
| [`pattern\hasSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L168) | `hasSuffix(source, pattern)` | Check for a match at the source's end. |
| [`pattern\lastCapture`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L236) | `lastCapture(result, name)` | Obtain Maybe containing the span of the last capture with the specified name. |
| [`pattern\matchAt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L38) | `matchAt(source, pattern, position)` | Find a match beginning at the specified position. |
| [`pattern\matchedSpan`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L199) | `matchedSpan(result)` | Obtain the full match's span. |
| [`pattern\matchedValue`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L206) | `matchedValue(result)` | Obtain the value of the full matched fragment. |
| [`pattern\matches`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L190) | `matches(source, pattern)` | Check whether the Pattern matches the whole source. |
| [`pattern\replace`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L302) | `replace(source, pattern, replacement)` | Create a source with matching occurrences replaced. |
| [`pattern\replaceFirst`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L279) | `replaceFirst(source, pattern, replacement)` | Create a source with the first match replaced. |
| [`pattern\split`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L327) | `split(source, pattern)` | Split the source at Pattern matches. |
| [`pattern\wholeMatch`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx#L49) | `wholeMatch(source, pattern)` | Return Maybe containing a match covering the whole source. |

### Primitive patterns

| Method | Form | Action |
| --- | --- | --- |
| [`pattern\boundaryOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L210) | `boundaryOf(predicate)` | Check a source boundary using the supplied predicate. |
| [`pattern\element`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L430) | `element(value)` | Build a Pattern for one whole typed element. |
| [`pattern\literal`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L60) | `literal(value)` | Build a Pattern for a literal sequence of source elements. |
| [`pattern\noneOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L105) | `noneOf(values)` | Match one element outside the specified set. |
| [`pattern\oneOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L103) | `oneOf(values)` | Match one element from the specified set. |
| [`pattern\sameAs`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L243) | `sameAs(name)` | Match content against a previous named capture. |
| [`pattern\satisfy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L179) | `satisfy(predicate)` | Match an element accepted by the predicate. |
| [`pattern\within`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx#L141) | `within(first, last, order)` | Match an element within an inclusive value range. Defaults: `order` — `0`. |

### Array sources

| Method | Form | Action |
| --- | --- | --- |
| [`pattern\arrayView`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx#L23) | `arrayView(items)` | Prepare a finite typed Array as a Pattern source. |

### Text sources

| Method | Form | Action |
| --- | --- | --- |
| [`pattern\byteText`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx#L133) | `byteText(source)` | Prepare a source under the byte-text profile. |
| [`pattern\utf8Text`](../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx#L126) | `utf8Text(source)` | Prepare a source under the UTF-8 text profile. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-match"></a>
## Selecting a branch with Pattern

| Method | Action |
| --- | --- |
| `match` | Select a branch under the chosen Pattern family's contract. |

[Branch selection](../LMX_semantics.en.md#branches)

[All operator groups](../operators.en.md)
