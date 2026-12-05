# Астрономические вычисления

Астрономические вычисления — библиотека ERFA.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `astro`.

Задача начинается с выбора шкалы времени и системы координат. Затем вычисляются параметры наблюдателя или преобразования, а по ним — положение объекта. Операции с углами, векторами и матрицами служат отдельными строительными блоками этих расчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ERFA | [Справка](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/astro.lm2#L5) | Астрономические эталонные алгоритмы, включая приведение углов к стандартным диапазонам. |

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

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L2057)
- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L2100)
- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L2434)
- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L2070)
- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L2085)
- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L2847)
- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L2453)
- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L2865)
- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L1989)
- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L2867)
- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L2001)
- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L1516)
- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L2030)
- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L1718)
- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L934)
- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L1731)
- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L1744)
- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L1757)
- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L1770)
- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L948)
- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L43)
- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L29)
- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L1783)
- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L1796)
- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L976)
- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L962)
- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L1004)
- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L990)
- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L1018)
- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L1809)
- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L1032)

<a id="purpose-angles"></a>
## Углы и атмосферная рефракция

Нормализация приводит угол к заданному диапазону; преобразование в часы, градусы, минуты и секунды меняет его представление. В примере ниже `eraAnp` возвращает угол в диапазоне `[0, 2π)`.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Углы в радианах: широта, часовой угол, склонение, азимут/высота либо координаты двух направлений. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Градусы/угловые минуты/секунды, знак и выходное разложение угла; `ndp` — знаки дробной части секунд. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | Для рефракции: давление hPa, температура °C, влажность 0–1 и длина волны µm; `refa`/`refb` получают коэффициенты. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L2044)
- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L864)
- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L15)
- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L2785)
- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L2787)
- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L2905)
- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L906)
- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L2879)
- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L2480)
- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L2796)
- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L749)
- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L2490)
- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L2798)

<a id="example-capi_d75e5c4f7bf302fb"></a>
### Пример: `astro\eraAnp`

Приведение -0.1 радиана к диапазону от 0 включительно до 2*pi исключительно.

```lmx
Examples:
    usage:
        double: a -0.1
        return: double
        run:
            return: astro\eraAnp(a := a)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_science_extra_erfa\Examples\usage\run(-0.1)
```

Результаты по порядку: `6.183185307179587`. Допуск: `0.00000000000001`.


В проверке примера ожидается: `6.183185307179587`.

[Пример на LMX](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx#L55)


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

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1377)
- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L1408)
- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1395)
- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L1625)
- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1279)
- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L158)
- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1218)
- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1346)
- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L233)
- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L66)
- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L213)
- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L462)
- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L340)
- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L1597)
- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L192)
- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L613)
- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L1611)
- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L1437)
- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L282)
- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L1485)
- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L2388)
- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L2404)
- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1105)
- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1110)
- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1115)
- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1306)
- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L552)
- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L819)
- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L2311)
- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L511)
- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L516)
- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L521)
- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L2195)
- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L2182)
- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L116)
- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L134)
- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L2143)
- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L362)
- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L920)
- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L383)
- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L404)
- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L849)
- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L2660)
- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L764)
- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L1692)
- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L2130)
- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1362)
- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L2016)
- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L537)
- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L425)
- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L656)
- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L1705)
- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1202)
- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L806)
- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L495)
- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1319)

<a id="purpose-earth"></a>
## Вращение Земли, прецессия и нутация

Матрицы прецессии, нутации, вращения Земли и движения полюса описывают разные части преобразования. Выбор модели и даты задаётся аргументами соответствующей операции.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Двухчастная дата TT для precession/nutation; части суммируются. |
| `uta`, `utb` | Двухчастная дата UT1 для вращения Земли. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Углы nutation, средний наклон и параметры небесного полюса/CIO в радианах. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | Матрицы 3 × 3 для frame bias, precession, nutation и их композиции: построители заполняют их, запросы углов используют готовые матрицы. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1233)
- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1238)
- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L2335)
- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L2836)
- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L2805)
- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L2807)
- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L2809)
- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L2811)
- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L2813)
- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L2155)
- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L2869)
- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L2929)
- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L2931)
- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L2871)
- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L2933)
- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L2918)
- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L580)
- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L2935)
- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L2920)
- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L1638)
- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L1643)
- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L1648)
- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L1653)
- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1154)
- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L2817)
- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L2819)
- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L2298)
- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L633)
- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L1457)
- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L1462)
- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L638)
- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L1467)
- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1088)
- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1093)
- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1190)
- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1178)
- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L832)
- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L597)
- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L2856)
- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L2821)
- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L2823)
- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L2858)
- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L2825)
- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L2827)
- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L1679)
- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L1573)
- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L1578)
- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L1583)

<a id="purpose-ephemerides"></a>
## Эфемериды и движение тел

Эфемериды связывают дату с положением и скоростью тела. Система координат и шкала времени определяются выбранной моделью.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Двухчастная дата/пары эпох; для переноса каталожных данных используются даты TDB. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Начальные RA/Dec в радианах, собственные движения rad/year, параллакс arcsec и лучевая скорость km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Выходные каталожные параметры в тех же единицах. |
| `pv`, `pvh`, `pvb` | Массив 2 × 3: положение и скорость. У эфемерид ERFA — au и au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1293)
- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1915)
- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L2115)
- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L2224)
- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1059)
- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L1046)
- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L301)
- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L92)
- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L2255)
- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L97)
- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L479)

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

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L2210)
- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L1976)
- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L1420)
- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L253)
- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L444)
- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L2362)
- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L2765)
- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L2591)
- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L2623)
- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L2671)
- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L704)
- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1127)
- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L719)
- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L2815)
- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L2885)
- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L2887)
- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L2889)
- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L2891)
- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L2893)
- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L2895)
- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L2897)
- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L2899)
- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L2901)
- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L2903)
- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L2907)
- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L2909)
- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L2911)
- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L566)
- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L734)
- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L2775)
- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L2644)
- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L878)
- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1821)
- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L892)
- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1832)
- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1843)
- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1854)
- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1865)
- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1139)
- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1144)
- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1149)
- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L793)
- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L1544)
- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L2602)
- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L2285)
- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L1559)
- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L2485)
- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L1501)
- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L2575)
- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1071)
- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1076)
- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1166)
- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L2514)
- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L2531)
- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L2169)
- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L1666)
- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L2634)
- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L2271)
- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L2502)
- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L2323)
- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L2519)
- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L2536)
- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L319)
- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1940)
- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1928)
- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L2560)
- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L2565)
- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L2741)
- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L2752)
- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1876)
- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L2683)
- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L2707)
- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L2548)
- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1898)
- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1887)
- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L2416)
- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L2463)
- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1952)
- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1964)
- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L673)
- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1252)
- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L779)
- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1332)
- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L689)
- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L2238)
- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L2730)
- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L2695)
- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L2719)
- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L2468)
- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L2941)
- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L2943)
- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L2945)
- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L2580)
- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L2612)
- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L2649)

[Все группы операторов](../operators.ru.md)
