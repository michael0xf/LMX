# 073. Service Locator

Компонент сам запрашивает нужную службу у общего каталога по известному ему ключу.

## Пример

По ключу 1 получить источник 42; неизвестный ключ направляется к fallback 0.

**Результат** — 42.

Замены реализаций и динамического dictionary нет в этом минимуме. Добавление locator не делает зависимости клиента явными в его сигнатуре.

## LMX

```lmx
Services:
    return: int
    answer:
        return: 42
    fallback:
        return: 0

Locator:
    int: key
    return: @
    resolve:
        if: key = 1
            return: Services\answer
        return: Services\fallback

Client:
    @: locator := @Locator
    return: int
    demo:
        @: service := locator\resolve(key := 1)
        return: service()
```

Вызов `Client\demo()`. Locator — пользовательская Structure, явно доступная через DATA. Он не создаёт встроенного process-global namespace.

[Отдельный листинг](examples/lmx/073_service_locator.lm3)

## Java

```java
import java.util.function.IntSupplier;
class Example {
    static class Locator {
        IntSupplier resolve(int key) { return key == 1 ? () -> 42 : () -> 0; }
    }
    static int client(Locator locator) { return locator.resolve(1).getAsInt(); }
    static int demo() { return client(new Locator()); }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/073_service_locator.java)

## Python

```python
class Locator:
    def resolve(self, key):
        return (lambda: 42) if key == 1 else (lambda: 0)

def client(locator):
    return locator.resolve(1)()

def demo():
    return client(Locator())
```

Вызов `demo()`.

[Отдельный листинг](examples/python/073_service_locator.py)

## Сопоставление

В отличие от DI конкретный сервис клиент запрашивает внутри своей логики. Все реализации используют один фиксированный ключ и определённый fallback.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 224 | 19 |
| Java | 238 | 8 |
| Python | 151 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Service Locator versus Dependency Injection](https://martinfowler.com/articles/injection.html) — Авторское сравнение locator и injection.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
