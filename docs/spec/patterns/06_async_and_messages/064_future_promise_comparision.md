# 064. Future / Promise

Обещание позволяет передать результат позже. У того, кто ждёт ответ, заранее есть способ его получить.

## Пример

Два клиента запрашивают результат до resolve(7), третий — после. Повтор resolve(9) отклоняется.

**Результат** — три клиента получают 7; resolve принимает только первое значение.

Ошибка, cancellation, срок жизни, удаление потерянных клиентов и распределённая доставка — отдельные расширения. «Отклоняется» в сценарии означает отсутствие изменения, без отдельного error reply.

## LMX

```lmx
FutureMessage:
    int: requestId
    int: next
    int: ready := 0
    int: value := 0
    @: waiters
    @: replies
    reply:
        replies\send(requestId node\int\value)
    get:
        if: node\int\ready = 1
            reply()
            return
        waiters\push(requestId)
    resolve:
        if: node\int\ready = 1
            return
        node\int\value := next
        node\int\ready := 1
        while: waiters\size() > 0
            reply(waiters\pop())
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

waiters — supplied owner-local FIFO ID; replies.send(id,value):void доставляет ответ живому клиентскому Message. Это явно выбранный future protocol, не встроенный тип Future LMX; callback не ссылается на завершённый кадр. Повтор resolve игнорируется без изменения результата во всех трёх версиях. Общий reply полностью включён в листинг и подсчёт. reply() получает requestId явно, а reply(waiters\pop()) получает очередной ID позиционно; оба читают текущее node\value.

[Отдельный листинг](examples/lmx/064_future_promise.lm3)

## Go

```go
import "sync"
type Future struct { once sync.Once; done chan struct{}; value int }
func NewFuture() *Future { return &Future{done: make(chan struct{})} }
func (f *Future) Resolve(value int) {
    f.once.Do(func() { f.value = value; close(f.done) })
}
func (f *Future) Get() int { <-f.done; return f.value }
```

[Отдельный листинг](examples/go/064_future_promise.go)

## Erlang

```erlang
future(pending, Waiters) ->
    receive
        {get, From, Ref} -> future(pending, [{From,Ref}|Waiters]);
        {resolve, Value} ->
            [P ! {R,Value} || {P,R} <- Waiters], future({ready,Value}, [])
    end;
future({ready,Value}, []) ->
    receive
        {get, From, Ref} -> From ! {Ref,Value}, future({ready,Value}, []);
        {resolve, _} -> future({ready,Value}, [])
    end.
```

[Отдельный листинг](examples/erlang/064_future_promise.erl)

## Сопоставление

LMX/Erlang сохраняют ожидающих у владельца. Go close(done) одновременно публикует значение и разблокирует читателей по контракту каналов; это не polling.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 267 | 21 |
| Go | 256 | 7 |
| Erlang | 292 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — Однократно завершённый результат доступен всем ожидающим и поздним читателям.
- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — Однократно завершённый результат доступен всем ожидающим и поздним читателям.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
