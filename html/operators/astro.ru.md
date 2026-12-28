# Астрономические вычисления

Астрономические вычисления — библиотека ERFA.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `astro`.

Задача начинается с выбора шкалы времени и системы координат. Затем вычисляются параметры наблюдателя или преобразования, а по ним — положение объекта. Операции с углами, векторами и матрицами служат отдельными строительными блоками этих расчётов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| ERFA | [Справка](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/astro.lm2#L3) | Астрономические эталонные алгоритмы, включая приведение углов к стандартным диапазонам. |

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

- [`astro.eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3071)

  **Форма вызова [`eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3071):**

  ```lm2
  astro.erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
  ```

  **Реализация C:** [a2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-4)

  Источник: [erfa.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-444) · [LMX adapter: astro.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3061) · [a2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ea308b92df3baa5).

  <a id="reading-method-capi_3ea308b92df3baa5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3132)

  Астрономия/Календари

  **Форма вызова [`eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3132):**

  ```lm2
  astro.erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
  ```

  **Реализация C:** [cal2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=ru#line-4)

  Источник: [erfa.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-50) · [LMX adapter: astro.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3121) · [erfa.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-51) · [LMX adapter: astro.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3121)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d862494f7b336d95).

  <a id="reading-method-capi_d862494f7b336d95"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

  <a id="scenario-more_science_calendar_julian_day"></a>
  **Календарная дата и юлианский день**

  Преобразуем полночь 1 января 2000 года в двухчастную юлианскую дату. Раздельные части позволяют сохранять точность при работе с малыми временными интервалами.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/astro.lm2"

  CalendarJulianDay:
      return: int
      run:
          double: base day fraction
          int: year month date
          standard.assert(astro.eraCal2jd(2000 1 1 @base @day) = 0)
          standard.assert(base + day = 2451544.5)
          standard.assert(astro.eraJd2cal(base day @year @month @date @fraction) = 0)
          standard.assert(year = 2000 && month = 1 && date = 1 && fraction = 0)
          standard.puts("2000-01-01 00:00 = JD 2451544.5; calendar round trip passed")
          return: 0
  ```

  Сумма частей равна 2451544.5; обратное преобразование даёт 2000-01-01 и нулевую долю суток.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.lm3&lang=ru&ref=main#line-1)

- [`astro.eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L643)

  Астрономия/Временные шкалы

  **Форма вызова [`eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L643):**

  ```lm2
  astro.erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
  ```

  **Реализация C:** [d2dtf.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-5)

  Источник: [erfa.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-390) · [LMX adapter: astro.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-626) · [erfa.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-391) · [LMX adapter: astro.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-626)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_84563a7958ef2fa5).

  <a id="reading-method-capi_84563a7958ef2fa5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3085)

  **Форма вызова [`eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3085):**

  ```lm2
  astro.erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
  ```

  **Реализация C:** [d2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-4)

  Источник: [erfa.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-448) · [LMX adapter: astro.lm2:3075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3075) · [d2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cc8390b8546f6d6f).

  <a id="reading-method-capi_cc8390b8546f6d6f"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3116)

  **Форма вызова [`eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3116):**

  ```lm2
  astro.erfa\eraDat(input_iy input_im input_id input_fd input_deltat)
  ```

  **Реализация C:** [dat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-4)

  Источник: [erfa.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-393) · [LMX adapter: astro.lm2:3105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3105) · [dat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1672d6a71f0d69de).

  <a id="reading-method-capi_1672d6a71f0d69de"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L140)

  **Форма вызова [`eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L140):**

  ```lm2
  astro.erfa\eraDtdb(input_date1 input_date2 input_ut input_elong input_u input_v)
  ```

  **Реализация C:** [dtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-4)

  Источник: [erfa.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-394) · [LMX adapter: astro.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-130) · [dtdb.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_491474806ca8e7d9).

  <a id="reading-method-capi_491474806ca8e7d9"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L664)

  **Форма вызова [`eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L664):**

  ```lm2
  astro.erfa\eraDtf2d(input_scale input_iy input_im input_id input_ihr input_imn input_sec input_d1 input_d2)
  ```

  **Реализация C:** [dtf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-5)

  Источник: [erfa.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-396) · [LMX adapter: astro.lm2:648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-648) · [dtf2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14e353024bc3ffa7).

  <a id="reading-method-capi_14e353024bc3ffa7"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L170)

  **Форма вызова [`eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L170):**

  ```lm2
  astro.erfa\eraEpb(input_dj1 input_dj2)
  ```

  <a id="worked-capi_cff463e139ba6d73"></a>
  **Пример на LMX · `eraEpb`**

  Передадим юлианскую дату эпохи J2000.0 двумя частями.

  ```lm2
  double:
      day := 2451545.0
      fraction := 0.0
      measured := astro.erfa\eraEpb(day fraction)
  ```

  Для другого времени того же дня достаточно изменить дробную часть даты.

  **Реализация C:** [epb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-4)

  Источник: [erfa.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-52) · [LMX adapter: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [epb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cff463e139ba6d73).

  <a id="reading-method-capi_cff463e139ba6d73"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L2972)

  **Форма вызова [`eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L2972):**

  ```lm2
  astro.erfa\eraEpb2jd(input_epb input_djm0 input_djm)
  ```

  **Реализация C:** [epb2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-4)

  Источник: [erfa.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-53) · [LMX adapter: astro.lm2:2965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2965) · [epb2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1e81448e2b4dbbc3).

  <a id="reading-method-capi_1e81448e2b4dbbc3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L176)

  **Форма вызова [`eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L176):**

  ```lm2
  astro.erfa\eraEpj(input_dj1 input_dj2)
  ```

  <a id="worked-capi_2d019c8fcddcccef"></a>
  **Пример на LMX · `eraEpj`**

  Переведём юлианскую дату 2451545,0 в номер юлианской эпохи.

  ```lm2
  JulianEpoch:
      return: double
      run:
          double:
              day := 2451545.0, fraction := 0.0
          return: astro.erfa\eraEpj(day fraction)
  ```

  Результат 2000,0 соответствует эпохе J2000.0.

  **Реализация C:** [epj.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-4)

  Источник: [erfa.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-54) · [LMX adapter: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [epj.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2d019c8fcddcccef).

  <a id="reading-method-capi_2d019c8fcddcccef"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L2983)

  **Форма вызова [`eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L2983):**

  ```lm2
  astro.erfa\eraEpj2jd(input_epj input_djm0 input_djm)
  ```

  **Реализация C:** [epj2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-4)

  Источник: [erfa.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-55) · [LMX adapter: astro.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2976) · [epj2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6020d808bfe2a7d3).

  <a id="reading-method-capi_6020d808bfe2a7d3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L2960)

  **Форма вызова [`eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L2960):**

  ```lm2
  astro.erfa\eraJd2cal(input_dj1 input_dj2 input_iy input_im input_id input_fd)
  ```

  **Реализация C:** [jd2cal.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-5)

  Источник: [erfa.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-56) · [LMX adapter: astro.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2948) · [jd2cal.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_306e36455a585a81).

  <a id="reading-method-capi_306e36455a585a81"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3041)

  **Форма вызова [`eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3041):**

  ```lm2
  astro.erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
  ```

  **Реализация C:** [jdcalf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-4)

  Источник: [erfa.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-58) · [LMX adapter: astro.lm2:3031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3031) · [jdcalf.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9ddad21dc7040360).

  <a id="reading-method-capi_9ddad21dc7040360"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L2614)

  **Форма вызова [`eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L2614):**

  ```lm2
  astro.erfa\eraTaitt(input_tai1 input_tai2 input_tt1 input_tt2)
  ```

  **Реализация C:** [taitt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-4)

  Источник: [erfa.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-398) · [LMX adapter: astro.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2605) · [taitt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_720b0ecd03d398dd).

  <a id="reading-method-capi_720b0ecd03d398dd"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2384)

  **Форма вызова [`eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2384):**

  ```lm2
  astro.erfa\eraTaiut1(input_tai1 input_tai2 input_dta input_ut11 input_ut12)
  ```

  **Реализация C:** [taiut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-4)

  Источник: [erfa.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-399) · [LMX adapter: astro.lm2:2374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2374) · [taiut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_69e08451d8750d34).

  <a id="reading-method-capi_69e08451d8750d34"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L2627)

  **Форма вызова [`eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L2627):**

  ```lm2
  astro.erfa\eraTaiutc(input_tai1 input_tai2 input_utc1 input_utc2)
  ```

  **Реализация C:** [taiutc.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-3)

  Источник: [erfa.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-401) · [LMX adapter: astro.lm2:2618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2618) · [taiutc.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da4fad6d481de084).

  <a id="reading-method-capi_da4fad6d481de084"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L2640)

  **Форма вызова [`eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L2640):**

  ```lm2
  astro.erfa\eraTcbtdb(input_tcb1 input_tcb2 input_tdb1 input_tdb2)
  ```

  **Реализация C:** [tcbtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-4)

  Источник: [erfa.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-402) · [LMX adapter: astro.lm2:2631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2631) · [tcbtdb.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2bf88bd9a8ffa433).

  <a id="reading-method-capi_2bf88bd9a8ffa433"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L2653)

  **Форма вызова [`eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L2653):**

  ```lm2
  astro.erfa\eraTcgtt(input_tcg1 input_tcg2 input_tt1 input_tt2)
  ```

  **Реализация C:** [tcgtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-4)

  Источник: [erfa.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-403) · [LMX adapter: astro.lm2:2644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2644) · [tcgtt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_100cca20ceb1c1db).

  <a id="reading-method-capi_100cca20ceb1c1db"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L2666)

  **Форма вызова [`eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L2666):**

  ```lm2
  astro.erfa\eraTdbtcb(input_tdb1 input_tdb2 input_tcb1 input_tcb2)
  ```

  **Реализация C:** [tdbtcb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-4)

  Источник: [erfa.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-404) · [LMX adapter: astro.lm2:2657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2657) · [tdbtcb.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_77b21084c415350d).

  <a id="reading-method-capi_77b21084c415350d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2398)

  **Форма вызова [`eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2398):**

  ```lm2
  astro.erfa\eraTdbtt(input_tdb1 input_tdb2 input_dtr input_tt1 input_tt2)
  ```

  **Реализация C:** [tdbtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-4)

  Источник: [erfa.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-405) · [LMX adapter: astro.lm2:2388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2388) · [tdbtt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9114d3b4d1f7bdd8).

  <a id="reading-method-capi_9114d3b4d1f7bdd8"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L549)

  **Форма вызова [`eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L549):**

  ```lm2
  astro.erfa\eraTf2a(input_s input_ihour input_imin input_sec input_rad)
  ```

  **Реализация C:** [tf2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-5)

  Источник: [erfa.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-449) · [LMX adapter: astro.lm2:537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-537) · [tf2a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1466c81d2dad6cc5).

  <a id="reading-method-capi_1466c81d2dad6cc5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L533)

  **Форма вызова [`eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L533):**

  ```lm2
  astro.erfa\eraTf2d(input_s input_ihour input_imin input_sec input_days)
  ```

  **Реализация C:** [tf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-5)

  Источник: [erfa.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-450) · [LMX adapter: astro.lm2:521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-521) · [tf2d.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6a25e7f41335fe72).

  <a id="reading-method-capi_6a25e7f41335fe72"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L2679)

  **Форма вызова [`eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L2679):**

  ```lm2
  astro.erfa\eraTttai(input_tt1 input_tt2 input_tai1 input_tai2)
  ```

  **Реализация C:** [tttai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-4)

  Источник: [erfa.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-407) · [LMX adapter: astro.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2670) · [tttai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4b2d637c0c9698ed).

  <a id="reading-method-capi_4b2d637c0c9698ed"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L2692)

  **Форма вызова [`eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L2692):**

  ```lm2
  astro.erfa\eraTttcg(input_tt1 input_tt2 input_tcg1 input_tcg2)
  ```

  **Реализация C:** [tttcg.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-4)

  Источник: [erfa.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-408) · [LMX adapter: astro.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2683) · [tttcg.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1226554e9e2cfe1).

  <a id="reading-method-capi_e1226554e9e2cfe1"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2426)

  **Форма вызова [`eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2426):**

  ```lm2
  astro.erfa\eraTttdb(input_tt1 input_tt2 input_dtr input_tdb1 input_tdb2)
  ```

  **Реализация C:** [tttdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-4)

  Источник: [erfa.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-409) · [LMX adapter: astro.lm2:2416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2416) · [tttdb.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1cb9cb9f27cba9bc).

  <a id="reading-method-capi_1cb9cb9f27cba9bc"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2412)

  **Форма вызова [`eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2412):**

  ```lm2
  astro.erfa\eraTtut1(input_tt1 input_tt2 input_dt input_ut11 input_ut12)
  ```

  **Реализация C:** [ttut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-4)

  Источник: [erfa.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-411) · [LMX adapter: astro.lm2:2402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2402) · [ttut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0544b8941b15bf93).

  <a id="reading-method-capi_0544b8941b15bf93"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2454)

  **Форма вызова [`eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2454):**

  ```lm2
  astro.erfa\eraUt1tai(input_ut11 input_ut12 input_dta input_tai1 input_tai2)
  ```

  **Реализация C:** [ut1tai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-4)

  Источник: [erfa.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-413) · [LMX adapter: astro.lm2:2444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2444) · [ut1tai.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f9f4c81d988afe20).

  <a id="reading-method-capi_f9f4c81d988afe20"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2440)

  **Форма вызова [`eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2440):**

  ```lm2
  astro.erfa\eraUt1tt(input_ut11 input_ut12 input_dt input_tt1 input_tt2)
  ```

  **Реализация C:** [ut1tt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-4)

  Источник: [erfa.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-415) · [LMX adapter: astro.lm2:2430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2430) · [ut1tt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d352980bb2e0c9e8).

  <a id="reading-method-capi_d352980bb2e0c9e8"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2468)

  **Форма вызова [`eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2468):**

  ```lm2
  astro.erfa\eraUt1utc(input_ut11 input_ut12 input_dut1 input_utc1 input_utc2)
  ```

  **Реализация C:** [ut1utc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-4)

  Источник: [erfa.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-417) · [LMX adapter: astro.lm2:2458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2458) · [ut1utc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f3b8a0f419dad119).

  <a id="reading-method-capi_f3b8a0f419dad119"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L2705)

  **Форма вызова [`eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L2705):**

  ```lm2
  astro.erfa\eraUtctai(input_utc1 input_utc2 input_tai1 input_tai2)
  ```

  **Реализация C:** [utctai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-4)

  Источник: [erfa.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-419) · [LMX adapter: astro.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2696) · [utctai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_43b09af049d9ef69).

  <a id="reading-method-capi_43b09af049d9ef69"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2482)

  **Форма вызова [`eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2482):**

  ```lm2
  astro.erfa\eraUtcut1(input_utc1 input_utc2 input_dut1 input_ut11 input_ut12)
  ```

  **Реализация C:** [utcut1.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-3)

  Источник: [erfa.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-420) · [LMX adapter: astro.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2472) · [utcut1.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4f8240129e0d054).

  <a id="reading-method-capi_d4f8240129e0d054"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

