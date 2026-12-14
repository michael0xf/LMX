# 109. Request-Response / Ask

A client sends a request and continues to handle messages. What happens if the answer arrives after the deadline?

## Example

The first request times out. The client starts a second request and only then gets the reply to the first. A status query must still receive an answer while a request is active.

Each request has a unique `token`. A reply with token 1 is late, while the reply with token 2 carries the expected value **12**. The first request times out once and the second returns one result.

## LMX

**Status:** OCC occurrence selection requires new P0 support; this LMX example has not yet been validated with the new syntax.

The timer sends `expire(token)` as a separate message. A service reply reaches `received`. Both handlers check the token against the active request. In `finished`, status 0 means success and 1 means timeout. The value field is meaningful only on success.

```lmx
# OCC occurrence selection requires new P0 support; not yet validated.
# Handle one pending business request. Ordinary post owns transport correlation.
AskReply:
    i64: token := 0
    int: value := 0

AskClientMessage:
    int: value
    i64: token
    @AskReply: response
    @: service timer selfAddress events
    int: active := 0
    i64:
        next := 0
        current := 0
    start:
        if: node\(1)int\active = 1
            events\rejected(1)
            return
        if: node\(1)i64\next = 9223372036854775807
            events\rejected(2)
            return
        node\(1)i64\next += 1
        node\(1)i64\current := node\(1)i64\next
        node\(1)int\active := 1
        timer\schedule(node\(1)i64\current selfAddress)
        post:
            ask:
                service\compute(token := node\(1)i64\current, value := value)
            answer:
                selfAddress\received
    received:
        if: node\(1)int\active = 0 || response\i64\token != node\(1)i64\current
            return
        node\(1)int\active := 0
        events\finished(response\i64\token 0 response\int\value)
    expire:
        if: node\(1)int\active = 0 || token != node\(1)i64\current
            return
        node\(1)int\active := 0
        events\finished(token 1 0)
    query:
        events\status(node\(1)int\active node\(1)i64\current)

AskServiceMessage:
    i64: token
    int: value
    return: @AskReply
    compute:
        @AskReply: result := (i64: token := 0; int: value := 0)
        result\i64\token := token
        result\int\value := value * 2
        return: result
```

[Source](examples/lmx/109_request_response_ask.lm3)

## Go

In Go the channel loop receives replies and timer events. In Erlang the client process receives them and `send_after` schedules the timeout.

```go
type AskReply struct { Token int64; Value int }
type AskEvent struct { Kind int; Token int64; Value int; Reply AskReply }
type AskPorts struct {
    Compute func(int64, int)
    Schedule func(int64)
    Finished func(int64, bool, int)
    Rejected func(int)
    Status func(bool, int64)
}
func RunAsk(in <-chan AskEvent, p AskPorts) {
    var next, current int64
    active := false
    for event := range in {
        switch event.Kind {
        case 0:
            if active { p.Rejected(1); continue }
            if next == 9223372036854775807 { p.Rejected(2); continue }
            next++; current = next; active = true
            p.Schedule(current)
            p.Compute(current, event.Value)
        case 1:
            if active && event.Reply.Token == current {
                active = false
                p.Finished(current, false, event.Reply.Value)
            }
        case 2:
            if active && event.Token == current {
                active = false
                p.Finished(current, true, 0)
            }
        case 3:
            p.Status(active, current)
        }
    }
}
func DoubleReply(token int64, value int) AskReply {
    return AskReply{Token: token, Value: value * 2}
}
```

[Source](examples/go/109_request_response_ask.go)

## Erlang

```erlang
ask_client(Service, Observer, Delay) ->
    ask_loop(Service, Observer, Delay, 0, 0, false).
ask_loop(Service, Observer, Delay, Next, Current, Active) ->
    receive
        {start, _} when Active ->
            Observer ! {rejected, 1},
            ask_loop(Service, Observer, Delay, Next, Current, Active);
        {start, _} when Next =:= 9223372036854775807 ->
            Observer ! {rejected, 2},
            ask_loop(Service, Observer, Delay, Next, Current, Active);
        {start, Value} ->
            Token = Next + 1,
            erlang:send_after(Delay, self(), {expire, Token}),
            Service ! {compute, self(), Token, Value},
            ask_loop(Service, Observer, Delay, Token, Token, true);
        {computed, Current, Value} when Active ->
            Observer ! {finished, Current, false, Value},
            ask_loop(Service, Observer, Delay, Next, Current, false);
        {expire, Current} when Active ->
            Observer ! {finished, Current, true, 0},
            ask_loop(Service, Observer, Delay, Next, Current, false);
        query ->
            Observer ! {status, Active, Current},
            ask_loop(Service, Observer, Delay, Next, Current, Active);
        stop -> ok;
        _ -> ask_loop(Service, Observer, Delay, Next, Current, Active)
    end.
ask_service() ->
    receive
        {compute, From, Token, Value} ->
            From ! {computed, Token, Value * 2}, ask_service();
        stop -> ok
    end.
```

[Source](examples/erlang/109_request_response_ask.erl)

## What the example shows

Each client admits one active request. A busy client or an exhausted token counter rejects new requests. Duplicate events cannot create a second result. A timeout stops the local wait, but the service may still perform the work. After a restart a fresh client identity keeps old replies separate.

## Source size

| Language | Non-whitespace characters | Nonblank lines |
| --- | ---: | ---: |
| LMX | 1099 | 51 |
| Go | 799 | 38 |
| Erlang | 1024 | 33 |

[Counting rules](../COMPARISON_METHODOLOGY.en.md)

## Sources

- [Go specification: channel and select](https://go.dev/ref/spec)
- [Erlang gen_statem: asynchronous requests](https://www.erlang.org/doc/apps/stdlib/gen_statem.html)

[Message delivery in LMX](../MESSAGE_HTTP_PROFILE.md)
