# Results and failures

[All operator groups](../operators.en.md)

Group: `result`.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| [`result\bind`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L70) (Result) | `bind(input, next)` | Continue with a successful Result value and retain an existing failure. |
| [`result\err`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L60) | `err(reason)` | Create a Result carrying a typed failure reason. |
| [`result\ok`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L50) | `ok(value)` | Create a successful Result carrying a typed value. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| [`result\attempt`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L161) | `attempt(operation, args)` | Represent a successful call as ok and a declared failure as err carrying its original failure data. Defaults: `args` — `()`. |
| [`result\foldResult`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L140) | `foldResult(input, onError, onSuccess)` | Execute the success or failure branch with its corresponding value. |
| [`result\mapErr`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L112) | `mapErr(input, transform)` | Transform a failure reason into a new Result. |
| [`result\mapResult`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L100) | `mapResult(input, transform)` | Transform a successful value into a new Result. |
| [`result\orElseResult`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L126) | `orElseResult(input, fallback)` | Handle a failure using a method returning Result. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-failures"></a>
## Named failures and handlers

| Method | Action |
| --- | --- |
| `throws` | Describe the method's finite set of named recoverable failures. |
| `throw` | Finish the call with a named failure and its supplied data. |
| `catch` | Group named handlers under shared DATA. |

[Failures and handlers](../LMX_semantics.en.md#exceptions)

[All operator groups](../operators.en.md)
