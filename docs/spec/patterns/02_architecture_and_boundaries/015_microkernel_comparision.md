# 015. Microkernel / Plug-in

Ядро оставляет часть работы подключаемому модулю. Чтобы заменить модуль, достаточно сохранить согласованный способ вызова.

## Пример

Установить plugin x*2, выполнить 5; затем установить x*3 и повторить без изменения ядра.

**Результат** — 10 + 15 = 25.

Динамическая загрузка DLL/JAR, sandbox, ABI/version negotiation и выгрузка модулей не реализованы. Паттерн microkernel шире показанного in-process ядра.

## LMX

```lmx
Plugins:
    int: value
    return: int
    twice:
        return: value * 2
    thrice:
        return: value * 3

Kernel:
    @:
        extension := @Plugins\twice
        implementation
    int: value
    return: int
    install:
        node\@\extension := implementation
        return: 1
    execute:
        return: node\@\extension(value)
    demo:
        install(implementation := @Plugins\twice)
        int: first := execute(value := 5)
        install(implementation := @Plugins\thrice)
        return: first + execute(value := 5)
```

Вызов `Kernel\demo()`. Изменяется ссылка extension на уже существующий метод. Это не редактирование исполняемого тела и не скрытая компиляция.

[Отдельный листинг](examples/lmx/015_microkernel.lm3)

## Java

```java
import java.util.function.IntUnaryOperator;
class Example {
    static class Kernel {
        IntUnaryOperator extension = x -> x * 2;
        void install(IntUnaryOperator implementation) { extension = implementation; }
        int execute(int value) { return extension.applyAsInt(value); }
    }
    static int demo() {
        Kernel kernel = new Kernel();
        int first = kernel.execute(5);
        kernel.install(x -> x * 3);
        return first + kernel.execute(5);
    }
}
```

[Отдельный листинг](examples/java/015_microkernel.java)

## Go

```go
package main
type Kernel struct { extension func(int) int }
func (k *Kernel) Install(implementation func(int) int) { k.extension = implementation }
func (k *Kernel) Execute(value int) int { return k.extension(value) }
func demo() int {
    k := &Kernel{extension: func(x int) int { return x * 2 }}
    first := k.Execute(5)
    k.Install(func(x int) int { return x * 3 })
    return first + k.Execute(5)
}
```

[Отдельный листинг](examples/go/015_microkernel.go)

## Сопоставление

Сравнивается минимальная extension point; registry множества имён и discovery не нужны для одной точки. Все реализации используют заменяемое поведение.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 363 | 23 |
| Java | 356 | 14 |
| Go | 326 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Eclipse — Notes on the Plug-in Architecture](https://www.eclipse.org/articles/Article-Plug-in-architecture/plugin_architecture.html) — Практическое устройство ядра и extension points.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
