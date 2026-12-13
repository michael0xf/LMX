# Results and failures

[All operator groups](../operators.en.md)

Group: `result`.

Result stores one of two outcomes: an ok value or an err reason. mapResult handles success, mapErr handles the failure reason, and bind continues a successful computation. foldResult selects the handler for the actual outcome.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| `result\bind` (Result) | `bind(input, next)` | Continue with a successful Result value and retain an existing failure. |
| `result\err` | `err(reason)` | Create a Result carrying a typed failure reason. |
| `result\ok` | `ok(value)` | Create a successful Result carrying a typed value. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| `result\attempt` | `attempt(operation, args)` | Represent a successful call as ok and a declared failure as err carrying its original failure data. Defaults: `args` — `()`. |
| `result\foldResult` | `foldResult(input, onError, onSuccess)` | Execute the success or failure branch with its corresponding value. |
| `result\mapErr` | `mapErr(input, transform)` | Transform a failure reason into a new Result. |
| `result\mapResult` | `mapResult(input, transform)` | Transform a successful value into a new Result. |
| `result\orElseResult` | `orElseResult(input, fallback)` | Handle a failure using a method returning Result. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-failures"></a>
## Named failures and handlers

| Method | Action |
| --- | --- |
| `throws` | Describe the method's finite set of named recoverable failures. |
| `throw` | Finish the call with a named failure and its supplied data. |
| `catch` | Group named handlers under a common header. Each call owns its inputs. |

[Failures and handlers](../LMX_semantics.en.md#exceptions)

[All operator groups](../operators.en.md)
