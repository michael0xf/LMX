# 093. Pipe — implementation

Операция `pipe` передаёт результат каждого шага следующему. В ходе обработки тип значения может измениться.

**Примеры использования:** [013. Pipe and Filter](013_pipe_and_filter_comparision.md)

## Пример

Получить начальный int и упорядоченный список callable int→int. Применить каждый один раз; при пустом списке вернуть исходное значение.

**Результат** — для -3 и стадий normalize,double,offset результаты 3,6,7; пустой список сохраняет -3.

LMX показывает общий алгоритм с фактическими типами и исходным контекстом. Контрольные реализации сохраняют явно указанный прикладной профиль. Сравнение одного профиля не означает одинакового охвата библиотек или скорости; для полной стоимости прибавляются общие зависимости и runtime каждого языка.

## LMX

```lmx
FxPipe:
    @: value
    @: stages
    return: @
    pipe:
        throws: copy(@FxThrows\call) FxArity ReceiverIndex
        @: heldStages := stages
        FxSeqInfo\get(heldStages)
        @: current := value
        int: i := 0
        while: i < length(heldStages)
            @: stage := \FxSeqRead\read(heldStages i)
            @: shape := FxKernel\signature(stage)
            if: length(shape\inputTypes) != 1 || shape\hasResult = 0
                throw: FxArity()
            current := FxApply\apply(stage, FxOne\make(current))
            i += 1
        return: current
```

Точное текущее определение FxPipe извлечено из общего ядра. Клиенты используют его каноническое имя и явные доменные аргументы; второго алгоритма в локальном модуле нет. Общие зависимости перечислены и считаются один раз в [реестре](../COMMON_OPERATION_DEPENDENCIES.md).

[Отдельный листинг](examples/lmx/093_pipe_implementation.lm3)

## Java

```java
package examplelib;
import java.util.function.IntUnaryOperator;
public final class Pipe {
    public static int apply(int value, IntUnaryOperator... stages) {
        for (IntUnaryOperator stage : stages) value = stage.applyAsInt(value);
        return value;
    }
}
```

Полный examplelib/Pipe.java. IntUnaryOperator задаёт только контракт вызова; обход реализован здесь.

[Отдельный листинг](examples/java/093_pipe_implementation.java)

## Go

```go
package pipe
func Apply(value int, stages ...func(int) int) int {
    for _, stage := range stages { value = stage(value) }
    return value
}
```

Полный pipe/pipe.go в модуле example; Apply не использует готовую функцию конвейера.

[Отдельный листинг](examples/go/093_pipe_implementation.go)

## Сопоставление

В LMX общий исполнитель формирует right, а библиотека явно выполняет обход. Java использует int-specialized functional interface, Go — обычные функции и variadic slice. Ни один вариант не импортирует готовый Pipe или готовый pipeline/fold для реализации самого Pipe. Обобщённая версия сохранена [отдельно](extended_comparisons/093_pipe_implementation_generalized_comparision.md); она не подменяет эту узкую задачу.

## Более общий случай

[Расширенный пример](extended_comparisons/093_pipe_implementation_generalized_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 369 | 18 |
| Java | 215 | 8 |
| Go | 111 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Gregor Hohpe and Bobby Woolf — Pipes and Filters](https://www.enterpriseintegrationpatterns.com/patterns/messaging/PipesAndFilters.html) — Независимые стадии и соединяющие каналы.
- [Oracle — IntUnaryOperator](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/function/IntUnaryOperator.html) — Контракт int→int и прямой applyAsInt.
- [Go specification — variadic parameters](https://go.dev/ref/spec#Passing_arguments_to_..._parameters) — Передача вариадического списка как slice и его порядок.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
