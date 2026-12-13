# 023. DTO — Data Transfer Object

Для передачи данных через границу приложения соберём нужные получателю поля в один объект. Такой объект называют DTO.

## Пример

Доменная запись имеет id=7, cents=1250 и секретное поле token. Проекция export выбирает только id и cents.

**Результат** — результат содержит ровно id=7 и cents=1250; token и методы доменного объекта не попадают в DTO.

Сетевой round trip не исполняется листингом. Транспортный профиль задаёт кодировку, versioning и допуск; DTO не является Value Object только из-за отсутствия методов.

## LMX

```lmx
independent: AccountDto:
    int: id := 0
    int: cents := 0

Export:
    @: account
    return: @
    dto:
        return: (merge(@AccountDto, (int: id := account\int\id; int: cents := account\int\cents)))
```

AccountDto — independent-шаблон двух готовых примитивных полей. dto копирует его, явно записывает вычисленные значения в слоты и возвращает готовый DTO. HTTP-профиль LMX уже передаёт application/lmx; проекция предшествует сериализации и Message intake. Сокращение: One merge initializes both independent DTO fields; the source account is not returned.

[Отдельный листинг](examples/lmx/023_dto.lm3)

## Python

```python
from dataclasses import dataclass
@dataclass(frozen=True)
class AccountDto:
    id: int
    cents: int
def export(account):
    return AccountDto(account.id, account.cents)
```

[Отдельный листинг](examples/python/023_dto.py)

## C#

```csharp
public sealed record AccountDto(int Id,int Cents);
public sealed record Account(int Id,int Cents,string Token);
public static class Export {
    public static AccountDto Dto(Account account) => new(account.Id,account.Cents);
}
```

[Отдельный листинг](examples/csharp/023_dto.cs)

## Сопоставление

Во всех трёх вариантах проекция явная. Само наличие сериализатора не делает автоматическую выгрузку всего доменного графа подходящим DTO.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 137 | 8 |
| Python | 145 | 7 |
| C# | 197 | 5 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Data Transfer Object](https://martinfowler.com/eaaCatalog/dataTransferObject.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
