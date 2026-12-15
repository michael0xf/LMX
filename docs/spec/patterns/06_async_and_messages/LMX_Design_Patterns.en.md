# LMX: Asynchrony, workers and Message

Go illustrates channels and goroutines; Erlang illustrates isolated processes, mail and OTP supervision. They are characteristic controls for LMX Message. Comparisons distinguish logical workers, OS threads, readiness and completed I/O.

15 comparisons cover basic workers/Message, structured concurrency, supervision, MapReduce and four explicit application protocols 109–112. Message keeps ordinary execution; physically blocking native operations remain at the L2 boundary.

## Files

- [Markdown](LMX_Comparison_06_async_and_messages.md)
- [Excel](LMX_Comparison_06_async_and_messages.xlsx)
- [PDF](LMX_Comparison_06_async_and_messages.pdf)
- [CSV](LMX_Comparison_06_async_and_messages.csv)

## Catalog

### 058. [Thread Pool](058_thread_pool_comparision.en.md)

A bounded set of workers is reused for a sequence of jobs.

**Scenario:** Two workers process four jobs 1,2,3,4, computing their squares.

**Observation:** The result multiset is {1,4,9,16}; no more than two workers are active. Reply order is unspecified.

LMX bounds logical workers; the ordinary Thread scheduler determines OS-thread mapping. Go goroutines and Erlang processes likewise are not dedicated OS threads.

### 059. [Producer-Consumer](059_producer_consumer_comparision.en.md)

A producer and consumer communicate through a queue while preserving one sender order.

**Scenario:** One producer sends 1,2,3 and then finish. The consumer sums the values.

**Observation:** After finish the result is 6; each item is consumed once in this failure-free local scenario.

LMX and Erlang make the consumer an owner of state; Go uses a channel between producer and caller goroutines. The Go buffer is bounded at two; the base mailbox does not acquire that limit automatically.

### 060. [Actor Model](060_actor_model_comparision.en.md)

An isolated state owner receives complete operations through messages.

**Scenario:** Two clients send add(2) and add(5) to one counter initially at zero.

**Observation:** After both operations are confirmed complete, read returns 7 in either admission order.

Message directly realizes this actor model: one mutable-graph owner and serial execution. Structural callables and transport do not create a shared mutable heap across owners.

### 061. [Active Object](061_active_object_comparision.en.md)

Invocation queues an operation for its owner and is separated from execution.

**Scenario:** The client submits compute(6); a separate executor doubles it and delivers 12.

**Observation:** Submit does not execute compute on the client lane; one result 12 is delivered.

LMX already specifies transport of ordinary calls through post. Go uses a request/reply object; Erlang uses an envelope with Ref. Result destinations are not rediscovered through listener enumeration.

### 062. [Reactor](062_reactor_comparision.en.md)

Descriptor readiness triggers a handler that performs a nonblocking read itself.

**Scenario:** A provider reports ready(fd=3); ReadReady(3) returns 2 bytes, then would-block=0.

**Observation:** The first readiness event performs a read and emits sink(2); would-block does not close the connection.

An LMX readiness notification becomes a Message. The Reactor distinction is preserved: the handler reads actual bytes after notification. Go/Erlang loops show the same adapter boundary.

### 063. [Proactor](063_proactor_comparision.en.md)

Reading is initiated in advance; the handler receives an already completed result.

**Scenario:** SubmitRead(fd=3,token=7), then completion(7,2). The handler does not perform another read.

**Observation:** Exactly one submit and sink(2); a completion with a different token is ignored.

It differs from Reactor in when I/O happens and what the notification contains. An LMX Message does not itself turn a readiness provider into a completion provider.

### 064. [Future / Promise](064_future_promise_comparision.en.md)

A once-completed result is available to current waiters and later readers.

**Scenario:** Two clients request the result before resolve(7), and a third after it. A second resolve(9) is rejected.

**Observation:** All three clients receive 7; resolve accepts only the first value.

LMX/Erlang retain waiters at the owner. Go close(done) publishes the value and releases readers under channel synchronization; it is not polling.

### 071. [Half-Sync / Half-Async](071_half_sync_half_async_comparision.en.md)

Asynchronous ingress is separated by a queue from synchronous processing and response delivery.

**Scenario:** Ingress delivers frames 3 and 4; a worker computes each square synchronously; the writer receives 9 and 16.

**Observation:** Processing does not run inside the I/O callback; the writer receives 9,16.

Independent Messages and mail express the role separation. A Go channel connects the async-facing layer to a synchronous worker; Erlang separates the worker process from the sender.

### 088. [Structured Concurrency](088_structured_concurrency_comparision.en.md)

A parent bounds two child tasks to its scope and waits for both even after a failure.

**Scenario:** Children return 2 and 3: result 5. If one fails, the other receives a stop request; scope finishes only after both stopped notifications.

**Observation:** Success yields 5. A failure is returned only after both tasks finish; no live child outlives the scope.

LMX uses its existing Message hierarchy and adds an explicit result barrier. Go shows cooperative cancellation; Erlang uses monitors and shutdown signals. These cancellation mechanisms are not identical.

### 089. [Supervision Tree](089_supervision_tree_comparision.en.md)

A parent monitors its direct child and restarts it after failure under a bounded policy.

**Scenario:** The first child launch fails and the second succeeds. Allow one restart; a second failure stops recovery.

**Observation:** Two distinct child identities are created; a successful child is not restarted.

LMX uses ordinary direct parenthood; restart strategy remains application policy. Erlang OTP supplies a supervisor; the Go example implements a small bounded controller.

### 090. [MapReduce](090_map_reduce_comparision.en.md)

Map emits keys, shuffle routes them to owners, and reduce combines values per key.

**Scenario:** Two partitions [1,2] and [3,4] are grouped by parity. Map emits (n mod 2,1); reduce counts values.

**Observation:** Result {0:2,1:2}. Final reads occur after four acknowledged reduce operations.

LMX expresses shuffle as explicit selection of the key owner Message; Go channels and Erlang mail carry keys. This exposes map/group/reduce without claiming to implement the distributed Google MapReduce engine.

### 109. [Request-Response / Ask](109_request_response_ask_comparision.en.md)

A client sends a request and continues to handle messages. What happens if the answer arrives after the deadline?

Each request has a unique `token`. A reply with token 1 is late, while the reply with token 2 carries the expected value **12**. The first request times out once and the second returns one result.

### 110. [Become / Selective Stash](110_become_selective_stash_comparision.en.md)

When a handler changes mode, it can defer work while continuing to accept commands, queries and replies.

After `become(1)` the jobs produce **4** and **6** in order. If the handler stops earlier, it processes `stop` immediately, rejects the remaining jobs and clears the queue.

### 111. [Phased Message Lifecycle](111_phased_message_lifecycle_comparision.en.md)

A parent shuts down in stages. It must collect the results of its children and observe their termination while it can still process messages.

The parent waits for both replies and requests shutdown of its children. Only after receiving two `stopped` notifications does it publish **one final result** and stop itself.

### 112. [External Blocking Adapter](112_external_blocking_adapter_comparision.en.md)

A library call may occupy a thread for a long time. An external worker can make that call while the main handler continues to receive messages.

`active` remains 1 until completion arrives. The handler accepts **exactly one result**, releases the adapter and closes. A message with a stale token has no effect.
