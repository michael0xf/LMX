# 014. Blackboard

Несколько независимых участников читают общую доску. Тот, кому хватает сведений, дописывает свой результат, и им могут воспользоваться остальные.

## Пример

В доске raw=4. Эксперт A выводит normalized=5, эксперт B выводит result=10. Планировщик пробует B раньше A.

**Результат** — 10; требуется следующий проход после добавления normalized.

Два монотонных правила на положительном fixture. Для произвольных правил нужна политика agenda, конфликтов и завершения; zero служит доменным маркером отсутствующего факта, не LMX uninit.

## LMX

```lmx
Board:
    int:
        raw := 4
        normalized := 0
        result := 0

Experts:
    @: board := @Board
    return: int
    normalize:
        if: board\int\normalized = 0
            board\int\normalized := board\int\raw + 1
            return: 1
        return: 0
    derive:
        if: board\int\normalized != 0 && board\int\result = 0
            board\int\result := board\int\normalized * 2
            return: 1
        return: 0
    demo:
        board\int\normalized := 0
        board\int\result := 0
        int: changed := 1
        while: changed != 0
            changed := derive() + normalize()
        return: board\int\result
```

Вызов `Experts\demo()`. Доска и источники знаний живут в одном Message; общий граф меняет только его последовательный исполнитель.

[Отдельный листинг](examples/lmx/014_blackboard.lm3)

## Java

```java
class Example {
    static class Board { int raw = 4, normalized, result; }
    static int normalize(Board b) {
        if (b.normalized != 0) return 0;
        b.normalized = b.raw + 1;
        return 1;
    }
    static int derive(Board b) {
        if (b.normalized == 0 || b.result != 0) return 0;
        b.result = b.normalized * 2;
        return 1;
    }
    static int demo() {
        Board b = new Board(); int changed = 1;
        while (changed != 0) changed = derive(b) + normalize(b);
        return b.result;
    }
}
```

[Отдельный листинг](examples/java/014_blackboard.java)

## Go

```go
package main
type Board struct { Raw, Normalized, Result int }
func normalize(b *Board) int {
    if b.Normalized != 0 { return 0 }
    b.Normalized = b.Raw + 1
    return 1
}
func derive(b *Board) int {
    if b.Normalized == 0 || b.Result != 0 { return 0 }
    b.Result = b.Normalized * 2
    return 1
}
func demo() int {
    b := &Board{Raw: 4}
    changed := 1
    for changed != 0 { changed = derive(b) + normalize(b) }
    return b.Result
}
```

[Отдельный листинг](examples/go/014_blackboard.go)

## Сопоставление

Порядок B→A показывает отличие от фиксированной цепочки фильтров. Источник знаний проверяет применимость; controller повторяет проход до отсутствия изменений.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 397 | 25 |
| Java | 351 | 18 |
| Go | 325 | 18 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Daniel D. Corkill — Blackboard Systems](https://dancorkill.com/pubs/ai-expert.pdf) — Авторская статья об источниках знаний, доске и управлении.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
