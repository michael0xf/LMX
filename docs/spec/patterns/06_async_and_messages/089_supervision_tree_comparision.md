# 089. Supervision Tree

Родитель наблюдает за дочерней задачей. Если та завершится с ошибкой, родитель решит, можно ли её перезапустить.

## Пример

Первый запуск ребёнка отказывает, второй успешен. Разрешён один restart; повторный отказ останавливает восстановление.

**Результат** — созданы две разные child identities; успешный ребёнок не перезапускается.

Политики бюджета различаются: LMX/Go — один restart за жизнь примера, OTP — один за 60 секунд. Сценарий исполняется внутри этого окна. Recovery внешних эффектов и повтор jobs отдельно.

## LMX

```lmx
SupervisorMessage:
    int: failed
    int: restarts := 0
    @: template
    @: lifecycle
    @: child := 0
    stopped:
        if: failed = 0
            return
        if: node\int\restarts >= 1
            lifecycle\reportExhausted()
            return
        node\int\restarts += 1
        node\@\child := lifecycle\startChild(template)
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

lifecycle.startChild(template):MessageAddress явно создаёт нового прямого ребёнка с копией шаблона/своей ареной; reportExhausted():void сообщает отказ родителю. Lifecycle-провайдер передаёт stopped однократно, только для текущего child и после его полной остановки; события прежних поколений не поступают в этот handler. child — прикладная ссылка, не альтернативный membership registry. Erlang фрагмент — callbacks модуля -behaviour(supervisor), WorkerModule поставляет start_link/0.

[Отдельный листинг](examples/lmx/089_supervision_tree.lm3)

## Go

```go
func Supervise(run func() error) error {
    for attempt:=0; attempt<2; attempt++ {
        done := make(chan error, 1)
        go func() { done <- run() }()
        err := <-done
        if err == nil { return nil }
        if attempt == 1 { return err }
    }
    return nil
}
```

[Отдельный листинг](examples/go/089_supervision_tree.go)

## Erlang

```erlang
start_link(WorkerModule) -> supervisor:start_link(?MODULE, WorkerModule).
init(WorkerModule) ->
    Flags = #{strategy => one_for_one, intensity => 1, period => 60},
    Child = #{id => worker, start => {WorkerModule,start_link,[]},
              restart => transient, shutdown => 5000, type => worker},
    {ok,{Flags,[Child]}}.
```

[Отдельный листинг](examples/erlang/089_supervision_tree.erl)

## Сопоставление

LMX использует штатное отношение прямого родительства; restart strategy остаётся приложением. Erlang OTP поставляет зрелый supervisor; Go пример реализует короткий ограниченный контроллер.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 205 | 14 |
| Go | 181 | 10 |
| Erlang | 269 | 6 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Erlang — Supervisor Behaviour](https://www.erlang.org/doc/system/sup_princ.html) — Родитель наблюдает за прямым ребёнком и ограниченно перезапускает его после отказа.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
