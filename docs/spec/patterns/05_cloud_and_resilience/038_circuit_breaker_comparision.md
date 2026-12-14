# 038. Circuit Breaker

Если служба многократно отвечает отказом, новые запросы к ней временно прекращают. Позже пробный вызов позволяет проверить, восстановилась ли она.

## Пример

Вызовы в моменты 0 и 1 завершаются отказом; вызов в 2 должен быть отклонён; проба в 6 успешна.

**Результат** — результаты 0, 0, −1, 1; провайдер вызывается три раза; после пробы счётчик отказов равен нулю.

Это минимальный breaker по последовательным отказам. Оконная статистика, конкурентные in-flight запросы, классификация ошибок и длительность самой попытки требуют отдельного профиля.

## LMX

**Статус:** Выбор вхождения OCC требует поддержки нового P0; этот LMX-пример ещё не принят на новом синтаксисе.

```lmx
# OCC occurrence selection requires new P0 support; not yet validated.
BreakerMessage:
    int: now
    @: request
    int:
        failures := 0
        until := 0
    return: int
    invoke:
        if: now < node\(1)int\until
            return: -1
        int: ok := request()
        if: ok = 1
            node\(1)int\failures := 0
            node\(1)int\until := 0
            return: 1
        node\(1)int\failures += 1
        if: node\(1)int\failures >= 2
            node\(1)int\until := now + 5
        return: 0
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

request(): int возвращает 1 только при семантическом успехе, 0 при отказе; now — монотонное время из хоста. Провайдер завершает одну попытку до возврата; тест подаёт последовательность 0,0,1. Все три реализации вызываются последовательно одним владельцем.

[Отдельный листинг](examples/lmx/038_circuit_breaker.lm3)

## Go

```go
type Breaker struct { failures, until int }
func (b *Breaker) Invoke(now int, request func() int) int {
    if now < b.until { return -1 }
    if request() == 1 { b.failures = 0; b.until = 0; return 1 }
    b.failures++
    if b.failures >= 2 { b.until = now + 5 }
    return 0
}
```

[Отдельный листинг](examples/go/038_circuit_breaker.go)

## C#

```csharp
sealed class Breaker {
    int failures, until;
    public int Invoke(int now, System.Func<int> request) {
        if (now < until) return -1;
        if (request() == 1) { failures = 0; until = 0; return 1; }
        failures++;
        if (failures >= 2) until = now + 5;
        return 0;
    }
}
```

[Отдельный листинг](examples/csharp/038_circuit_breaker.cs)

## Сопоставление

LMX выражает автомат состоянием Message; Go и C# используют состояние экземпляра. Единственная проба обеспечивается выбранным последовательным контрактом, а не атомарной проверкой общего флага.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 320 | 20 |
| Go | 205 | 8 |
| C# | 200 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) — После двух последовательных отказов владелец временно запрещает новые обращения и затем допускает пробу.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
