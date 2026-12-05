# Астрономические вычисления

Астрономические вычисления — библиотека ERFA.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `astro`.

Задача начинается с выбора шкалы времени и системы координат. Затем вычисляются параметры наблюдателя или преобразования, а по ним — положение объекта. Операции с углами, векторами и матрицами служат отдельными строительными блоками этих расчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ERFA | [Справка](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/science_extra_erfa.lm3) | Астрономические эталонные алгоритмы, включая приведение углов к стандартным диапазонам. |

## Содержание

- [Шкалы времени и календарь](#purpose-time)
- [Углы и атмосферная рефракция](#purpose-angles)
- [Небесные координаты и преобразования](#purpose-coordinates)
- [Вращение Земли, прецессия и нутация](#purpose-earth)
- [Эфемериды и движение тел](#purpose-ephemerides)
- [Векторы, матрицы и кинематика](#purpose-vectors)

<a id="purpose-time"></a>
## Шкалы времени и календарь

Преобразования явно указывают исходную и целевую шкалы: UTC, TAI, TT, UT1 или TDB. В интерфейсах с двумя частями Julian date обе части вместе задают одну дату.

| Аргументы | Назначение и использование |
| --- | --- |
| `iy`, `im`, `id`, `ihmsf`, `ndp` | Год, месяц, день; `ihmsf` — часы, минуты, секунды и дробная часть. `ndp` задаёт число десятичных знаков при форматировании. |
| `dj1`, `dj2`, `djm0`, `djm` | Две части Julian Date либо начало и смещение Modified Julian Date; обе части суммируются. |
| `tai1`, `tai2`, `tt1`, `tt2`, `utc1`, `utc2`, `ut11`, `ut12`, `tdb1`, `tdb2` | Пары частей даты в шкале, указанной префиксом; UTC использует quasi-Julian Date с учётом leap seconds. |
| `dut1`, `dta`, `dtr`, `dt`, `sec` | Поправки между шкалами времени и секунды внутри календарного времени задаются в секундах. |

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2312)
- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3212)
- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3267)
- [`astro\eraD2tf`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3286)
- [`astro\eraDat`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3301)
- [`astro\eraDtdb`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1881)
- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3317)
- [`astro\eraEpb`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1950)
- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3395)
- [`astro\eraEpj`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1959)
- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3409)
- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3815)
- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3832)
- [`astro\eraTaitt`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5112)
- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5127)
- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5143)
- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5158)
- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5173)
- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5188)
- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5203)
- [`astro\eraTf2a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5219)
- [`astro\eraTf2d`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5235)
- [`astro\eraTttai`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5391)
- [`astro\eraTttcg`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5406)
- [`astro\eraTttdb`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5421)
- [`astro\eraTtut1`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5437)
- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5453)
- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5469)
- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5485)
- [`astro\eraUtctai`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5501)
- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5516)

<a id="purpose-angles"></a>
## Углы и атмосферная рефракция

Нормализация приводит угол к заданному диапазону; преобразование в часы, градусы, минуты и секунды меняет его представление. В примере ниже `eraAnp` возвращает угол в диапазоне `[0, 2π)`.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Углы в радианах: широта, часовой угол, склонение, азимут/высота либо координаты двух направлений. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Градусы/угловые минуты/секунды, знак и выходное разложение угла; `ndp` — знаки дробной части секунд. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | Для рефракции: давление hPa, температура °C, влажность 0–1 и длина волны µm; `refa`/`refb` получают коэффициенты. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2297)
- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2343)
- [`astro\eraAf2a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2359)
- [`astro\eraAnp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1865)
- [`astro\eraAnpm`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1873)
- [`astro\eraFapa03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2066)
- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3753)
- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2169)
- [`astro\eraPap`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4195)
- [`astro\eraPas`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2197)
- [`astro\eraRefco`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4816)
- [`astro\eraSepp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5002)
- [`astro\eraSeps`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2257)

<a id="example-capi_d75e5c4f7bf302fb"></a>
### Пример: `astro\eraAnp`

Приведение -0.1 радиана к диапазону от 0 включительно до 2*pi исключительно.

```lmx
Examples:
    usage:
        double: a -0.1
        return: double
        run:
            return: C99Direct_capi_d75e5c4f7bf302fb\invoke(a := a)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_science_extra_erfa\Examples\usage\run(-0.1)
```

Результаты по порядку: `6.183185307179587`. Допуск: `0.00000000000001`.


В проверке примера ожидается: `6.183185307179587`.

[Пример на LMX](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx#L53)


<a id="purpose-coordinates"></a>
## Небесные координаты и преобразования

Здесь собраны переходы между небесными системами координат и расчёт наблюдаемых координат. Подготовленные астрометрические параметры позволяют повторять преобразование для разных объектов с теми же условиями наблюдения.

| Аргументы | Назначение и использование |
| --- | --- |
| `astrom` | Подготовленные астрометрические параметры. `Ap*` заполняет их, быстрые формы `*q` используют для многих звёзд. |
| `rc`, `dc`, `ri`, `di`, `elong`, `phi`, `xp`, `yp` | Угловые координаты, долгота/широта наблюдателя и полярное движение в радианах. |
| `pr`, `pd`, `px`, `rv`, `hm` | Собственное движение в rad/year, параллакс в arcsec, лучевая скорость в km/s, высота наблюдателя в метрах. |
| `date1`, `date2`, `utc1`, `utc2` | Двухчастная дата; вход `date1/date2` у `Atci13` — TDB, `utc1/utc2` — UTC. |
| `rc2i`, `rc2t`, `rbpn` | Матрицы вращения 3 × 3 для перехода между системами координат. |
| `phpa`, `tc`, `rh`, `wl` | Давление hPa, температура °C, относительная влажность 0–1 и длина волны µm для атмосферной поправки. |

- [`astro\eraApcg`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2375)
- [`astro\eraApcg13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2391)
- [`astro\eraApci`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2405)
- [`astro\eraApci13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2424)
- [`astro\eraApco`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2439)
- [`astro\eraApco13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2467)
- [`astro\eraApcs`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2492)
- [`astro\eraApcs13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2509)
- [`astro\eraApio`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2551)
- [`astro\eraApio13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2572)
- [`astro\eraAtci13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2637)
- [`astro\eraAtciq`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2659)
- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2679)
- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2701)
- [`astro\eraAtco13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2717)
- [`astro\eraAtic13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2752)
- [`astro\eraAticq`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2770)
- [`astro\eraAticqn`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2786)
- [`astro\eraAtio13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2804)
- [`astro\eraAtioq`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2834)
- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2881)
- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2909)
- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2986)
- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3000)
- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3014)
- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3028)
- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3043)
- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3059)
- [`astro\eraC2s`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3074)
- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3088)
- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3106)
- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3124)
- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3142)
- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3157)
- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3172)
- [`astro\eraC2txy`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3192)
- [`astro\eraEform`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3368)
- [`astro\eraFk425`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3455)
- [`astro\eraFk45z`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3478)
- [`astro\eraFk524`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3494)
- [`astro\eraFk52h`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3517)
- [`astro\eraFk54z`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3540)
- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3558)
- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3571)
- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3621)
- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3636)
- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3652)
- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3669)
- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3685)
- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3730)
- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3769)
- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3788)
- [`astro\eraS2c`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4940)
- [`astro\eraS2p`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4954)
- [`astro\eraS2pv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4969)
- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4987)

<a id="purpose-earth"></a>
## Вращение Земли, прецессия и нутация

Матрицы прецессии, нутации, вращения Земли и движения полюса описывают разные части преобразования. Выбор модели и даты задаётся аргументами соответствующей операции.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Двухчастная дата TT для precession/nutation; части суммируются. |
| `uta`, `utb` | Двухчастная дата UT1 для вращения Земли. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Углы nutation, средний наклон и параметры небесного полюса/CIO в радианах. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | Матрицы 3 × 3 для frame bias, precession, nutation и их композиции: построители заполняют их, запросы углов используют готовые матрицы. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2940)
- [`astro\eraBp06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2956)
- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2972)
- [`astro\eraEe00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1894)
- [`astro\eraEe00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1905)
- [`astro\eraEe00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1914)
- [`astro\eraEe06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1923)
- [`astro\eraEect00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1932)
- [`astro\eraEo06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1941)
- [`astro\eraEors`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3382)
- [`astro\eraEra00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1977)
- [`astro\eraGmst00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2098)
- [`astro\eraGmst06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2109)
- [`astro\eraGmst82`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2120)
- [`astro\eraGst00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2129)
- [`astro\eraGst00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2140)
- [`astro\eraGst06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3714)
- [`astro\eraGst06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2149)
- [`astro\eraGst94`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2160)
- [`astro\eraNut00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4064)
- [`astro\eraNut00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4079)
- [`astro\eraNut06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4094)
- [`astro\eraNut80`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4109)
- [`astro\eraNutm80`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4124)
- [`astro\eraObl06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2179)
- [`astro\eraObl80`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2188)
- [`astro\eraPn`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4384)
- [`astro\eraPn00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4398)
- [`astro\eraPn00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4419)
- [`astro\eraPn00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4440)
- [`astro\eraPn06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4461)
- [`astro\eraPn06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4482)
- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4503)
- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4517)
- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4531)
- [`astro\eraPnm80`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4545)
- [`astro\eraPom00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4559)
- [`astro\eraPrec76`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4618)
- [`astro\eraS00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2208)
- [`astro\eraS00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2219)
- [`astro\eraS00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2228)
- [`astro\eraS06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2237)
- [`astro\eraS06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2248)
- [`astro\eraSp00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2268)
- [`astro\eraXy06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5543)
- [`astro\eraXys00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5558)
- [`astro\eraXys00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5574)
- [`astro\eraXys06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5590)

<a id="purpose-ephemerides"></a>
## Эфемериды и движение тел

Эфемериды связывают дату с положением и скоростью тела. Система координат и шкала времени определяются выбранной моделью.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Двухчастная дата/пары эпох; для переноса каталожных данных используются даты TDB. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Начальные RA/Dec в радианах, собственные движения rad/year, параллакс arcsec и лучевая скорость km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Выходные каталожные параметры в тех же единицах. |
| `pv`, `pvh`, `pvb` | Массив 2 × 3: положение и скорость. У эфемерид ERFA — au и au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3423)
- [`astro\eraLd`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3847)
- [`astro\eraLdn`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3865)
- [`astro\eraLdsun`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3881)
- [`astro\eraMoon98`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3993)
- [`astro\eraPlan94`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4254)
- [`astro\eraPmpx`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4337)
- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4357)
- [`astro\eraPvstar`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4723)
- [`astro\eraStarpm`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5039)
- [`astro\eraStarpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5066)

