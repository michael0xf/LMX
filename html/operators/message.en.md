# Messages

[All operator groups](../operators.en.md)

Group: `message`.

Messaging separates sending a request from receiving its outcome. A post description specifies an addressed call, reply destinations, and delivery or timeout handlers. The isolated Message graph retains the exchange data.

## Standard methods

| Method | Form | Action |
| --- | --- | --- |
| `message\retryPost` | `retryPost(request, retryOn, attempts, delay, firstDelay, maxDelay, timeoutMs, complete)` | Retry posting under a bounded policy with backoff, timeout and retained final outcome. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-message-operations"></a>
## Message exchange and ownership

A Message owns an isolated graph; an executing Message is called a Thread. Postal forms describe calls and how their outcomes are handled.

| Method or exchange component | Action |
| --- | --- |
| `post` | Prepare and publish a message-exchange description. |
| `ask` | Specify an addressed ordinary call. |
| `answer` | Specify destinations for the call's result. |
| `timeout` | Set the waiting time. |
| `undelivered` | Handle inability to deliver the request before execution. |
| `unanswered` | Handle expiration of the reply wait. |
| `send` | Send a message through the common postal mechanism. |
| `receive` | Receive messages as data under the selected filter. |
| `adopt: msg newParent` | Change a Message's supervising parent after checking ownership of its used branches. |
| `independent: msg newParent` | Prepare a Message transfer by copying used branches whose owners would leave the new ancestor chain. |

[Post and exchange outcomes](../LMX_semantics.en.md#thread-message-api) · [Ownership and transfer](../LMX_semantics.en.md#eternal)

[All operator groups](../operators.en.md)
