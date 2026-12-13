# 011. CQRS

Команда меняет данные, а запрос возвращает удобное для чтения представление. В CQRS для этих двух задач можно выбрать разные модели.

## Пример

WriteMessage принимает add(5). Пока событие не доставлено, ReadMessage возвращает 0. После доставки проекции она возвращает 5.

**Результат** — команда меняет write-state и отправляет snapshot=5; query до доставки даёт 0, после доставки — 5. Query не вызывает командный метод.

В примере один писатель и FIFO-доставка без потерь/дубликатов. Durable outbox, восстановление и версия проекции нужны отдельно для crash-safe развёртывания; отдельные методы GET/POST при общей модели сами по себе ещё не CQRS.

## LMX

```lmx
WriteMessage:
    int:
        balance := 0
        amount
    @: transport
    add:
        throws: Amount
        if: amount < 0
            throw: Amount()
        node\int\balance += amount
        node\@\transport\publish(node\int\balance)

ReadMessage:
    int:
        visible := 0
        snapshot
    return: int
    apply:
        node\int\visible := snapshot
        return: query()
    query:
        return: node\int\visible
```

WriteMessage и ReadMessage — шаблоны двух отдельных исполняемых Message. transport.publish(snapshot) — явный адаптер к post/Message, с единственным получателем проекции. Он может использовать HTTP §32 с application/lmx и корреляцией; это не отсутствующая в LMX возможность.

[Отдельный листинг](examples/lmx/011_cqrs.lm3)

## Java

```java
import java.util.function.IntConsumer;
final class WriteModel {
    private int balance;
    private final IntConsumer publish;
    WriteModel(IntConsumer publish) { this.publish=publish; }
    void add(int amount) {
        if (amount<0) throw new IllegalArgumentException("amount");
        balance+=amount;
        publish.accept(balance);
    }
}
final class ReadModel {
    private int visible;
    int apply(int snapshot) { visible=snapshot; return visible; }
    int query() { return visible; }
}
```

[Отдельный листинг](examples/java/011_cqrs.java)

## Go

```go
package patterns
import "fmt"
type WriteModel struct { Balance int; Publish func(int) }
func (w *WriteModel) Add(amount int) error {
    if amount < 0 { return fmt.Errorf("amount") }
    w.Balance += amount
    w.Publish(w.Balance)
    return nil
}
type ReadModel struct { Visible int }
func (r *ReadModel) Apply(snapshot int) int { r.Visible=snapshot; return r.Visible }
func (r *ReadModel) Query() int { return r.Visible }
```

[Отдельный листинг](examples/go/011_cqrs.go)

## Сопоставление

Все листинги показывают обработчики двух последовательных владельцев и порт доставки; runtime запуска/сеть не входят в длину. CQRS допускает синхронную проекцию, но здесь специально показано окно eventual consistency.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 271 | 21 |
| Java | 395 | 16 |
| Go | 347 | 12 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — CQRS](https://martinfowler.com/bliki/CQRS.html) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
