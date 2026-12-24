# Results and failures

[All operator groups](../operators.en.md)

Group: `result`.

`Result` holds either a successful value `ok` or a reason for failure `err`. `foldResult` chooses a handler for the outcome it finds.

Use `mapResult` to transform the value and `mapErr` to transform the reason. To continue after success with a method that returns a `Result`, use `bind`.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| `result.bind` (Result) | `bind(input, next)` | Continue with a successful Result value and retain an existing failure. |
| `result.err` | `err(reason)` | Create a Result carrying a typed failure reason. |
| `result.ok` | `ok(value)` | Create a successful Result carrying a typed value. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| `result.attempt` | `attempt(operation, args)` | Represent a successful call as ok and a declared failure as err carrying its original failure data. Defaults: `args` — `()`. |
| `result.foldResult` | `foldResult(input, onError, onSuccess)` | Execute the success or failure branch with its corresponding value. |
| `result.mapErr` | `mapErr(input, transform)` | Transform a failure reason into a new Result. |
| `result.mapResult` | `mapResult(input, transform)` | Transform a successful value into a new Result. |
| `result.orElseResult` | `orElseResult(input, fallback)` | Handle a failure using a method returning Result. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-failures"></a>
## Named failures and handlers

| Method | Action |
| --- | --- |
| `throws` | Describe the method's finite set of named recoverable failures. |
| `throw` | Finish the call with a named failure and its supplied data. |
| `catch` | Group named handlers under a common header. Each call owns its inputs. |

[Failures and handlers](../LMX_semantics.en.md#exceptions)

<a id="operator-error"></a>
### Where did parsing stop?

Suppose a [configuration file](../reading/configuration.en.md#reading-content) contains a repeat count. The string `0` specifies a number, `x` starts with a letter, and `7x` has trailing text. Returning zero in every doubtful case would lose the reason for failure.

![Reading 7x consumes one digit and leaves the letter x.](../figures/result-parse.en.svg)

“The member `ptr` of the return value points to the first character not matching the pattern…” [C++ draft, from_chars](https://eel.is/c++draft/charconv.from.chars)

In LMX, counting the leading digits gives the same position. Decimal digits occupy codes 48 through 57 in [ASCII](../reading/unicode-text.en.md#reading-content). The [bounds check](basic.en.md#operator-guard) comes first, so the loop never reads past the end of the string.

```lmx
PrefixLength:
    return: int
    run:
        text :[]char "7x"
        i :int 0
        while: i < length(text) && text[i] >= 48 && text[i] <= 57
            i += 1
        return: i
```

`PrefixLength.run()` returns 1 for `"7x"`, the index of `x`. For `"0"` it also returns 1, but now that index equals the length of the text. Compare three outcomes of [checking the field](pattern.en.md#operator-match).

- `"x"` has no leading digit. Return `result.err("digit")`.
- `"7x"` has trailing characters. Return `result.err("tail")`.
- `"0"` represents a valid number. After conversion return `result.ok(0)`.

For a longer string of digits you still need to check [whether the number fits the chosen type](../reading/big-integers.en.md#reading-content). A `Result` can be stored for later inspection. A [named failure](../LMX_semantics.en.md#exceptions) ends the current call immediately. A [missing field](maybe.en.md#operator-absence) may need only a `Maybe`.

[All operator groups](../operators.en.md)
