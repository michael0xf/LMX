# 072. Dependency Injection

Компоненту передают готовую зависимость. Тот, кто собирает приложение, выбирает её реализацию.

## Пример

Один клиент читает число из двух переданных источников и удваивает его. Источники возвращают 5 и 7.

**Результат** — 10 + 14 = 24.

Scope dependency — один client/call. Контейнер DI, автоматическое сканирование, lifetime scopes и циклы зависимостей в задачу не входят.

## LMX

```lmx
Sources:
    return: int
    first:
        return: 5
    second:
        return: 7

Client:
    @: read
    return: int
    execute:
        return: read() * 2
    demo:
        return: execute(read := @Sources\first) + execute(read := @Sources\second)
```

Вызов `Client\demo()`. Именованный actual read явно задаёт зависимость; это не неявное автодозаполнение и не скрытый registry.

[Отдельный листинг](examples/lmx/072_dependency_injection.lm3)

## Java

```java
import java.util.function.IntSupplier;
class Example {
    static class Client {
        final IntSupplier read;
        Client(IntSupplier read) { this.read = read; }
        int execute() { return read.getAsInt() * 2; }
    }
    static int demo() { return new Client(() -> 5).execute() + new Client(() -> 7).execute(); }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/072_dependency_injection.java)

## Python

```python
class Client:
    def __init__(self, read):
        self.read = read
    def execute(self):
        return self.read() * 2

def demo():
    return Client(lambda: 5).execute() + Client(lambda: 7).execute()
```

Вызов `demo()`.

[Отдельный листинг](examples/python/072_dependency_injection.py)

## Сопоставление

LMX показывает injection при вызове, Java/Python — через конструктор объекта. Контракт источника одинаков: ()→int без дополнительных эффектов.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 165 | 13 |
| Java | 246 | 9 |
| Python | 154 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Inversion of Control Containers and Dependency Injection](https://martinfowler.com/articles/injection.html) — Разделение конфигурации и использования зависимости.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
