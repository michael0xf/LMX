# 051. Sharding

Записи распределяют по нескольким хранилищам. Чтобы найти запись, вычисляют номер хранилища по её ключу.

## Пример

Три шарда. Для неотрицательных customerId 7,8,9 вычислить shard=customerId%3 и передать get в соответствующий endpoint.

**Результат** — ключи идут в шарды 1,2,0. Повторный ключ всегда выбирает тот же shard при неизменном наборе.

Число шардов фиксировано и больше нуля; id>=0. Изменение N перемещает ключи, поэтому миграция, metadata epochs и распределённые запросы не покрыты. Это routing core, не готовая система ребалансировки.

## LMX

```lmx
RouterMessage:
    []@: targets
    @: transport
    int: id
    return: @
    get:
        throws: Shard
        if: id < 0 || length(targets) = 0
            throw: Shard()
        int: index := id % length(targets)
        return: transport\get(targets[index], id)
```

RouterMessage владеет таблицей targets и получает запросы. transport.get(target,id) — синхронный профиль документированного HTTP транспорта: target содержит endpoint+route, результат получен после Message intake/исполнения на шарде. Это отдельный явно переданный адаптер, не builtin HTTP singleton.

[Отдельный листинг](examples/lmx/051_sharding.lm3)

## Java

```java
import java.util.List;
interface Transport { Object get(String target,int id); }
final class Router {
    static Object get(List<String> targets,Transport transport,int id) {
        if (id<0 || targets.isEmpty()) throw new IllegalArgumentException("shard");
        int index=id%targets.size();
        return transport.get(targets.get(index),id);
    }
}
```

[Отдельный листинг](examples/java/051_sharding.java)

## Go

```go
package patterns
import "fmt"
type Transport interface { Get(string,int) (any,error) }
func Get(targets []string,transport Transport,id int) (any,error) {
    if id<0 || len(targets)==0 { return nil,fmt.Errorf("shard") }
    return transport.Get(targets[id%len(targets)],id)
}
```

[Отдельный листинг](examples/go/051_sharding.go)

## Сопоставление

Каждый язык вычисляет одну и ту же функцию маршрутизации и вызывает порт. В LMX шарды — отдельные Message/сервисы с независимым состоянием.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 171 | 11 |
| Java | 291 | 9 |
| Go | 240 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure Architecture Center — Sharding](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
