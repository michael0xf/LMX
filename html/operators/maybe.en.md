# Optional values

[All operator groups](../operators.en.md)

Group: `maybe`.

Maybe stores a presence flag and a value. some creates a present value and none represents absence; zero and an empty string can be present values. mapOption transforms the contents, while bind continues with a method that itself returns Maybe.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| `maybe\bind` (Maybe) | `bind(input, next)` | Pass a present value to the next method returning Maybe. |
| `maybe\none` | `none()` | Create an absent Maybe. |
| `maybe\some` | `some(value)` | Create Maybe containing a present value of any admitted type, including null. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| `maybe\filterOption` | `filterOption(input, accepts)` | Retain a present Maybe when a predicate accepts its value. |
| `maybe\flattenOption` | `flattenOption(input)` | Remove one level of nested Maybe while retaining the inner container. |
| `maybe\foldOption` | `foldOption(input, whenEmpty, whenPresent)` | Execute one branch for absence or for a present value. |
| `maybe\mapOption` | `mapOption(input, transform)` | Transform a present value into a new Maybe. |
| `maybe\orElse` | `orElse(input, fallback)` | Return the present value or an already evaluated fallback. |
| `maybe\orElseGet` | `orElseGet(input, fallback)` | Return the present value or invoke a nullary fallback. |
| `maybe\orElseOption` | `orElseOption(input, fallback)` | Return the present Maybe or the Maybe produced by a fallback call. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

[All operator groups](../operators.en.md)
