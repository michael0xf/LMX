# Астрономические вычисления

Астрономические вычисления — библиотека ERFA.

[Все группы операторов](../operators.ru.md)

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

- `astro\eraA2tf`
- `astro\eraCal2jd`
- `astro\eraD2dtf`
- `astro\eraD2tf`
- `astro\eraDat`
- `astro\eraDtdb`
- `astro\eraDtf2d`
- `astro\eraEpb`
- `astro\eraEpb2jd`
- `astro\eraEpj`
- `astro\eraEpj2jd`
- `astro\eraJd2cal`
- `astro\eraJdcalf`
- `astro\eraTaitt`
- `astro\eraTaiut1`
- `astro\eraTaiutc`
- `astro\eraTcbtdb`
- `astro\eraTcgtt`
- `astro\eraTdbtcb`
- `astro\eraTdbtt`
- `astro\eraTf2a`
- `astro\eraTf2d`
- `astro\eraTttai`
- `astro\eraTttcg`
- `astro\eraTttdb`
- `astro\eraTtut1`
- `astro\eraUt1tai`
- `astro\eraUt1tt`
- `astro\eraUt1utc`
- `astro\eraUtctai`
- `astro\eraUtcut1`

<a id="purpose-angles"></a>
## Углы и атмосферная рефракция

Нормализация приводит угол к заданному диапазону; преобразование в часы, градусы, минуты и секунды меняет его представление. В примере ниже `eraAnp` возвращает угол в диапазоне `[0, 2π)`.

- `astro\eraA2af`
- `astro\eraAe2hd`
- `astro\eraAf2a`
- `astro\eraAnp`
- `astro\eraAnpm`
- `astro\eraFapa03`
- `astro\eraHd2ae`
- `astro\eraHd2pa`
- `astro\eraPap`
- `astro\eraPas`
- `astro\eraRefco`
- `astro\eraSepp`
- `astro\eraSeps`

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

- `astro\eraApcg`
- `astro\eraApcg13`
- `astro\eraApci`
- `astro\eraApci13`
- `astro\eraApco`
- `astro\eraApco13`
- `astro\eraApcs`
- `astro\eraApcs13`
- `astro\eraApio`
- `astro\eraApio13`
- `astro\eraAtci13`
- `astro\eraAtciq`
- `astro\eraAtciqn`
- `astro\eraAtciqz`
- `astro\eraAtco13`
- `astro\eraAtic13`
- `astro\eraAticq`
- `astro\eraAticqn`
- `astro\eraAtio13`
- `astro\eraAtioq`
- `astro\eraAtoi13`
- `astro\eraAtoiq`
- `astro\eraC2i00a`
- `astro\eraC2i00b`
- `astro\eraC2i06a`
- `astro\eraC2ibpn`
- `astro\eraC2ixy`
- `astro\eraC2ixys`
- `astro\eraC2s`
- `astro\eraC2t00a`
- `astro\eraC2t00b`
- `astro\eraC2t06a`
- `astro\eraC2tcio`
- `astro\eraC2teqx`
- `astro\eraC2tpe`
- `astro\eraC2txy`
- `astro\eraEform`
- `astro\eraFk425`
- `astro\eraFk45z`
- `astro\eraFk524`
- `astro\eraFk52h`
- `astro\eraFk54z`
- `astro\eraFk5hip`
- `astro\eraFk5hz`
- `astro\eraG2icrs`
- `astro\eraGc2gd`
- `astro\eraGc2gde`
- `astro\eraGd2gc`
- `astro\eraGd2gce`
- `astro\eraH2fk5`
- `astro\eraHfk5z`
- `astro\eraIcrs2g`
- `astro\eraS2c`
- `astro\eraS2p`
- `astro\eraS2pv`
- `astro\eraS2xpv`

<a id="purpose-earth"></a>
## Вращение Земли, прецессия и нутация

Матрицы прецессии, нутации, вращения Земли и движения полюса описывают разные части преобразования. Выбор модели и даты задаётся аргументами соответствующей операции.

