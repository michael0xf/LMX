# Орбиты

Орбиты — библиотека SGP4.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `orbit`.

Пара строк TLE задаёт элементы орбиты и эпоху. После разбора и инициализации SGP4 вычисляет положение и скорость для нужного времени; функции календаря и звёздного времени подготавливают временные аргументы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SGP4 | [Справка](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/orbits_sgp4.lm3) | Расчёт движения спутников и вспомогательные операции, включая гринвичское звёздное время по юлианской дате UT1. |

## Содержание

- [Расчёт положения на орбите](#purpose-propagation)
- [Элементы орбиты и время](#purpose-elements)

<a id="purpose-propagation"></a>
## Расчёт положения на орбите

| Аргументы | Назначение и использование |
| --- | --- |
| `rec`, `satrec` | Подготовленное состояние SGP4 с элементами орбиты и выбранными гравитационными константами; вычисление обновляет рабочие поля. |
| `tsince`, `tc` | Время относительно эпохи орбиты в минутах в процедурах распространения. |
| `r`, `v` | Выходные массивы по три координаты: положение в km, скорость в km/s. |
| `epoch`, `opsmode` | Эпоха и выбранный режим SGP4 при инициализации. |

- [`orbit\dpper`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L137)
- [`orbit\dscom`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L183)
- [`orbit\dsinit`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L202)
- [`orbit\dspace`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L216)
- [`orbit\getgravconst`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L259)
- [`orbit\gstime`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L127)
- [`orbit\initl`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L272)
- [`orbit\jday`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L285)
- [`orbit\sgp4`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L331)
- [`orbit\sgp4init`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L346)

<a id="example-capi_321d925afa0ec545"></a>
### Пример: `orbit\gstime`

Вычисление гринвичского звёздного угла в радианах для юлианской даты 2451545.0.

```lmx
Examples:
    usage:
        double: jdut1 2451545.0
        return: double
        run:
            return: C99Direct_capi_321d925afa0ec545\invoke(jdut1 := jdut1)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_orbits_sgp4\Examples\usage\run(2451545.0)
```

Результаты по порядку: `4.894961212823059`. Допуск: `0.000000000001`.


Условия примера:

- Вход — юлианская дата UT1, а не временная метка Unix или строковая дата UTC.

В проверке примера ожидается: `4.894961212823059`.

[Пример на LMX](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx#L40) · [Тест на LMX](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx#L54)


<a id="purpose-elements"></a>
## Элементы орбиты и время

| Аргументы | Назначение и использование |
| --- | --- |
| `tle`, `line1`, `line2` | Структура орбиты и две строки TLE, из которых она заполняется. |
| `minutesAfterEpoch`, `millisSince1970` | Момент вычисления: минуты после эпохи TLE либо миллисекунды после Unix epoch. |
| `r`, `v` | Выходные массивы из трёх координат: km и km/s. |
| `rec`, `str` | Состояние орбиты и текст эпохи TLE для `parseEpoch`. |

- [`orbit\getRV`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L229)
- [`orbit\getRVForDate`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L244)
- [`orbit\parseEpoch`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L304)
- [`orbit\parseLines`](../../docs/core_catalog/bindings/orbits_sgp4.lm3#L317)

[Все группы операторов](../operators.ru.md)
