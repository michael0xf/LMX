# 013. Pipe and Filter

Преобразование удобно разбить на этапы. Выход одного этапа становится входом следующего.

**Отдельное сравнение реализации:** [093. Pipe — implementation](093_pipe_implementation_comparision.md)

## Пример

Для одного элемента -3 выполнить нормализацию знака, удвоение и смещение +1.

**Результат** — 7; промежуточные значения 3 и 6.

Один int-поток в одном последовательном контексте; выбранный вход не переполняется. Стадии имеют один int-вход, int-результат и не объявляют recoverable failures. Очереди, backpressure и планировщик не включены. Тело Pipe не входит в клиентский размер, но полностью показано и измерено отдельно для всех трёх языков.

## LMX

```lmx
Filters:
    value :int
    return: int
    normalize:
        if: value < 0
            return: -value
        return: value
    double:
        return: value * 2
    offset:
        return: value + 1
    pipeline:
        throws: copy(@(FxThrows\call)) FxArity FxRecordArity ReceiverIndex
        return: value pipe (@normalize @double @offset)
    demo:
        throws: copy(@(FxThrows\call)) FxArity FxRecordArity ReceiverIndex
        return: pipeline(-3)
```

pipe применяет стадии к фактическому значению и сохраняет точный результат последней стадии; его операндная и обычная формы используют один алгоритм ядра. Стадии normalize/double/offset в данном доменном примере принимают int, но общий проход этим типом не ограничен. Каждая стадия вызывается один раз по порядку; неизвестные свободные имена сохраняют обычную динамическую связь. compose отдельно строит функцию. Подготовленный вход и полный договор ошибок отражены в throws.

[Отдельный листинг](examples/lmx/013_pipe_and_filter.lm3)

## Java

```java
import java.util.function.IntUnaryOperator;
class Example {
    static int normalize(int value) { return Math.abs(value); }
    static int twice(int value) { return value * 2; }
    static int offset(int value) { return value + 1; }
    static int pipeline(int value) {
        IntUnaryOperator first = Example::normalize;
        return first.andThen(Example::twice).andThen(Example::offset).applyAsInt(value);
    }
    static int demo() { return pipeline(-3); }
}
```

Используется настоящий java.util.function.IntUnaryOperator.andThen. Реализация из093 здесь не подключается.

[Отдельный листинг](examples/java/013_pipe_and_filter.java)

## Go

```go
package main
func normalize(value int) int { if value < 0 { return -value }; return value }
func twice(value int) int { return value * 2 }
func offset(value int) int { return value + 1 }
func pipeline(value int) int { return offset(twice(normalize(value))) }
func demo() int { return pipeline(-3) }
```

Для фиксированного конвейера достаточно обычных вложенных вызовов; самописный package pipe не подключается.

[Отдельный листинг](examples/go/013_pipe_and_filter.go)

## Сопоставление

Из −3 получили 3, затем 6 и, наконец, 7. Каждая операция знает только о своём входе и результате, поэтому порядок преобразований можно менять отдельно от их реализации.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 313 | 17 |
| Java | 374 | 11 |
| Go | 246 | 6 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java IntUnaryOperator](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/IntUnaryOperator.html) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
