# 016. Repository

Репозиторий даёт доступ к хранимым объектам как к коллекции и берёт на себя поиск в конкретном хранилище.

**Отдельное сравнение реализации:** [094. FindById — implementation](094_find_by_id_implementation_comparision.md)

## Пример

В памяти уже есть два счёта. На счёте 7 лежат 100 центов, а на счёте 9 — 250. Запросим по очереди счета 9 и 10.

**Результат** — первый запрос вернёт существующий объект счёта 9, второй сообщит, что совпадений нет. Новых счетов при поиске не появится.

Поиск идёт в памяти по номеру счёта. При совпадении нескольких номеров возвращается первая запись. Обратите внимание, где хранится сам счёт и где описано условие поиска.

## LMX

```lmx
Repository:
    []@: rows
    int: id
    return: @
    Match:
        int: id
        @: row
        return: int
        accepts:
            return: row\int\id = id
    ---
    find:
        throws: copy(@FxThrows\predicate) copy(@partial\throws)
        @: found := findFirst(rows, partial(@Match\accepts, (id)))
        if: found\present != 0
            return: \found\value
        @: missing := 0
        return: missing
```

findFirst выполняет единственный общий поиск; локальный Match задаёт только доменное равенство id. id является явным первым входом Match; partial связывает его перед передачей unary-предиката в findFirst. Общий поиск не ограничен типом ключа. Maybe явно преобразуется в прежний договор клиента: исходная ссылка при успехе и нулевая ссылка при отсутствии. Тело обхода в клиенте не повторяется.

[Отдельный листинг](examples/lmx/016_repository.lm3)

## Python

```python
from dataclasses import dataclass

@dataclass
class Account:
    id: int
    cents: int

class Repository:
    def __init__(self, rows): self.rows = rows
    def find(self, id): return next((row for row in self.rows if row.id == id), None)
```

Используются настоящие dataclass и next(generator, default). Реализация094 не импортируется.

[Отдельный листинг](examples/python/016_repository.py)

## C#

```csharp
#nullable enable
using System.Collections.Generic;
using System.Linq;
public sealed record Account(int Id, int Cents);
public sealed class Repository(IReadOnlyList<Account> rows) {
    public Account? Find(int id) => rows.FirstOrDefault(row => row.Id == id);
}
```

Настоящий LINQ FirstOrDefault; Account сохраняет поля Id и Cents.

[Отдельный листинг](examples/csharp/016_repository.cs)

## Сопоставление

Клиент указывает номер счёта. Репозиторий выбирает способ поиска и возвращает найденный объект. Если заменить перебор записей поиском по индексу, порядок обращения клиента останется тем же.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 258 | 18 |
| Python | 189 | 8 |
| C# | 227 | 7 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Python next](https://docs.python.org/3/library/functions.html#next) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.
- [LINQ FirstOrDefault](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.firstordefault) — Официальный контракт; самостоятельные реализации написаны для указанной границы сравнения.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
