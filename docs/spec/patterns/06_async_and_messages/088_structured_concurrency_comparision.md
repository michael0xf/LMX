# 088. Structured Concurrency

Родительская задача отвечает за завершение дочерних. При выходе из общей области работы она дожидается их окончания.

## Пример

Дочерние задачи возвращают 2 и 3: итог 5. Если первая отказывает, вторая получает stop request; scope завершается только после обоих stopped notifications.

**Результат** — успех даёт 5. При ошибке ошибка возвращается после завершения обеих задач; живого ребёнка за границей scope нет.

Parent-child hierarchy сама по себе не вычисляет join результата. Зависшая некооперативная Go задача задержит scope; LMX применяет свой close/watchdog профиль; Erlang shutdown может не выполнить пользовательский finally. В этом ограниченном fixture scope вызывается один раз в отдельном новом collector process с пустым mailbox; в него поступают только результаты и DOWN двух созданных monitored children. Для использования в общем mailbox необходимы scope correlation и фильтрация своих monitor references; показанный gather такой общей маршрутизацией не является.

## LMX

**Статус:** Историческая запись выбора вхождения: владелец и номера требуют проверки по ASTRA-OCC-1213. Этот LMX-пример не принят для нового P0.

```lmx
# Historical square occurrence selection; owner and occurrence indices await review.
ScopeMessage:
    int: childId ok value
    []int: seen := [0 0]
    int:
        remaining := 2
        failed := 0
        total := 0
    @: lifecycle result
    stopped:
        if: node\[]int\seen[childId] = 1
            return
        node\[]int\seen[childId] := 1
        if: ok = 0
            node\[3]int\failed := 1
            lifecycle\requestStopChildren()
        if: ok = 1
            node\[3]int\total += value
        node\[3]int\remaining -= 1
        if: node\[3]int\remaining = 0
            result\finish(1 - node\[3]int\failed, node\[3]int\total)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

Хост запускает двух дочерних исполнителей `ScopeMessage`. Каждый сообщает `stopped` только после освобождения своих ресурсов и завершения. Поле `seen` позволяет учесть сообщение от каждого ребёнка один раз.

Первый отказ запускает `requestStopChildren()`. Итог отправляется через `result\finish` только после двух сообщений о завершении. При `ok=0` накопленная сумма не считается успешным результатом. Так родитель ждёт завершения всех детей, даже когда один из них отказал.

[Отдельный листинг](examples/lmx/088_structured_concurrency.lm3)

## Go

```go
import ("context"; "sync")
type Outcome struct { value int; err error }
func Scope(a, b func(context.Context) (int, error)) (int, error) {
    ctx, cancel := context.WithCancel(context.Background()); defer cancel()
    out := make(chan Outcome, 2)
    var wg sync.WaitGroup
    for _, fn := range []func(context.Context)(int,error){a,b} {
        wg.Add(1)
        go func(f func(context.Context)(int,error)) {
            defer wg.Done(); v,e := f(ctx); out <- Outcome{v,e}
        }(fn)
    }
    total := 0; var first error
    for i:=0; i<2; i++ {
        r := <-out
        if r.err != nil && first == nil { first = r.err; cancel() }
        total += r.value
    }
    wg.Wait(); return total, first
}
```

Две goroutine выполняют действия с общим контекстом отмены. Первый отказ вызывает `cancel()`, но каждое действие должно само отреагировать на отмену. `WaitGroup` удерживает выход из `Scope`, пока оба действия не завершатся.

[Отдельный листинг](examples/go/088_structured_concurrency.go)

## Erlang

```erlang
scope(A, B) ->
    Parent = self(),
    Children = [spawn_monitor(fun() -> Parent ! {result,self(),F()} end) || F <- [A,B]],
    gather(Children, 0, none).
gather([], Total, none) -> {ok,Total};
gather([], _, Error) -> {error,Error};
gather(Children, Total, Error) ->
    receive
        {result,_,{ok,V}} -> gather(Children, Total+V, Error);
        {result,_,{error,E}} ->
            [exit(P,shutdown) || {P,_} <- Children], gather(Children, Total, E);
        {'DOWN',Ref,process,_,normal} ->
            gather(lists:keydelete(Ref,2,Children), Total, Error);
        {'DOWN',Ref,process,_,Reason} ->
            Rest = lists:keydelete(Ref,2,Children),
            [exit(P,shutdown) || {P,_} <- Rest],
            gather(Rest, Total, case Error of none -> Reason; _ -> Error end)
    end.
```

Для каждого действия создаётся процесс под наблюдением. При отказе `gather` посылает остальным `shutdown` и продолжает ждать сообщений `DOWN`, подтверждающих завершение.

Пример запускает `scope` один раз в отдельном процессе с пустой почтой. Туда приходят только результаты и `DOWN` двух созданных детей. Для общей почты потребовалась бы дополнительная фильтрация по ссылкам наблюдения; здесь изоляцию обеспечивает отдельный процесс.

[Отдельный листинг](examples/erlang/088_structured_concurrency.erl)

## Сопоставление

LMX использует уже описанную иерархию Message и добавляет явный result barrier. Go показывает cooperative cancellation, Erlang — monitor и принудительный shutdown; эти способы отмены не тождественны.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 434 | 21 |
| Go | 517 | 20 |
| Erlang | 602 | 18 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Go — Pipelines and cancellation](https://go.dev/blog/pipelines) — Родитель ограничивает время жизни двух дочерних задач своим scope и дожидается обеих даже при ошибке.
- [Erlang — Supervision principles](https://www.erlang.org/doc/system/sup_princ.html) — Родитель ограничивает время жизни двух дочерних задач своим scope и дожидается обеих даже при ошибке.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
