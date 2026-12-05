# Астрономические вычисления

Астрономические вычисления — библиотека ERFA.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `astro`.

Задача начинается с выбора шкалы времени и системы координат. Затем вычисляются параметры наблюдателя или преобразования, а по ним — положение объекта. Операции с углами, векторами и матрицами служат отдельными строительными блоками этих расчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ERFA | [Справка](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/astro.lm2#L8) | Астрономические эталонные алгоритмы, включая приведение углов к стандартным диапазонам. |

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

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L5303)
- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L5354)
- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L5358)
- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L5359)
- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L5360)
- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L5361)
- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L5362)
- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L5373)
- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L5374)
- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L5375)
- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L5376)
- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L5424)
- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L5425)
- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L5518)
- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L5519)
- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L5520)
- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L5521)
- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L5522)
- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L5523)
- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L5524)
- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L5525)
- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L5526)
- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L5536)
- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L5537)
- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L5538)
- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L5539)
- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L5540)
- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L5541)
- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L5542)
- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L5543)
- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L5544)

<a id="purpose-angles"></a>
## Углы и атмосферная рефракция

Нормализация приводит угол к заданному диапазону; преобразование в часы, градусы, минуты и секунды меняет его представление. В примере ниже `eraAnp` возвращает угол в диапазоне `[0, 2π)`.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Углы в радианах: широта, часовой угол, склонение, азимут/высота либо координаты двух направлений. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Градусы/угловые минуты/секунды, знак и выходное разложение угла; `ndp` — знаки дробной части секунд. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | Для рефракции: давление hPa, температура °C, влажность 0–1 и длина волны µm; `refa`/`refb` получают коэффициенты. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L5302)
- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L5305)
- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L5306)
- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L5307)
- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L5308)
- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L5391)
- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L5419)
- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L5420)
- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L5451)
- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L5452)
- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L5491)
- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L5509)
- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L5510)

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

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L5309)
- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L5310)
- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L5311)
- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L5312)
- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L5313)
- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L5314)
- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L5315)
- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L5316)
- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L5319)
- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L5320)
- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L5323)
- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L5324)
- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L5325)
- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L5326)
- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L5327)
- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L5328)
- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L5329)
- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L5330)
- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L5331)
- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L5332)
- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L5334)
- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L5335)
- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L5340)
- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L5341)
- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L5342)
- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L5343)
- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L5344)
- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L5345)
- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L5346)
- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L5347)
- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L5348)
- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L5349)
- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L5350)
- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L5351)
- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L5352)
- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L5353)
- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L5370)
- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L5395)
- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L5396)
- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L5397)
- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L5398)
- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L5399)
- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L5400)
- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L5401)
- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L5404)
- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L5405)
- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L5406)
- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L5407)
- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L5408)
- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L5418)
- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L5421)
- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L5422)
- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L5505)
- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L5506)
- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L5507)
- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L5508)

<a id="purpose-earth"></a>
## Вращение Земли, прецессия и нутация

Матрицы прецессии, нутации, вращения Земли и движения полюса описывают разные части преобразования. Выбор модели и даты задаётся аргументами соответствующей операции.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Двухчастная дата TT для precession/nutation; части суммируются. |
| `uta`, `utb` | Двухчастная дата UT1 для вращения Земли. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Углы nutation, средний наклон и параметры небесного полюса/CIO в радианах. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | Матрицы 3 × 3 для frame bias, precession, nutation и их композиции: построители заполняют их, запросы углов используют готовые матрицы. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L5337)
- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L5338)
- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L5339)
- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L5365)
- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L5366)
- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L5367)
- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L5368)
- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L5369)
- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L5371)
- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L5372)
- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L5380)
- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L5410)
- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L5411)
- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L5412)
- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L5413)
- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L5414)
- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L5415)
- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L5416)
- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L5417)
- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L5441)
- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L5442)
- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L5443)
- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L5444)
- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L5445)
- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L5446)
- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L5447)
- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L5464)
- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L5465)
- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L5466)
- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L5467)
- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L5468)
- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L5469)
- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L5470)
- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L5471)
- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L5472)
- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L5473)
- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L5474)
- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L5478)
- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L5500)
- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L5501)
- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L5502)
- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L5503)
- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L5504)
- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L5513)
- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L5549)
- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L5550)
- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L5551)
- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L5552)

<a id="purpose-ephemerides"></a>
## Эфемериды и движение тел

Эфемериды связывают дату с положением и скоростью тела. Система координат и шкала времени определяются выбранной моделью.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Двухчастная дата/пары эпох; для переноса каталожных данных используются даты TDB. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Начальные RA/Dec в радианах, собственные движения rad/year, параллакс arcsec и лучевая скорость km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Выходные каталожные параметры в тех же единицах. |
| `pv`, `pvh`, `pvb` | Массив 2 × 3: положение и скорость. У эфемерид ERFA — au и au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L5377)
- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L5426)
- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L5427)
- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L5428)
- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L5436)
- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L5456)
- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L5462)
- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L5463)
- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L5485)
- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L5514)
- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L5515)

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

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L5304)
- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L5317)
- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L5318)
- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L5321)
- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L5322)
- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L5333)
- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L5336)
- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L5355)
- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L5356)
- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L5357)
- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L5363)
- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L5364)
- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L5378)
- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L5379)
- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L5381)
- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L5382)
- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L5383)
- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L5384)
- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L5385)
- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L5386)
- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L5387)
- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L5388)
- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L5389)
- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L5390)
- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L5392)
- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L5393)
- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L5394)
- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L5402)
- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L5403)
- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L5409)
- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L5423)
- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L5429)
- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L5430)
- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L5431)
- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L5432)
- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L5433)
- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L5434)
- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L5435)
- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L5437)
- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L5438)
- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L5439)
- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L5440)
- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L5448)
- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L5449)
- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L5450)
- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L5453)
- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L5454)
- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L5455)
- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L5457)
- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L5458)
- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L5459)
- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L5460)
- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L5461)
- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L5475)
- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L5476)
- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L5477)
- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L5479)
- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L5480)
- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L5481)
- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L5482)
- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L5483)
- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L5484)
- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L5486)
- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L5487)
- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L5488)
- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L5489)
- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L5490)
- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L5492)
- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L5493)
- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L5494)
- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L5495)
- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L5496)
- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L5497)
- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L5498)
- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L5499)
- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L5511)
- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L5512)
- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L5516)
- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L5517)
- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L5527)
- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L5528)
- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L5529)
- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L5530)
- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L5531)
- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L5532)
- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L5533)
- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L5534)
- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L5535)
- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L5545)
- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L5546)
- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L5547)
- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L5548)
- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L5553)
- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L5554)
- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L5555)

[Все группы операторов](../operators.ru.md)
