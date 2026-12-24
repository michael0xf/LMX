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

The [specification for `std::from_chars`](https://eel.is/c++draft/charconv.from.chars) gives the result two fields. `ec` reports a conversion error and `ptr` shows where parsing stopped. Try this check in C++17.

```cpp
#include <charconv>
#include <initializer_list>
#include <iostream>
#include <string_view>
#include <system_error>

int main() {
    for (std::string_view text : {"0", "x", "7x"}) {
        int value = 0;
        auto end = text.data() + text.size();
        auto [ptr, ec] = std::from_chars(text.data(), end, value);
        if (ec != std::errc{}) {
            std::cout << "invalid\n";
        } else if (ptr != end) {
            std::cout << "tail\n";
        } else {
            std::cout << value << '\n';
        }
    }
}
```

The output is `0`, `invalid` and `tail` in order. The parser read 7 successfully but consumed only part of the [input text](pattern.en.md#operator-match).

In LMX the choice depends on where you want to handle the outcome. You can save `result.err(reason)` for later inspection. [`throw`](../LMX_semantics.en.md#exceptions) ends the call and transfers control to a matching failure handler. For a [missing field](maybe.en.md#operator-absence), a presence flag may suffice.

[All operator groups](../operators.en.md)
