# Optional values

[All operator groups](../operators.en.md)

Group: `maybe`.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| [`maybe\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L30) (Maybe) | `bind(input, next)` | Pass a present value to the next method returning Maybe. |
| [`maybe\none`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L22) | `none()` | Create an absent Maybe. |
| [`maybe\some`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L14) | `some(value)` | Create Maybe containing a present value of any admitted type, including null. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| [`maybe\filterOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L24) | `filterOption(input, accepts)` | Retain a present Maybe when a predicate accepts its value. |
| [`maybe\flattenOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L89) | `flattenOption(input)` | Remove one level of nested Maybe while retaining the inner container. |
| [`maybe\foldOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L80) | `foldOption(input, whenEmpty, whenPresent)` | Execute one branch for absence or for a present value. |
| [`maybe\mapOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L12) | `mapOption(input, transform)` | Transform a present value into a new Maybe. |
| [`maybe\orElse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L41) | `orElse(input, fallback)` | Return the present value or an already evaluated fallback. |
| [`maybe\orElseGet`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L51) | `orElseGet(input, fallback)` | Return the present value or invoke a nullary fallback. |
| [`maybe\orElseOption`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L64) | `orElseOption(input, fallback)` | Return the present Maybe or the Maybe produced by a fallback call. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

[All operator groups](../operators.en.md)
