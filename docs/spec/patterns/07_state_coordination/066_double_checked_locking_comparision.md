# 066. Double-Checked Locking

Сначала программа проверяет, создан ли нужный объект. Если нет, после получения исключительного доступа она проверяет это ещё раз.

## Пример

Два клиента одновременно запрашивают ресурс; factory строит значение 42 и считает вызовы.

**Результат** — оба получают 42; factory вызывается один раз. Java использует volatile+DCL, Rust — OnceLock, LMX — единственного владельца.

Не обещается одинаковая цена быстрого пути: LMX клиент отправляет запрос. Reentrant factory, failure/retry и асинхронная инициализация требуют явного состояния initializing и отдельной политики.

## LMX

```lmx
LazyMessage:
    @: build
    int:
        ready := 0
        value := 0
    return: int
    get:
        if: node\int\ready = 0
            node\int\value := build()
            node\int\ready := 1
        return: node\int\value
```

В LMX изменять данные может только их владелец. Он принимает [сообщения](../MESSAGE_HTTP_PROFILE.md) с запросами и обрабатывает их по очереди.

build():int / IntSupplier / FnOnce — предоставленная синхронная factory, успешно возвращающая 42. Инициализация завершается в одном owner turn; factory не ждёт письма этому же занятому владельцу.

[Отдельный листинг](examples/lmx/066_double_checked_locking.lm3)

## Java

```java
final class Lazy {
    private volatile Integer value;
    private final java.util.function.IntSupplier build;
    Lazy(java.util.function.IntSupplier build) { this.build = build; }
    int get() {
        Integer result = value;
        if (result == null) {
            synchronized (this) {
                result = value;
                if (result == null) value = result = build.getAsInt();
            }
        }
        return result;
    }
}
```

[Отдельный листинг](examples/java/066_double_checked_locking.java)

## Rust

```rust
use std::sync::OnceLock;
struct Lazy { value: OnceLock<i32> }
impl Lazy {
    fn new() -> Self { Self { value: OnceLock::new() } }
    fn get(&self, build: impl FnOnce() -> i32) -> i32 {
        *self.value.get_or_init(build)
    }
}
```

[Отдельный листинг](examples/rust/066_double_checked_locking.rs)

## Сопоставление

У LMX отсутствует необходимость двойной проверки, потому что конкурентные клиенты сериализованы у owner. Это смена механизма при той же цели once-only. В Java volatile обязателен для выбранного DCL; Rust использует готовую корректную примитиву.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 133 | 11 |
| Java | 292 | 15 |
| Rust | 179 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Language Specification — threads and memory model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) — Безопасная однократная ленивая инициализация при конкурентных обращениях.
- [Rust — OnceLock](https://doc.rust-lang.org/std/sync/struct.OnceLock.html) — Безопасная однократная ленивая инициализация при конкурентных обращениях.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
