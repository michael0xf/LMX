# 057. Claim Check

Большой объект можно оставить в хранилище и передать по очереди только ключ. Получатель воспользуется этим ключом при чтении.

## Пример

Сохранить ASCII payload длиной 10000 и послать только ticket(key,length). Получатель проверяет полномочия своего store-порта, читает blob и сравнивает длину.

**Результат** — через очередь/HTTP идёт маленький DTO из двух чисел; обработчик получает исходный payload длиной 10000. Несовпадение длины выдаёт Payload.

ASCII фиксирует одинаковую длину в char/UTF-16/байтах. Длина не заменяет digest. Доступ, retention, cleanup сирот, повторное чтение и expiry токена задаются хранилищем; ticket сам не выдаёт полномочия.

## LMX

```lmx
independent: TicketData:
    int: key := 0
    int: size := 0

SenderMessage:
    @: blobs
    @: transport
    []char: payload
    send:
        int: key := blobs\put(payload)
        @: ticket := (int: key := 0; int: size := 0)
        ticket\int\key := key
        ticket\int\size := length(payload)
        transport\publish(ticket := ticket)

ConsumerMessage:
    @: blobs
    @: consume
    @: ticket
    receivePayload:
        throws: Payload
        @: payload := blobs\get(ticket\int\key)
        if: length(payload) != ticket\int\size
            throw: Payload()
        consume(payload := payload)
```

`SenderMessage` и `ConsumerMessage` владеют разными данными. `blobs\put` сохраняет большой объект и возвращает переносимый ключ, по которому `blobs\get` затем читает его. В сообщение входит только квитанция `ticket` с ключом и длиной.

Отправитель сначала записывает готовые `key` и `size` в квитанцию, затем публикует её. Поэтому получатель получает сами значения; ему не нужны локальные переменные завершившегося отправителя. `receivePayload` проверяет длину прочитанного объекта и передаёт его в `consume`.

[Отдельный листинг](examples/lmx/057_claim_check.lm3)

## Java

```java
import java.util.function.Consumer;
record Ticket(int key,int size) {}
interface Blobs { int put(String payload); String get(int key); }
final class ClaimCheck {
    static void send(Blobs blobs,Consumer<Ticket> publish,String payload) {
        int key=blobs.put(payload);
        publish.accept(new Ticket(key,payload.length()));
    }
    static void receive(Blobs blobs,Consumer<String> consume,Ticket ticket) {
        String payload=blobs.get(ticket.key());
        if (payload.length()!=ticket.size()) throw new IllegalStateException("payload");
        consume.accept(payload);
    }
}
```

[Отдельный листинг](examples/java/057_claim_check.java)

## Go

```go
package patterns
import "fmt"
type Ticket struct { Key,Size int }
type Blobs interface { Put(string) (int,error); Get(int) (string,error) }
func Send(blobs Blobs,publish func(Ticket) error,payload string) error {
    key,err:=blobs.Put(payload); if err!=nil { return err }
    return publish(Ticket{key,len(payload)})
}
func Receive(blobs Blobs,consume func(string) error,ticket Ticket) error {
    payload,err:=blobs.Get(ticket.Key); if err!=nil { return err }
    if len(payload)!=ticket.Size { return fmt.Errorf("payload") }
    return consume(payload)
}
```

[Отдельный листинг](examples/go/057_claim_check.go)

## Сопоставление

Во всех вариантах сначала завершается сохранение blob, затем публикуется ticket. Это согласуется с LMX HTTP-профилем, допускающим cursor/range для большого тела.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 390 | 23 |
| Java | 488 | 14 |
| Go | 476 | 13 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure Architecture Center — Claim Check](https://learn.microsoft.com/en-us/azure/architecture/patterns/claim-check) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
