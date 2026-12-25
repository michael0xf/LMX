# Messages

[All operator groups](../operators.en.md) · [Application text API](basic.en.md#agent-api)

Group: `message`.

Sending a request and receiving its reply are separate actions. A `post` describes whom to call, where to put the result and how to handle a missing recipient or a late reply. The isolated [Message](../LMX_semantics.en.md#messages) graph holds the exchange data.

## Standard methods

| Method | Form | Action |
| --- | --- | --- |
| `message.retryPost` | `retryPost(request, retryOn, attempts, delay, firstDelay, maxDelay, timeoutMs, complete)` | Retry posting under a bounded policy with backoff, timeout and retained final outcome. |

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

<a id="operator-reply"></a>
### Two paths for a single request

Suppose a worker must add [three numbers](basic.en.md#operator-loop) for a client. One [queue](../reading/arrays-lists.en.md#reading-content) in the diagram carries the numbers 3, 5 and 7 to the worker. The other carries their sum, 15, back to the client.

![One queue carries 3, 5 and 7 to the worker. The other carries 15 back.](../figures/message-reply.en.svg)

A single `post` describes both directions of the exchange. The `Sum\add` method on `worker` takes three integers. The `Report\save` method on `client` takes one integer and saves the result.

```lmx
post:
    ask:
        worker\Sum\add(3 5 7)
    answer:
        client\Report\save
```

The `ask` entry supplies a call with all its arguments. The `answer` entry specifies a destination without parentheses. When the result arrives, `save` receives 15. Adding a second [reply destination](../LMX_semantics.en.md#thread-message-api) sends the result of a single addition to both.

A delivery failure before execution invokes `undelivered`. A [reply timeout](../reading/events-async.en.md#reading-example-events-async-timeout) invokes `unanswered`. The worker may already have completed the job. Take this into account when [retrying a request](../LMX_semantics_guide.en.md#post-transport).

[Graph ownership](../LMX_semantics.en.md#one-owner-one-active-turn) · [One turn of the event loop](../reading/events-async.en.md#reading-example-events-async-turn)

[All operator groups](../operators.en.md)
