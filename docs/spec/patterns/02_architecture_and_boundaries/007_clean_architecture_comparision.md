# 007. Clean Architecture

Входные данные сначала приводят к виду, с которым работают правила предметной области. Поэтому один сценарий можно вызвать из разных интерфейсов.

## Пример

При доходе 100 и расходах 60 правило требует остаток не менее 30; внешний presenter переводит решение в код 200.

**Результат** — 200; при доходе 70 и расходах 60 — 422.

Числовой ответ — работа presenter, не отправка HTTP. Аутентификация, хранилище и compile-time module enforcement не показаны.

## LMX

```lmx
Policy:
    int: income
    int: expense
    return: int
    eligible:
        return: income - expense >= 30

Presenter:
    int: decision
    return: int
    render:
        if: decision != 0
            return: 200
        return: 422

UseCase:
    int: income
    int: expense
    @: output
    return: int
    execute:
        return: output(decision := Policy\eligible(income expense))
    demo:
        return: execute(100, 60, @Presenter\render)
```

Вызов `UseCase\demo()`. output(decision:int)→int — внешний порт отображения; бизнес-правило не читает HTTP-профиль или GUI. Сокращение: income/expense use ordinary autofill; the predicate still sees both actual values.

[Отдельный листинг](examples/lmx/007_clean_architecture.lm3)

## Java

```java
class Example {
    interface Output { int present(boolean decision); }
    static boolean eligible(int income, int expense) { return income - expense >= 30; }
    static int execute(int income, int expense, Output output) {
        return output.present(eligible(income, expense));
    }
    static int render(boolean decision) { return decision ? 200 : 422; }
    static int demo() { return execute(100, 60, Example::render); }
}
```

[Отдельный листинг](examples/java/007_clean_architecture.java)

## Go

```go
package main
func eligible(income, expense int) bool { return income-expense >= 30 }
func execute(income, expense int, output func(bool) int) int {
    return output(eligible(income, expense))
}
func render(decision bool) int { if decision { return 200 }; return 422 }
func demo() int { return execute(100, 60, render) }
```

[Отдельный листинг](examples/go/007_clean_architecture.go)

## Сопоставление

Важна направленность зависимостей к policy/use case. Один файл показывает связи; отсутствие ссылок внутрь UI проверяется по выделенным модулям реального проекта.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 300 | 22 |
| Java | 341 | 9 |
| Go | 268 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Robert C. Martin — The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) — Правило направления зависимостей и use cases.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
