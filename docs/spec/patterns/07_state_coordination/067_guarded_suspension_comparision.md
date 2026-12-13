# 067. Guarded Suspension

Если условие для работы пока не выполнено, запрос откладывают. Появление нужных данных даёт возможность продолжить.

## Пример

Два клиента ждут значение; publish(7) делает его готовым и завершает оба ожидания.

**Результат** — до publish ответов нет; после — оба клиента получают 7. LMX owner продолжает обслуживать publish, пока запросы ждут.

Отмена ожидания, исчезновение клиента и повторные publish требуют политики. Без неё список ожидающих может расти; это не автоматическое продление жизни исходного stack frame.

## LMX

```lmx
ReadyMessage:
    int: requestId
    int: next
    int: ready := 0
    int: value := 0
    @: waiters
    @: replies
    reply:
        replies\send(requestId node\int\value)
    awaitValue:
        if: node\int\ready = 1
            reply()
            return
        waiters\push(requestId)
    publish:
        node\int\value := next
        node\int\ready := 1
        while: waiters\size() > 0
            reply(waiters\pop())
```

В LMX изменять данные может только их владелец. Он принимает [сообщения](../MESSAGE_HTTP_PROFILE.md) с запросами и обрабатывает их по очереди.

waiters.push(int)/pop():int/size():int — owner-local FIFO логических ID запросов. replies.send(id:int,value:int):void — supplied reliable delivery конкретному живому ожидающему Message. ID — прикладной идентификатор этого явно выбранного deferred protocol, не замена корреляции штатного post. Нельзя блокировать owner на собственной очереди. Общий reply целиком показан и учтён: готовый запрос явно передаёт requestId, а publish передаёт очередной ID из FIFO позиционно. Это не добавляет ожидания и не меняет правило повторной публикации.

[Отдельный листинг](examples/lmx/067_guarded_suspension.lm3)

## Java

```java
final class Ready {
    private boolean ready;
    private int value;
    synchronized int awaitValue() throws InterruptedException {
        while (!ready) wait();
        return value;
    }
    synchronized void publish(int next) {
        value = next; ready = true; notifyAll();
    }
}
```

[Отдельный листинг](examples/java/067_guarded_suspension.java)

## Rust

```rust
use std::sync::{Condvar, Mutex};
struct Ready { value: Mutex<Option<i32>>, changed: Condvar }
impl Ready {
    fn new() -> Self { Self { value: Mutex::new(None), changed: Condvar::new() } }
    fn wait(&self) -> i32 {
        let guard = self.value.lock().unwrap();
        let guard = self.changed.wait_while(guard, |v| v.is_none()).unwrap();
        guard.unwrap()
    }
    fn publish(&self, next: i32) {
        *self.value.lock().unwrap() = Some(next);
        self.changed.notify_all();
    }
}
```

[Отдельный листинг](examples/rust/067_guarded_suspension.rs)

## Сопоставление

Java/Rust освобождают lock во время ожидания и повторно проверяют predicate. LMX сохраняет запрос и завершает turn, позволяя publish дойти до владельца; это событийная форма guarded wait.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 252 | 19 |
| Java | 208 | 11 |
| Rust | 386 | 14 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Language Specification — Wait Sets and Notification](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — Запрос получает результат только после выполнения предиката готовности.
- [Rust — Condvar](https://doc.rust-lang.org/std/sync/struct.Condvar.html) — Запрос получает результат только после выполнения предиката готовности.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
