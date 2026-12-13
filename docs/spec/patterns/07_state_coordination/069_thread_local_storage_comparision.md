# 069. Thread-Local Storage

Каждому потоку нужно своё значение переменной. Изменение в одном потоке не должно затронуть другой.

## Пример

Участник A вызывает next дважды, участник B один раз.

**Результат** — A получает 1,2; B получает 1. В LMX участник — Message; в Java/Rust — OS/Java thread.

Нельзя переносить обещание OS-thread affinity на Message. В Java значение принадлежит потоку, а не автоматически HTTP запросу; в Rust ссылка LocalKey не должна покидать свой контракт жизни.

## LMX

```lmx
CounterMessage:
    int: count := 0
    return: int
    next:
        node\int\count += 1
        return: node\int\count
```

В LMX изменять данные может только их владелец. Он принимает [сообщения](../MESSAGE_HTTP_PROFILE.md) с запросами и обрабатывает их по очереди.

Хост создаёт два независимых CounterMessage. Он не использует node-предка как глобальное хранилище. Контрольный harness запускает A и B на разных threads; Java clear вызывается при завершении ограниченного request scope, если поток переиспользуется.

[Отдельный листинг](examples/lmx/069_thread_local_storage.lm3)

## Java

```java
final class LocalCounter {
    private static final ThreadLocal<Integer> count = ThreadLocal.withInitial(() -> 0);
    static int next() {
        int value = count.get() + 1; count.set(value); return value;
    }
    static void clear() { count.remove(); }
}
```

[Отдельный листинг](examples/java/069_thread_local_storage.java)

## Rust

```rust
use std::cell::Cell;
thread_local! { static COUNT: Cell<i32> = const { Cell::new(0) }; }
fn next() -> i32 {
    COUNT.with(|count| { let value = count.get() + 1; count.set(value); value })
}
```

[Отдельный листинг](examples/rust/069_thread_local_storage.rs)

## Сопоставление

Message-local state сохраняется при миграции turn на другой OS worker. Это полезная альтернатива task/actor-local state, но не тождество TLS: для thread-affine native ресурса нужна именно политика привязки к OS thread.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 80 | 6 |
| Java | 202 | 7 |
| Rust | 157 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Rust — LocalKey](https://doc.rust-lang.org/std/thread/struct.LocalKey.html) — Изоляция счётчика внутри конкретного исполнителя.
- [Java — ThreadLocal](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ThreadLocal.html) — Изоляция счётчика внутри конкретного исполнителя.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
