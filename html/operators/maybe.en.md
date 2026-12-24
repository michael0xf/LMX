# Optional values

[All operator groups](../operators.en.md)

Group: `maybe`.

`Maybe` holds a presence flag and a value. `some` marks a value as present and `none` records absence. Zero and the empty string can be [explicit values](#operator-absence).

Use `mapOption` to transform the contents. If the next method itself returns a `Maybe`, connect the steps with `bind`.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| `maybe.bind` (Maybe) | `bind(input, next)` | Pass a present value to the next method returning Maybe. |
| `maybe.none` | `none()` | Create an absent Maybe. |
| `maybe.some` | `some(value)` | Create Maybe containing a present value of any admitted type, including null. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| `maybe.filterOption` | `filterOption(input, accepts)` | Retain a present Maybe when a predicate accepts its value. |
| `maybe.flattenOption` | `flattenOption(input)` | Remove one level of nested Maybe while retaining the inner container. |
| `maybe.foldOption` | `foldOption(input, whenEmpty, whenPresent)` | Execute one branch for absence or for a present value. |
| `maybe.mapOption` | `mapOption(input, transform)` | Transform a present value into a new Maybe. |
| `maybe.orElse` | `orElse(input, fallback)` | Return the present value or an already evaluated fallback. |
| `maybe.orElseGet` | `orElseGet(input, fallback)` | Return the present value or invoke a nullary fallback. |
| `maybe.orElseOption` | `orElseOption(input, fallback)` | Return the present Maybe or the Maybe produced by a fallback call. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="operator-absence"></a>
## When the counter is zero

Consider the [string with a `count` field](../operators.en.md#operator-paths). The counter has never been incremented, so it contains zero. An older version of the program had no such field. Use 42 only when the field is missing.

| Input | Arguments to `maybe.orElse` | Result |
| --- | --- | --- |
| `{"count":0}` | `maybe.some(0)` and 42 | 0 |
| `{}` | `maybe.none()` and 42 | 42 |

![The fallback applies only when the field is absent.](../figures/maybe-some.en.svg)

“Returns the contained `Some` value or a provided default.” [Rust standard library, Option::unwrap_or](https://doc.rust-lang.org/std/option/enum.Option.html#method.unwrap_or)

In LMX the first argument to `maybe.orElse` selects the result. Here `current` receives zero and `legacy` receives 42.

```lmx
current :@ maybe.orElse(maybe.some(0) 42)
legacy :@ maybe.orElse(maybe.none() 42)
```

The presence flag is also set for `some(null)`. Rejecting an explicit `null` in the input requires a separate check. See [looking up a JSON field](../reading/json.en.md#reading-example-json-field) and [testing presence explicitly](sys.en.md#operator-read).

If the fallback requires reading a [configuration file](../reading/configuration.en.md#reading-content), supply a reader method to `orElseGet`. Only a missing field requires that call. If [parsing JSON](../reading/json.en.md#reading-example-json-parse) fails, keep [the reason for failure](result.en.md#operator-error).

[All operator groups](../operators.en.md)
