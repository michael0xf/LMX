# 052. Throttling

Ограничение частоты запросов защищает службу от перегрузки. Для каждого запроса нужно решить, можно ли принять его сейчас.

## Пример

Лимит два запроса на окно длиной 10. Запросы приходят в моменты 0,1,2,10.

**Результат** — результаты allow: 1,1,0,1.

Fixed window допускает всплеск на границе соседних окон. Это не token bucket, скользящее окно или распределённая квота.

## LMX

```lmx
ThrottleMessage:
    int:
        now
        window := -1
        count := 0
    return: int
    allow:
        int: current := now / 10
        if: current != node\int\window
            node\int\window := current
            node\int\count := 0
        if: node\int\count >= 2
            return: 0
        node\int\count += 1
        return: 1
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

now:int — неубывающее целое время; целочисленное деление. Вызовы последовательны в одном владельце. HTTP-профиль отображает allow=0 в выбранный admission отказ, например 429, и не исполняет бизнес-операцию.

[Отдельный листинг](examples/lmx/052_throttling.lm3)

## Go

```go
type Throttle struct { window, count int }
func (t *Throttle) Allow(now int) bool {
    current := now / 10
    if current != t.window { t.window = current; t.count = 0 }
    if t.count >= 2 { return false }
    t.count++; return true
}
```

[Отдельный листинг](examples/go/052_throttling.go)

## C#

```csharp
sealed class Throttle {
    int window = -1, count;
    public bool Allow(int now) {
        int current = now / 10;
        if (current != window) { window = current; count = 0; }
        if (count >= 2) return false;
        count++; return true;
    }
}
```

[Отдельный листинг](examples/csharp/052_throttling.cs)

## Сопоставление

Алгоритм и состояние совпадают; Message устраняет конкурентную модификацию счётчика внутри данного владельца. Разные владельцы не делят один глобальный лимит автоматически.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 197 | 15 |
| Go | 177 | 7 |
| C# | 170 | 9 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Throttling](https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling) — Admission ограничивает число запросов в фиксированном временном окне.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
