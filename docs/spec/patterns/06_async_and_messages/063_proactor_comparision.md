# 063. Proactor

Сначала программа поручает службе операцию ввода или вывода. Затем обработчик получает уведомление о её завершении вместе с результатом.

## Пример

SubmitRead(fd=3,token=7) затем completion(7,2). Handler не вызывает дополнительное чтение.

**Результат** — ровно один submit и sink(2); completion с чужим token игнорируется.

Провайдер должен действительно поддерживать завершение операции: имитация чтения в handler была бы Reactor. Cancellation/completion races и lifetime буфера остаются обязанностями I/O-адаптера.

## LMX

```lmx
ProactorMessage:
    int: token
    int: bytes
    @: io
    @: completionTarget
    @: sink
    begin:
        io\submitRead(3 7 completionTarget)
    completed:
        if: token = 7
            sink\write(bytes)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

io.submitRead(fd:int,token:int,target:MessageAddress):void — supplied completion I/O provider, выполняющий чтение до отправки completed(token,bytes). Он удерживает буфер до завершения, а completionTarget — живой адрес именно ProactorMessage. sink.write(int):void получает byte count, −1 означает выбранную ошибку. Erlang Ref — тот же корреляционный token.

[Отдельный листинг](examples/lmx/063_proactor.lm3)

## Go

```go
type Completion struct { token, bytes int }
func Proactor(submit func(int, int, chan<- Completion), write func(int)) {
    completed := make(chan Completion, 1)
    submit(3, 7, completed)
    for c := range completed {
        if c.token == 7 { write(c.bytes); return }
    }
}
```

[Отдельный листинг](examples/go/063_proactor.go)

## Erlang

```erlang
proactor(Submit, Write) ->
    Ref = make_ref(), Submit(3, Ref, self()),
    receive {completed, Ref, Bytes} -> Write(Bytes) end.
```

[Отдельный листинг](examples/erlang/063_proactor.erl)

## Сопоставление

От Reactor отличается момент выполнения I/O и содержимое уведомления. Сообщение LMX само не превращает readiness provider в completion provider.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 138 | 11 |
| Go | 214 | 8 |
| Erlang | 106 | 3 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Douglas Schmidt — Proactor and completion dispatch](https://www.dre.vanderbilt.edu/~schmidt/patterns-ace.html) — Операция чтения запускается заранее; обработчик получает уже завершённый результат.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
