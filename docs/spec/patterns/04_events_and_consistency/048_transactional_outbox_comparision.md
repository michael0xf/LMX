# 048. Transactional Outbox

Изменение данных и сообщение о нём сохраняют в одной транзакции. Позже отправитель читает накопленные сообщения и доставляет их получателям.

## Пример

Команда меняет счёт 7 на 120 и создаёт событие id=51. Relay отправляет событие; в контрольном сбое процесс падает после publish и до markSent.

**Результат** — при rollback нет ни изменения, ни outbox-строки. После commit оба существуют. После контрольного сбоя relay повторно отправляет id=51: потребитель должен уметь подавить дубль.

Один relay, упорядоченный pending batch и уникальный event-id. Параллельные relay требуют claim/lease. Broker ack, retries и idempotent consumer задаются инфраструктурой; exactly-once доставка не обещается.

## LMX

```lmx
OutboxMessage:
    @: db
    int: accountId
    int: cents
    int: eventId
    write:
        db\updateAccount(accountId cents)
        db\insertOutbox(eventId accountId cents)
    execute:
        throws: copy(@partial\throws)
        db\atomic(body := partial(@write, (db; accountId; cents; eventId)))

RelayMessage:
    @: db
    @: transport
    relay:
        @: batch := node\@\db\pending()
        int: i := 0
        while: i < length(batch)
            @: event := batch[i]
            node\@\transport\publish(event := event)
            node\@\db\markSent(event\id)
            i += 1
```

OutboxMessage и RelayMessage — отдельные владельцы. db.atomic(write) синхронно вызывает write; бизнес-строка и outbox находятся в одной транзакционной БД. transport.publish — адаптер к Message/post либо HTTP-профилю; его успешный возврат означает оговорённое подтверждение брокера, а не исполнение потребителем. Имена формалов этих портов закреплены в примере: atomic(body: @), save(account: @), publish(event: @) или publish(ticket: @), consume(payload: @) по соответствующему листингу. Явное `@Struct` сохраняет структуру или метод целиком; именованный actual выбирает уже определённое место DATA и не меняет правило раскрытия `lmx`.

[Отдельный листинг](examples/lmx/048_transactional_outbox.lm3)

## Java

```java
import java.util.List;
record Event(int id,int accountId,int cents) {}
interface OutboxDb {
    void atomic(Runnable body);
    void updateAccount(int id,int cents);
    void insertOutbox(int eventId,int accountId,int cents);
    List<Event> pending();
    void markSent(int eventId);
}
interface Publisher { void publish(Event event); }
final class Outbox {
    static void execute(OutboxDb db,int id,int cents,int eventId) {
        db.atomic(() -> { db.updateAccount(id,cents); db.insertOutbox(eventId,id,cents); });
    }
    static void relay(OutboxDb db,Publisher publisher) {
        for (Event event:db.pending()) {
            publisher.publish(event);
            db.markSent(event.id());
        }
    }
}
```

[Отдельный листинг](examples/java/048_transactional_outbox.java)

## Go

```go
package patterns
type Event struct { ID,AccountID,Cents int }
type OutboxDB interface {
    Atomic(func() error) error
    UpdateAccount(int,int) error
    InsertOutbox(int,int,int) error
    Pending() ([]Event,error)
    MarkSent(int) error
}
func Execute(db OutboxDB,id,cents,eventID int) error {
    return db.Atomic(func() error {
        if err:=db.UpdateAccount(id,cents); err!=nil { return err }
        return db.InsertOutbox(eventID,id,cents)
    })
}
func Relay(db OutboxDB,publish func(Event) error) error {
    batch,err:=db.Pending(); if err!=nil { return err }
    for _,event:=range batch {
        if err=publish(event); err!=nil { return err }
        if err=db.MarkSent(event.ID); err!=nil { return err }
    }
    return nil
}
```

[Отдельный листинг](examples/go/048_transactional_outbox.go)

## Сопоставление

Все версии явно делают запись в outbox до commit и markSent после публикации. Сама по себе очередь исходящих Message в конце turn не равна durable outbox БД.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 390 | 22 |
| Java | 563 | 21 |
| Go | 588 | 23 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Chris Richardson — Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
