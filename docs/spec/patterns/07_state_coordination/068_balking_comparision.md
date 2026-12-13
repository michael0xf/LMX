# 068. Balking

Если операция уже идёт, следующий запрос сразу получает отказ. Поэтому работа не дублируется.

## Пример

Начать сохранение, повторить start до finish, завершить, затем снова start.

**Результат** — результаты start: 1,0,1. Второй запрос не создаёт дополнительной работы.

Флаг не является durable lock и не публикует произвольную память между Message. Потерянный finish после crash требует recovery; дубли finish запрещены контрактом.

## LMX

```lmx
SaveMessage:
    int: busy := 0
    return: int
    start:
        if: node\int\busy = 1
            return: 0
        node\int\busy := 1
        return: 1
    finish:
        node\int\busy := 0
        return: 1
```

В LMX изменять данные может только их владелец. Он принимает [сообщения](../MESSAGE_HTTP_PROFILE.md) с запросами и обрабатывает их по очереди.

Листинг реализует admission gate; actual save запускает caller только после start=1 и вызывает finish ровно один раз после окончания. LMX длинная работа выполняется отдельным Message, а SaveMessage остаётся доступен для повторных запросов.

[Отдельный листинг](examples/lmx/068_balking.lm3)

## Java

```java
final class Save {
    private final java.util.concurrent.atomic.AtomicBoolean busy =
        new java.util.concurrent.atomic.AtomicBoolean();
    boolean start() { return busy.compareAndSet(false, true); }
    int finish() { busy.set(false); return 1; }
}
```

[Отдельный листинг](examples/java/068_balking.java)

## Rust

```rust
use std::sync::atomic::{AtomicBool, Ordering};
struct Save { busy: AtomicBool }
impl Save {
    fn new() -> Self { Self { busy: AtomicBool::new(false) } }
    fn start(&self) -> bool {
        self.busy.compare_exchange(false, true, Ordering::AcqRel, Ordering::Acquire).is_ok()
    }
    fn finish(&self) -> i32 { self.busy.store(false, Ordering::Release); 1 }
}
```

[Отдельный листинг](examples/rust/068_balking.rs)

## Сопоставление

Balking возвращает отказ, тогда как Guarded Suspension сохраняет ожидание. LMX делает проверку и изменение флага в одном turn; Java/Rust используют atomic compare-and-set.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 120 | 11 |
| Java | 211 | 6 |
| Rust | 296 | 9 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Language Specification — synchronization and memory model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — Если действие уже началось, повторный запрос сразу отказывается от выполнения.
- [Rust — synchronization primitives](https://doc.rust-lang.org/std/sync/) — Если действие уже началось, повторный запрос сразу отказывается от выполнения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
