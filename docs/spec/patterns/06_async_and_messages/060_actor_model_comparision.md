# 060. Actor Model

Актор хранит собственное состояние и обрабатывает адресованные ему сообщения по очереди.

## Пример

Два клиента отправляют add(2) и add(5) в один счётчик из состояния 0.

**Результат** — после подтверждённого выполнения обеих операций read возвращает 7 при любом порядке их admission.

Нет общего sender-clock порядка, exactly-once delivery или автоматического rollback. Повтор add после потерянного ответа может удвоить эффект.

## LMX

```lmx
CounterMessage:
    int: delta
    int: total := 0
    return: int
    add:
        node\int\total += delta
        return: read()
    read:
        return: node\int\total
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

LMX создаёт один CounterMessage; add/read — обычные методы в адресованных post requests. Общий sender ожидает два семантических результата перед read. В Go каждая команда содержит отдельный reply channel; в Erlang From/Ref коррелируют ответы. После обновления add вызывает уже показанный read: это обычный локальный вызов того же владельца, без нового письма.

[Отдельный листинг](examples/lmx/060_actor_model.lm3)

## Go

```go
type Command struct { delta int; read bool; reply chan int }
func Counter(in <-chan Command) {
    total := 0
    for c := range in {
        if !c.read { total += c.delta }
        c.reply <- total
    }
}
```

[Отдельный листинг](examples/go/060_actor_model.go)

## Erlang

```erlang
counter(Total) ->
    receive
        {add, Delta, From, Ref} ->
            Next = Total + Delta, From ! {Ref, Next}, counter(Next);
        {read, From, Ref} ->
            From ! {Ref, Total}, counter(Total)
    end.
```

[Отдельный листинг](examples/erlang/060_actor_model.erl)

## Сопоставление

Message непосредственно соответствует выбранной actor-модели: один владелец mutable graph и последовательное исполнение. Структурный callable и транспорт не создают общего mutable heap между владельцами.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 100 | 9 |
| Go | 141 | 8 |
| Erlang | 144 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Erlang — Concurrent Programming](https://www.erlang.org/doc/system/conc_prog.html) — Владелец изолированного состояния принимает целые операции через сообщения.
- [Go — Effective Go concurrency](https://go.dev/doc/effective_go) — Владелец изолированного состояния принимает целые операции через сообщения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
