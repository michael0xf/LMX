# 070. Monitor Object

Объект управляет доступом к своему состоянию. Его операции согласованы так, чтобы вызывающие видели только завершённые изменения.

## Пример

Баланс равен 10. Два клиента запрашивают withdraw(7); проверка и списание должны быть одной операцией.

**Результат** — ровно один запрос успешен; итоговый баланс 3. Отдельные read+write этим свойством не обладают.

Переполнение целого, durability и многосчётный перевод вне сценария. Ошибка после изменения графа не означает автоматический rollback.

## LMX

```lmx
AccountMessage:
    int: amount
    int: balance := 10
    return: int
    withdraw:
        if: amount < 0 || read() < amount
            return: 0
        node\int\balance -= amount
        return: 1
    read:
        return: node\int\balance
```

В LMX изменять данные может только их владелец. Он принимает [сообщения](../MESSAGE_HTTP_PROFILE.md) с запросами и обрабатывает их по очереди.

Один AccountMessage получает оба withdraw через обычную почту. Инвариант полностью находится внутри handler, без ожидания внешнего ответа между проверкой и записью. Контрольные версии защищают весь метод одним монитором/Mutex. Проверка использует уже показанный read() как локальный вызов: между проверкой и списанием нет post или ожидания. При отрицательном amount короткое замыкание по-прежнему пропускает чтение баланса.

[Отдельный листинг](examples/lmx/070_monitor_object.lm3)

## Java

```java
final class Account {
    private int balance = 10;
    synchronized boolean withdraw(int amount) {
        if (amount < 0 || balance < amount) return false;
        balance -= amount; return true;
    }
    synchronized int read() { return balance; }
}
```

[Отдельный листинг](examples/java/070_monitor_object.java)

## Rust

```rust
use std::sync::Mutex;
struct Account { balance: Mutex<i32> }
impl Account {
    fn new() -> Self { Self { balance: Mutex::new(10) } }
    fn withdraw(&self, amount: i32) -> bool {
        let mut balance = self.balance.lock().unwrap();
        if amount < 0 || *balance < amount { return false; }
        *balance -= amount; true
    }
    fn read(&self) -> i32 { *self.balance.lock().unwrap() }
}
```

[Отдельный листинг](examples/rust/070_monitor_object.rs)

## Сопоставление

Последовательный turn позволяет выражать владельца-инвариант без пользовательского lock на L3. Это не распределённая транзакция: другой владелец не включается в ту же атомарную операцию автоматически.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 143 | 11 |
| Java | 184 | 8 |
| Rust | 299 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Language Specification — monitors](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — Объект защищает инвариант всей операции над своим состоянием.
- [Rust — synchronization primitives](https://doc.rust-lang.org/std/sync/) — Объект защищает инвариант всей операции над своим состоянием.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
