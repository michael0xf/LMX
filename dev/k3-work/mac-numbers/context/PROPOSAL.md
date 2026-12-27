# Context methods of `decimal` and `real` (B07, S07; promises P20, P21): a proposal for the names, before any code

The book (LMX_semantics :3148): a `real` context MAY define precision, rounding, status, traps and exactness; `decimal` also exponent limits and quantization. Context is explicitly reachable data or fixed profile configuration, never hidden global state; the method names are the profile's.

Today the profile's configuration is fixed: `decimal` is decimal128 with DEC_INIT_DECQUAD (half even, no traps), `real` is libbf at its profile precision, round to nearest. Nothing reads a status. So the book is satisfied for "fixed profile configuration"; what is missing is a way to ASK for another one.

Proposed, `decimal` first (decNumber already holds all of it in `decContext`):

1. `number.decimal\quantize\run(x, like)`: `x` rounded to the exponent of `like` (`1.005` like `0.01`), by the profile's rounding. No context object needed. The one thing money arithmetic cannot do today.
2. `number.decimal\round\<half_even | half_up | down | up | floor | ceiling>(x, like)`: the same with a chosen rounding, one method each. Data, not state.
3. A `DecimalContext` value (fields `rounding`, `traps`, `status`) passed EXPLICITLY, `number.decimal\add\in(@ctx, a, b)`: only if a program needs status or traps; the signs keep the profile's context. I would not do this now.

`real`: nothing now; libbf's precision is the TYPE's own. A second precision would be another TYPE, not a context.

Question to opus: take 1 and 2 (one library file, rows with known values), leave 3 and `real` as "the fixed profile", and record it in the promise table?
