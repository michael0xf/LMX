# 065. Read-Write Lock

Несколько читателей могут работать одновременно. Для записи нужен исключительный доступ к данным.

## Пример

Начальное значение 10. Прочитать, записать 20, прочитать снова; затем рассмотреть одновременно пришедшие чтения.

**Результат** — сначала 10, затем 20. В Java и Rust несколько читателей могут работать одновременно. В LMX запросы обрабатываются по очереди.

Это различие влияет на время ожидания читателей. В случае Rust предполагается, что ни один из потоков не завершился аварийно во время записи.

## LMX

```lmx
ValueMessage:
    int: newValue
    int: value := 10
    return: int
    read:
        return: node\int\value
    write:
        node\int\value := newValue
        return: read()
```

В LMX изменять данные может только их владелец. Он принимает [сообщения](../MESSAGE_HTTP_PROFILE.md) с запросами и обрабатывает их по очереди.

Пока выполняется `read` или `write`, следующая операция ждёт. Вызывающая сторона получает копию числа. В Java и Rust к одним и тем же данным могут одновременно обратиться несколько потоков. Метод `write` после записи вызывает `read` и возвращает полученное число.

[Отдельный листинг](examples/lmx/065_read_write_lock.lm3)

## Java

```java
final class Value {
    private final java.util.concurrent.locks.ReentrantReadWriteLock lock =
        new java.util.concurrent.locks.ReentrantReadWriteLock();
    private int value = 10;
    int read() {
        lock.readLock().lock();
        try { return value; } finally { lock.readLock().unlock(); }
    }
    int write(int next) {
        lock.writeLock().lock();
        try { value = next; return value; }
        finally { lock.writeLock().unlock(); }
    }
}
```

[Отдельный листинг](examples/java/065_read_write_lock.java)

## Rust

```rust
use std::sync::RwLock;
struct Value { value: RwLock<i32> }
impl Value {
    fn new() -> Self { Self { value: RwLock::new(10) } }
    fn read(&self) -> i32 { *self.value.read().unwrap() }
    fn write(&self, next: i32) -> i32 {
        let mut value = self.value.write().unwrap();
        *value = next; *value
    }
}
```

[Отдельный листинг](examples/rust/065_read_write_lock.rs)

## Сопоставление

Это функциональная альтернатива для согласованных скалярных чтений, а не реализация самого RW-lock на L3. Параллельный доступ к большому неизменяемому снимку можно вынести в отдельный протокол.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 107 | 9 |
| Java | 348 | 14 |
| Rust | 239 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java — ReentrantReadWriteLock](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/locks/ReentrantReadWriteLock.html) — Чтение согласованного снимка при исключении пересечения с изменением.
- [Rust — RwLock](https://doc.rust-lang.org/std/sync/struct.RwLock.html) — Чтение согласованного снимка при исключении пересечения с изменением.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
