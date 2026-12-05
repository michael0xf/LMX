# Орбиты

Орбиты — библиотека SGP4.

[Все группы операторов](../operators.ru.md)

Группа: `orbit`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SGP4 | [Справка](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/orbits_sgp4.lm3) | [Каталог](../../docs/core_catalog/catalog/orbits_sgp4.lmx) |

## Содержание

- [Расчёт положения на орбите](#purpose-propagation)
- [Элементы орбиты и время](#purpose-elements)

<a id="purpose-propagation"></a>
## Расчёт положения на орбите

- [`orbit\dpper`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L43)
- [`orbit\dscom`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L44)
- [`orbit\dsinit`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L45)
- [`orbit\dspace`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L46)
- [`orbit\getgravconst`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L49)
- [`orbit\gstime`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L50)
- [`orbit\initl`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L51)
- [`orbit\jday`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L52)
- [`orbit\sgp4`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L55)
- [`orbit\sgp4init`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L56)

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

Условия примера:

- Вход — юлианская дата UT1, а не временная метка Unix или строковая дата UTC.

В проверке примера ожидается: `4.894961212823059`.

[Пример и проверка результата](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx)

<a id="purpose-elements"></a>
## Элементы орбиты и время

- [`orbit\getRV`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L47)
- [`orbit\getRVForDate`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L48)
- [`orbit\parseEpoch`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L53)
- [`orbit\parseLines`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L54)

[Все группы операторов](../operators.ru.md)