<a id="purpose-angles"></a>
## Углы и атмосферная рефракция

Нормализация приводит угол к заданному диапазону; преобразование в часы, градусы, минуты и секунды меняет его представление. В примере ниже `eraAnp` возвращает угол в диапазоне `[0, 2π)`.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Углы в радианах: широта, часовой угол, склонение, азимут/высота либо координаты двух направлений. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Градусы/угловые минуты/секунды, знак и выходное разложение угла; `ndp` — знаки дробной части секунд. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | Для рефракции: давление hPa, температура °C, влажность 0–1 и длина волны µm; `refa`/`refb` получают коэффициенты. |

- [`astro.eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3057)

  VectorMatrix/AngleOps

  **Форма вызова [`eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3057):**

  ```lm2
  astro.erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
  ```

  **Реализация C:** [a2af.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-4)

  Источник: [erfa.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-442) · [LMX adapter: astro.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3046) · [erfa.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-443) · [LMX adapter: astro.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3046)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bde448c0023b3706).

  <a id="reading-method-capi_bde448c0023b3706"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2318)

  Astronomy/HorizonEquatorial

  **Форма вызова [`eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2318):**

  ```lm2
  astro.erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
  ```

  **Реализация C:** [ae2hd.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-3)

  Источник: [erfa.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-423) · [LMX adapter: astro.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2308) · [erfa.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-424) · [LMX adapter: astro.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2308)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f1f961242d064650).

  <a id="reading-method-capi_f1f961242d064650"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L517)

  **Форма вызова [`eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L517):**

  ```lm2
  astro.erfa\eraAf2a(input_s input_ideg input_iamin input_asec input_rad)
  ```

  **Реализация C:** [af2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-5)

  Источник: [erfa.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-445) · [LMX adapter: astro.lm2:505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-505) · [af2a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4129ce2fef72493d).

  <a id="reading-method-capi_4129ce2fef72493d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L12)

  **Пример LMX:**

  ```lm2
  astro.erfa\eraAnp(-0.1)
  ```

  Ожидаемый результат — `6.183185307179587`.

  **Форма вызова [`eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L12):**

  ```lm2
  astro.erfa\eraAnp(input_a)
  ```

  **Реализация C:** [anp.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=ru#line-4)

  Источник: [erfa.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-446) · [LMX adapter: astro.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-7) · [anp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d75e5c4f7bf302fb).

  <a id="reading-method-capi_d75e5c4f7bf302fb"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L17)

  **Форма вызова [`eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L17):**

  ```lm2
  astro.erfa\eraAnpm(input_a)
  ```

  <a id="worked-capi_f8c98d4361137977"></a>
  **Пример на LMX · `eraAnpm`**

  Измерим отклонение результата `eraAnpm` от опорного значения `reference`.

  ```lm2
  double:
      observed := astro.erfa\eraAnpm(a), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [anpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-4)

  Источник: [erfa.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-447) · [LMX adapter: astro.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-7) · [anpm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f8c98d4361137977).

  <a id="reading-method-capi_f8c98d4361137977"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L259)

  **Форма вызова [`eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L259):**

  ```lm2
  astro.erfa\eraFapa03(input_t)
  ```

  **Реализация C:** [fapa03.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-3)

  Источник: [erfa.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-189) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fapa03.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_655d1eda1c937779).

  <a id="reading-method-capi_655d1eda1c937779"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2357)

  **Форма вызова [`eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2357):**

  ```lm2
  astro.erfa\eraHd2ae(input_ha input_dec input_phi input_az input_el)
  ```

  **Реализация C:** [hd2ae.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-4)

  Источник: [erfa.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-426) · [LMX adapter: astro.lm2:2348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2348) · [hd2ae.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c1d9a23f88e92484).

  <a id="reading-method-capi_c1d9a23f88e92484"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L199)

  **Форма вызова [`eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L199):**

  ```lm2
  astro.erfa\eraHd2pa(input_ha input_dec input_phi)
  ```

  **Реализация C:** [hd2pa.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-3)

  Источник: [erfa.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-428) · [LMX adapter: astro.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-192) · [hd2pa.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ce86a33a043a00e4).

  <a id="reading-method-capi_ce86a33a043a00e4"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPap`](../../docs/core_catalog/bindings/astro.lm2#L460)

  VectorMatrix/SeparationAndAngle

  **Форма вызова [`eraPap`](../../docs/core_catalog/bindings/astro.lm2#L460):**

  ```lm2
  astro.erfa\eraPap(input_a input_b)
  ```

  **Реализация C:** [pap.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=ru#line-3)

  Источник: [erfa.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-484) · [LMX adapter: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453) · [erfa.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-485) · [LMX adapter: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a0caf67b36370b1e).

  <a id="reading-method-capi_a0caf67b36370b1e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPas`](../../docs/core_catalog/bindings/astro.lm2#L29)

  **Форма вызова [`eraPas`](../../docs/core_catalog/bindings/astro.lm2#L29):**

  ```lm2
  astro.erfa\eraPas(input_al input_ap input_bl input_bp)
  ```

  **Реализация C:** [pas.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-3)

  Источник: [erfa.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-486) · [LMX adapter: astro.lm2:21](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-21) · [pas.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_55eb6951dec08043).

  <a id="reading-method-capi_55eb6951dec08043"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2205)

  **Форма вызова [`eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2205):**

  ```lm2
  astro.erfa\eraRefco(input_phpa input_tc input_rh input_wl input_refa input_refb)
  ```

  **Реализация C:** [refco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-4)

  Источник: [erfa.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-169) · [LMX adapter: astro.lm2:2195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2195) · [refco.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b00c1b2a57321d9b).

  <a id="reading-method-capi_b00c1b2a57321d9b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L473)

  **Форма вызова [`eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L473):**

  ```lm2
  astro.erfa\eraSepp(input_a input_b)
  ```

  **Реализация C:** [sepp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-3)

  Источник: [erfa.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-487) · [LMX adapter: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453) · [sepp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_790e032e5187fc2c).

  <a id="reading-method-capi_790e032e5187fc2c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L37)

  **Форма вызова [`eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L37):**

  ```lm2
  astro.erfa\eraSeps(input_al input_ap input_bl input_bp)
  ```

  **Реализация C:** [seps.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-3)

  Источник: [erfa.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-488) · [LMX adapter: astro.lm2:21](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-21) · [seps.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72017a131272651b).

  <a id="reading-method-capi_72017a131272651b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

<a id="example-capi_d75e5c4f7bf302fb"></a>
### Пример на LMX · `eraAnp`

Угол −0,1 радиана нужно записать в пределах одного оборота, начиная с нуля.

```lm2
PositiveAngle:
    return: double
    run:
        radians :double -0.1
        return: astro.erfa\eraAnp(radians)
```

Добавив полный оборот, получаем примерно 6,183 радиана. Направление при этом сохраняется.

[`eraAnp`](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d75e5c4f7bf302fb) · [Исходные данные](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L54)

**Практические примеры**

- [Календарная дата и юлианский день](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#scenario-more_science_calendar_julian_day)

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

- [`astro.eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1239)

  **Форма вызова [`eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1239):**

  ```lm2
  astro.erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
  ```

  **Реализация C:** [apcg.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-3)

  Источник: [erfa.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-63) · [LMX adapter: astro.lm2:1228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1228) · [apcg.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9641288de014e81e).

  <a id="reading-method-capi_9641288de014e81e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2852)

  **Форма вызова [`eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2852):**

  ```lm2
  astro.erfa\eraApcg13(input_date1 input_date2 input_astrom)
  ```

  **Реализация C:** [apcg13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-3)

  Источник: [erfa.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-66) · [LMX adapter: astro.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2845) · [apcg13.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c18a7e65781cbb04).

  <a id="reading-method-capi_c18a7e65781cbb04"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1223)

  **Форма вызова [`eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1223):**

  ```lm2
  astro.erfa\eraApci(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_astrom)
  ```

  **Реализация C:** [apci.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-3)

  Источник: [erfa.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-67) · [LMX adapter: astro.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1208) · [apci.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b1ce12b61a28f528).

  <a id="reading-method-capi_b1ce12b61a28f528"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L2896)

  **Форма вызова [`eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L2896):**

  ```lm2
  astro.erfa\eraApci13(input_date1 input_date2 input_astrom input_eo)
  ```

  **Реализация C:** [apci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-3)

  Источник: [erfa.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-71) · [LMX adapter: astro.lm2:2887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2887) · [apci13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f752eef5efb3ff57).

  <a id="reading-method-capi_f752eef5efb3ff57"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1203)

  **Форма вызова [`eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1203):**

  ```lm2
  astro.erfa\eraApco(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_theta input_elong input_phi input_hm input_xp input_yp input_sp input_refa input_refb input_astrom)
  ```

  **Реализация C:** [apco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-4)

  Источник: [erfa.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-73) · [LMX adapter: astro.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1179) · [apco.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2cabe8723cb5562f).

  <a id="reading-method-capi_2cabe8723cb5562f"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1831)

  **Форма вызова [`eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1831):**

  ```lm2
  astro.erfa\eraApco13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom input_eo)
  ```

  **Реализация C:** [apco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-4)

  Источник: [erfa.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-80) · [LMX adapter: astro.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1811) · [apco13.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6392f7b04d673f98).

  <a id="reading-method-capi_6392f7b04d673f98"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1147)

  **Форма вызова [`eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1147):**

  ```lm2
  astro.erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
  ```

  **Реализация C:** [apcs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-4)

  Источник: [erfa.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-84) · [LMX adapter: astro.lm2:1135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1135) · [apcs.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_11f913ec19c559ef).

  <a id="reading-method-capi_11f913ec19c559ef"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1253)

  **Форма вызова [`eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1253):**

  ```lm2
  astro.erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
  ```

  **Реализация C:** [apcs13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-3)

  Источник: [erfa.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-87) · [LMX adapter: astro.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1244) · [apcs13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b997d9b7d2b39929).

  <a id="reading-method-capi_b997d9b7d2b39929"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApio`](../../docs/core_catalog/bindings/astro.lm2#L1907)

  **Форма вызова [`eraApio`](../../docs/core_catalog/bindings/astro.lm2#L1907):**

  ```lm2
  astro.erfa\eraApio(input_sp input_theta input_elong input_phi input_hm input_xp input_yp input_refa input_refb input_astrom)
  ```

  **Реализация C:** [apio.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-4)

  Источник: [erfa.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-91) · [LMX adapter: astro.lm2:1893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1893) · [apio.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1b652591afe78167).

  <a id="reading-method-capi_1b652591afe78167"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L1888)

  **Форма вызова [`eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L1888):**

  ```lm2
  astro.erfa\eraApio13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom)
  ```

  **Реализация C:** [apio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-4)

  Источник: [erfa.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-95) · [LMX adapter: astro.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1870) · [apio13.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7d16dc7a278e65c0).

  <a id="reading-method-capi_7d16dc7a278e65c0"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L1927)

  **Форма вызова [`eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L1927):**

  ```lm2
  astro.erfa\eraAtci13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ri input_di input_eo)
  ```

  **Реализация C:** [atci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-3)

  Источник: [erfa.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-106) · [LMX adapter: astro.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1912) · [atci13.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9b9506036c1f2dc4).

  <a id="reading-method-capi_9b9506036c1f2dc4"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2096)

  **Форма вызова [`eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2096):**

  ```lm2
  astro.erfa\eraAtciq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ri input_di)
  ```

  **Реализация C:** [atciq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-3)

  Источник: [erfa.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-110) · [LMX adapter: astro.lm2:2082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2082) · [atciq.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6de117ee0c709430).

  <a id="reading-method-capi_6de117ee0c709430"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2059)

  **Форма вызова [`eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2059):**

  ```lm2
  astro.erfa\eraAtciqn(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_n input_b input_ri input_di)
  ```

  **Реализация C:** [atciqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-3)

  Источник: [erfa.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-113) · [LMX adapter: astro.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2041) · [atciqn.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e79a904e5f5a16e2).

  <a id="reading-method-capi_e79a904e5f5a16e2"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L2911)

  **Форма вызова [`eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L2911):**

  ```lm2
  astro.erfa\eraAtciqz(input_rc input_dc input_astrom input_ri input_di)
  ```

  **Реализация C:** [atciqz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-3)

  Источник: [erfa.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-116) · [LMX adapter: astro.lm2:2901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2901) · [atciqz.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e2f7313009c21a01).

  <a id="reading-method-capi_e2f7313009c21a01"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L1865)

  **Форма вызова [`eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L1865):**

  ```lm2
  astro.erfa\eraAtco13(input_rc input_dc input_pr input_pd input_px input_rv input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob input_eo)
  ```

  **Реализация C:** [atco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-4)

  Источник: [erfa.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-118) · [LMX adapter: astro.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1836) · [atco13.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff2ea1a979a80e1f).

  <a id="reading-method-capi_ff2ea1a979a80e1f"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2264)

  **Форма вызова [`eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2264):**

  ```lm2
  astro.erfa\eraAtic13(input_ri input_di input_date1 input_date2 input_rc input_dc input_eo)
  ```

  **Реализация C:** [atic13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-3)

  Источник: [erfa.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-125) · [LMX adapter: astro.lm2:2253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2253) · [atic13.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3697f0fcb511338c).

  <a id="reading-method-capi_3697f0fcb511338c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L2925)

  **Форма вызова [`eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L2925):**

  ```lm2
  astro.erfa\eraAticq(input_ri input_di input_astrom input_rc input_dc)
  ```

  **Реализация C:** [aticq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-3)

  Источник: [erfa.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-128) · [LMX adapter: astro.lm2:2915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2915) · [aticq.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7e1fa7c37acdbbbe).

  <a id="reading-method-capi_7e1fa7c37acdbbbe"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L2882)

  **Форма вызова [`eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L2882):**

  ```lm2
  astro.erfa\eraAticqn(input_ri input_di input_astrom input_n input_b input_rc input_dc)
  ```

  **Реализация C:** [aticqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-3)

  Источник: [erfa.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-130) · [LMX adapter: astro.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2868) · [aticqn.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_677019739754799e).

  <a id="reading-method-capi_677019739754799e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L1806)

  **Форма вызова [`eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L1806):**

  ```lm2
  astro.erfa\eraAtio13(input_ri input_di input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob)
  ```

  **Реализация C:** [atio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-4)

  Источник: [erfa.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-132) · [LMX adapter: astro.lm2:1782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1782) · [atio13.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-34)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eca2081316433be3).

  <a id="reading-method-capi_eca2081316433be3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L2943)

  **Форма вызова [`eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L2943):**

  ```lm2
  astro.erfa\eraAtioq(input_ri input_di input_astrom input_aob input_zob input_hob input_dob input_rob)
  ```

  **Реализация C:** [atioq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-3)

  Источник: [erfa.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-138) · [LMX adapter: astro.lm2:2930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2930) · [atioq.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-40)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3f2da91d5d49571).

  <a id="reading-method-capi_c3f2da91d5d49571"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L604)

  **Форма вызова [`eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L604):**

  ```lm2
  astro.erfa\eraAtoi13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_ri input_di)
  ```

  **Реализация C:** [atoi13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-4)

  Источник: [erfa.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-146) · [LMX adapter: astro.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-581) · [atoi13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4bc39aa12870d107).

  <a id="reading-method-capi_4bc39aa12870d107"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L621)

  **Форма вызова [`eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L621):**

  ```lm2
  astro.erfa\eraAtoiq(input_type input_ob1 input_ob2 input_astrom input_ri input_di)
  ```

  **Реализация C:** [atoiq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-3)

  Источник: [erfa.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-151) · [LMX adapter: astro.lm2:609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-609) · [atoiq.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d852a2cf08b186c0).

  <a id="reading-method-capi_d852a2cf08b186c0"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1301)

  **Форма вызова [`eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1301):**

  ```lm2
  astro.erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-3)

  Источник: [erfa.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-201) · [LMX adapter: astro.lm2:1294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1294) · [c2i00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0d6bcb59a4b60397).

  <a id="reading-method-capi_0d6bcb59a4b60397"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1308)

  **Форма вызова [`eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1308):**

  ```lm2
  astro.erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-3)

  Источник: [erfa.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-202) · [LMX adapter: astro.lm2:1294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1294) · [c2i00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b926a4079219f0dd).

  <a id="reading-method-capi_b926a4079219f0dd"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1315)

  **Форма вызова [`eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1315):**

  ```lm2
  astro.erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-3)

  Источник: [erfa.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-203) · [LMX adapter: astro.lm2:1294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1294) · [c2i06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a604c98d74210608).

  <a id="reading-method-capi_a604c98d74210608"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1404)

  **Форма вызова [`eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1404):**

  ```lm2
  astro.erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
  ```

  **Реализация C:** [c2ibpn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-3)

  Источник: [erfa.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-204) · [LMX adapter: astro.lm2:1396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1396) · [c2ibpn.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eefcf8047ca96e1b).

  <a id="reading-method-capi_eefcf8047ca96e1b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1548)

  **Форма вызова [`eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1548):**

  ```lm2
  astro.erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
  ```

  **Реализация C:** [c2ixy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-3)

  Источник: [erfa.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-206) · [LMX adapter: astro.lm2:1539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1539) · [c2ixy.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bd77b5e2a75decb6).

  <a id="reading-method-capi_bd77b5e2a75decb6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1509)

  **Форма вызова [`eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1509):**

  ```lm2
  astro.erfa\eraC2ixys(input_x input_y input_s input_rc2i)
  ```

  **Реализация C:** [c2ixys.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-3)

  Источник: [erfa.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-208) · [LMX adapter: astro.lm2:1501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1501) · [c2ixys.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3985e7f0805b1e70).

  <a id="reading-method-capi_3985e7f0805b1e70"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L956)

  VectorMatrix/SphericalCartesian

  **Форма вызова [`eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L956):**

  ```lm2
  astro.erfa\eraC2s(input_p input_theta input_phi)
  ```

  **Реализация C:** [c2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=ru#line-3)

  Источник: [erfa.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-490) · [LMX adapter: astro.lm2:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-948) · [erfa.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-491) · [LMX adapter: astro.lm2:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-948)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e197142b743eb051).

  <a id="reading-method-capi_e197142b743eb051"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1639)

  **Форма вызова [`eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1639):**

  ```lm2
  astro.erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-3)

  Источник: [erfa.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-209) · [LMX adapter: astro.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1628) · [c2t00a.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d026b92b33e5e607).

  <a id="reading-method-capi_d026b92b33e5e607"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1650)

  **Форма вызова [`eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1650):**

  ```lm2
  astro.erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-3)

  Источник: [erfa.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-211) · [LMX adapter: astro.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1628) · [c2t00b.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80cce4532c2f5aa0).

  <a id="reading-method-capi_80cce4532c2f5aa0"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1661)

  **Форма вызова [`eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1661):**

  ```lm2
  astro.erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-3)

  Источник: [erfa.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-213) · [LMX adapter: astro.lm2:1628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1628) · [c2t06a.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_322d0f7f73d34ac8).

  <a id="reading-method-capi_322d0f7f73d34ac8"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L838)

  **Форма вызова [`eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L838):**

  ```lm2
  astro.erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
  ```

  **Реализация C:** [c2tcio.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-3)

  Источник: [erfa.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-215) · [LMX adapter: astro.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-829) · [c2tcio.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20856b3514f7a915).

  <a id="reading-method-capi_20856b3514f7a915"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L825)

  **Форма вызова [`eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L825):**

  ```lm2
  astro.erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
  ```

  **Реализация C:** [c2teqx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-3)

  Источник: [erfa.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-217) · [LMX adapter: astro.lm2:816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-816) · [c2teqx.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffbb72c297b40898).

  <a id="reading-method-capi_ffbb72c297b40898"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1714)

  **Форма вызова [`eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1714):**

  ```lm2
  astro.erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2tpe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-3)

  Источник: [erfa.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-219) · [LMX adapter: astro.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1701) · [c2tpe.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8e722688b787874).

  <a id="reading-method-capi_a8e722688b787874"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1731)

  **Форма вызова [`eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1731):**

  ```lm2
  astro.erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2txy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-3)

  Источник: [erfa.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-222) · [LMX adapter: astro.lm2:1718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1718) · [c2txy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aaa8b17238543440).

  <a id="reading-method-capi_aaa8b17238543440"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3146)

  Astronomy/GeodeticGeocentric

  **Форма вызова [`eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3146):**

  ```lm2
  astro.erfa\eraEform(input_n input_a input_f)
  ```

  **Реализация C:** [eform.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=ru#line-4)

  Источник: [erfa.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-379) · [LMX adapter: astro.lm2:3137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3137) · [erfa.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-380) · [LMX adapter: astro.lm2:3137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3137)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c754ba51202fdf5).

  <a id="reading-method-capi_0c754ba51202fdf5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L1972)

  Astronomy/StarCatalogs

  **Форма вызова [`eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L1972):**

  ```lm2
  astro.erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
  ```

  **Реализация C:** [fk425.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-4)

  Источник: [erfa.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-328) · [LMX adapter: astro.lm2:1951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1951) · [erfa.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-329) · [LMX adapter: astro.lm2:1951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1951)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80a86ba93eaa0b89).

  <a id="reading-method-capi_80a86ba93eaa0b89"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2370)

  **Форма вызова [`eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2370):**

  ```lm2
  astro.erfa\eraFk45z(input_r1950 input_d1950 input_bepoch input_r2000 input_d2000)
  ```

  **Реализация C:** [fk45z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-4)

  Источник: [erfa.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-335) · [LMX adapter: astro.lm2:2361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2361) · [fk45z.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b68a9880a1b134c6).

  <a id="reading-method-capi_b68a9880a1b134c6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L1996)

  **Форма вызова [`eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L1996):**

  ```lm2
  astro.erfa\eraFk524(input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000 input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950)
  ```

  **Реализация C:** [fk524.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-4)

  Источник: [erfa.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-337) · [LMX adapter: astro.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1976) · [fk524.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cdacf2dd329e4716).

  <a id="reading-method-capi_cdacf2dd329e4716"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2016)

  **Форма вызова [`eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2016):**

  ```lm2
  astro.erfa\eraFk52h(input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5 input_rh input_dh input_drh input_ddh input_pxh input_rvh)
  ```

  **Реализация C:** [fk52h.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-3)

  Источник: [erfa.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-343) · [LMX adapter: astro.lm2:2000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2000) · [fk52h.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aedb50d0e2d979ca).

  <a id="reading-method-capi_aedb50d0e2d979ca"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2500)

  **Форма вызова [`eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2500):**

  ```lm2
  astro.erfa\eraFk54z(input_r2000 input_d2000 input_bepoch input_r1950 input_d1950 input_dr1950 input_dd1950)
  ```

  **Реализация C:** [fk54z.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-3)

  Источник: [erfa.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-347) · [LMX adapter: astro.lm2:2487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2487) · [fk54z.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61666c86b501ed2e).

  <a id="reading-method-capi_61666c86b501ed2e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L776)

  **Форма вызова [`eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L776):**

  ```lm2
  astro.erfa\eraFk5hip(input_r5h input_s5h)
  ```

  <a id="worked-capi_8e7131031ffefe61"></a>
  **Пример на LMX · `eraFk5hip`**

  Посчитаем вызовы `eraFk5hip` при обработке очередного элемента.

  ```lm2
  if: hasItem
      astro.erfa\eraFk5hip(r5h s5h)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [fk5hip.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-4)

  Источник: [erfa.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-350) · [LMX adapter: astro.lm2:770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-770) · [fk5hip.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e7131031ffefe61).

  <a id="reading-method-capi_8e7131031ffefe61"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2219)

  **Форма вызова [`eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2219):**

  ```lm2
  astro.erfa\eraFk5hz(input_r5 input_d5 input_date1 input_date2 input_rh input_dh)
  ```

  **Реализация C:** [fk5hz.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-4)

  Источник: [erfa.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-351) · [LMX adapter: astro.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2209) · [fk5hz.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9e7dcf4d5f6e6ec4).

  <a id="reading-method-capi_9e7dcf4d5f6e6ec4"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L2589)

  Astronomy/GalacticCoordinates

  **Форма вызова [`eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L2589):**

  ```lm2
  astro.erfa\eraG2icrs(input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [g2icrs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-4)

  Источник: [erfa.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-375) · [LMX adapter: astro.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2580) · [erfa.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-376) · [LMX adapter: astro.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2580)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a89ac616fdf1860).

  <a id="reading-method-capi_8a89ac616fdf1860"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3010)

  **Форма вызова [`eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3010):**

  ```lm2
  astro.erfa\eraGc2gd(input_n input_xyz input_elong input_phi input_height)
  ```

  **Реализация C:** [gc2gd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-4)

  Источник: [erfa.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-381) · [LMX adapter: astro.lm2:2999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2999) · [gc2gd.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9319bd88f71867a4).

  <a id="reading-method-capi_9319bd88f71867a4"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1484)

  **Форма вызова [`eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1484):**

  ```lm2
  astro.erfa\eraGc2gde(input_a input_f input_xyz input_elong input_phi input_height)
  ```

  **Реализация C:** [gc2gde.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-4)

  Источник: [erfa.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-383) · [LMX adapter: astro.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1472) · [gc2gde.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38e80c6131081f35).

  <a id="reading-method-capi_38e80c6131081f35"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3026)

  **Форма вызова [`eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3026):**

  ```lm2
  astro.erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
  ```

  **Реализация C:** [gd2gc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-4)

  Источник: [erfa.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-385) · [LMX adapter: astro.lm2:3015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3015) · [gd2gc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_001e11d2b327849b).

  <a id="reading-method-capi_001e11d2b327849b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1591)

  **Форма вызова [`eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1591):**

  ```lm2
  astro.erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
  ```

  **Реализация C:** [gd2gce.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-4)

  Источник: [erfa.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-387) · [LMX adapter: astro.lm2:1580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1580) · [gd2gce.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a269af365036b05).

  <a id="reading-method-capi_8a269af365036b05"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2036)

  **Форма вызова [`eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2036):**

  ```lm2
  astro.erfa\eraH2fk5(input_rh input_dh input_drh input_ddh input_pxh input_rvh input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5)
  ```

  **Реализация C:** [h2fk5.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-3)

  Источник: [erfa.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-353) · [LMX adapter: astro.lm2:2020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2020) · [h2fk5.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c42ee8ccb204c2c7).

  <a id="reading-method-capi_c42ee8ccb204c2c7"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2281)

  **Форма вызова [`eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2281):**

  ```lm2
  astro.erfa\eraHfk5z(input_rh input_dh input_date1 input_date2 input_r5 input_d5 input_dr5 input_dd5)
  ```

  **Реализация C:** [hfk5z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-4)

  Источник: [erfa.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-357) · [LMX adapter: astro.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2269) · [hfk5z.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9cf81620e119b33).

  <a id="reading-method-capi_d9cf81620e119b33"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L2601)

  **Форма вызова [`eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L2601):**

  ```lm2
  astro.erfa\eraIcrs2g(input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [icrs2g.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-3)

  Источник: [erfa.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-377) · [LMX adapter: astro.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2593) · [icrs2g.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d0f1c8dab6ba3b1b).

  <a id="reading-method-capi_d0f1c8dab6ba3b1b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1439)

  **Форма вызова [`eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1439):**

  ```lm2
  astro.erfa\eraS2c(input_theta input_phi input_c)
  ```

  **Реализация C:** [s2c.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-3)

  Источник: [erfa.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-496) · [LMX adapter: astro.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1432) · [s2c.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_00e949a4d10d7562).

  <a id="reading-method-capi_00e949a4d10d7562"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1534)

  **Форма вызова [`eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1534):**

  ```lm2
  astro.erfa\eraS2p(input_theta input_phi input_r input_p)
  ```

  **Реализация C:** [s2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-3)

  Источник: [erfa.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-497) · [LMX adapter: astro.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1526) · [s2p.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3c83e5d66dd6caa0).

  <a id="reading-method-capi_3c83e5d66dd6caa0"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1623)

  **Форма вызова [`eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1623):**

  ```lm2
  astro.erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
  ```

  **Реализация C:** [s2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-3)

  Источник: [erfa.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-498) · [LMX adapter: astro.lm2:1612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1612) · [s2pv.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b60d234589f2793a).

  <a id="reading-method-capi_b60d234589f2793a"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1174)

  **Форма вызова [`eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1174):**

  ```lm2
  astro.erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
  ```

  **Реализация C:** [s2xpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-3)

  Источник: [erfa.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-517) · [LMX adapter: astro.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1166) · [s2xpv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_42e45fe6f38ba8f1).

  <a id="reading-method-capi_42e45fe6f38ba8f1"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

<a id="purpose-earth"></a>
## Вращение Земли, прецессия и нутация

Матрицы прецессии, нутации, вращения Земли и движения полюса описывают разные части преобразования. Выбор модели и даты задаётся аргументами соответствующей операции.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Двухчастная дата TT для precession/nutation; части суммируются. |
| `uta`, `utb` | Двухчастная дата UT1 для вращения Земли. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Углы nutation, средний наклон и параметры небесного полюса/CIO в радианах. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | Матрицы 3 × 3 для frame bias, precession, nutation и их композиции: построители заполняют их, запросы углов используют готовые матрицы. |

- [`astro.eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1418)

  **Форма вызова [`eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1418):**

  ```lm2
  astro.erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **Реализация C:** [bp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-4)

  Источник: [erfa.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-196) · [LMX adapter: astro.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1409) · [bp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0f1392ca24809929).

  <a id="reading-method-capi_0f1392ca24809929"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1427)

  **Форма вызова [`eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1427):**

  ```lm2
  astro.erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **Реализация C:** [bp06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-4)

  Источник: [erfa.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-198) · [LMX adapter: astro.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1409) · [bp06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cae8a0298ff8d917).

  <a id="reading-method-capi_cae8a0298ff8d917"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L850)

  **Форма вызова [`eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L850):**

  ```lm2
  astro.erfa\eraBpn2xy(input_rbpn input_x input_y)
  ```

  **Реализация C:** [bpn2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-3)

  Источник: [erfa.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-200) · [LMX adapter: astro.lm2:843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-843) · [bpn2xy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e6cd1feb1ba521aa).

  <a id="reading-method-capi_e6cd1feb1ba521aa"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L126)

  Астрономия/RotationAndTime

  **Форма вызова [`eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L126):**

  ```lm2
  astro.erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
  ```

  **Реализация C:** [ee00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=ru#line-3)

  Источник: [erfa.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-303) · [LMX adapter: astro.lm2:117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-117) · [erfa.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-304) · [LMX adapter: astro.lm2:117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22796729158b9a98).

  <a id="reading-method-capi_22796729158b9a98"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L47)

  **Форма вызова [`eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L47):**

  ```lm2
  astro.erfa\eraEe00a(input_date1 input_date2)
  ```

  **Реализация C:** [ee00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-3)

  Источник: [erfa.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-305) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [ee00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7b97cc4d4fbe88d2).

  <a id="reading-method-capi_7b97cc4d4fbe88d2"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L53)

  **Форма вызова [`eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L53):**

  ```lm2
  astro.erfa\eraEe00b(input_date1 input_date2)
  ```

  **Реализация C:** [ee00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-3)

  Источник: [erfa.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-306) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [ee00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_15fdbada9272dd7e).

  <a id="reading-method-capi_15fdbada9272dd7e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L59)

  **Форма вызова [`eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L59):**

  ```lm2
  astro.erfa\eraEe06a(input_date1 input_date2)
  ```

  **Реализация C:** [ee06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-3)

  Источник: [erfa.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-307) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [ee06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_886720143bbb84d1).

  <a id="reading-method-capi_886720143bbb84d1"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L65)

  **Форма вызова [`eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L65):**

  ```lm2
  astro.erfa\eraEect00(input_date1 input_date2)
  ```

  **Реализация C:** [eect00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-4)

  Источник: [erfa.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-308) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [eect00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_168114aa60da3dfd).

  <a id="reading-method-capi_168114aa60da3dfd"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L71)

  **Форма вызова [`eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L71):**

  ```lm2
  astro.erfa\eraEo06a(input_date1 input_date2)
  ```

  **Реализация C:** [eo06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-3)

  Источник: [erfa.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-225) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [eo06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5bb57e8fb25c33c).

  <a id="reading-method-capi_e5bb57e8fb25c33c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEors`](../../docs/core_catalog/bindings/astro.lm2#L744)

  **Форма вызова [`eraEors`](../../docs/core_catalog/bindings/astro.lm2#L744):**

  ```lm2
  astro.erfa\eraEors(input_rnpb input_s)
  ```

  **Реализация C:** [eors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-3)

  Источник: [erfa.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-226) · [LMX adapter: astro.lm2:737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-737) · [eors.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c424759edced09b1).

  <a id="reading-method-capi_c424759edced09b1"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L182)

  **Форма вызова [`eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L182):**

  ```lm2
  astro.erfa\eraEra00(input_dj1 input_dj2)
  ```

  **Реализация C:** [era00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-4)

  Источник: [erfa.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-310) · [LMX adapter: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [era00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0dc6ed437c19e835).

  <a id="reading-method-capi_0dc6ed437c19e835"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L302)

  **Форма вызова [`eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L302):**

  ```lm2
  astro.erfa\eraGmst00(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gmst00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-4)

  Источник: [erfa.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-311) · [LMX adapter: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gmst00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_935565e21b67b9de).

  <a id="reading-method-capi_935565e21b67b9de"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L310)

  **Форма вызова [`eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L310):**

  ```lm2
  astro.erfa\eraGmst06(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gmst06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-4)

  Источник: [erfa.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-312) · [LMX adapter: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gmst06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53e5e20ffcb5d3f3).

  <a id="reading-method-capi_53e5e20ffcb5d3f3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L188)

  **Форма вызова [`eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L188):**

  ```lm2
  astro.erfa\eraGmst82(input_dj1 input_dj2)
  ```

  **Реализация C:** [gmst82.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-4)

  Источник: [erfa.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-313) · [LMX adapter: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [gmst82.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eda3c471c61a9754).

  <a id="reading-method-capi_eda3c471c61a9754"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L318)

  **Форма вызова [`eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L318):**

  ```lm2
  astro.erfa\eraGst00a(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gst00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-3)

  Источник: [erfa.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-314) · [LMX adapter: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gst00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20d4792532a4304b).

  <a id="reading-method-capi_20d4792532a4304b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L284)

  **Форма вызова [`eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L284):**

  ```lm2
  astro.erfa\eraGst00b(input_uta input_utb)
  ```

  **Реализация C:** [gst00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-3)

  Источник: [erfa.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-315) · [LMX adapter: astro.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-278) · [gst00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_36a43bea025a80f9).

  <a id="reading-method-capi_36a43bea025a80f9"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1575)

  **Форма вызова [`eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1575):**

  ```lm2
  astro.erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
  ```

  **Реализация C:** [gst06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-3)

  Источник: [erfa.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-316) · [LMX adapter: astro.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1565) · [gst06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8489185266070a3).

  <a id="reading-method-capi_a8489185266070a3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L326)

  **Форма вызова [`eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L326):**

  ```lm2
  astro.erfa\eraGst06a(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gst06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-3)

  Источник: [erfa.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-318) · [LMX adapter: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gst06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7ff690c64216005a).

  <a id="reading-method-capi_7ff690c64216005a"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L290)

  **Форма вызова [`eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L290):**

  ```lm2
  astro.erfa\eraGst94(input_uta input_utb)
  ```

  **Реализация C:** [gst94.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-3)

  Источник: [erfa.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-319) · [LMX adapter: astro.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-278) · [gst94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a1706a175bf5c7d5).

  <a id="reading-method-capi_a1706a175bf5c7d5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L2528)

  **Форма вызова [`eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L2528):**

  ```lm2
  astro.erfa\eraNut00a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut00a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-4)

  Источник: [erfa.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-239) · [LMX adapter: astro.lm2:2520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2520) · [nut00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_65927e5a5251823d).

  <a id="reading-method-capi_65927e5a5251823d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L2536)

  **Форма вызова [`eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L2536):**

  ```lm2
  astro.erfa\eraNut00b(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut00b.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-4)

  Источник: [erfa.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-240) · [LMX adapter: astro.lm2:2520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2520) · [nut00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_44ac6eb22c3f483c).

  <a id="reading-method-capi_44ac6eb22c3f483c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L2544)

  **Форма вызова [`eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L2544):**

  ```lm2
  astro.erfa\eraNut06a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut06a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-4)

  Источник: [erfa.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-241) · [LMX adapter: astro.lm2:2520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2520) · [nut06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_993933c37341d545).

  <a id="reading-method-capi_993933c37341d545"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L2552)

  **Форма вызова [`eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L2552):**

  ```lm2
  astro.erfa\eraNut80(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-4)

  Источник: [erfa.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-242) · [LMX adapter: astro.lm2:2520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2520) · [nut80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2c18d5b542494ebb).

  <a id="reading-method-capi_2c18d5b542494ebb"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1358)

  **Форма вызова [`eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1358):**

  ```lm2
  astro.erfa\eraNutm80(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [nutm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-3)

  Источник: [erfa.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-243) · [LMX adapter: astro.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1330) · [nutm80.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bcd9d64dcb182e0b).

  <a id="reading-method-capi_bcd9d64dcb182e0b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L83)

  **Форма вызова [`eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L83):**

  ```lm2
  astro.erfa\eraObl06(input_date1 input_date2)
  ```

  **Реализация C:** [obl06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-4)

  Источник: [erfa.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-244) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [obl06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cf96cef6d16df9e8).

  <a id="reading-method-capi_cf96cef6d16df9e8"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L89)

  **Форма вызова [`eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L89):**

  ```lm2
  astro.erfa\eraObl80(input_date1 input_date2)
  ```

  **Реализация C:** [obl80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-4)

  Источник: [erfa.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-245) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [obl80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d5faa0c84fc2ba63).

  <a id="reading-method-capi_d5faa0c84fc2ba63"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPn`](../../docs/core_catalog/bindings/astro.lm2#L943)

  **Форма вызова [`eraPn`](../../docs/core_catalog/bindings/astro.lm2#L943):**

  ```lm2
  astro.erfa\eraPn(input_p input_r input_u)
  ```

  **Реализация C:** [pn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-3)

  Источник: [erfa.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-506) · [LMX adapter: astro.lm2:935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-935) · [pn.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_58a213635e1f3c33).

  <a id="reading-method-capi_58a213635e1f3c33"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2116)

  **Форма вызова [`eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2116):**

  ```lm2
  astro.erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-3)

  Источник: [erfa.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-259) · [LMX adapter: astro.lm2:2101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2101) · [pn00.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_31173781bb289bc3).

  <a id="reading-method-capi_31173781bb289bc3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L2770)

  **Форма вызова [`eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L2770):**

  ```lm2
  astro.erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-3)

  Источник: [erfa.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-263) · [LMX adapter: astro.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2755) · [pn00a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_dd5b54774aeb471d).

  <a id="reading-method-capi_dd5b54774aeb471d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L2784)

  **Форма вызова [`eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L2784):**

  ```lm2
  astro.erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-3)

  Источник: [erfa.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-267) · [LMX adapter: astro.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2755) · [pn00b.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bbfb71eb1e1cf729).

  <a id="reading-method-capi_bbfb71eb1e1cf729"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2130)

  **Форма вызова [`eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2130):**

  ```lm2
  astro.erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-4)

  Источник: [erfa.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-271) · [LMX adapter: astro.lm2:2101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2101) · [pn06.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2b0c4287886e31d5).

  <a id="reading-method-capi_2b0c4287886e31d5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L2798)

  **Форма вызова [`eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L2798):**

  ```lm2
  astro.erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-3)

  Источник: [erfa.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-275) · [LMX adapter: astro.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2755) · [pn06a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f31af7d836933260).

  <a id="reading-method-capi_f31af7d836933260"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1283)

  **Форма вызова [`eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1283):**

  ```lm2
  astro.erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
  ```

  **Реализация C:** [pnm00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-3)

  Источник: [erfa.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-279) · [LMX adapter: astro.lm2:1276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1276) · [pnm00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3a564a5b0ac52a3a).

  <a id="reading-method-capi_3a564a5b0ac52a3a"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1290)

  **Форма вызова [`eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1290):**

  ```lm2
  astro.erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
  ```

  **Реализация C:** [pnm00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-3)

  Источник: [erfa.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-280) · [LMX adapter: astro.lm2:1276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1276) · [pnm00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3b1c88c57b0326e).

  <a id="reading-method-capi_c3b1c88c57b0326e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1391)

  **Форма вызова [`eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1391):**

  ```lm2
  astro.erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
  ```

  **Реализация C:** [pnm06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-3)

  Источник: [erfa.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-281) · [LMX adapter: astro.lm2:1384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1384) · [pnm06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_467676fb91f33166).

  <a id="reading-method-capi_467676fb91f33166"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1380)

  **Форма вызова [`eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1380):**

  ```lm2
  astro.erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
  ```

  **Реализация C:** [pnm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-3)

  Источник: [erfa.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-282) · [LMX adapter: astro.lm2:1373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1373) · [pnm80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bb18df9a705af6c8).

  <a id="reading-method-capi_bb18df9a705af6c8"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1521)

  **Форма вызова [`eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1521):**

  ```lm2
  astro.erfa\eraPom00(input_xp input_yp input_sp input_rpom)
  ```

  **Реализация C:** [pom00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-3)

  Источник: [erfa.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-283) · [LMX adapter: astro.lm2:1513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1513) · [pom00.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_630ad5a4c70b413d).

  <a id="reading-method-capi_630ad5a4c70b413d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2249)

  **Форма вызова [`eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2249):**

  ```lm2
  astro.erfa\eraPrec76(input_date01 input_date02 input_date11 input_date12 input_zeta input_z input_theta)
  ```

  **Реализация C:** [prec76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-4)

  Источник: [erfa.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-286) · [LMX adapter: astro.lm2:2238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2238) · [prec76.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53ae70c91e9d5979).

  <a id="reading-method-capi_53ae70c91e9d5979"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS00`](../../docs/core_catalog/bindings/astro.lm2#L152)

  **Форма вызова [`eraS00`](../../docs/core_catalog/bindings/astro.lm2#L152):**

  ```lm2
  astro.erfa\eraS00(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [s00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-4)

  Источник: [erfa.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-289) · [LMX adapter: astro.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-144) · [s00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_621d64311cdf694a).

  <a id="reading-method-capi_621d64311cdf694a"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L95)

  **Форма вызова [`eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L95):**

  ```lm2
  astro.erfa\eraS00a(input_date1 input_date2)
  ```

  <a id="worked-capi_0afe551e5626306b"></a>
  **Пример на LMX · `eraS00a`**

  Передадим юлианскую дату эпохи J2000.0 двумя частями.

  ```lm2
  double:
      day := 2451545.0
      fraction := 0.0
      measured := astro.erfa\eraS00a(day fraction)
  ```

  Для другого времени того же дня достаточно изменить дробную часть даты.

  **Реализация C:** [s00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-3)

  Источник: [erfa.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-290) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [s00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0afe551e5626306b).

  <a id="reading-method-capi_0afe551e5626306b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L101)

  **Форма вызова [`eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L101):**

  ```lm2
  astro.erfa\eraS00b(input_date1 input_date2)
  ```

  **Реализация C:** [s00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-3)

  Источник: [erfa.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-291) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [s00b.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ff6f16c46bab0df).

  <a id="reading-method-capi_3ff6f16c46bab0df"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS06`](../../docs/core_catalog/bindings/astro.lm2#L160)

  **Форма вызова [`eraS06`](../../docs/core_catalog/bindings/astro.lm2#L160):**

  ```lm2
  astro.erfa\eraS06(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [s06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-4)

  Источник: [erfa.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-292) · [LMX adapter: astro.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-144) · [s06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7dfbcb94d5e76607).

  <a id="reading-method-capi_7dfbcb94d5e76607"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L107)

  **Форма вызова [`eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L107):**

  ```lm2
  astro.erfa\eraS06a(input_date1 input_date2)
  ```

  **Реализация C:** [s06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-3)

  Источник: [erfa.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-293) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [s06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0ca2aeb745da2c50).

  <a id="reading-method-capi_0ca2aeb745da2c50"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L113)

  **Форма вызова [`eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L113):**

  ```lm2
  astro.erfa\eraSp00(input_date1 input_date2)
  ```

  **Реализация C:** [sp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-4)

  Источник: [erfa.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-294) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [sp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad401db7ee77dc28).

  <a id="reading-method-capi_ad401db7ee77dc28"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L2576)

  **Форма вызова [`eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L2576):**

  ```lm2
  astro.erfa\eraXy06(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [xy06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-4)

  Источник: [erfa.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-295) · [LMX adapter: astro.lm2:2568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2568) · [xy06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9a2cc0853c4b5fc).

  <a id="reading-method-capi_d9a2cc0853c4b5fc"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L2732)

  **Форма вызова [`eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L2732):**

  ```lm2
  astro.erfa\eraXys00a(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-3)

  Источник: [erfa.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-296) · [LMX adapter: astro.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2723) · [xys00a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13024ac1d68b8a86).

  <a id="reading-method-capi_13024ac1d68b8a86"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L2741)

  **Форма вызова [`eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L2741):**

  ```lm2
  astro.erfa\eraXys00b(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-3)

  Источник: [erfa.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-298) · [LMX adapter: astro.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2723) · [xys00b.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab74c5ba44fee39c).

  <a id="reading-method-capi_ab74c5ba44fee39c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L2750)

  **Форма вызова [`eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L2750):**

  ```lm2
  astro.erfa\eraXys06a(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-3)

  Источник: [erfa.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-300) · [LMX adapter: astro.lm2:2723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2723) · [xys06a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_436c8f93896a53b3).

  <a id="reading-method-capi_436c8f93896a53b3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

<a id="purpose-ephemerides"></a>
## Эфемериды и движение тел

Эфемериды связывают дату с положением и скоростью тела. Система координат и шкала времени определяются выбранной моделью.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Двухчастная дата/пары эпох; для переноса каталожных данных используются даты TDB. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Начальные RA/Dec в радианах, собственные движения rad/year, параллакс arcsec и лучевая скорость km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Выходные каталожные параметры в тех же единицах. |
| `pv`, `pvh`, `pvb` | Массив 2 × 3: положение и скорость. У эфемерид ERFA — au и au/day. |

- [`astro.eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1162)

  Астрономия/Эфемериды

  **Форма вызова [`eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1162):**

  ```lm2
  astro.erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
  ```

  <a id="worked-capi_a181ee2fab5178d3"></a>
  **Пример на LMX · `eraEpv00`**

  Сверим ответ `eraEpv00` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := astro.erfa\eraEpv00(date1 date2 pvh pvb), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [epv00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=ru#line-4)

  Источник: [erfa.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-172) · [LMX adapter: astro.lm2:1152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1152) · [erfa.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-173) · [LMX adapter: astro.lm2:1152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1152)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a181ee2fab5178d3).

  <a id="reading-method-capi_a181ee2fab5178d3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1118)

  **Форма вызова [`eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1118):**

  ```lm2
  astro.erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
  ```

  **Реализация C:** [ld.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-4)

  Источник: [erfa.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-154) · [LMX adapter: astro.lm2:1105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1105) · [ld.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5e07e6896ff9648).

  <a id="reading-method-capi_e5e07e6896ff9648"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3100)

  **Форма вызова [`eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3100):**

  ```lm2
  astro.erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
  ```

  **Реализация C:** [ldn.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-4)

  Источник: [erfa.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-156) · [LMX adapter: astro.lm2:3090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3090) · [ldn.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_60fe4944af12c910).

  <a id="reading-method-capi_60fe4944af12c910"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L902)

  **Форма вызова [`eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L902):**

  ```lm2
  astro.erfa\eraLdsun(input_p input_e input_em input_p1)
  ```

  **Реализация C:** [ldsun.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-3)

  Источник: [erfa.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-158) · [LMX adapter: astro.lm2:893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-893) · [ldsun.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_10be2e4f54b9597d).

  <a id="reading-method-capi_10be2e4f54b9597d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1130)

  **Форма вызова [`eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1130):**

  ```lm2
  astro.erfa\eraMoon98(input_date1 input_date2 input_pv)
  ```

  **Реализация C:** [moon98.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-5)

  Источник: [erfa.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-175) · [LMX adapter: astro.lm2:1123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1123) · [moon98.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_efc8851b3578c9d6).

  <a id="reading-method-capi_efc8851b3578c9d6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2515)

  **Форма вызова [`eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2515):**

  ```lm2
  astro.erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
  ```

  **Реализация C:** [plan94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-4)

  Источник: [erfa.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-176) · [LMX adapter: astro.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2505) · [plan94.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2e4a79ca59c0ab83).

  <a id="reading-method-capi_2e4a79ca59c0ab83"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1696)

  **Форма вызова [`eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1696):**

  ```lm2
  astro.erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
  ```

  **Реализация C:** [pmpx.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-4)

  Источник: [erfa.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-159) · [LMX adapter: astro.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1683) · [pmpx.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9146216701150a2b).

  <a id="reading-method-capi_9146216701150a2b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L1757)

  **Форма вызова [`eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L1757):**

  ```lm2
  astro.erfa\eraPmsafe(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **Реализация C:** [pmsafe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-3)

  Источник: [erfa.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-162) · [LMX adapter: astro.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1736) · [pmsafe.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a03069dffbf7f552).

  <a id="reading-method-capi_a03069dffbf7f552"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L717)

  Astronomy/SpaceMotion

  **Форма вызова [`eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L717):**

  ```lm2
  astro.erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
  ```

  **Реализация C:** [pvstar.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-4)

  Источник: [erfa.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-321) · [LMX adapter: astro.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-704) · [erfa.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-322) · [LMX adapter: astro.lm2:704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-704)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_247e308844c15175).

  <a id="reading-method-capi_247e308844c15175"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L1777)

  **Форма вызова [`eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L1777):**

  ```lm2
  astro.erfa\eraStarpm(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **Реализация C:** [starpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-4)

  Источник: [erfa.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-359) · [LMX adapter: astro.lm2:1736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1736) · [starpm.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03ba7de34033ed33).

  <a id="reading-method-capi_03ba7de34033ed33"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1608)

  **Форма вызова [`eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1608):**

  ```lm2
  astro.erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
  ```

  **Реализация C:** [starpv.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-4)

  Источник: [erfa.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-324) · [LMX adapter: astro.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1596) · [starpv.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1de34387e2598da).

  <a id="reading-method-capi_e1de34387e2598da"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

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

- [`astro.eraAb`](../../docs/core_catalog/bindings/astro.lm2#L888)

  Астрономия/Астрометрия

  **Форма вызова [`eraAb`](../../docs/core_catalog/bindings/astro.lm2#L888):**

  ```lm2
  astro.erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
  ```

  **Реализация C:** [ab.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-4)

  Источник: [erfa.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-60) · [LMX adapter: astro.lm2:877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-877) · [erfa.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-61) · [LMX adapter: astro.lm2:877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-877)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff365e3a0423b5da).

  <a id="reading-method-capi_ff365e3a0423b5da"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAper`](../../docs/core_catalog/bindings/astro.lm2#L2994)

  **Форма вызова [`eraAper`](../../docs/core_catalog/bindings/astro.lm2#L2994):**

  ```lm2
  astro.erfa\eraAper(input_theta input_astrom)
  ```

  **Реализация C:** [aper.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-3)

  Источник: [erfa.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-89) · [LMX adapter: astro.lm2:2988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2988) · [aper.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b994973c0d659b75).

  <a id="reading-method-capi_b994973c0d659b75"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L2863)

  **Форма вызова [`eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L2863):**

  ```lm2
  astro.erfa\eraAper13(input_ut11 input_ut12 input_astrom)
  ```

  **Реализация C:** [aper13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-3)

  Источник: [erfa.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-90) · [LMX adapter: astro.lm2:2856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2856) · [aper13.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da0fc0d436c2e8a7).

  <a id="reading-method-capi_da0fc0d436c2e8a7"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L1946)

  **Форма вызова [`eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L1946):**

  ```lm2
  astro.erfa\eraAtcc13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ra input_da)
  ```

  **Реализация C:** [atcc13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-3)

  Источник: [erfa.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-99) · [LMX adapter: astro.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1932) · [atcc13.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_35e679a3d0933544).

  <a id="reading-method-capi_35e679a3d0933544"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2078)

  **Форма вызова [`eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2078):**

  ```lm2
  astro.erfa\eraAtccq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ra input_da)
  ```

  **Реализация C:** [atccq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-3)

  Источник: [erfa.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-103) · [LMX adapter: astro.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2064) · [atccq.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f36dfcc0cef4539).

  <a id="reading-method-capi_5f36dfcc0cef4539"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L577)

  **Форма вызова [`eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L577):**

  ```lm2
  astro.erfa\eraAtoc13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_rc input_dc)
  ```

  **Реализация C:** [atoc13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-4)

  Источник: [erfa.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-141) · [LMX adapter: astro.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-554) · [atoc13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38f8cab91a6cb835).

  <a id="reading-method-capi_38f8cab91a6cb835"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3206)

  Астрономия/PrecNutPolar

  **Форма вызова [`eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3206):**

  ```lm2
  astro.erfa\eraBi00(input_dpsibi input_depsbi input_dra)
  ```

  **Реализация C:** [bi00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=ru#line-4)

  Источник: [erfa.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-194) · [LMX adapter: astro.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3199) · [erfa.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-195) · [LMX adapter: astro.lm2:3199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3199)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1382de5cd58da2b9).

  <a id="reading-method-capi_1382de5cd58da2b9"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraCp`](../../docs/core_catalog/bindings/astro.lm2#L500)

  VectorMatrix/CopyExtendExtract

  **Форма вызова [`eraCp`](../../docs/core_catalog/bindings/astro.lm2#L500):**

  ```lm2
  astro.erfa\eraCp(input_p input_c)
  ```

  **Реализация C:** [cp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=ru#line-3)

  Источник: [erfa.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-457) · [LMX adapter: astro.lm2:494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-494) · [erfa.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-458) · [LMX adapter: astro.lm2:494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-494)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f257df4a71838d8e).

  <a id="reading-method-capi_f257df4a71838d8e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L366)

  **Форма вызова [`eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L366):**

  ```lm2
  astro.erfa\eraCpv(input_pv input_c)
  ```

  **Реализация C:** [cpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-3)

  Источник: [erfa.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-459) · [LMX adapter: astro.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-361) · [cpv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a7bf4f302bc16f0).

  <a id="reading-method-capi_1a7bf4f302bc16f0"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraCr`](../../docs/core_catalog/bindings/astro.lm2#L418)

  **Форма вызова [`eraCr`](../../docs/core_catalog/bindings/astro.lm2#L418):**

  ```lm2
  astro.erfa\eraCr(input_r input_c)
  ```

  **Реализация C:** [cr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-3)

  Источник: [erfa.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-460) · [LMX adapter: astro.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-413) · [cr.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c4ddeb7a8f5c811).

  <a id="reading-method-capi_0c4ddeb7a8f5c811"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2163)

  Astronomy/EclipticCoordinates

  **Форма вызова [`eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2163):**

  ```lm2
  astro.erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [eceq06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=ru#line-3)

  Источник: [erfa.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-365) · [LMX adapter: astro.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2152) · [erfa.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-366) · [LMX adapter: astro.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2152)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5795082fb0d9b156).

  <a id="reading-method-capi_5795082fb0d9b156"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1326)

  **Форма вызова [`eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1326):**

  ```lm2
  astro.erfa\eraEcm06(input_date1 input_date2 input_rm)
  ```

  **Реализация C:** [ecm06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-3)

  Источник: [erfa.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-368) · [LMX adapter: astro.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1319) · [ecm06.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a140c0a9261f6966).

  <a id="reading-method-capi_a140c0a9261f6966"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2177)

  **Форма вызова [`eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2177):**

  ```lm2
  astro.erfa\eraEqec06(input_date1 input_date2 input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [eqec06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-3)

  Источник: [erfa.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-369) · [LMX adapter: astro.lm2:2167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2167) · [eqec06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22ac651c50c352a5).

  <a id="reading-method-capi_22ac651c50c352a5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L77)

  **Форма вызова [`eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L77):**

  ```lm2
  astro.erfa\eraEqeq94(input_date1 input_date2)
  ```

  **Реализация C:** [eqeq94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-4)

  Источник: [erfa.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-309) · [LMX adapter: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [eqeq94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9de21b86113e84d5).

  <a id="reading-method-capi_9de21b86113e84d5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L209)

  Astronomy/FundamentalArgs

  **Форма вызова [`eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L209):**

  ```lm2
  astro.erfa\eraFad03(input_t)
  ```

  <a id="worked-capi_22047e155dbb40be"></a>
  **Пример на LMX · `eraFad03`**

  Измерим отклонение результата `eraFad03` от опорного значения `reference`.

  ```lm2
  double:
      observed := astro.erfa\eraFad03(t), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [fad03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=ru#line-4)

  Источник: [erfa.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-178) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [erfa.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-179) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22047e155dbb40be).

  <a id="reading-method-capi_22047e155dbb40be"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L214)

  **Форма вызова [`eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L214):**

  ```lm2
  astro.erfa\eraFae03(input_t)
  ```

  **Реализация C:** [fae03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-4)

  Источник: [erfa.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-180) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fae03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5bf2fc2cec699fa1).

  <a id="reading-method-capi_5bf2fc2cec699fa1"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L219)

  **Форма вызова [`eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L219):**

  ```lm2
  astro.erfa\eraFaf03(input_t)
  ```

  **Реализация C:** [faf03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-4)

  Источник: [erfa.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-181) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faf03.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f8c48e8a8d6b6e7).

  <a id="reading-method-capi_5f8c48e8a8d6b6e7"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L224)

  **Форма вызова [`eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L224):**

  ```lm2
  astro.erfa\eraFaju03(input_t)
  ```

  **Реализация C:** [faju03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-4)

  Источник: [erfa.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-182) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faju03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eb8db714fce43f5c).

  <a id="reading-method-capi_eb8db714fce43f5c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L229)

  **Форма вызова [`eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L229):**

  ```lm2
  astro.erfa\eraFal03(input_t)
  ```

  **Реализация C:** [fal03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-4)

  Источник: [erfa.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-183) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fal03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d3fbc4ea010dd6ef).

  <a id="reading-method-capi_d3fbc4ea010dd6ef"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L234)

  **Форма вызова [`eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L234):**

  ```lm2
  astro.erfa\eraFalp03(input_t)
  ```

  **Реализация C:** [falp03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-4)

  Источник: [erfa.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-184) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [falp03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_464f30d393b4fe0d).

  <a id="reading-method-capi_464f30d393b4fe0d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L239)

  **Форма вызова [`eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L239):**

  ```lm2
  astro.erfa\eraFama03(input_t)
  ```

  **Реализация C:** [fama03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-4)

  Источник: [erfa.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-185) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fama03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3356a2b1cb73824a).

  <a id="reading-method-capi_3356a2b1cb73824a"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L244)

  **Форма вызова [`eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L244):**

  ```lm2
  astro.erfa\eraFame03(input_t)
  ```

  **Реализация C:** [fame03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-4)

  Источник: [erfa.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-186) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fame03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d240f645b1163ca6).

  <a id="reading-method-capi_d240f645b1163ca6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L249)

  **Форма вызова [`eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L249):**

  ```lm2
  astro.erfa\eraFane03(input_t)
  ```

  **Реализация C:** [fane03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-4)

  Источник: [erfa.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-187) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fane03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff8d4cffa8328b35).

  <a id="reading-method-capi_ff8d4cffa8328b35"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L254)

  **Форма вызова [`eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L254):**

  ```lm2
  astro.erfa\eraFaom03(input_t)
  ```

  **Реализация C:** [faom03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-4)

  Источник: [erfa.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-188) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faom03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b61a57aed52c8178).

  <a id="reading-method-capi_b61a57aed52c8178"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L264)

  **Форма вызова [`eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L264):**

  ```lm2
  astro.erfa\eraFasa03(input_t)
  ```

  **Реализация C:** [fasa03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-4)

  Источник: [erfa.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-190) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fasa03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fb7d125a0bace9bc).

  <a id="reading-method-capi_fb7d125a0bace9bc"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L269)

  **Форма вызова [`eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L269):**

  ```lm2
  astro.erfa\eraFaur03(input_t)
  ```

  **Реализация C:** [faur03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-4)

  Источник: [erfa.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-191) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faur03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a40e58ed44e8337f).

  <a id="reading-method-capi_a40e58ed44e8337f"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L274)

  **Форма вызова [`eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L274):**

  ```lm2
  astro.erfa\eraFave03(input_t)
  ```

  **Реализация C:** [fave03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-4)

  Источник: [erfa.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-192) · [LMX adapter: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fave03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a61f8622bd5a590f).

  <a id="reading-method-capi_a61f8622bd5a590f"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1561)

  **Форма вызова [`eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1561):**

  ```lm2
  astro.erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
  ```

  **Реализация C:** [fw2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-3)

  Источник: [erfa.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-227) · [LMX adapter: astro.lm2:1552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1552) · [fw2m.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4309205f39b217ca).

  <a id="reading-method-capi_4309205f39b217ca"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2191)

  **Форма вызова [`eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2191):**

  ```lm2
  astro.erfa\eraFw2xy(input_gamb input_phib input_psi input_eps input_x input_y)
  ```

  **Реализация C:** [fw2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-3)

  Источник: [erfa.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-229) · [LMX adapter: astro.lm2:2181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2181) · [fw2xy.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61da7f64009d3585).

  <a id="reading-method-capi_61da7f64009d3585"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3216)

  **Форма вызова [`eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3216):**

  ```lm2
  astro.erfa\eraGetLeapSeconds(input_leapseconds)
  ```

  **Реализация C:** [erfadatextra.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-25)

  Источник: [erfaextra.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-74) · [LMX adapter: astro.lm2:3211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3211) · [erfadatextra.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8c0d5ac95784893).

  <a id="reading-method-capi_a8c0d5ac95784893"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraIr`](../../docs/core_catalog/bindings/astro.lm2#L404)

  VectorMatrix/Initialization

  **Форма вызова [`eraIr`](../../docs/core_catalog/bindings/astro.lm2#L404):**

  ```lm2
  astro.erfa\eraIr(input_r)
  ```

  **Реализация C:** [ir.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=ru#line-3)

  Источник: [erfa.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-464) · [LMX adapter: astro.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399) · [erfa.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-465) · [LMX adapter: astro.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7448f064615586d6).

  <a id="reading-method-capi_7448f064615586d6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2331)

  **Форма вызова [`eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2331):**

  ```lm2
  astro.erfa\eraLteceq(input_epj input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [lteceq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-3)

  Источник: [erfa.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-371) · [LMX adapter: astro.lm2:2322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2322) · [lteceq.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_07ff2b10d45d65c3).

  <a id="reading-method-capi_07ff2b10d45d65c3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1016)

  **Форма вызова [`eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1016):**

  ```lm2
  astro.erfa\eraLtecm(input_epj input_rm)
  ```

  **Реализация C:** [ltecm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-4)

  Источник: [erfa.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-372) · [LMX adapter: astro.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1010) · [ltecm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b0646f3beb0ed6da).

  <a id="reading-method-capi_b0646f3beb0ed6da"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2344)

  **Форма вызова [`eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2344):**

  ```lm2
  astro.erfa\eraLteqec(input_epj input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [lteqec.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-3)

  Источник: [erfa.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-373) · [LMX adapter: astro.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2335) · [lteqec.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bc07d0569f2bfc6b).

  <a id="reading-method-capi_bc07d0569f2bfc6b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1026)

  **Форма вызова [`eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1026):**

  ```lm2
  astro.erfa\eraLtp(input_epj input_rp)
  ```

  **Реализация C:** [ltp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-3)

  Источник: [erfa.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-231) · [LMX adapter: astro.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1020) · [ltp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b7f2f61b98cebd22).

  <a id="reading-method-capi_b7f2f61b98cebd22"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1036)

  **Форма вызова [`eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1036):**

  ```lm2
  astro.erfa\eraLtpb(input_epj input_rpb)
  ```

  **Реализация C:** [ltpb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-4)

  Источник: [erfa.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-232) · [LMX adapter: astro.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1030) · [ltpb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e021044852681f3).

  <a id="reading-method-capi_8e021044852681f3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1078)

  **Форма вызова [`eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1078):**

  ```lm2
  astro.erfa\eraLtpecl(input_epj input_vec)
  ```

  **Реализация C:** [ltpecl.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-4)

  Источник: [erfa.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-233) · [LMX adapter: astro.lm2:1072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1072) · [ltpecl.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d686904272bfb00e).

  <a id="reading-method-capi_d686904272bfb00e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1088)

  **Форма вызова [`eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1088):**

  ```lm2
  astro.erfa\eraLtpequ(input_epj input_veq)
  ```

  **Реализация C:** [ltpequ.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-4)

  Источник: [erfa.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-234) · [LMX adapter: astro.lm2:1082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1082) · [ltpequ.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c98496e6d1d2fc6d).

  <a id="reading-method-capi_c98496e6d1d2fc6d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1337)

  **Форма вызова [`eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1337):**

  ```lm2
  astro.erfa\eraNum00a(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-3)

  Источник: [erfa.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-235) · [LMX adapter: astro.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1330) · [num00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_04dbe3231e82a72c).

  <a id="reading-method-capi_04dbe3231e82a72c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1344)

  **Форма вызова [`eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1344):**

  ```lm2
  astro.erfa\eraNum00b(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-3)

  Источник: [erfa.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-236) · [LMX adapter: astro.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1330) · [num00b.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46e1a617821dc77c).

  <a id="reading-method-capi_46e1a617821dc77c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1351)

  **Форма вызова [`eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1351):**

  ```lm2
  astro.erfa\eraNum06a(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-3)

  Источник: [erfa.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-237) · [LMX adapter: astro.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1330) · [num06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7fb9df4aa33a644a).

  <a id="reading-method-capi_7fb9df4aa33a644a"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1497)

  **Форма вызова [`eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1497):**

  ```lm2
  astro.erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
  ```

  **Реализация C:** [numat.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-3)

  Источник: [erfa.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-238) · [LMX adapter: astro.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1489) · [numat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f7e99c4c45207030).

  <a id="reading-method-capi_f7e99c4c45207030"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L2840)

  **Форма вызова [`eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L2840):**

  ```lm2
  astro.erfa\eraP06e(input_date1 input_date2 input_eps0 input_psia input_oma input_bpa input_bqa input_pia input_bpia input_epsa input_chia input_za input_zetaa input_thetaa input_pa input_gam input_phi input_psi)
  ```

  **Реализация C:** [p06e.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-4)

  Источник: [erfa.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-246) · [LMX adapter: astro.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2818) · [p06e.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e73dd73718b7d56b).

  <a id="reading-method-capi_e73dd73718b7d56b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L861)

  **Форма вызова [`eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L861):**

  ```lm2
  astro.erfa\eraP2pv(input_p input_pv)
  ```

  **Реализация C:** [p2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-3)

  Источник: [erfa.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-461) · [LMX adapter: astro.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-855) · [p2pv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03f0bbbee1018129).

  <a id="reading-method-capi_03f0bbbee1018129"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L969)

  **Форма вызова [`eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L969):**

  ```lm2
  astro.erfa\eraP2s(input_p input_theta input_phi input_r)
  ```

  **Реализация C:** [p2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-3)

  Источник: [erfa.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-492) · [LMX adapter: astro.lm2:961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-961) · [p2s.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fddd09db243795cd).

  <a id="reading-method-capi_fddd09db243795cd"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L2719)

  **Форма вызова [`eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L2719):**

  ```lm2
  astro.erfa\eraPb06(input_date1 input_date2 input_bzeta input_bz input_btheta)
  ```

  **Реализация C:** [pb06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-3)

  Источник: [erfa.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-252) · [LMX adapter: astro.lm2:2710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2710) · [pb06.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0617d01ad64e9ba2).

  <a id="reading-method-capi_0617d01ad64e9ba2"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L467)

  VectorMatrix/VectorOps

  **Форма вызова [`eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L467):**

  ```lm2
  astro.erfa\eraPdp(input_a input_b)
  ```

  **Реализация C:** [pdp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=ru#line-3)

  Источник: [erfa.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-502) · [LMX adapter: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453) · [erfa.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-503) · [LMX adapter: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46012da0a9b23792).

  <a id="reading-method-capi_46012da0a9b23792"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L2813)

  **Форма вызова [`eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L2813):**

  ```lm2
  astro.erfa\eraPfw06(input_date1 input_date2 input_gamb input_phib input_psib input_epsa)
  ```

  **Реализация C:** [pfw06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-4)

  Источник: [erfa.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-254) · [LMX adapter: astro.lm2:2803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2803) · [pfw06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a9fed392bd892dfa).

  <a id="reading-method-capi_a9fed392bd892dfa"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPm`](../../docs/core_catalog/bindings/astro.lm2#L482)

  **Форма вызова [`eraPm`](../../docs/core_catalog/bindings/astro.lm2#L482):**

  ```lm2
  astro.erfa\eraPm(input_p)
  ```

  **Реализация C:** [pm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-3)

  Источник: [erfa.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-504) · [LMX adapter: astro.lm2:477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-477) · [pm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1211587f2ddd1f98).

  <a id="reading-method-capi_1211587f2ddd1f98"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1265)

  **Форма вызова [`eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1265):**

  ```lm2
  astro.erfa\eraPmat00(input_date1 input_date2 input_rbp)
  ```

  **Реализация C:** [pmat00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-3)

  Источник: [erfa.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-256) · [LMX adapter: astro.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1258) · [pmat00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_725fd345760f7b12).

  <a id="reading-method-capi_725fd345760f7b12"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1272)

  **Форма вызова [`eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1272):**

  ```lm2
  astro.erfa\eraPmat06(input_date1 input_date2 input_rbp)
  ```

  **Реализация C:** [pmat06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-3)

  Источник: [erfa.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-257) · [LMX adapter: astro.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1258) · [pmat06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e13128b09ebee9e1).

  <a id="reading-method-capi_e13128b09ebee9e1"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1369)

  **Форма вызова [`eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1369):**

  ```lm2
  astro.erfa\eraPmat76(input_date1 input_date2 input_rmatp)
  ```

  **Реализация C:** [pmat76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-4)

  Источник: [erfa.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-258) · [LMX adapter: astro.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1362) · [pmat76.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_431601e72cc80bd3).

  <a id="reading-method-capi_431601e72cc80bd3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L429)

  **Форма вызова [`eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L429):**

  ```lm2
  astro.erfa\eraPmp(input_a input_b input_amb)
  ```

  **Реализация C:** [pmp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-3)

  Источник: [erfa.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-505) · [LMX adapter: astro.lm2:423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-423) · [pmp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_89c0a274ef433bf9).

  <a id="reading-method-capi_89c0a274ef433bf9"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L439)

  **Форма вызова [`eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L439):**

  ```lm2
  astro.erfa\eraPpp(input_a input_b input_apb)
  ```

  **Реализация C:** [ppp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-3)

  Источник: [erfa.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-507) · [LMX adapter: astro.lm2:433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-433) · [ppp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5aea49dd05f0f6a2).

  <a id="reading-method-capi_5aea49dd05f0f6a2"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L930)

  **Форма вызова [`eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L930):**

  ```lm2
  astro.erfa\eraPpsp(input_a input_s input_b input_apsb)
  ```

  **Реализация C:** [ppsp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-3)

  Источник: [erfa.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-508) · [LMX adapter: astro.lm2:921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-921) · [ppsp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14a5de8fcc65b38e).

  <a id="reading-method-capi_14a5de8fcc65b38e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L2564)

  **Форма вызова [`eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L2564):**

  ```lm2
  astro.erfa\eraPr00(input_date1 input_date2 input_dpsipr input_depspr)
  ```

  **Реализация C:** [pr00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-4)

  Источник: [erfa.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-284) · [LMX adapter: astro.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2556) · [pr00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b711333f615992c4).

  <a id="reading-method-capi_b711333f615992c4"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L687)

  **Форма вызова [`eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L687):**

  ```lm2
  astro.erfa\eraPv2p(input_pv input_p)
  ```

  **Реализация C:** [pv2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-3)

  Источник: [erfa.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-462) · [LMX adapter: astro.lm2:681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-681) · [pv2p.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ccea65c4d349e75f).

  <a id="reading-method-capi_ccea65c4d349e75f"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L732)

  **Форма вызова [`eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L732):**

  ```lm2
  astro.erfa\eraPv2s(input_pv input_theta input_phi input_r input_td input_pd input_rd)
  ```

  **Реализация C:** [pv2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-3)

  Источник: [erfa.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-493) · [LMX adapter: astro.lm2:721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-721) · [pv2s.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72c52fa57a85e345).

  <a id="reading-method-capi_72c52fa57a85e345"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L676)

  **Форма вызова [`eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L676):**

  ```lm2
  astro.erfa\eraPvdpv(input_a input_b input_adb)
  ```

  **Реализация C:** [pvdpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-3)

  Источник: [erfa.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-509) · [LMX adapter: astro.lm2:669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-669) · [pvdpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_924e83b3e06c27a0).

  <a id="reading-method-capi_924e83b3e06c27a0"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L699)

  **Форма вызова [`eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L699):**

  ```lm2
  astro.erfa\eraPvm(input_pv input_r input_s)
  ```

  **Реализация C:** [pvm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-3)

  Источник: [erfa.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-510) · [LMX adapter: astro.lm2:692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-692) · [pvm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f30f3d104f504308).

  <a id="reading-method-capi_f30f3d104f504308"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L337)

  **Форма вызова [`eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L337):**

  ```lm2
  astro.erfa\eraPvmpv(input_a input_b input_amb)
  ```

  **Реализация C:** [pvmpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-3)

  Источник: [erfa.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-511) · [LMX adapter: astro.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-331) · [pvmpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1650c429e91e1fce).

  <a id="reading-method-capi_1650c429e91e1fce"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L347)

  **Форма вызова [`eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L347):**

  ```lm2
  astro.erfa\eraPvppv(input_a input_b input_apb)
  ```

  **Реализация C:** [pvppv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-3)

  Источник: [erfa.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-512) · [LMX adapter: astro.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-341) · [pvppv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fc091eb467fb53e6).

  <a id="reading-method-capi_fc091eb467fb53e6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1678)

  **Форма вызова [`eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1678):**

  ```lm2
  astro.erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
  ```

  **Реализация C:** [pvtob.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-4)

  Источник: [erfa.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-167) · [LMX adapter: astro.lm2:1666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1666) · [pvtob.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6f80fdd849af0442).

  <a id="reading-method-capi_6f80fdd849af0442"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L981)

  **Форма вызова [`eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L981):**

  ```lm2
  astro.erfa\eraPvu(input_dt input_pv input_upv)
  ```

  **Реализация C:** [pvu.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-3)

  Источник: [erfa.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-513) · [LMX adapter: astro.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-974) · [pvu.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6255a08c7a492a19).

  <a id="reading-method-capi_6255a08c7a492a19"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1005)

  **Форма вызова [`eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1005):**

  ```lm2
  astro.erfa\eraPvup(input_dt input_pv input_p)
  ```

  **Реализация C:** [pvup.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-3)

  Источник: [erfa.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-514) · [LMX adapter: astro.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-997) · [pvup.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_173cbac2f675ecbe).

  <a id="reading-method-capi_173cbac2f675ecbe"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L357)

  **Форма вызова [`eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L357):**

  ```lm2
  astro.erfa\eraPvxpv(input_a input_b input_axb)
  ```

  **Реализация C:** [pvxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-3)

  Источник: [erfa.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-515) · [LMX adapter: astro.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-351) · [pvxpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_62a289c32c42fc7f).

  <a id="reading-method-capi_62a289c32c42fc7f"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L449)

  **Форма вызова [`eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L449):**

  ```lm2
  astro.erfa\eraPxp(input_a input_b input_axb)
  ```

  **Реализация C:** [pxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-3)

  Источник: [erfa.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-516) · [LMX adapter: astro.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-443) · [pxp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_914b5519b824f9c3).

  <a id="reading-method-capi_914b5519b824f9c3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L787)

  VectorMatrix/RotationVectors

  **Форма вызова [`eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L787):**

  ```lm2
  astro.erfa\eraRm2v(input_r input_w)
  ```

  **Реализация C:** [rm2v.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=ru#line-3)

  Источник: [erfa.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-480) · [LMX adapter: astro.lm2:780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-780) · [erfa.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-481) · [LMX adapter: astro.lm2:780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-780)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0003c13aa1446c24).

  <a id="reading-method-capi_0003c13aa1446c24"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L872)

  **Форма вызова [`eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L872):**

  ```lm2
  astro.erfa\eraRv2m(input_w input_r)
  ```

  **Реализация C:** [rv2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-3)

  Источник: [erfa.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-482) · [LMX adapter: astro.lm2:866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-866) · [rv2m.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1aad26e2bf9fe3b5).

  <a id="reading-method-capi_1aad26e2bf9fe3b5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1047)

  VectorMatrix/BuildRotations

  **Форма вызова [`eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1047):**

  ```lm2
  astro.erfa\eraRx(input_phi input_r)
  ```

  **Реализация C:** [rx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=ru#line-3)

  Источник: [erfa.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-452) · [LMX adapter: astro.lm2:1040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1040) · [erfa.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-453) · [LMX adapter: astro.lm2:1040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1040)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffafccf0aa489ca5).

  <a id="reading-method-capi_ffafccf0aa489ca5"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L800)

  VectorMatrix/MatrixVectorProducts

  **Форма вызова [`eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L800):**

  ```lm2
  astro.erfa\eraRxp(input_r input_p input_rp)
  ```

  **Реализация C:** [rxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=ru#line-3)

  Источник: [erfa.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-474) · [LMX adapter: astro.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-792) · [erfa.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-475) · [LMX adapter: astro.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-792)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13a0b2a5781299af).

  <a id="reading-method-capi_13a0b2a5781299af"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L755)

  **Форма вызова [`eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L755):**

  ```lm2
  astro.erfa\eraRxpv(input_r input_pv input_rpv)
  ```

  **Реализация C:** [rxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-3)

  Источник: [erfa.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-476) · [LMX adapter: astro.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-749) · [rxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4b1dfb196dac001).

  <a id="reading-method-capi_d4b1dfb196dac001"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L386)

  VectorMatrix/MatrixOps

  **Форма вызова [`eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L386):**

  ```lm2
  astro.erfa\eraRxr(input_a input_b input_atb)
  ```

  **Реализация C:** [rxr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=ru#line-3)

  Источник: [erfa.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-470) · [LMX adapter: astro.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-379) · [erfa.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-471) · [LMX adapter: astro.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9d724135dc16fb82).

  <a id="reading-method-capi_9d724135dc16fb82"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1067)

  **Форма вызова [`eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1067):**

  ```lm2
  astro.erfa\eraRy(input_theta input_r)
  ```

  **Реализация C:** [ry.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-3)

  Источник: [erfa.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-454) · [LMX adapter: astro.lm2:1061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1061) · [ry.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2878fa4197ef9687).

  <a id="reading-method-capi_2878fa4197ef9687"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1057)

  **Форма вызова [`eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1057):**

  ```lm2
  astro.erfa\eraRz(input_psi input_r)
  ```

  **Реализация C:** [rz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-3)

  Источник: [erfa.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-455) · [LMX adapter: astro.lm2:1051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1051) · [rz.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7af55ce6e6145a79).

  <a id="reading-method-capi_7af55ce6e6145a79"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3157)

  **Форма вызова [`eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3157):**

  ```lm2
  astro.erfa\eraSetLeapSeconds(input_leapseconds input_count)
  ```

  **Реализация C:** [erfadatextra.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-49)

  Источник: [erfaextra.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-75) · [LMX adapter: astro.lm2:3151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3151) · [erfadatextra.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad160e1e554f91c6).

  <a id="reading-method-capi_ad160e1e554f91c6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3167)

  * Возвращает соответствующую версию SOFA, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3167):**

  ```lm2
  astro.erfa\eraSofaVersion()
  ```

  **Реализация C:** [erfaversion.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-40)

  Источник: [erfaextra.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-57) · [LMX adapter: astro.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3161) · [erfaextra.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-62) · [LMX adapter: astro.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3161)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_829cb52971946b97).

  <a id="reading-method-capi_829cb52971946b97"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1100)

  **Форма вызова [`eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1100):**

  ```lm2
  astro.erfa\eraSxp(input_s input_p input_sp)
  ```

  **Реализация C:** [sxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-3)

  Источник: [erfa.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-518) · [LMX adapter: astro.lm2:1093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1093) · [sxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3e7ffb75bee67400).

  <a id="reading-method-capi_3e7ffb75bee67400"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L992)

  **Форма вызова [`eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L992):**

  ```lm2
  astro.erfa\eraSxpv(input_s input_pv input_spv)
  ```

  **Реализация C:** [sxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-3)

  Источник: [erfa.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-519) · [LMX adapter: astro.lm2:985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-985) · [sxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_013c165b836e2c08).

  <a id="reading-method-capi_013c165b836e2c08"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2303)

  Астрономия/Гномоника

  **Форма вызова [`eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2303):**

  ```lm2
  astro.erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
  ```

  **Реализация C:** [tpors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-3)

  Источник: [erfa.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-430) · [LMX adapter: astro.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2285) · [erfa.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-431) · [LMX adapter: astro.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2285)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab7954310ea5d9d6).

  <a id="reading-method-capi_ab7954310ea5d9d6"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1454)

  **Форма вызова [`eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1454):**

  ```lm2
  astro.erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
  ```

  **Реализация C:** [tporv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-3)

  Источник: [erfa.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-433) · [LMX adapter: astro.lm2:1444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1444) · [tporv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a55945cd2b0f7321).

  <a id="reading-method-capi_a55945cd2b0f7321"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2233)

  **Форма вызова [`eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2233):**

  ```lm2
  astro.erfa\eraTpsts(input_xi input_eta input_a0 input_b0 input_a input_b)
  ```

  **Реализация C:** [tpsts.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-3)

  Источник: [erfa.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-435) · [LMX adapter: astro.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2223) · [tpsts.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_199e0fdcff3ffb67).

  <a id="reading-method-capi_199e0fdcff3ffb67"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1467)

  **Форма вызова [`eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1467):**

  ```lm2
  astro.erfa\eraTpstv(input_xi input_eta input_v0 input_v)
  ```

  **Реализация C:** [tpstv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-3)

  Источник: [erfa.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-437) · [LMX adapter: astro.lm2:1459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1459) · [tpstv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a3f84e6700c045c).

  <a id="reading-method-capi_1a3f84e6700c045c"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2148)

  **Форма вызова [`eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2148):**

  ```lm2
  astro.erfa\eraTpxes(input_a input_b input_a0 input_b0 input_xi input_eta)
  ```

  **Реализация C:** [tpxes.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-3)

  Источник: [erfa.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-438) · [LMX adapter: astro.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2135) · [tpxes.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fccf0ba41cb92f11).

  <a id="reading-method-capi_fccf0ba41cb92f11"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L916)

  **Форма вызова [`eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L916):**

  ```lm2
  astro.erfa\eraTpxev(input_v input_v0 input_xi input_eta)
  ```

  **Реализация C:** [tpxev.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-3)

  Источник: [erfa.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-440) · [LMX adapter: astro.lm2:907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-907) · [tpxev.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2748d3262367a39b).

  <a id="reading-method-capi_2748d3262367a39b"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTr`](../../docs/core_catalog/bindings/astro.lm2#L395)

  **Форма вызова [`eraTr`](../../docs/core_catalog/bindings/astro.lm2#L395):**

  ```lm2
  astro.erfa\eraTr(input_r input_rt)
  ```

  **Реализация C:** [tr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-3)

  Источник: [erfa.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-472) · [LMX adapter: astro.lm2:390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-390) · [tr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fe6e091c5096977d).

  <a id="reading-method-capi_fe6e091c5096977d"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L811)

  **Форма вызова [`eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L811):**

  ```lm2
  astro.erfa\eraTrxp(input_r input_p input_trp)
  ```

  **Реализация C:** [trxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-3)

  Источник: [erfa.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-477) · [LMX adapter: astro.lm2:804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-804) · [trxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e40fc85faea00690).

  <a id="reading-method-capi_e40fc85faea00690"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L765)

  **Форма вызова [`eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L765):**

  ```lm2
  astro.erfa\eraTrxpv(input_r input_pv input_trpv)
  ```

  **Реализация C:** [trxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-3)

  Источник: [erfa.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-478) · [LMX adapter: astro.lm2:759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-759) · [trxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_39e7252d42c6300e).

  <a id="reading-method-capi_39e7252d42c6300e"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3173)

  * Возвращает версию пакета, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3173):**

  ```lm2
  astro.erfa\eraVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  config.h определяет макросы информации о версии; он автоматически генерируется в процессе сборки autotools.
  без него макросы придется определять явно при вызове compiler.

  </details>

  **Реализация C:** [erfaversion.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-20)

  Источник: [erfaversion.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-9) · [erfaextra.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-29) · [LMX adapter: astro.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3161)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a3fc426a4cda2cba).

  <a id="reading-method-capi_a3fc426a4cda2cba"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3182)

  * Возвращает основную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3182):**

  ```lm2
  astro.erfa\eraVersionMajor()
  ```

  **Реализация C:** [erfaversion.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-25)

  Источник: [erfaextra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-36) · [LMX adapter: astro.lm2:3176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3176) · [erfaextra.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-41) · [LMX adapter: astro.lm2:3176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3176)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b4865be6302a62a2).

  <a id="reading-method-capi_b4865be6302a62a2"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3188)

  * Возвращает микроверсию пакета * как определено в configure.ac * как integer

  **Форма вызова [`eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3188):**

  ```lm2
  astro.erfa\eraVersionMicro()
  ```

  **Реализация C:** [erfaversion.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-35)

  Источник: [erfaextra.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-50) · [LMX adapter: astro.lm2:3176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3176) · [erfaextra.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-55) · [LMX adapter: astro.lm2:3176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3176)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fdd537f651c29220).

  <a id="reading-method-capi_fdd537f651c29220"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3194)

  * Возвращает дополнительную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3194):**

  ```lm2
  astro.erfa\eraVersionMinor()
  ```

  **Реализация C:** [erfaversion.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-30)

  Источник: [erfaextra.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-43) · [LMX adapter: astro.lm2:3176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3176) · [erfaextra.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-48) · [LMX adapter: astro.lm2:3176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3176)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1912fd28910e6539).

  <a id="reading-method-capi_1912fd28910e6539"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraZp`](../../docs/core_catalog/bindings/astro.lm2#L490)

  **Форма вызова [`eraZp`](../../docs/core_catalog/bindings/astro.lm2#L490):**

  ```lm2
  astro.erfa\eraZp(input_p)
  ```

  **Реализация C:** [zp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-3)

  Источник: [erfa.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-466) · [LMX adapter: astro.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-486) · [zp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4066e082bc59350a).

  <a id="reading-method-capi_4066e082bc59350a"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L374)

  **Форма вызова [`eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L374):**

  ```lm2
  astro.erfa\eraZpv(input_pv)
  ```

  **Реализация C:** [zpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-3)

  Источник: [erfa.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-467) · [LMX adapter: astro.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-370) · [zpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5d0bd9d99c1e60d3).

  <a id="reading-method-capi_5d0bd9d99c1e60d3"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

- [`astro.eraZr`](../../docs/core_catalog/bindings/astro.lm2#L409)

  **Форма вызова [`eraZr`](../../docs/core_catalog/bindings/astro.lm2#L409):**

  ```lm2
  astro.erfa\eraZr(input_r)
  ```

  **Реализация C:** [zr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-3)

  Источник: [erfa.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-468) · [LMX adapter: astro.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399) · [zr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b944969d956b00fb).

  <a id="reading-method-capi_b944969d956b00fb"></a>

  [По теме: Как time scales, coordinates и orbit models описывают небо](../read.html?doc=html/reading/astronomy.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