- `astro\eraBp00`
- `astro\eraBp06`
- `astro\eraBpn2xy`
- `astro\eraEe00`
- `astro\eraEe00a`
- `astro\eraEe00b`
- `astro\eraEe06a`
- `astro\eraEect00`
- `astro\eraEo06a`
- `astro\eraEors`
- `astro\eraEra00`
- `astro\eraGmst00`
- `astro\eraGmst06`
- `astro\eraGmst82`
- `astro\eraGst00a`
- `astro\eraGst00b`
- `astro\eraGst06`
- `astro\eraGst06a`
- `astro\eraGst94`
- `astro\eraNut00a`
- `astro\eraNut00b`
- `astro\eraNut06a`
- `astro\eraNut80`
- `astro\eraNutm80`
- `astro\eraObl06`
- `astro\eraObl80`
- `astro\eraPn`
- `astro\eraPn00`
- `astro\eraPn00a`
- `astro\eraPn00b`
- `astro\eraPn06`
- `astro\eraPn06a`
- `astro\eraPnm00a`
- `astro\eraPnm00b`
- `astro\eraPnm06a`
- `astro\eraPnm80`
- `astro\eraPom00`
- `astro\eraPrec76`
- `astro\eraS00`
- `astro\eraS00a`
- `astro\eraS00b`
- `astro\eraS06`
- `astro\eraS06a`
- `astro\eraSp00`
- `astro\eraXy06`
- `astro\eraXys00a`
- `astro\eraXys00b`
- `astro\eraXys06a`

<a id="purpose-ephemerides"></a>
## Эфемериды и движение тел

Эфемериды связывают дату с положением и скоростью тела. Система координат и шкала времени определяются выбранной моделью.

- `astro\eraEpv00`
- `astro\eraLd`
- `astro\eraLdn`
- `astro\eraLdsun`
- `astro\eraMoon98`
- `astro\eraPlan94`
- `astro\eraPmpx`
- `astro\eraPmsafe`
- `astro\eraPvstar`
- `astro\eraStarpm`
- `astro\eraStarpv`

<a id="purpose-vectors"></a>
## Векторы, матрицы и кинематика

Для положения используются трёхкомпонентные векторы; пары положения и скорости обрабатываются отдельными операциями. Поворот вектора и умножение матриц сохраняют порядок операндов.

- `astro\eraAb`
- `astro\eraAper`
- `astro\eraAper13`
- `astro\eraAtcc13`
- `astro\eraAtccq`
- `astro\eraAtoc13`
- `astro\eraBi00`
- `astro\eraCp`
- `astro\eraCpv`
- `astro\eraCr`
- `astro\eraEceq06`
- `astro\eraEcm06`
- `astro\eraEqec06`
- `astro\eraEqeq94`
- `astro\eraFad03`
- `astro\eraFae03`
- `astro\eraFaf03`
- `astro\eraFaju03`
- `astro\eraFal03`
- `astro\eraFalp03`
- `astro\eraFama03`
- `astro\eraFame03`
- `astro\eraFane03`
- `astro\eraFaom03`
- `astro\eraFasa03`
- `astro\eraFaur03`
- `astro\eraFave03`
- `astro\eraFw2m`
- `astro\eraFw2xy`
- `astro\eraGetLeapSeconds`
- `astro\eraIr`
- `astro\eraLteceq`
- `astro\eraLtecm`
- `astro\eraLteqec`
- `astro\eraLtp`
- `astro\eraLtpb`
- `astro\eraLtpecl`
- `astro\eraLtpequ`
- `astro\eraNum00a`
- `astro\eraNum00b`
- `astro\eraNum06a`
- `astro\eraNumat`
- `astro\eraP06e`
- `astro\eraP2pv`
- `astro\eraP2s`
- `astro\eraPb06`
- `astro\eraPdp`
- `astro\eraPfw06`
- `astro\eraPm`
- `astro\eraPmat00`
- `astro\eraPmat06`
- `astro\eraPmat76`
- `astro\eraPmp`
- `astro\eraPpp`
- `astro\eraPpsp`
- `astro\eraPr00`
- `astro\eraPv2p`
- `astro\eraPv2s`
- `astro\eraPvdpv`
- `astro\eraPvm`
- `astro\eraPvmpv`
- `astro\eraPvppv`
- `astro\eraPvtob`
- `astro\eraPvu`
- `astro\eraPvup`
- `astro\eraPvxpv`
- `astro\eraPxp`
- `astro\eraRm2v`
- `astro\eraRv2m`
- `astro\eraRx`
- `astro\eraRxp`
- `astro\eraRxpv`
- `astro\eraRxr`
- `astro\eraRy`
- `astro\eraRz`
- `astro\eraSetLeapSeconds`
- `astro\eraSofaVersion`
- `astro\eraSxp`
- `astro\eraSxpv`
- `astro\eraTpors`
- `astro\eraTporv`
- `astro\eraTpsts`
- `astro\eraTpstv`
- `astro\eraTpxes`
- `astro\eraTpxev`
- `astro\eraTr`
- `astro\eraTrxp`
- `astro\eraTrxpv`
- `astro\eraVersion`
- `astro\eraVersionMajor`
- `astro\eraVersionMicro`
- `astro\eraVersionMinor`
- `astro\eraZp`
- `astro\eraZpv`
- `astro\eraZr`

[Все группы операторов](../operators.ru.md)
