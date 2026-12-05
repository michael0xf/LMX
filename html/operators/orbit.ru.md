# Орбиты

Орбиты — библиотека SGP4.

[Все группы операторов](../operators.ru.md)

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

- `orbit\dpper`
- `orbit\dscom`
- `orbit\dsinit`
- `orbit\dspace`
- `orbit\getgravconst`
- `orbit\gstime`
- `orbit\initl`
- `orbit\jday`
- `orbit\sgp4`
- `orbit\sgp4init`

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

- `orbit\getRV`
- `orbit\getRVForDate`
- `orbit\parseEpoch`
- `orbit\parseLines`

[Все группы операторов](../operators.ru.md)
