# 086. Idempotent Consumer / Transactional Inbox

Если сообщение доставили повторно, его устойчивый идентификатор помогает распознать уже выполненную операцию.

## Пример

Дважды доставить subscriber=7,event=51,delta=5 при исходном balance=100. Первый commit проходит, но ACK теряется, поэтому broker повторяет доставку.

**Результат** — после обеих доставок balance=105 и ровно одна inbox-запись (7,51). Обе успешные обработки могут ACK. При сбое транзакции ни метка, ни изменение не остаются, ACK не посылается.

Добавленный пункт 86. Инвариант ограничен одной транзакционной БД; внешний платёж не становится exactly-once от записи inbox. Retention ключей, повтор с тем же id и другим payload, poison messages и retries требуют явного контракта.

## LMX

```lmx
InboxMessage:
    @: db
    @: broker
    int: subscriber
    int: eventId
    int: delta
    apply:
        if: db\tryInsert(subscriber eventId)
            db\addBalance(delta)
    ---
    receiveEvent:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@apply, (db; broker; subscriber; eventId; delta)))
        broker\ack(eventId)
```

InboxMessage — единственный владелец обработчика, но дедупликация хранится в БД. tryInsert(subscriber,event) использует unique key и возвращает false при уже committed записи; изменение баланса и вставка входят в один db.atomic. ack — явный broker-порт после commit. Имена формалов этих портов закреплены в примере: atomic(body: @), save(account: @), publish(event: @) или publish(ticket: @), consume(payload: @) по соответствующему листингу. Явное `@Struct` сохраняет структуру или метод целиком; именованный actual выбирает уже определённое место DATA и не меняет правило раскрытия `lmx`.

[Отдельный листинг](examples/lmx/086_idempotent_consumer_inbox.lm3)

## Java

```java
interface InboxDb {
    void atomic(Runnable body);
    boolean tryInsert(int subscriber,int eventId);
    void addBalance(int delta);
}
interface Broker { void ack(int eventId); }
final class Inbox {
    static void receive(InboxDb db,Broker broker,int subscriber,int eventId,int delta) {
        db.atomic(() -> {
            if (db.tryInsert(subscriber,eventId)) db.addBalance(delta);
        });
        broker.ack(eventId);
    }
}
```

[Отдельный листинг](examples/java/086_idempotent_consumer_inbox.java)

## Go

```go
package patterns
type InboxDB interface {
    Atomic(func() error) error
    TryInsert(int,int) (bool,error)
    AddBalance(int) error
}
type Broker interface { Ack(int) error }
func Receive(db InboxDB,broker Broker,subscriber,eventID,delta int) error {
    err:=db.Atomic(func() error {
        inserted,err:=db.TryInsert(subscriber,eventID)
        if err!=nil { return err }
        if !inserted { return nil }
        return db.AddBalance(delta)
    })
    if err!=nil { return err }
    return broker.Ack(eventID)
}
```

[Отдельный листинг](examples/go/086_idempotent_consumer_inbox.go)

## Сопоставление

Все варианты связывают durable marker с бизнес-изменением одной транзакцией. Обычный set в памяти годится для окна жизни одного процесса, но не эквивалентен transactional inbox после рестарта.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 251 | 14 |
| Java | 337 | 14 |
| Go | 405 | 17 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Chris Richardson — Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
