# 012. Event Sourcing

Если сохранять каждое изменение как событие, текущее состояние можно восстановить, применив события в исходном порядке.

## Пример

Журнал содержит дельты 100,20,-5. Восстановить баланс, затем добавить 10 с ожидаемой версией 3 и восстановить заново.

**Результат** — баланс 115, затем 125. Append со старой версией отвергается; replay не отправляет повторные внешние платежи.

Листинг использует один поток событий без snapshots и schema evolution. Crash durability, checksums и transaction log реализует store. HTTP admission не означает durable append.

## LMX

```lmx
EventMessage:
    @: store
    int: expected
    int: delta
    return: int
    balance:
        @: events := node\@\store\read()
        int: result := 0
        int: i := 0
        while: i < length(events)
            result += events[i]
            i += 1
        return: result
    append:
        throws: Conflict
        if: !node\@\store\append(expected delta)
            throw: Conflict()
        return: balance()
```

EventMessage владеет обработкой команд. store.read() возвращает упорядоченный массив int; append(expected,delta) атомарно проверяет версию и надёжно добавляет событие. Это явный event-store порт, не свойство арены.

[Отдельный листинг](examples/lmx/012_event_sourcing.lm3)

## Java

```java
interface EventStore {
    int[] read();
    boolean append(int expected,int delta);
}
final class EventAccount {
    private final EventStore store;
    EventAccount(EventStore store) { this.store=store; }
    int balance() {
        int result=0;
        for (int delta:store.read()) result+=delta;
        return result;
    }
    int append(int expected,int delta) {
        if (!store.append(expected,delta)) throw new IllegalStateException("conflict");
        return balance();
    }
}
```

[Отдельный листинг](examples/java/012_event_sourcing.java)

## Go

```go
package patterns
import "fmt"
type EventStore interface { Read() []int; Append(int,int) bool }
type EventAccount struct { Store EventStore }
func (a *EventAccount) Balance() int {
    result:=0
    for _,delta:=range a.Store.Read() { result+=delta }
    return result
}
func (a *EventAccount) Append(expected,delta int) (int,error) {
    if !a.Store.Append(expected,delta) { return 0,fmt.Errorf("conflict") }
    return a.Balance(),nil
}
```

[Отдельный листинг](examples/go/012_event_sourcing.go)

## Сопоставление

Во всех языках состояние является результатом одного fold над журналом. Message сериализует собственные обращения, а version check защищает журнал и от других клиентов.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 247 | 18 |
| Java | 372 | 17 |
| Go | 366 | 13 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
