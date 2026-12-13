# 074. Null Object

Вместо отсутствующего обработчика передают объект с тем же интерфейсом, который при вызове ничего не меняет.

## Пример

Выполнить работу с value=10 и отключённым журналированием через объект с пустым поведением.

**Результат** — 10; logger вызван один раз и не изменяет состояние.

Пустое поведение допустимо только для необязательного журнала. Такой объект не следует использовать для сокрытия обязательного отказа платежа или записи.

## LMX

```lmx
Silent:
    int: value
    write:
        return

Client:
    int: value
    @: log := @Silent\write
    return: int
    execute:
        log(value := value)
        return: value
    demo:
        return: execute(value := 10)
```

Вызов `Client\demo()`. Silent\write — существующий метод-процедура; initialized null-reference 0 или uninit вместо него не подставляются.

[Отдельный листинг](examples/lmx/074_null_object.lm3)

## Java

```java
import java.util.function.IntConsumer;
class Example {
    static final IntConsumer SILENT = value -> {};
    static int execute(int value, IntConsumer log) {
        log.accept(value);
        return value;
    }
    static int demo() { return execute(10, SILENT); }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/074_null_object.java)

## Python

```python
def silent(value):
    pass

def execute(value, log=silent):
    log(value)
    return value

def demo():
    return execute(10)
```

Вызов `demo()`.

[Отдельный листинг](examples/python/074_null_object.py)

## Сопоставление

Нейтральный callable достаточен, если контракт состоит из одной операции. Это функциональная реализация Null Object, без принудительного отдельного класса.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 139 | 13 |
| Java | 205 | 9 |
| Python | 98 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Special Case](https://martinfowler.com/eaaCatalog/specialCase.html) — Нейтральный объект с ожидаемым интерфейсом вместо null.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
