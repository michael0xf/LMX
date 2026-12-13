# 094. FindById — implementation

Операция `findFirst` ищет первый элемент, для которого выполняется переданное условие. Если совпадений нет, она возвращает пустой `Maybe`.

**Примеры использования:** [016. Repository](016_repository_comparision.md)

## Пример

Просмотреть упорядоченную последовательность записей, вернуть первую с нужным id или отсутствие.

**Результат** — для id 7 возвращается исходная запись 7; при повторном id возвращается первая; неизвестный id и пустой список дают отсутствие.

LMX показывает общий алгоритм с фактическими типами и исходным контекстом. Контрольные реализации сохраняют явно указанный прикладной профиль. Сравнение одного профиля не означает одинакового охвата библиотек или скорости; для полной стоимости прибавляются общие зависимости и runtime каждого языка.

## LMX

```lmx
FxFindFirst:
    @: items accepts
    return: @
    findFirst:
        throws: copy(@FxThrows\predicate)
        @: heldItems := items
        FxSeqInfo\get(heldItems)
        int: count := length(heldItems)
        if: count = 0
            return: FxNone\none()
        @: heldAccepts := accepts
        int: i := 0
        while: i < count
            @:
                value := FxSeqRead\read(heldItems i)
                accepted := FxApply\apply(heldAccepts, FxOne\make(value))
            if: FxSeqPredicate\truth(accepted) != 0
                return: FxSome\some(value := value)
            i += 1
        return: FxNone\none()
```

Точное текущее определение FxFindFirst извлечено из общего ядра. Клиенты используют его каноническое имя и явные доменные аргументы; второго алгоритма в локальном модуле нет. Общие зависимости перечислены и считаются один раз в [реестре](../COMMON_OPERATION_DEPENDENCIES.md).

[Отдельный листинг](examples/lmx/094_find_by_id_implementation.lm3)

## Python

```python
def find_by_id(rows, id):
    for row in rows:
        if row.id == id:
            return row
    return None
```

Полный lookup.py; используются только for, чтение поля, сравнение и return.

[Отдельный листинг](examples/python/094_find_by_id_implementation.py)

## C#

```csharp
#nullable enable
using System.Collections.Generic;
namespace ExampleLib {
    public interface IIdentified { int Id { get; } }
    public static class Records {
        public static T? FindById<T>(IEnumerable<T> rows, int id) where T : class, IIdentified {
            foreach (T row in rows) {
                if (row.Id == id) return row;
            }
            return null;
        }
    }
}
```

Полный ExampleLib.Records с минимальным Id-контрактом; IEnumerable даёт только базовый обход, поиск написан здесь.

[Отдельный листинг](examples/csharp/094_find_by_id_implementation.cs)

## Сопоставление

Во всех трёх языках написаны собственный цикл, сравнение id, ранний return и ветвь отсутствия. Python next/filter и C# FirstOrDefault не используются для реализации helper. LMX и Python требуют поле id структурно, C# выражает тот же нужный доступ через IIdentified. Обобщённая версия сохранена [отдельно](extended_comparisons/094_find_by_id_implementation_generalized_comparision.md); она не подменяет эту узкую задачу.

## Более общий случай

[Расширенный пример](extended_comparisons/094_find_by_id_implementation_generalized_comparision.md). Его размер посчитан отдельно.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 400 | 20 |
| Python | 68 | 5 |
| C# | 266 | 13 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Martin Fowler — Repository](https://martinfowler.com/eaaCatalog/repository.html) — Определение и границы паттерна.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
