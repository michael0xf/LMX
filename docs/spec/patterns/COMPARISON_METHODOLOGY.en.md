# How to compare the examples

Each task defines its inputs and the result that every solution should produce. Start with those.
In [Adapter](04_adapter_comparison.en.md), for instance, we want 8 − 3. The older library accepts its arguments
in reverse order. In every language the adapter must give the caller **5** when passed the numbers in the usual order.

Equal numbers alone may hide a difference in behaviour. In [Memento](17_memento_comparison.en.md) we need to
recover two earlier states after further changes. The result includes both digits to make both restorations visible.

## What the solution includes

- **An application example** uses existing operations. It shows the data, the order of actions and how failures are handled.
- **An implementation** shows the algorithm behind an operation. Its size is counted separately.
- **A protocol** describes an exchange of messages. When the program calls a database or a timer, the example
  specifies what that service must do. The service itself lies outside the example.

Check which part of the work belongs to a library before comparing the listings. Calling a search function
and implementing the search solve different parts of the problem. The [index of common operations](COMMON_OPERATION_DEPENDENCIES.md)
connects the two.

## Reading LMX

A structure brings together fields (`DATA`) and methods. The method body (`CODE`) works with these fields and
local variables. The call shown next to a listing binds arguments to fields and returns the result.
The [section on calls](../LMX_semantics.en.md#structural-call) explains how this works.

You may see two ways to express the same algorithm. A procedural version spells out the steps.
A functional version expresses them through operations passed as arguments. Compare each version separately.

In the message examples `post` sends a request and associates it with the reply.
Each recipient owns its data and handles requests one at a time. The [message description](MESSAGE_HTTP_PROFILE.md)
explains which work belongs to the application.

## Reading the numbers

The main measure counts non-whitespace Unicode characters in the listing. Thus `a + b` and `a+b` both count as 3.
Declarations, imports, comments, helpers and lists of possible failures (`throws`) all count.
When a failure list is copied, we count the written `copy` expression.

Explanations and calls shown outside the listing are excluded. Alternative implementations are counted separately.
Where a table gives line counts, check the heading. Physical lines include blank lines, while nonblank lines count only lines with text.

In the basic patterns the LMX listing provides the denominator. A solution with 300 non-whitespace characters
compared with 200 for LMX has a ratio of **1.5**. Summary tables underline the minimum among comparable solutions
in green. Ties share the marking.

Use the counts to find where two solutions differ, then read both to see why. Performance and memory use
require separate measurements.