<a id="purpose-vectors"></a>
## Векторы, матрицы и кинематика

Для положения используются трёхкомпонентные векторы; пары положения и скорости обрабатываются отдельными операциями. Поворот вектора и умножение матриц сохраняют порядок операндов.

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `a`, `b`, `v` | `p`/`v` — векторы из трёх компонентов. `a`/`b` имеют форму 3, 2 × 3 или 3 × 3 в векторных, PV- и матричных операциях; в gnomonic-формах это угловые координаты. |
| `r` | Матрица вращения 3 × 3 либо скалярный радиус в сферических преобразованиях. |
| `pv` | Пара векторов 2 × 3: положение и скорость. |
| `theta`, `phi`, `psi` | Сферические координаты и углы поворотов в радианах. |
| `t`, `date1`, `date2`, `epj` | В фундаментальных аргументах `t` — Julian centuries от J2000.0; даты задаются двумя частями, `epj` — Julian epoch. |
| `xi`, `eta` | Координаты на касательной плоскости для gnomonic-проекции. |

- [`astro\eraAb`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2327)
- [`astro\eraAper`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2524)
- [`astro\eraAper13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2537)
- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2596)
- [`astro\eraAtccq`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2617)
- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2853)
- [`astro\eraBi00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2926)
- [`astro\eraCp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3228)
- [`astro\eraCpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3241)
- [`astro\eraCr`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3254)
- [`astro\eraEceq06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3337)
- [`astro\eraEcm06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3354)
- [`astro\eraEqec06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3438)
- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1968)
- [`astro\eraFad03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1986)
- [`astro\eraFae03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L1994)
- [`astro\eraFaf03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2002)
- [`astro\eraFaju03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2010)
- [`astro\eraFal03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2018)
- [`astro\eraFalp03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2026)
- [`astro\eraFama03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2034)
- [`astro\eraFame03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2042)
- [`astro\eraFane03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2050)
- [`astro\eraFaom03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2058)
- [`astro\eraFasa03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2074)
- [`astro\eraFaur03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2082)
- [`astro\eraFave03`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2090)
- [`astro\eraFw2m`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3588)
- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3604)
- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3702)
- [`astro\eraIr`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3803)
- [`astro\eraLteceq`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3896)
- [`astro\eraLtecm`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3912)
- [`astro\eraLteqec`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3925)
- [`astro\eraLtp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3941)
- [`astro\eraLtpb`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3954)
- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3967)
- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L3980)
- [`astro\eraNum00a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4007)
- [`astro\eraNum00b`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4021)
- [`astro\eraNum06a`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4035)
- [`astro\eraNumat`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4049)
- [`astro\eraP06e`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4138)
- [`astro\eraP2pv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4167)
- [`astro\eraP2s`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4180)
- [`astro\eraPb06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4208)
- [`astro\eraPdp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4224)
- [`astro\eraPfw06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4237)
- [`astro\eraPm`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4269)
- [`astro\eraPmat00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4281)
- [`astro\eraPmat06`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4295)
- [`astro\eraPmat76`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4309)
- [`astro\eraPmp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4323)
- [`astro\eraPpp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4574)
- [`astro\eraPpsp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4588)
- [`astro\eraPr00`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4603)
- [`astro\eraPv2p`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4636)
- [`astro\eraPv2s`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4649)
- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4667)
- [`astro\eraPvm`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4681)
- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4695)
- [`astro\eraPvppv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4709)
- [`astro\eraPvtob`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4741)
- [`astro\eraPvu`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4760)
- [`astro\eraPvup`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4774)
- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4788)
- [`astro\eraPxp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4802)
- [`astro\eraRm2v`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4833)
- [`astro\eraRv2m`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4846)
- [`astro\eraRx`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4859)
- [`astro\eraRxp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4872)
- [`astro\eraRxpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4886)
- [`astro\eraRxr`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4900)
- [`astro\eraRy`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4914)
- [`astro\eraRz`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L4927)
- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5015)
- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5028)
- [`astro\eraSxp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5084)
- [`astro\eraSxpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5098)
- [`astro\eraTpors`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5251)
- [`astro\eraTporv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5270)
- [`astro\eraTpsts`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5286)
- [`astro\eraTpstv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5303)
- [`astro\eraTpxes`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5318)
- [`astro\eraTpxev`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5335)
- [`astro\eraTr`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5350)
- [`astro\eraTrxp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5363)
- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5377)
- [`astro\eraVersion`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5532)
- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2277)
- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2283)
- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L2289)
- [`astro\eraZp`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5606)
- [`astro\eraZpv`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5618)
- [`astro\eraZr`](../../docs/core_catalog/bindings/science_extra_erfa.lm3#L5630)

[Все группы операторов](../operators.ru.md)
