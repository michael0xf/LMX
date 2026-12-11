# 046. Anti-Corruption Layer (ACL)

На границе двух систем отдельный преобразователь переводит обозначения и правила одной системы в понятия другой.

## Пример

Legacy возвращает цену 12 в целых долларах; новый домен ожидает центы. Для quantity=2 получить 2400.

**Результат** — 2400; 12 превращается в 1200 ровно на ACL-границе.

Одна валюта и целое число долларов без overflow. Обменный курс, дробные доллары, rounding, schema migration и ошибки legacy требуют дополнительных правил.

## LMX

```lmx
Legacy:
    return: int
    dollars:
        return: 12

ACL:
    return: int
    cents:
        return: Legacy\dollars() * 100

Checkout:
    int: quantity
    return: int
    total:
        return: quantity * ACL\cents()
    demo:
        return: total(2)
```

Вызов `Checkout\demo()`. Преобразование единиц написано явно; исходный primitive int не несёт автоматического знания о валюте.

[Отдельный листинг](examples/lmx/046_anti_corruption_layer.lm3)

## Java

```java
class Example {
    static int legacyDollars() { return 12; }
    static int cents() { return legacyDollars() * 100; }
    static int total(int quantity) { return quantity * cents(); }
    static int demo() { return total(2); }
}
```

[Отдельный листинг](examples/java/046_anti_corruption_layer.java)

## Go

```go
package main
func legacyDollars() int { return 12 }
func cents() int { return legacyDollars() * 100 }
func total(quantity int) int { return quantity * cents() }
func demo() int { return total(2) }
```

[Отдельный листинг](examples/go/046_anti_corruption_layer.go)

## Сопоставление

ACL отвечает за смысловые различия, а не только переименование метода. Перенос Legacy за HTTP не меняет эту обязанность; transport adapter работает отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 165 | 15 |
| Java | 177 | 6 |
| Go | 162 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft — Anti-Corruption Layer](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer) — Изоляция различных семантических моделей.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
