# 061. Active Object

Активный объект принимает запрос сейчас, а выполняет его позже. Вызвавшая сторона может в это время заниматься другой работой.

## Пример

Клиент отправляет compute(6); отдельный исполнитель вычисляет удвоение и доставляет 12.

**Результат** — Submit не исполняет compute на полосе клиента; получен один результат 12.

Отмена, timeout и прекращение service требуют lifecycle policy. Завершение scope клиента не должно оставлять callback на умерший стек; destination здесь долгоживущий Message.

## LMX

```lmx
ClientMessage:
    @: service
    @: sink
    start:
        post:
            ask:
                service\compute(value := 6)
            answer:
                sink\accept

ServiceMessage:
    int: value
    return: int
    compute:
        return: value * 2
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

sink.accept(int):void — supplied destination, заранее привязанный в answer. service — отдельно созданный Message. post дерево выведено из нормативного ask/answer контракта; буквального parser fixture в исходной документации нет. В Go Submit может ждать admission в unbuffered queue, но не завершения compute.

[Отдельный листинг](examples/lmx/061_active_object.lm3)

## Go

```go
type Request struct { value int; reply chan int }
type Active chan Request
func NewActive() Active {
    a := make(Active)
    go func() { for r := range a { r.reply <- r.value * 2 } }()
    return a
}
func (a Active) Submit(value int) <-chan int {
    reply := make(chan int, 1)
    a <- Request{value, reply}; return reply
}
```

[Отдельный листинг](examples/go/061_active_object.go)

## Erlang

```erlang
active() ->
    receive
        {compute, Value, From, Ref} ->
            From ! {Ref, Value * 2}, active();
        stop -> ok
    end.
submit(Pid, Value) ->
    Ref = make_ref(), Pid ! {compute, Value, self(), Ref}, Ref.
result(Ref) -> receive {Ref, Value} -> Value end.
```

[Отдельный листинг](examples/erlang/061_active_object.erl)

## Сопоставление

В LMX транспорт обычного вызова уже описан через post. Go выделяет request/reply object; Erlang использует envelope с Ref. Методы результата не выбираются заново по списку слушателей.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 143 | 14 |
| Go | 247 | 11 |
| Erlang | 194 | 9 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Douglas Schmidt — Active Object and concurrency patterns](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Вызов ставит операцию в очередь владельца и отделён от её исполнения.
- [Erlang — gen_server behaviour](https://www.erlang.org/doc/system/gen_server_concepts.html) — Вызов ставит операцию в очередь владельца и отделён от её исполнения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
