# Астрономические вычисления

Астрономические вычисления — библиотека ERFA.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `astro`.

Задача начинается с выбора шкалы времени и системы координат. Затем вычисляются параметры наблюдателя или преобразования, а по ним — положение объекта. Операции с углами, векторами и матрицами служат отдельными строительными блоками этих расчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ERFA | [Справка](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/astro.lm2#L4) | Астрономические эталонные алгоритмы, включая приведение углов к стандартным диапазонам. |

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

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3107)

  **Форма вызова [`eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3107):**

  ```lm2
  astro\erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
  ```

  **Реализация C:** [a2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-4)

  Источник: [erfa.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-444) · [Адаптер LMX: astro.lm2:3097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3097) · [a2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ea308b92df3baa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3168)

  Астрономия/Календари

  **Форма вызова [`eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3168):**

  ```lm2
  astro\erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
  ```

  **Реализация C:** [cal2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=ru#line-4)

  Источник: [erfa.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-50) · [Адаптер LMX: astro.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3157) · [erfa.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-51) · [Адаптер LMX: astro.lm2:3157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3157)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d862494f7b336d95).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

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
          Standard\assert(astro\eraCal2jd(2000 1 1 @base @day) = 0)
          Standard\assert(base + day = 2451544.5)
          Standard\assert(astro\eraJd2cal(base day @year @month @date @fraction) = 0)
          Standard\assert(year = 2000 && month = 1 && date = 1 && fraction = 0)
          Standard\puts("2000-01-01 00:00 = JD 2451544.5; calendar round trip passed")
          return: 0
  ```

  Сумма частей равна 2451544.5; обратное преобразование даёт 2000-01-01 и нулевую долю суток.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.lm3&lang=ru&ref=main#line-1)

- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L679)

  Астрономия/Временные шкалы

  **Форма вызова [`eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L679):**

  ```lm2
  astro\erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
  ```

  **Реализация C:** [d2dtf.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-5)

  Источник: [erfa.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-390) · [Адаптер LMX: astro.lm2:662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-662) · [erfa.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-391) · [Адаптер LMX: astro.lm2:662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-662)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_84563a7958ef2fa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3121)

  **Форма вызова [`eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3121):**

  ```lm2
  astro\erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
  ```

  **Реализация C:** [d2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-4)

  Источник: [erfa.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-448) · [Адаптер LMX: astro.lm2:3111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3111) · [d2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cc8390b8546f6d6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3152)

  **Форма вызова [`eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3152):**

  ```lm2
  astro\erfa\eraDat(input_iy input_im input_id input_fd input_deltat)
  ```

  **Реализация C:** [dat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-4)

  Источник: [erfa.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-393) · [Адаптер LMX: astro.lm2:3141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3141) · [dat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1672d6a71f0d69de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L140)

  **Форма вызова [`eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L140):**

  ```lm2
  astro\erfa\eraDtdb(input_date1 input_date2 input_ut input_elong input_u input_v)
  ```

  **Реализация C:** [dtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-4)

  Источник: [erfa.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-394) · [Адаптер LMX: astro.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-130) · [dtdb.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_491474806ca8e7d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L700)

  **Форма вызова [`eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L700):**

  ```lm2
  astro\erfa\eraDtf2d(input_scale input_iy input_im input_id input_ihr input_imn input_sec input_d1 input_d2)
  ```

  **Реализация C:** [dtf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-5)

  Источник: [erfa.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-396) · [Адаптер LMX: astro.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-684) · [dtf2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14e353024bc3ffa7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L170)

  **Форма вызова [`eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L170):**

  ```lm2
  astro\erfa\eraEpb(input_dj1 input_dj2)
  ```

  <a id="worked-capi_cff463e139ba6d73"></a>
  **Пример на LMX · `eraEpb`**

  Передадим юлианскую дату эпохи J2000.0 двумя частями.

  ```lm2
  double:
      day := 2451545.0
      fraction := 0.0
      measured := astro\erfa\eraEpb(day fraction)
  ```

  Для другого времени того же дня достаточно изменить дробную часть даты.

  **Реализация C:** [epb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-4)

  Источник: [erfa.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-52) · [Адаптер LMX: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [epb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cff463e139ba6d73).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3008)

  **Форма вызова [`eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3008):**

  ```lm2
  astro\erfa\eraEpb2jd(input_epb input_djm0 input_djm)
  ```

  **Реализация C:** [epb2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-4)

  Источник: [erfa.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-53) · [Адаптер LMX: astro.lm2:3001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3001) · [epb2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1e81448e2b4dbbc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L176)

  **Форма вызова [`eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L176):**

  ```lm2
  astro\erfa\eraEpj(input_dj1 input_dj2)
  ```

  <a id="worked-capi_2d019c8fcddcccef"></a>
  **Пример на LMX · `eraEpj`**

  Переведём юлианскую дату 2451545,0 в номер юлианской эпохи.

  ```lm2
  JulianEpoch:
      return: double
      run:
          double: day := 2451545.0, fraction := 0.0
          return: astro\erfa\eraEpj(day fraction)
  ```

  Результат 2000,0 соответствует эпохе J2000.0.

  **Реализация C:** [epj.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-4)

  Источник: [erfa.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-54) · [Адаптер LMX: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [epj.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2d019c8fcddcccef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3019)

  **Форма вызова [`eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3019):**

  ```lm2
  astro\erfa\eraEpj2jd(input_epj input_djm0 input_djm)
  ```

  **Реализация C:** [epj2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-4)

  Источник: [erfa.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-55) · [Адаптер LMX: astro.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3012) · [epj2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6020d808bfe2a7d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L2996)

  **Форма вызова [`eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L2996):**

  ```lm2
  astro\erfa\eraJd2cal(input_dj1 input_dj2 input_iy input_im input_id input_fd)
  ```

  **Реализация C:** [jd2cal.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-5)

  Источник: [erfa.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-56) · [Адаптер LMX: astro.lm2:2984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2984) · [jd2cal.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_306e36455a585a81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3077)

  **Форма вызова [`eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3077):**

  ```lm2
  astro\erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
  ```

  **Реализация C:** [jdcalf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-4)

  Источник: [erfa.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-58) · [Адаптер LMX: astro.lm2:3067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3067) · [jdcalf.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9ddad21dc7040360).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L2650)

  **Форма вызова [`eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L2650):**

  ```lm2
  astro\erfa\eraTaitt(input_tai1 input_tai2 input_tt1 input_tt2)
  ```

  **Реализация C:** [taitt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-4)

  Источник: [erfa.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-398) · [Адаптер LMX: astro.lm2:2641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2641) · [taitt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_720b0ecd03d398dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2420)

  **Форма вызова [`eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2420):**

  ```lm2
  astro\erfa\eraTaiut1(input_tai1 input_tai2 input_dta input_ut11 input_ut12)
  ```

  **Реализация C:** [taiut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-4)

  Источник: [erfa.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-399) · [Адаптер LMX: astro.lm2:2410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2410) · [taiut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_69e08451d8750d34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L2663)

  **Форма вызова [`eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L2663):**

  ```lm2
  astro\erfa\eraTaiutc(input_tai1 input_tai2 input_utc1 input_utc2)
  ```

  **Реализация C:** [taiutc.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-3)

  Источник: [erfa.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-401) · [Адаптер LMX: astro.lm2:2654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2654) · [taiutc.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da4fad6d481de084).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L2676)

  **Форма вызова [`eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L2676):**

  ```lm2
  astro\erfa\eraTcbtdb(input_tcb1 input_tcb2 input_tdb1 input_tdb2)
  ```

  **Реализация C:** [tcbtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-4)

  Источник: [erfa.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-402) · [Адаптер LMX: astro.lm2:2667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2667) · [tcbtdb.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2bf88bd9a8ffa433).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L2689)

  **Форма вызова [`eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L2689):**

  ```lm2
  astro\erfa\eraTcgtt(input_tcg1 input_tcg2 input_tt1 input_tt2)
  ```

  **Реализация C:** [tcgtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-4)

  Источник: [erfa.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-403) · [Адаптер LMX: astro.lm2:2680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2680) · [tcgtt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_100cca20ceb1c1db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L2702)

  **Форма вызова [`eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L2702):**

  ```lm2
  astro\erfa\eraTdbtcb(input_tdb1 input_tdb2 input_tcb1 input_tcb2)
  ```

  **Реализация C:** [tdbtcb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-4)

  Источник: [erfa.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-404) · [Адаптер LMX: astro.lm2:2693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2693) · [tdbtcb.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_77b21084c415350d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2434)

  **Форма вызова [`eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2434):**

  ```lm2
  astro\erfa\eraTdbtt(input_tdb1 input_tdb2 input_dtr input_tt1 input_tt2)
  ```

  **Реализация C:** [tdbtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-4)

  Источник: [erfa.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-405) · [Адаптер LMX: astro.lm2:2424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2424) · [tdbtt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9114d3b4d1f7bdd8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L585)

  **Форма вызова [`eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L585):**

  ```lm2
  astro\erfa\eraTf2a(input_s input_ihour input_imin input_sec input_rad)
  ```

  **Реализация C:** [tf2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-5)

  Источник: [erfa.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-449) · [Адаптер LMX: astro.lm2:573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-573) · [tf2a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1466c81d2dad6cc5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L569)

  **Форма вызова [`eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L569):**

  ```lm2
  astro\erfa\eraTf2d(input_s input_ihour input_imin input_sec input_days)
  ```

  **Реализация C:** [tf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-5)

  Источник: [erfa.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-450) · [Адаптер LMX: astro.lm2:557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-557) · [tf2d.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6a25e7f41335fe72).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L2715)

  **Форма вызова [`eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L2715):**

  ```lm2
  astro\erfa\eraTttai(input_tt1 input_tt2 input_tai1 input_tai2)
  ```

  **Реализация C:** [tttai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-4)

  Источник: [erfa.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-407) · [Адаптер LMX: astro.lm2:2706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2706) · [tttai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4b2d637c0c9698ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L2728)

  **Форма вызова [`eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L2728):**

  ```lm2
  astro\erfa\eraTttcg(input_tt1 input_tt2 input_tcg1 input_tcg2)
  ```

  **Реализация C:** [tttcg.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-4)

  Источник: [erfa.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-408) · [Адаптер LMX: astro.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2719) · [tttcg.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1226554e9e2cfe1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2462)

  **Форма вызова [`eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2462):**

  ```lm2
  astro\erfa\eraTttdb(input_tt1 input_tt2 input_dtr input_tdb1 input_tdb2)
  ```

  **Реализация C:** [tttdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-4)

  Источник: [erfa.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-409) · [Адаптер LMX: astro.lm2:2452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2452) · [tttdb.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1cb9cb9f27cba9bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2448)

  **Форма вызова [`eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2448):**

  ```lm2
  astro\erfa\eraTtut1(input_tt1 input_tt2 input_dt input_ut11 input_ut12)
  ```

  **Реализация C:** [ttut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-4)

  Источник: [erfa.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-411) · [Адаптер LMX: astro.lm2:2438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2438) · [ttut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0544b8941b15bf93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2490)

  **Форма вызова [`eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2490):**

  ```lm2
  astro\erfa\eraUt1tai(input_ut11 input_ut12 input_dta input_tai1 input_tai2)
  ```

  **Реализация C:** [ut1tai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-4)

  Источник: [erfa.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-413) · [Адаптер LMX: astro.lm2:2480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2480) · [ut1tai.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f9f4c81d988afe20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2476)

  **Форма вызова [`eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2476):**

  ```lm2
  astro\erfa\eraUt1tt(input_ut11 input_ut12 input_dt input_tt1 input_tt2)
  ```

  **Реализация C:** [ut1tt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-4)

  Источник: [erfa.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-415) · [Адаптер LMX: astro.lm2:2466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2466) · [ut1tt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d352980bb2e0c9e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2504)

  **Форма вызова [`eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2504):**

  ```lm2
  astro\erfa\eraUt1utc(input_ut11 input_ut12 input_dut1 input_utc1 input_utc2)
  ```

  **Реализация C:** [ut1utc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-4)

  Источник: [erfa.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-417) · [Адаптер LMX: astro.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2494) · [ut1utc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f3b8a0f419dad119).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L2741)

  **Форма вызова [`eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L2741):**

  ```lm2
  astro\erfa\eraUtctai(input_utc1 input_utc2 input_tai1 input_tai2)
  ```

  **Реализация C:** [utctai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-4)

  Источник: [erfa.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-419) · [Адаптер LMX: astro.lm2:2732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2732) · [utctai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_43b09af049d9ef69).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2518)

  **Форма вызова [`eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2518):**

  ```lm2
  astro\erfa\eraUtcut1(input_utc1 input_utc2 input_dut1 input_ut11 input_ut12)
  ```

  **Реализация C:** [utcut1.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-3)

  Источник: [erfa.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-420) · [Адаптер LMX: astro.lm2:2508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2508) · [utcut1.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4f8240129e0d054).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

<a id="purpose-angles"></a>
## Углы и атмосферная рефракция

Нормализация приводит угол к заданному диапазону; преобразование в часы, градусы, минуты и секунды меняет его представление. В примере ниже `eraAnp` возвращает угол в диапазоне `[0, 2π)`.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Углы в радианах: широта, часовой угол, склонение, азимут/высота либо координаты двух направлений. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Градусы/угловые минуты/секунды, знак и выходное разложение угла; `ndp` — знаки дробной части секунд. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | Для рефракции: давление hPa, температура °C, влажность 0–1 и длина волны µm; `refa`/`refb` получают коэффициенты. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3093)

  VectorMatrix/AngleOps

  **Форма вызова [`eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3093):**

  ```lm2
  astro\erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
  ```

  **Реализация C:** [a2af.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-4)

  Источник: [erfa.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-442) · [Адаптер LMX: astro.lm2:3082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3082) · [erfa.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-443) · [Адаптер LMX: astro.lm2:3082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3082)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bde448c0023b3706).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2354)

  Astronomy/HorizonEquatorial

  **Форма вызова [`eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2354):**

  ```lm2
  astro\erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
  ```

  **Реализация C:** [ae2hd.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-3)

  Источник: [erfa.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-423) · [Адаптер LMX: astro.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2344) · [erfa.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-424) · [Адаптер LMX: astro.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2344)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f1f961242d064650).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L553)

  **Форма вызова [`eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L553):**

  ```lm2
  astro\erfa\eraAf2a(input_s input_ideg input_iamin input_asec input_rad)
  ```

  **Реализация C:** [af2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-5)

  Источник: [erfa.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-445) · [Адаптер LMX: astro.lm2:541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-541) · [af2a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4129ce2fef72493d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L12)

  **Пример LMX:**

  ```lm2
  astro\erfa\eraAnp(-0.1)
  ```

  Ожидаемый результат — `6.183185307179587`.

  **Форма вызова [`eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L12):**

  ```lm2
  astro\erfa\eraAnp(input_a)
  ```

  **Реализация C:** [anp.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=ru#line-4)

  Источник: [erfa.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-446) · [Адаптер LMX: astro.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-7) · [anp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d75e5c4f7bf302fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L17)

  **Форма вызова [`eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L17):**

  ```lm2
  astro\erfa\eraAnpm(input_a)
  ```

  <a id="worked-capi_f8c98d4361137977"></a>
  **Пример на LMX · `eraAnpm`**

  Измерим отклонение результата `eraAnpm` от опорного значения `reference`.

  ```lm2
  double: observed := astro\erfa\eraAnpm(a), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [anpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-4)

  Источник: [erfa.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-447) · [Адаптер LMX: astro.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-7) · [anpm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f8c98d4361137977).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L259)

  **Форма вызова [`eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L259):**

  ```lm2
  astro\erfa\eraFapa03(input_t)
  ```

  **Реализация C:** [fapa03.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-3)

  Источник: [erfa.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-189) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fapa03.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_655d1eda1c937779).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2393)

  **Форма вызова [`eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2393):**

  ```lm2
  astro\erfa\eraHd2ae(input_ha input_dec input_phi input_az input_el)
  ```

  **Реализация C:** [hd2ae.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-4)

  Источник: [erfa.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-426) · [Адаптер LMX: astro.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2384) · [hd2ae.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c1d9a23f88e92484).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L199)

  **Форма вызова [`eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L199):**

  ```lm2
  astro\erfa\eraHd2pa(input_ha input_dec input_phi)
  ```

  **Реализация C:** [hd2pa.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-3)

  Источник: [erfa.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-428) · [Адаптер LMX: astro.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-192) · [hd2pa.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ce86a33a043a00e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L460)

  VectorMatrix/SeparationAndAngle

  **Форма вызова [`eraPap`](../../docs/core_catalog/bindings/astro.lm2#L460):**

  ```lm2
  astro\erfa\eraPap(input_a input_b)
  ```

  **Реализация C:** [pap.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=ru#line-3)

  Источник: [erfa.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-484) · [Адаптер LMX: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453) · [erfa.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-485) · [Адаптер LMX: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a0caf67b36370b1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L29)

  **Форма вызова [`eraPas`](../../docs/core_catalog/bindings/astro.lm2#L29):**

  ```lm2
  astro\erfa\eraPas(input_al input_ap input_bl input_bp)
  ```

  **Реализация C:** [pas.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-3)

  Источник: [erfa.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-486) · [Адаптер LMX: astro.lm2:21](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-21) · [pas.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_55eb6951dec08043).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2241)

  **Форма вызова [`eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2241):**

  ```lm2
  astro\erfa\eraRefco(input_phpa input_tc input_rh input_wl input_refa input_refb)
  ```

  **Реализация C:** [refco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-4)

  Источник: [erfa.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-169) · [Адаптер LMX: astro.lm2:2231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2231) · [refco.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b00c1b2a57321d9b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L473)

  **Форма вызова [`eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L473):**

  ```lm2
  astro\erfa\eraSepp(input_a input_b)
  ```

  **Реализация C:** [sepp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-3)

  Источник: [erfa.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-487) · [Адаптер LMX: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453) · [sepp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_790e032e5187fc2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L37)

  **Форма вызова [`eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L37):**

  ```lm2
  astro\erfa\eraSeps(input_al input_ap input_bl input_bp)
  ```

  **Реализация C:** [seps.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-3)

  Источник: [erfa.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-488) · [Адаптер LMX: astro.lm2:21](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-21) · [seps.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72017a131272651b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

<a id="example-capi_d75e5c4f7bf302fb"></a>
### Пример на LMX · `eraAnp`

Угол −0,1 радиана нужно записать в пределах одного оборота, начиная с нуля.

```lm2
PositiveAngle:
    return: double
    run:
        double: radians := -0.1
        return: astro\erfa\eraAnp(radians)
```

Добавив полный оборот, получаем примерно 6,183 радиана. Направление при этом сохраняется.

[`eraAnp`](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d75e5c4f7bf302fb) · [Исходные данные](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L59)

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

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1275)

  **Форма вызова [`eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1275):**

  ```lm2
  astro\erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
  ```

  **Реализация C:** [apcg.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-3)

  Источник: [erfa.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-63) · [Адаптер LMX: astro.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1264) · [apcg.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9641288de014e81e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2888)

  **Форма вызова [`eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2888):**

  ```lm2
  astro\erfa\eraApcg13(input_date1 input_date2 input_astrom)
  ```

  **Реализация C:** [apcg13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-3)

  Источник: [erfa.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-66) · [Адаптер LMX: astro.lm2:2881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2881) · [apcg13.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c18a7e65781cbb04).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1259)

  **Форма вызова [`eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1259):**

  ```lm2
  astro\erfa\eraApci(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_astrom)
  ```

  **Реализация C:** [apci.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-3)

  Источник: [erfa.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-67) · [Адаптер LMX: astro.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1244) · [apci.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b1ce12b61a28f528).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L2932)

  **Форма вызова [`eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L2932):**

  ```lm2
  astro\erfa\eraApci13(input_date1 input_date2 input_astrom input_eo)
  ```

  **Реализация C:** [apci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-3)

  Источник: [erfa.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-71) · [Адаптер LMX: astro.lm2:2923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2923) · [apci13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f752eef5efb3ff57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1239)

  **Форма вызова [`eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1239):**

  ```lm2
  astro\erfa\eraApco(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_theta input_elong input_phi input_hm input_xp input_yp input_sp input_refa input_refb input_astrom)
  ```

  **Реализация C:** [apco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-4)

  Источник: [erfa.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-73) · [Адаптер LMX: astro.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1215) · [apco.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2cabe8723cb5562f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1867)

  **Форма вызова [`eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1867):**

  ```lm2
  astro\erfa\eraApco13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom input_eo)
  ```

  **Реализация C:** [apco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-4)

  Источник: [erfa.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-80) · [Адаптер LMX: astro.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1847) · [apco13.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6392f7b04d673f98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1183)

  **Форма вызова [`eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1183):**

  ```lm2
  astro\erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
  ```

  **Реализация C:** [apcs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-4)

  Источник: [erfa.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-84) · [Адаптер LMX: astro.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1171) · [apcs.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_11f913ec19c559ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1289)

  **Форма вызова [`eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1289):**

  ```lm2
  astro\erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
  ```

  **Реализация C:** [apcs13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-3)

  Источник: [erfa.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-87) · [Адаптер LMX: astro.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1280) · [apcs13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b997d9b7d2b39929).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L1943)

  **Форма вызова [`eraApio`](../../docs/core_catalog/bindings/astro.lm2#L1943):**

  ```lm2
  astro\erfa\eraApio(input_sp input_theta input_elong input_phi input_hm input_xp input_yp input_refa input_refb input_astrom)
  ```

  **Реализация C:** [apio.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-4)

  Источник: [erfa.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-91) · [Адаптер LMX: astro.lm2:1929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1929) · [apio.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1b652591afe78167).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L1924)

  **Форма вызова [`eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L1924):**

  ```lm2
  astro\erfa\eraApio13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom)
  ```

  **Реализация C:** [apio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-4)

  Источник: [erfa.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-95) · [Адаптер LMX: astro.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1906) · [apio13.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7d16dc7a278e65c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L1963)

  **Форма вызова [`eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L1963):**

  ```lm2
  astro\erfa\eraAtci13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ri input_di input_eo)
  ```

  **Реализация C:** [atci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-3)

  Источник: [erfa.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-106) · [Адаптер LMX: astro.lm2:1948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1948) · [atci13.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9b9506036c1f2dc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2132)

  **Форма вызова [`eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2132):**

  ```lm2
  astro\erfa\eraAtciq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ri input_di)
  ```

  **Реализация C:** [atciq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-3)

  Источник: [erfa.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-110) · [Адаптер LMX: astro.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2118) · [atciq.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6de117ee0c709430).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2095)

  **Форма вызова [`eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2095):**

  ```lm2
  astro\erfa\eraAtciqn(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_n input_b input_ri input_di)
  ```

  **Реализация C:** [atciqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-3)

  Источник: [erfa.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-113) · [Адаптер LMX: astro.lm2:2077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2077) · [atciqn.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e79a904e5f5a16e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L2947)

  **Форма вызова [`eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L2947):**

  ```lm2
  astro\erfa\eraAtciqz(input_rc input_dc input_astrom input_ri input_di)
  ```

  **Реализация C:** [atciqz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-3)

  Источник: [erfa.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-116) · [Адаптер LMX: astro.lm2:2937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2937) · [atciqz.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e2f7313009c21a01).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L1901)

  **Форма вызова [`eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L1901):**

  ```lm2
  astro\erfa\eraAtco13(input_rc input_dc input_pr input_pd input_px input_rv input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob input_eo)
  ```

  **Реализация C:** [atco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-4)

  Источник: [erfa.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-118) · [Адаптер LMX: astro.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1872) · [atco13.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff2ea1a979a80e1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2300)

  **Форма вызова [`eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2300):**

  ```lm2
  astro\erfa\eraAtic13(input_ri input_di input_date1 input_date2 input_rc input_dc input_eo)
  ```

  **Реализация C:** [atic13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-3)

  Источник: [erfa.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-125) · [Адаптер LMX: astro.lm2:2289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2289) · [atic13.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3697f0fcb511338c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L2961)

  **Форма вызова [`eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L2961):**

  ```lm2
  astro\erfa\eraAticq(input_ri input_di input_astrom input_rc input_dc)
  ```

  **Реализация C:** [aticq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-3)

  Источник: [erfa.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-128) · [Адаптер LMX: astro.lm2:2951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2951) · [aticq.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7e1fa7c37acdbbbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L2918)

  **Форма вызова [`eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L2918):**

  ```lm2
  astro\erfa\eraAticqn(input_ri input_di input_astrom input_n input_b input_rc input_dc)
  ```

  **Реализация C:** [aticqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-3)

  Источник: [erfa.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-130) · [Адаптер LMX: astro.lm2:2904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2904) · [aticqn.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_677019739754799e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L1842)

  **Форма вызова [`eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L1842):**

  ```lm2
  astro\erfa\eraAtio13(input_ri input_di input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob)
  ```

  **Реализация C:** [atio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-4)

  Источник: [erfa.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-132) · [Адаптер LMX: astro.lm2:1818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1818) · [atio13.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-34)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eca2081316433be3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L2979)

  **Форма вызова [`eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L2979):**

  ```lm2
  astro\erfa\eraAtioq(input_ri input_di input_astrom input_aob input_zob input_hob input_dob input_rob)
  ```

  **Реализация C:** [atioq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-3)

  Источник: [erfa.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-138) · [Адаптер LMX: astro.lm2:2966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2966) · [atioq.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-40)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3f2da91d5d49571).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L640)

  **Форма вызова [`eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L640):**

  ```lm2
  astro\erfa\eraAtoi13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_ri input_di)
  ```

  **Реализация C:** [atoi13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-4)

  Источник: [erfa.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-146) · [Адаптер LMX: astro.lm2:617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-617) · [atoi13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4bc39aa12870d107).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L657)

  **Форма вызова [`eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L657):**

  ```lm2
  astro\erfa\eraAtoiq(input_type input_ob1 input_ob2 input_astrom input_ri input_di)
  ```

  **Реализация C:** [atoiq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-3)

  Источник: [erfa.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-151) · [Адаптер LMX: astro.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-645) · [atoiq.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d852a2cf08b186c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1337)

  **Форма вызова [`eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1337):**

  ```lm2
  astro\erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-3)

  Источник: [erfa.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-201) · [Адаптер LMX: astro.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1330) · [c2i00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0d6bcb59a4b60397).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1344)

  **Форма вызова [`eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1344):**

  ```lm2
  astro\erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-3)

  Источник: [erfa.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-202) · [Адаптер LMX: astro.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1330) · [c2i00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b926a4079219f0dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1351)

  **Форма вызова [`eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1351):**

  ```lm2
  astro\erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-3)

  Источник: [erfa.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-203) · [Адаптер LMX: astro.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1330) · [c2i06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a604c98d74210608).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1440)

  **Форма вызова [`eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1440):**

  ```lm2
  astro\erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
  ```

  **Реализация C:** [c2ibpn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-3)

  Источник: [erfa.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-204) · [Адаптер LMX: astro.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1432) · [c2ibpn.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eefcf8047ca96e1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1584)

  **Форма вызова [`eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1584):**

  ```lm2
  astro\erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
  ```

  **Реализация C:** [c2ixy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-3)

  Источник: [erfa.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-206) · [Адаптер LMX: astro.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1575) · [c2ixy.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bd77b5e2a75decb6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1545)

  **Форма вызова [`eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1545):**

  ```lm2
  astro\erfa\eraC2ixys(input_x input_y input_s input_rc2i)
  ```

  **Реализация C:** [c2ixys.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-3)

  Источник: [erfa.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-208) · [Адаптер LMX: astro.lm2:1537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1537) · [c2ixys.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3985e7f0805b1e70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L992)

  VectorMatrix/SphericalCartesian

  **Форма вызова [`eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L992):**

  ```lm2
  astro\erfa\eraC2s(input_p input_theta input_phi)
  ```

  **Реализация C:** [c2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=ru#line-3)

  Источник: [erfa.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-490) · [Адаптер LMX: astro.lm2:984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-984) · [erfa.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-491) · [Адаптер LMX: astro.lm2:984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-984)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e197142b743eb051).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1675)

  **Форма вызова [`eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1675):**

  ```lm2
  astro\erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-3)

  Источник: [erfa.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-209) · [Адаптер LMX: astro.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1664) · [c2t00a.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d026b92b33e5e607).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1686)

  **Форма вызова [`eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1686):**

  ```lm2
  astro\erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-3)

  Источник: [erfa.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-211) · [Адаптер LMX: astro.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1664) · [c2t00b.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80cce4532c2f5aa0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1697)

  **Форма вызова [`eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1697):**

  ```lm2
  astro\erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-3)

  Источник: [erfa.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-213) · [Адаптер LMX: astro.lm2:1664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1664) · [c2t06a.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_322d0f7f73d34ac8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L874)

  **Форма вызова [`eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L874):**

  ```lm2
  astro\erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
  ```

  **Реализация C:** [c2tcio.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-3)

  Источник: [erfa.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-215) · [Адаптер LMX: astro.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-865) · [c2tcio.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20856b3514f7a915).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L861)

  **Форма вызова [`eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L861):**

  ```lm2
  astro\erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
  ```

  **Реализация C:** [c2teqx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-3)

  Источник: [erfa.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-217) · [Адаптер LMX: astro.lm2:852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-852) · [c2teqx.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffbb72c297b40898).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1750)

  **Форма вызова [`eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1750):**

  ```lm2
  astro\erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2tpe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-3)

  Источник: [erfa.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-219) · [Адаптер LMX: astro.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1737) · [c2tpe.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8e722688b787874).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1767)

  **Форма вызова [`eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1767):**

  ```lm2
  astro\erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2txy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-3)

  Источник: [erfa.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-222) · [Адаптер LMX: astro.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1754) · [c2txy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aaa8b17238543440).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3182)

  Astronomy/GeodeticGeocentric

  **Форма вызова [`eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3182):**

  ```lm2
  astro\erfa\eraEform(input_n input_a input_f)
  ```

  **Реализация C:** [eform.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=ru#line-4)

  Источник: [erfa.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-379) · [Адаптер LMX: astro.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3173) · [erfa.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-380) · [Адаптер LMX: astro.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3173)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c754ba51202fdf5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2008)

  Astronomy/StarCatalogs

  **Форма вызова [`eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2008):**

  ```lm2
  astro\erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
  ```

  **Реализация C:** [fk425.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-4)

  Источник: [erfa.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-328) · [Адаптер LMX: astro.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1987) · [erfa.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-329) · [Адаптер LMX: astro.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1987)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80a86ba93eaa0b89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2406)

  **Форма вызова [`eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2406):**

  ```lm2
  astro\erfa\eraFk45z(input_r1950 input_d1950 input_bepoch input_r2000 input_d2000)
  ```

  **Реализация C:** [fk45z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-4)

  Источник: [erfa.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-335) · [Адаптер LMX: astro.lm2:2397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2397) · [fk45z.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b68a9880a1b134c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2032)

  **Форма вызова [`eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2032):**

  ```lm2
  astro\erfa\eraFk524(input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000 input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950)
  ```

  **Реализация C:** [fk524.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-4)

  Источник: [erfa.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-337) · [Адаптер LMX: astro.lm2:2012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2012) · [fk524.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cdacf2dd329e4716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2052)

  **Форма вызова [`eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2052):**

  ```lm2
  astro\erfa\eraFk52h(input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5 input_rh input_dh input_drh input_ddh input_pxh input_rvh)
  ```

  **Реализация C:** [fk52h.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-3)

  Источник: [erfa.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-343) · [Адаптер LMX: astro.lm2:2036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2036) · [fk52h.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aedb50d0e2d979ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2536)

  **Форма вызова [`eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2536):**

  ```lm2
  astro\erfa\eraFk54z(input_r2000 input_d2000 input_bepoch input_r1950 input_d1950 input_dr1950 input_dd1950)
  ```

  **Реализация C:** [fk54z.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-3)

  Источник: [erfa.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-347) · [Адаптер LMX: astro.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2523) · [fk54z.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61666c86b501ed2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L812)

  **Форма вызова [`eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L812):**

  ```lm2
  astro\erfa\eraFk5hip(input_r5h input_s5h)
  ```

  <a id="worked-capi_8e7131031ffefe61"></a>
  **Пример на LMX · `eraFk5hip`**

  Посчитаем вызовы `eraFk5hip` при обработке очередного элемента.

  ```lm2
  if: hasItem
      astro\erfa\eraFk5hip(r5h s5h)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [fk5hip.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-4)

  Источник: [erfa.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-350) · [Адаптер LMX: astro.lm2:806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-806) · [fk5hip.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e7131031ffefe61).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2255)

  **Форма вызова [`eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2255):**

  ```lm2
  astro\erfa\eraFk5hz(input_r5 input_d5 input_date1 input_date2 input_rh input_dh)
  ```

  **Реализация C:** [fk5hz.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-4)

  Источник: [erfa.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-351) · [Адаптер LMX: astro.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2245) · [fk5hz.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9e7dcf4d5f6e6ec4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L2625)

  Astronomy/GalacticCoordinates

  **Форма вызова [`eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L2625):**

  ```lm2
  astro\erfa\eraG2icrs(input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [g2icrs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-4)

  Источник: [erfa.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-375) · [Адаптер LMX: astro.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2616) · [erfa.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-376) · [Адаптер LMX: astro.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2616)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a89ac616fdf1860).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3046)

  **Форма вызова [`eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3046):**

  ```lm2
  astro\erfa\eraGc2gd(input_n input_xyz input_elong input_phi input_height)
  ```

  **Реализация C:** [gc2gd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-4)

  Источник: [erfa.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-381) · [Адаптер LMX: astro.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3035) · [gc2gd.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9319bd88f71867a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1520)

  **Форма вызова [`eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1520):**

  ```lm2
  astro\erfa\eraGc2gde(input_a input_f input_xyz input_elong input_phi input_height)
  ```

  **Реализация C:** [gc2gde.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-4)

  Источник: [erfa.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-383) · [Адаптер LMX: astro.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1508) · [gc2gde.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38e80c6131081f35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3062)

  **Форма вызова [`eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3062):**

  ```lm2
  astro\erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
  ```

  **Реализация C:** [gd2gc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-4)

  Источник: [erfa.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-385) · [Адаптер LMX: astro.lm2:3051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3051) · [gd2gc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_001e11d2b327849b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1627)

  **Форма вызова [`eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1627):**

  ```lm2
  astro\erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
  ```

  **Реализация C:** [gd2gce.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-4)

  Источник: [erfa.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-387) · [Адаптер LMX: astro.lm2:1616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1616) · [gd2gce.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a269af365036b05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2072)

  **Форма вызова [`eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2072):**

  ```lm2
  astro\erfa\eraH2fk5(input_rh input_dh input_drh input_ddh input_pxh input_rvh input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5)
  ```

  **Реализация C:** [h2fk5.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-3)

  Источник: [erfa.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-353) · [Адаптер LMX: astro.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2056) · [h2fk5.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c42ee8ccb204c2c7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2317)

  **Форма вызова [`eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2317):**

  ```lm2
  astro\erfa\eraHfk5z(input_rh input_dh input_date1 input_date2 input_r5 input_d5 input_dr5 input_dd5)
  ```

  **Реализация C:** [hfk5z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-4)

  Источник: [erfa.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-357) · [Адаптер LMX: astro.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2305) · [hfk5z.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9cf81620e119b33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L2637)

  **Форма вызова [`eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L2637):**

  ```lm2
  astro\erfa\eraIcrs2g(input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [icrs2g.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-3)

  Источник: [erfa.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-377) · [Адаптер LMX: astro.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2629) · [icrs2g.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d0f1c8dab6ba3b1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1475)

  **Форма вызова [`eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1475):**

  ```lm2
  astro\erfa\eraS2c(input_theta input_phi input_c)
  ```

  **Реализация C:** [s2c.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-3)

  Источник: [erfa.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-496) · [Адаптер LMX: astro.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1468) · [s2c.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_00e949a4d10d7562).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1570)

  **Форма вызова [`eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1570):**

  ```lm2
  astro\erfa\eraS2p(input_theta input_phi input_r input_p)
  ```

  **Реализация C:** [s2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-3)

  Источник: [erfa.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-497) · [Адаптер LMX: astro.lm2:1562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1562) · [s2p.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3c83e5d66dd6caa0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1659)

  **Форма вызова [`eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1659):**

  ```lm2
  astro\erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
  ```

  **Реализация C:** [s2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-3)

  Источник: [erfa.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-498) · [Адаптер LMX: astro.lm2:1648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1648) · [s2pv.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b60d234589f2793a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1210)

  **Форма вызова [`eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1210):**

  ```lm2
  astro\erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
  ```

  **Реализация C:** [s2xpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-3)

  Источник: [erfa.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-517) · [Адаптер LMX: astro.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1202) · [s2xpv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_42e45fe6f38ba8f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

<a id="purpose-earth"></a>
## Вращение Земли, прецессия и нутация

Матрицы прецессии, нутации, вращения Земли и движения полюса описывают разные части преобразования. Выбор модели и даты задаётся аргументами соответствующей операции.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Двухчастная дата TT для precession/nutation; части суммируются. |
| `uta`, `utb` | Двухчастная дата UT1 для вращения Земли. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Углы nutation, средний наклон и параметры небесного полюса/CIO в радианах. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | Матрицы 3 × 3 для frame bias, precession, nutation и их композиции: построители заполняют их, запросы углов используют готовые матрицы. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1454)

  **Форма вызова [`eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1454):**

  ```lm2
  astro\erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **Реализация C:** [bp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-4)

  Источник: [erfa.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-196) · [Адаптер LMX: astro.lm2:1445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1445) · [bp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0f1392ca24809929).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1463)

  **Форма вызова [`eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1463):**

  ```lm2
  astro\erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **Реализация C:** [bp06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-4)

  Источник: [erfa.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-198) · [Адаптер LMX: astro.lm2:1445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1445) · [bp06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cae8a0298ff8d917).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L886)

  **Форма вызова [`eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L886):**

  ```lm2
  astro\erfa\eraBpn2xy(input_rbpn input_x input_y)
  ```

  **Реализация C:** [bpn2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-3)

  Источник: [erfa.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-200) · [Адаптер LMX: astro.lm2:879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-879) · [bpn2xy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e6cd1feb1ba521aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L126)

  Астрономия/RotationAndTime

  **Форма вызова [`eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L126):**

  ```lm2
  astro\erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
  ```

  **Реализация C:** [ee00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=ru#line-3)

  Источник: [erfa.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-303) · [Адаптер LMX: astro.lm2:117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-117) · [erfa.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-304) · [Адаптер LMX: astro.lm2:117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22796729158b9a98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L47)

  **Форма вызова [`eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L47):**

  ```lm2
  astro\erfa\eraEe00a(input_date1 input_date2)
  ```

  **Реализация C:** [ee00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-3)

  Источник: [erfa.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-305) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [ee00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7b97cc4d4fbe88d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L53)

  **Форма вызова [`eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L53):**

  ```lm2
  astro\erfa\eraEe00b(input_date1 input_date2)
  ```

  **Реализация C:** [ee00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-3)

  Источник: [erfa.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-306) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [ee00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_15fdbada9272dd7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L59)

  **Форма вызова [`eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L59):**

  ```lm2
  astro\erfa\eraEe06a(input_date1 input_date2)
  ```

  **Реализация C:** [ee06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-3)

  Источник: [erfa.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-307) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [ee06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_886720143bbb84d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L65)

  **Форма вызова [`eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L65):**

  ```lm2
  astro\erfa\eraEect00(input_date1 input_date2)
  ```

  **Реализация C:** [eect00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-4)

  Источник: [erfa.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-308) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [eect00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_168114aa60da3dfd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L71)

  **Форма вызова [`eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L71):**

  ```lm2
  astro\erfa\eraEo06a(input_date1 input_date2)
  ```

  **Реализация C:** [eo06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-3)

  Источник: [erfa.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-225) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [eo06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5bb57e8fb25c33c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L780)

  **Форма вызова [`eraEors`](../../docs/core_catalog/bindings/astro.lm2#L780):**

  ```lm2
  astro\erfa\eraEors(input_rnpb input_s)
  ```

  **Реализация C:** [eors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-3)

  Источник: [erfa.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-226) · [Адаптер LMX: astro.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-773) · [eors.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c424759edced09b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L182)

  **Форма вызова [`eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L182):**

  ```lm2
  astro\erfa\eraEra00(input_dj1 input_dj2)
  ```

  **Реализация C:** [era00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-4)

  Источник: [erfa.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-310) · [Адаптер LMX: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [era00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0dc6ed437c19e835).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L302)

  **Форма вызова [`eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L302):**

  ```lm2
  astro\erfa\eraGmst00(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gmst00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-4)

  Источник: [erfa.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-311) · [Адаптер LMX: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gmst00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_935565e21b67b9de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L310)

  **Форма вызова [`eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L310):**

  ```lm2
  astro\erfa\eraGmst06(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gmst06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-4)

  Источник: [erfa.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-312) · [Адаптер LMX: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gmst06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53e5e20ffcb5d3f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L188)

  **Форма вызова [`eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L188):**

  ```lm2
  astro\erfa\eraGmst82(input_dj1 input_dj2)
  ```

  **Реализация C:** [gmst82.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-4)

  Источник: [erfa.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-313) · [Адаптер LMX: astro.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-164) · [gmst82.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eda3c471c61a9754).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L318)

  **Форма вызова [`eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L318):**

  ```lm2
  astro\erfa\eraGst00a(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gst00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-3)

  Источник: [erfa.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-314) · [Адаптер LMX: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gst00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20d4792532a4304b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L284)

  **Форма вызова [`eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L284):**

  ```lm2
  astro\erfa\eraGst00b(input_uta input_utb)
  ```

  **Реализация C:** [gst00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-3)

  Источник: [erfa.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-315) · [Адаптер LMX: astro.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-278) · [gst00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_36a43bea025a80f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1611)

  **Форма вызова [`eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1611):**

  ```lm2
  astro\erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
  ```

  **Реализация C:** [gst06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-3)

  Источник: [erfa.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-316) · [Адаптер LMX: astro.lm2:1601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1601) · [gst06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8489185266070a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L326)

  **Форма вызова [`eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L326):**

  ```lm2
  astro\erfa\eraGst06a(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gst06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-3)

  Источник: [erfa.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-318) · [Адаптер LMX: astro.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-294) · [gst06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7ff690c64216005a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L290)

  **Форма вызова [`eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L290):**

  ```lm2
  astro\erfa\eraGst94(input_uta input_utb)
  ```

  **Реализация C:** [gst94.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-3)

  Источник: [erfa.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-319) · [Адаптер LMX: astro.lm2:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-278) · [gst94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a1706a175bf5c7d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L2564)

  **Форма вызова [`eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L2564):**

  ```lm2
  astro\erfa\eraNut00a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut00a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-4)

  Источник: [erfa.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-239) · [Адаптер LMX: astro.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2556) · [nut00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_65927e5a5251823d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L2572)

  **Форма вызова [`eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L2572):**

  ```lm2
  astro\erfa\eraNut00b(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut00b.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-4)

  Источник: [erfa.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-240) · [Адаптер LMX: astro.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2556) · [nut00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_44ac6eb22c3f483c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L2580)

  **Форма вызова [`eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L2580):**

  ```lm2
  astro\erfa\eraNut06a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut06a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-4)

  Источник: [erfa.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-241) · [Адаптер LMX: astro.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2556) · [nut06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_993933c37341d545).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L2588)

  **Форма вызова [`eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L2588):**

  ```lm2
  astro\erfa\eraNut80(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-4)

  Источник: [erfa.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-242) · [Адаптер LMX: astro.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2556) · [nut80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2c18d5b542494ebb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1394)

  **Форма вызова [`eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1394):**

  ```lm2
  astro\erfa\eraNutm80(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [nutm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-3)

  Источник: [erfa.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-243) · [Адаптер LMX: astro.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1366) · [nutm80.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bcd9d64dcb182e0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L83)

  **Форма вызова [`eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L83):**

  ```lm2
  astro\erfa\eraObl06(input_date1 input_date2)
  ```

  **Реализация C:** [obl06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-4)

  Источник: [erfa.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-244) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [obl06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cf96cef6d16df9e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L89)

  **Форма вызова [`eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L89):**

  ```lm2
  astro\erfa\eraObl80(input_date1 input_date2)
  ```

  **Реализация C:** [obl80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-4)

  Источник: [erfa.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-245) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [obl80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d5faa0c84fc2ba63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L979)

  **Форма вызова [`eraPn`](../../docs/core_catalog/bindings/astro.lm2#L979):**

  ```lm2
  astro\erfa\eraPn(input_p input_r input_u)
  ```

  **Реализация C:** [pn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-3)

  Источник: [erfa.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-506) · [Адаптер LMX: astro.lm2:971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-971) · [pn.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_58a213635e1f3c33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2152)

  **Форма вызова [`eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2152):**

  ```lm2
  astro\erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-3)

  Источник: [erfa.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-259) · [Адаптер LMX: astro.lm2:2137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2137) · [pn00.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_31173781bb289bc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L2806)

  **Форма вызова [`eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L2806):**

  ```lm2
  astro\erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-3)

  Источник: [erfa.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-263) · [Адаптер LMX: astro.lm2:2791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2791) · [pn00a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_dd5b54774aeb471d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L2820)

  **Форма вызова [`eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L2820):**

  ```lm2
  astro\erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-3)

  Источник: [erfa.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-267) · [Адаптер LMX: astro.lm2:2791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2791) · [pn00b.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bbfb71eb1e1cf729).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2166)

  **Форма вызова [`eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2166):**

  ```lm2
  astro\erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-4)

  Источник: [erfa.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-271) · [Адаптер LMX: astro.lm2:2137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2137) · [pn06.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2b0c4287886e31d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L2834)

  **Форма вызова [`eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L2834):**

  ```lm2
  astro\erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-3)

  Источник: [erfa.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-275) · [Адаптер LMX: astro.lm2:2791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2791) · [pn06a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f31af7d836933260).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1319)

  **Форма вызова [`eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1319):**

  ```lm2
  astro\erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
  ```

  **Реализация C:** [pnm00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-3)

  Источник: [erfa.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-279) · [Адаптер LMX: astro.lm2:1312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1312) · [pnm00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3a564a5b0ac52a3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1326)

  **Форма вызова [`eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1326):**

  ```lm2
  astro\erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
  ```

  **Реализация C:** [pnm00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-3)

  Источник: [erfa.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-280) · [Адаптер LMX: astro.lm2:1312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1312) · [pnm00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3b1c88c57b0326e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1427)

  **Форма вызова [`eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1427):**

  ```lm2
  astro\erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
  ```

  **Реализация C:** [pnm06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-3)

  Источник: [erfa.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-281) · [Адаптер LMX: astro.lm2:1420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1420) · [pnm06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_467676fb91f33166).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1416)

  **Форма вызова [`eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1416):**

  ```lm2
  astro\erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
  ```

  **Реализация C:** [pnm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-3)

  Источник: [erfa.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-282) · [Адаптер LMX: astro.lm2:1409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1409) · [pnm80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bb18df9a705af6c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1557)

  **Форма вызова [`eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1557):**

  ```lm2
  astro\erfa\eraPom00(input_xp input_yp input_sp input_rpom)
  ```

  **Реализация C:** [pom00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-3)

  Источник: [erfa.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-283) · [Адаптер LMX: astro.lm2:1549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1549) · [pom00.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_630ad5a4c70b413d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2285)

  **Форма вызова [`eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2285):**

  ```lm2
  astro\erfa\eraPrec76(input_date01 input_date02 input_date11 input_date12 input_zeta input_z input_theta)
  ```

  **Реализация C:** [prec76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-4)

  Источник: [erfa.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-286) · [Адаптер LMX: astro.lm2:2274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2274) · [prec76.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53ae70c91e9d5979).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L152)

  **Форма вызова [`eraS00`](../../docs/core_catalog/bindings/astro.lm2#L152):**

  ```lm2
  astro\erfa\eraS00(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [s00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-4)

  Источник: [erfa.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-289) · [Адаптер LMX: astro.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-144) · [s00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_621d64311cdf694a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L95)

  **Форма вызова [`eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L95):**

  ```lm2
  astro\erfa\eraS00a(input_date1 input_date2)
  ```

  <a id="worked-capi_0afe551e5626306b"></a>
  **Пример на LMX · `eraS00a`**

  Передадим юлианскую дату эпохи J2000.0 двумя частями.

  ```lm2
  double:
      day := 2451545.0
      fraction := 0.0
      measured := astro\erfa\eraS00a(day fraction)
  ```

  Для другого времени того же дня достаточно изменить дробную часть даты.

  **Реализация C:** [s00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-3)

  Источник: [erfa.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-290) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [s00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0afe551e5626306b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L101)

  **Форма вызова [`eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L101):**

  ```lm2
  astro\erfa\eraS00b(input_date1 input_date2)
  ```

  **Реализация C:** [s00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-3)

  Источник: [erfa.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-291) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [s00b.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ff6f16c46bab0df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L160)

  **Форма вызова [`eraS06`](../../docs/core_catalog/bindings/astro.lm2#L160):**

  ```lm2
  astro\erfa\eraS06(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [s06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-4)

  Источник: [erfa.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-292) · [Адаптер LMX: astro.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-144) · [s06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7dfbcb94d5e76607).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L107)

  **Форма вызова [`eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L107):**

  ```lm2
  astro\erfa\eraS06a(input_date1 input_date2)
  ```

  **Реализация C:** [s06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-3)

  Источник: [erfa.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-293) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [s06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0ca2aeb745da2c50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L113)

  **Форма вызова [`eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L113):**

  ```lm2
  astro\erfa\eraSp00(input_date1 input_date2)
  ```

  **Реализация C:** [sp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-4)

  Источник: [erfa.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-294) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [sp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad401db7ee77dc28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L2612)

  **Форма вызова [`eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L2612):**

  ```lm2
  astro\erfa\eraXy06(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [xy06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-4)

  Источник: [erfa.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-295) · [Адаптер LMX: astro.lm2:2604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2604) · [xy06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9a2cc0853c4b5fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L2768)

  **Форма вызова [`eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L2768):**

  ```lm2
  astro\erfa\eraXys00a(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-3)

  Источник: [erfa.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-296) · [Адаптер LMX: astro.lm2:2759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2759) · [xys00a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13024ac1d68b8a86).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L2777)

  **Форма вызова [`eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L2777):**

  ```lm2
  astro\erfa\eraXys00b(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-3)

  Источник: [erfa.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-298) · [Адаптер LMX: astro.lm2:2759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2759) · [xys00b.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab74c5ba44fee39c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L2786)

  **Форма вызова [`eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L2786):**

  ```lm2
  astro\erfa\eraXys06a(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-3)

  Источник: [erfa.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-300) · [Адаптер LMX: astro.lm2:2759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2759) · [xys06a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_436c8f93896a53b3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

<a id="purpose-ephemerides"></a>
## Эфемериды и движение тел

Эфемериды связывают дату с положением и скоростью тела. Система координат и шкала времени определяются выбранной моделью.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Двухчастная дата/пары эпох; для переноса каталожных данных используются даты TDB. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Начальные RA/Dec в радианах, собственные движения rad/year, параллакс arcsec и лучевая скорость km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Выходные каталожные параметры в тех же единицах. |
| `pv`, `pvh`, `pvb` | Массив 2 × 3: положение и скорость. У эфемерид ERFA — au и au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1198)

  Астрономия/Эфемериды

  **Форма вызова [`eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1198):**

  ```lm2
  astro\erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
  ```

  <a id="worked-capi_a181ee2fab5178d3"></a>
  **Пример на LMX · `eraEpv00`**

  Сверим ответ `eraEpv00` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := astro\erfa\eraEpv00(date1 date2 pvh pvb), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [epv00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=ru#line-4)

  Источник: [erfa.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-172) · [Адаптер LMX: astro.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1188) · [erfa.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-173) · [Адаптер LMX: astro.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1188)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a181ee2fab5178d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1154)

  **Форма вызова [`eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1154):**

  ```lm2
  astro\erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
  ```

  **Реализация C:** [ld.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-4)

  Источник: [erfa.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-154) · [Адаптер LMX: astro.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1141) · [ld.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5e07e6896ff9648).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3136)

  **Форма вызова [`eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3136):**

  ```lm2
  astro\erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
  ```

  **Реализация C:** [ldn.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-4)

  Источник: [erfa.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-156) · [Адаптер LMX: astro.lm2:3126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3126) · [ldn.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_60fe4944af12c910).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L938)

  **Форма вызова [`eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L938):**

  ```lm2
  astro\erfa\eraLdsun(input_p input_e input_em input_p1)
  ```

  **Реализация C:** [ldsun.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-3)

  Источник: [erfa.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-158) · [Адаптер LMX: astro.lm2:929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-929) · [ldsun.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_10be2e4f54b9597d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1166)

  **Форма вызова [`eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1166):**

  ```lm2
  astro\erfa\eraMoon98(input_date1 input_date2 input_pv)
  ```

  **Реализация C:** [moon98.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-5)

  Источник: [erfa.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-175) · [Адаптер LMX: astro.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1159) · [moon98.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_efc8851b3578c9d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2551)

  **Форма вызова [`eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2551):**

  ```lm2
  astro\erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
  ```

  **Реализация C:** [plan94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-4)

  Источник: [erfa.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-176) · [Адаптер LMX: astro.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2541) · [plan94.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2e4a79ca59c0ab83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1732)

  **Форма вызова [`eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1732):**

  ```lm2
  astro\erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
  ```

  **Реализация C:** [pmpx.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-4)

  Источник: [erfa.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-159) · [Адаптер LMX: astro.lm2:1719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1719) · [pmpx.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9146216701150a2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L1793)

  **Форма вызова [`eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L1793):**

  ```lm2
  astro\erfa\eraPmsafe(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **Реализация C:** [pmsafe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-3)

  Источник: [erfa.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-162) · [Адаптер LMX: astro.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1772) · [pmsafe.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a03069dffbf7f552).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L753)

  Astronomy/SpaceMotion

  **Форма вызова [`eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L753):**

  ```lm2
  astro\erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
  ```

  **Реализация C:** [pvstar.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-4)

  Источник: [erfa.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-321) · [Адаптер LMX: astro.lm2:740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-740) · [erfa.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-322) · [Адаптер LMX: astro.lm2:740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-740)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_247e308844c15175).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L1813)

  **Форма вызова [`eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L1813):**

  ```lm2
  astro\erfa\eraStarpm(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **Реализация C:** [starpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-4)

  Источник: [erfa.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-359) · [Адаптер LMX: astro.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1772) · [starpm.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03ba7de34033ed33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1644)

  **Форма вызова [`eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1644):**

  ```lm2
  astro\erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
  ```

  **Реализация C:** [starpv.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-4)

  Источник: [erfa.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-324) · [Адаптер LMX: astro.lm2:1632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1632) · [starpv.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1de34387e2598da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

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

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L924)

  Астрономия/Астрометрия

  **Форма вызова [`eraAb`](../../docs/core_catalog/bindings/astro.lm2#L924):**

  ```lm2
  astro\erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
  ```

  **Реализация C:** [ab.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-4)

  Источник: [erfa.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-60) · [Адаптер LMX: astro.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-913) · [erfa.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-61) · [Адаптер LMX: astro.lm2:913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-913)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff365e3a0423b5da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3030)

  **Форма вызова [`eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3030):**

  ```lm2
  astro\erfa\eraAper(input_theta input_astrom)
  ```

  **Реализация C:** [aper.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-3)

  Источник: [erfa.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-89) · [Адаптер LMX: astro.lm2:3024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3024) · [aper.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b994973c0d659b75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L2899)

  **Форма вызова [`eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L2899):**

  ```lm2
  astro\erfa\eraAper13(input_ut11 input_ut12 input_astrom)
  ```

  **Реализация C:** [aper13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-3)

  Источник: [erfa.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-90) · [Адаптер LMX: astro.lm2:2892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2892) · [aper13.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da0fc0d436c2e8a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L1982)

  **Форма вызова [`eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L1982):**

  ```lm2
  astro\erfa\eraAtcc13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ra input_da)
  ```

  **Реализация C:** [atcc13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-3)

  Источник: [erfa.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-99) · [Адаптер LMX: astro.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1968) · [atcc13.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_35e679a3d0933544).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2114)

  **Форма вызова [`eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2114):**

  ```lm2
  astro\erfa\eraAtccq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ra input_da)
  ```

  **Реализация C:** [atccq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-3)

  Источник: [erfa.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-103) · [Адаптер LMX: astro.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2100) · [atccq.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f36dfcc0cef4539).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L613)

  **Форма вызова [`eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L613):**

  ```lm2
  astro\erfa\eraAtoc13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_rc input_dc)
  ```

  **Реализация C:** [atoc13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-4)

  Источник: [erfa.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-141) · [Адаптер LMX: astro.lm2:590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-590) · [atoc13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38f8cab91a6cb835).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3242)

  Астрономия/PrecNutPolar

  **Форма вызова [`eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3242):**

  ```lm2
  astro\erfa\eraBi00(input_dpsibi input_depsbi input_dra)
  ```

  **Реализация C:** [bi00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=ru#line-4)

  Источник: [erfa.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-194) · [Адаптер LMX: astro.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3235) · [erfa.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-195) · [Адаптер LMX: astro.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3235)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1382de5cd58da2b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L500)

  VectorMatrix/CopyExtendExtract

  **Форма вызова [`eraCp`](../../docs/core_catalog/bindings/astro.lm2#L500):**

  ```lm2
  astro\erfa\eraCp(input_p input_c)
  ```

  **Реализация C:** [cp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=ru#line-3)

  Источник: [erfa.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-457) · [Адаптер LMX: astro.lm2:494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-494) · [erfa.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-458) · [Адаптер LMX: astro.lm2:494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-494)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f257df4a71838d8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L366)

  **Форма вызова [`eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L366):**

  ```lm2
  astro\erfa\eraCpv(input_pv input_c)
  ```

  **Реализация C:** [cpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-3)

  Источник: [erfa.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-459) · [Адаптер LMX: astro.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-361) · [cpv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a7bf4f302bc16f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L418)

  **Форма вызова [`eraCr`](../../docs/core_catalog/bindings/astro.lm2#L418):**

  ```lm2
  astro\erfa\eraCr(input_r input_c)
  ```

  **Реализация C:** [cr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-3)

  Источник: [erfa.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-460) · [Адаптер LMX: astro.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-413) · [cr.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c4ddeb7a8f5c811).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2199)

  Astronomy/EclipticCoordinates

  **Форма вызова [`eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2199):**

  ```lm2
  astro\erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [eceq06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=ru#line-3)

  Источник: [erfa.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-365) · [Адаптер LMX: astro.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2188) · [erfa.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-366) · [Адаптер LMX: astro.lm2:2188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2188)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5795082fb0d9b156).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1362)

  **Форма вызова [`eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1362):**

  ```lm2
  astro\erfa\eraEcm06(input_date1 input_date2 input_rm)
  ```

  **Реализация C:** [ecm06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-3)

  Источник: [erfa.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-368) · [Адаптер LMX: astro.lm2:1355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1355) · [ecm06.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a140c0a9261f6966).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2213)

  **Форма вызова [`eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2213):**

  ```lm2
  astro\erfa\eraEqec06(input_date1 input_date2 input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [eqec06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-3)

  Источник: [erfa.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-369) · [Адаптер LMX: astro.lm2:2203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2203) · [eqec06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22ac651c50c352a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L77)

  **Форма вызова [`eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L77):**

  ```lm2
  astro\erfa\eraEqeq94(input_date1 input_date2)
  ```

  **Реализация C:** [eqeq94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-4)

  Источник: [erfa.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-309) · [Адаптер LMX: astro.lm2:41](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-41) · [eqeq94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9de21b86113e84d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L209)

  Astronomy/FundamentalArgs

  **Форма вызова [`eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L209):**

  ```lm2
  astro\erfa\eraFad03(input_t)
  ```

  <a id="worked-capi_22047e155dbb40be"></a>
  **Пример на LMX · `eraFad03`**

  Измерим отклонение результата `eraFad03` от опорного значения `reference`.

  ```lm2
  double: observed := astro\erfa\eraFad03(t), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [fad03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=ru#line-4)

  Источник: [erfa.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-178) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [erfa.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-179) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22047e155dbb40be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L214)

  **Форма вызова [`eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L214):**

  ```lm2
  astro\erfa\eraFae03(input_t)
  ```

  **Реализация C:** [fae03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-4)

  Источник: [erfa.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-180) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fae03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5bf2fc2cec699fa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L219)

  **Форма вызова [`eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L219):**

  ```lm2
  astro\erfa\eraFaf03(input_t)
  ```

  **Реализация C:** [faf03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-4)

  Источник: [erfa.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-181) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faf03.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f8c48e8a8d6b6e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L224)

  **Форма вызова [`eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L224):**

  ```lm2
  astro\erfa\eraFaju03(input_t)
  ```

  **Реализация C:** [faju03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-4)

  Источник: [erfa.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-182) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faju03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eb8db714fce43f5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L229)

  **Форма вызова [`eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L229):**

  ```lm2
  astro\erfa\eraFal03(input_t)
  ```

  **Реализация C:** [fal03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-4)

  Источник: [erfa.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-183) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fal03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d3fbc4ea010dd6ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L234)

  **Форма вызова [`eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L234):**

  ```lm2
  astro\erfa\eraFalp03(input_t)
  ```

  **Реализация C:** [falp03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-4)

  Источник: [erfa.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-184) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [falp03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_464f30d393b4fe0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L239)

  **Форма вызова [`eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L239):**

  ```lm2
  astro\erfa\eraFama03(input_t)
  ```

  **Реализация C:** [fama03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-4)

  Источник: [erfa.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-185) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fama03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3356a2b1cb73824a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L244)

  **Форма вызова [`eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L244):**

  ```lm2
  astro\erfa\eraFame03(input_t)
  ```

  **Реализация C:** [fame03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-4)

  Источник: [erfa.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-186) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fame03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d240f645b1163ca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L249)

  **Форма вызова [`eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L249):**

  ```lm2
  astro\erfa\eraFane03(input_t)
  ```

  **Реализация C:** [fane03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-4)

  Источник: [erfa.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-187) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fane03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff8d4cffa8328b35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L254)

  **Форма вызова [`eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L254):**

  ```lm2
  astro\erfa\eraFaom03(input_t)
  ```

  **Реализация C:** [faom03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-4)

  Источник: [erfa.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-188) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faom03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b61a57aed52c8178).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L264)

  **Форма вызова [`eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L264):**

  ```lm2
  astro\erfa\eraFasa03(input_t)
  ```

  **Реализация C:** [fasa03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-4)

  Источник: [erfa.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-190) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fasa03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fb7d125a0bace9bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L269)

  **Форма вызова [`eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L269):**

  ```lm2
  astro\erfa\eraFaur03(input_t)
  ```

  **Реализация C:** [faur03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-4)

  Источник: [erfa.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-191) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [faur03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a40e58ed44e8337f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L274)

  **Форма вызова [`eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L274):**

  ```lm2
  astro\erfa\eraFave03(input_t)
  ```

  **Реализация C:** [fave03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-4)

  Источник: [erfa.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-192) · [Адаптер LMX: astro.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-203) · [fave03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a61f8622bd5a590f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1597)

  **Форма вызова [`eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1597):**

  ```lm2
  astro\erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
  ```

  **Реализация C:** [fw2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-3)

  Источник: [erfa.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-227) · [Адаптер LMX: astro.lm2:1588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1588) · [fw2m.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4309205f39b217ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2227)

  **Форма вызова [`eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2227):**

  ```lm2
  astro\erfa\eraFw2xy(input_gamb input_phib input_psi input_eps input_x input_y)
  ```

  **Реализация C:** [fw2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-3)

  Источник: [erfa.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-229) · [Адаптер LMX: astro.lm2:2217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2217) · [fw2xy.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61da7f64009d3585).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3252)

  **Форма вызова [`eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3252):**

  ```lm2
  astro\erfa\eraGetLeapSeconds(input_leapseconds)
  ```

  **Реализация C:** [erfadatextra.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-25)

  Источник: [erfaextra.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-74) · [Адаптер LMX: astro.lm2:3247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3247) · [erfadatextra.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8c0d5ac95784893).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L404)

  VectorMatrix/Initialization

  **Форма вызова [`eraIr`](../../docs/core_catalog/bindings/astro.lm2#L404):**

  ```lm2
  astro\erfa\eraIr(input_r)
  ```

  **Реализация C:** [ir.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=ru#line-3)

  Источник: [erfa.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-464) · [Адаптер LMX: astro.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399) · [erfa.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-465) · [Адаптер LMX: astro.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7448f064615586d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2367)

  **Форма вызова [`eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2367):**

  ```lm2
  astro\erfa\eraLteceq(input_epj input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [lteceq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-3)

  Источник: [erfa.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-371) · [Адаптер LMX: astro.lm2:2358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2358) · [lteceq.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_07ff2b10d45d65c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1052)

  **Форма вызова [`eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1052):**

  ```lm2
  astro\erfa\eraLtecm(input_epj input_rm)
  ```

  **Реализация C:** [ltecm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-4)

  Источник: [erfa.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-372) · [Адаптер LMX: astro.lm2:1046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1046) · [ltecm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b0646f3beb0ed6da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2380)

  **Форма вызова [`eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2380):**

  ```lm2
  astro\erfa\eraLteqec(input_epj input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [lteqec.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-3)

  Источник: [erfa.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-373) · [Адаптер LMX: astro.lm2:2371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2371) · [lteqec.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bc07d0569f2bfc6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1062)

  **Форма вызова [`eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1062):**

  ```lm2
  astro\erfa\eraLtp(input_epj input_rp)
  ```

  **Реализация C:** [ltp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-3)

  Источник: [erfa.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-231) · [Адаптер LMX: astro.lm2:1056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1056) · [ltp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b7f2f61b98cebd22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1072)

  **Форма вызова [`eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1072):**

  ```lm2
  astro\erfa\eraLtpb(input_epj input_rpb)
  ```

  **Реализация C:** [ltpb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-4)

  Источник: [erfa.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-232) · [Адаптер LMX: astro.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1066) · [ltpb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e021044852681f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1114)

  **Форма вызова [`eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1114):**

  ```lm2
  astro\erfa\eraLtpecl(input_epj input_vec)
  ```

  **Реализация C:** [ltpecl.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-4)

  Источник: [erfa.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-233) · [Адаптер LMX: astro.lm2:1108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1108) · [ltpecl.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d686904272bfb00e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1124)

  **Форма вызова [`eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1124):**

  ```lm2
  astro\erfa\eraLtpequ(input_epj input_veq)
  ```

  **Реализация C:** [ltpequ.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-4)

  Источник: [erfa.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-234) · [Адаптер LMX: astro.lm2:1118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1118) · [ltpequ.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c98496e6d1d2fc6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1373)

  **Форма вызова [`eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1373):**

  ```lm2
  astro\erfa\eraNum00a(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-3)

  Источник: [erfa.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-235) · [Адаптер LMX: astro.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1366) · [num00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_04dbe3231e82a72c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1380)

  **Форма вызова [`eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1380):**

  ```lm2
  astro\erfa\eraNum00b(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-3)

  Источник: [erfa.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-236) · [Адаптер LMX: astro.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1366) · [num00b.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46e1a617821dc77c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1387)

  **Форма вызова [`eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1387):**

  ```lm2
  astro\erfa\eraNum06a(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-3)

  Источник: [erfa.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-237) · [Адаптер LMX: astro.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1366) · [num06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7fb9df4aa33a644a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1533)

  **Форма вызова [`eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1533):**

  ```lm2
  astro\erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
  ```

  **Реализация C:** [numat.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-3)

  Источник: [erfa.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-238) · [Адаптер LMX: astro.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1525) · [numat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f7e99c4c45207030).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L2876)

  **Форма вызова [`eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L2876):**

  ```lm2
  astro\erfa\eraP06e(input_date1 input_date2 input_eps0 input_psia input_oma input_bpa input_bqa input_pia input_bpia input_epsa input_chia input_za input_zetaa input_thetaa input_pa input_gam input_phi input_psi)
  ```

  **Реализация C:** [p06e.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-4)

  Источник: [erfa.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-246) · [Адаптер LMX: astro.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2854) · [p06e.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e73dd73718b7d56b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L897)

  **Форма вызова [`eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L897):**

  ```lm2
  astro\erfa\eraP2pv(input_p input_pv)
  ```

  **Реализация C:** [p2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-3)

  Источник: [erfa.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-461) · [Адаптер LMX: astro.lm2:891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-891) · [p2pv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03f0bbbee1018129).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L1005)

  **Форма вызова [`eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L1005):**

  ```lm2
  astro\erfa\eraP2s(input_p input_theta input_phi input_r)
  ```

  **Реализация C:** [p2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-3)

  Источник: [erfa.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-492) · [Адаптер LMX: astro.lm2:997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-997) · [p2s.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fddd09db243795cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L2755)

  **Форма вызова [`eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L2755):**

  ```lm2
  astro\erfa\eraPb06(input_date1 input_date2 input_bzeta input_bz input_btheta)
  ```

  **Реализация C:** [pb06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-3)

  Источник: [erfa.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-252) · [Адаптер LMX: astro.lm2:2746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2746) · [pb06.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0617d01ad64e9ba2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L467)

  VectorMatrix/VectorOps

  **Форма вызова [`eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L467):**

  ```lm2
  astro\erfa\eraPdp(input_a input_b)
  ```

  **Реализация C:** [pdp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=ru#line-3)

  Источник: [erfa.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-502) · [Адаптер LMX: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453) · [erfa.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-503) · [Адаптер LMX: astro.lm2:453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46012da0a9b23792).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L2849)

  **Форма вызова [`eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L2849):**

  ```lm2
  astro\erfa\eraPfw06(input_date1 input_date2 input_gamb input_phib input_psib input_epsa)
  ```

  **Реализация C:** [pfw06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-4)

  Источник: [erfa.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-254) · [Адаптер LMX: astro.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2839) · [pfw06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a9fed392bd892dfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L482)

  **Форма вызова [`eraPm`](../../docs/core_catalog/bindings/astro.lm2#L482):**

  ```lm2
  astro\erfa\eraPm(input_p)
  ```

  **Реализация C:** [pm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-3)

  Источник: [erfa.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-504) · [Адаптер LMX: astro.lm2:477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-477) · [pm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1211587f2ddd1f98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1301)

  **Форма вызова [`eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1301):**

  ```lm2
  astro\erfa\eraPmat00(input_date1 input_date2 input_rbp)
  ```

  **Реализация C:** [pmat00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-3)

  Источник: [erfa.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-256) · [Адаптер LMX: astro.lm2:1294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1294) · [pmat00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_725fd345760f7b12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1308)

  **Форма вызова [`eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1308):**

  ```lm2
  astro\erfa\eraPmat06(input_date1 input_date2 input_rbp)
  ```

  **Реализация C:** [pmat06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-3)

  Источник: [erfa.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-257) · [Адаптер LMX: astro.lm2:1294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1294) · [pmat06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e13128b09ebee9e1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1405)

  **Форма вызова [`eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1405):**

  ```lm2
  astro\erfa\eraPmat76(input_date1 input_date2 input_rmatp)
  ```

  **Реализация C:** [pmat76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-4)

  Источник: [erfa.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-258) · [Адаптер LMX: astro.lm2:1398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1398) · [pmat76.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_431601e72cc80bd3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L429)

  **Форма вызова [`eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L429):**

  ```lm2
  astro\erfa\eraPmp(input_a input_b input_amb)
  ```

  **Реализация C:** [pmp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-3)

  Источник: [erfa.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-505) · [Адаптер LMX: astro.lm2:423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-423) · [pmp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_89c0a274ef433bf9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L439)

  **Форма вызова [`eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L439):**

  ```lm2
  astro\erfa\eraPpp(input_a input_b input_apb)
  ```

  **Реализация C:** [ppp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-3)

  Источник: [erfa.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-507) · [Адаптер LMX: astro.lm2:433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-433) · [ppp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5aea49dd05f0f6a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L966)

  **Форма вызова [`eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L966):**

  ```lm2
  astro\erfa\eraPpsp(input_a input_s input_b input_apsb)
  ```

  **Реализация C:** [ppsp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-3)

  Источник: [erfa.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-508) · [Адаптер LMX: astro.lm2:957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-957) · [ppsp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14a5de8fcc65b38e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L2600)

  **Форма вызова [`eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L2600):**

  ```lm2
  astro\erfa\eraPr00(input_date1 input_date2 input_dpsipr input_depspr)
  ```

  **Реализация C:** [pr00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-4)

  Источник: [erfa.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-284) · [Адаптер LMX: astro.lm2:2592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2592) · [pr00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b711333f615992c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L723)

  **Форма вызова [`eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L723):**

  ```lm2
  astro\erfa\eraPv2p(input_pv input_p)
  ```

  **Реализация C:** [pv2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-3)

  Источник: [erfa.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-462) · [Адаптер LMX: astro.lm2:717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-717) · [pv2p.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ccea65c4d349e75f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L768)

  **Форма вызова [`eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L768):**

  ```lm2
  astro\erfa\eraPv2s(input_pv input_theta input_phi input_r input_td input_pd input_rd)
  ```

  **Реализация C:** [pv2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-3)

  Источник: [erfa.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-493) · [Адаптер LMX: astro.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-757) · [pv2s.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72c52fa57a85e345).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L712)

  **Форма вызова [`eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L712):**

  ```lm2
  astro\erfa\eraPvdpv(input_a input_b input_adb)
  ```

  **Реализация C:** [pvdpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-3)

  Источник: [erfa.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-509) · [Адаптер LMX: astro.lm2:705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-705) · [pvdpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_924e83b3e06c27a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L735)

  **Форма вызова [`eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L735):**

  ```lm2
  astro\erfa\eraPvm(input_pv input_r input_s)
  ```

  **Реализация C:** [pvm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-3)

  Источник: [erfa.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-510) · [Адаптер LMX: astro.lm2:728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-728) · [pvm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f30f3d104f504308).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L337)

  **Форма вызова [`eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L337):**

  ```lm2
  astro\erfa\eraPvmpv(input_a input_b input_amb)
  ```

  **Реализация C:** [pvmpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-3)

  Источник: [erfa.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-511) · [Адаптер LMX: astro.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-331) · [pvmpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1650c429e91e1fce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L347)

  **Форма вызова [`eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L347):**

  ```lm2
  astro\erfa\eraPvppv(input_a input_b input_apb)
  ```

  **Реализация C:** [pvppv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-3)

  Источник: [erfa.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-512) · [Адаптер LMX: astro.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-341) · [pvppv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fc091eb467fb53e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1714)

  **Форма вызова [`eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1714):**

  ```lm2
  astro\erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
  ```

  **Реализация C:** [pvtob.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-4)

  Источник: [erfa.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-167) · [Адаптер LMX: astro.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1702) · [pvtob.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6f80fdd849af0442).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1017)

  **Форма вызова [`eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1017):**

  ```lm2
  astro\erfa\eraPvu(input_dt input_pv input_upv)
  ```

  **Реализация C:** [pvu.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-3)

  Источник: [erfa.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-513) · [Адаптер LMX: astro.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1010) · [pvu.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6255a08c7a492a19).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1041)

  **Форма вызова [`eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1041):**

  ```lm2
  astro\erfa\eraPvup(input_dt input_pv input_p)
  ```

  **Реализация C:** [pvup.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-3)

  Источник: [erfa.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-514) · [Адаптер LMX: astro.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1033) · [pvup.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_173cbac2f675ecbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L357)

  **Форма вызова [`eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L357):**

  ```lm2
  astro\erfa\eraPvxpv(input_a input_b input_axb)
  ```

  **Реализация C:** [pvxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-3)

  Источник: [erfa.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-515) · [Адаптер LMX: astro.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-351) · [pvxpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_62a289c32c42fc7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L449)

  **Форма вызова [`eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L449):**

  ```lm2
  astro\erfa\eraPxp(input_a input_b input_axb)
  ```

  **Реализация C:** [pxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-3)

  Источник: [erfa.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-516) · [Адаптер LMX: astro.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-443) · [pxp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_914b5519b824f9c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L823)

  VectorMatrix/RotationVectors

  **Форма вызова [`eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L823):**

  ```lm2
  astro\erfa\eraRm2v(input_r input_w)
  ```

  **Реализация C:** [rm2v.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=ru#line-3)

  Источник: [erfa.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-480) · [Адаптер LMX: astro.lm2:816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-816) · [erfa.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-481) · [Адаптер LMX: astro.lm2:816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-816)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0003c13aa1446c24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L908)

  **Форма вызова [`eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L908):**

  ```lm2
  astro\erfa\eraRv2m(input_w input_r)
  ```

  **Реализация C:** [rv2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-3)

  Источник: [erfa.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-482) · [Адаптер LMX: astro.lm2:902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-902) · [rv2m.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1aad26e2bf9fe3b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1083)

  VectorMatrix/BuildRotations

  **Форма вызова [`eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1083):**

  ```lm2
  astro\erfa\eraRx(input_phi input_r)
  ```

  **Реализация C:** [rx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=ru#line-3)

  Источник: [erfa.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-452) · [Адаптер LMX: astro.lm2:1076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1076) · [erfa.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-453) · [Адаптер LMX: astro.lm2:1076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1076)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffafccf0aa489ca5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L836)

  VectorMatrix/MatrixVectorProducts

  **Форма вызова [`eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L836):**

  ```lm2
  astro\erfa\eraRxp(input_r input_p input_rp)
  ```

  **Реализация C:** [rxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=ru#line-3)

  Источник: [erfa.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-474) · [Адаптер LMX: astro.lm2:828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-828) · [erfa.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-475) · [Адаптер LMX: astro.lm2:828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-828)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13a0b2a5781299af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L791)

  **Форма вызова [`eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L791):**

  ```lm2
  astro\erfa\eraRxpv(input_r input_pv input_rpv)
  ```

  **Реализация C:** [rxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-3)

  Источник: [erfa.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-476) · [Адаптер LMX: astro.lm2:785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-785) · [rxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4b1dfb196dac001).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L386)

  VectorMatrix/MatrixOps

  **Форма вызова [`eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L386):**

  ```lm2
  astro\erfa\eraRxr(input_a input_b input_atb)
  ```

  **Реализация C:** [rxr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=ru#line-3)

  Источник: [erfa.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-470) · [Адаптер LMX: astro.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-379) · [erfa.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-471) · [Адаптер LMX: astro.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9d724135dc16fb82).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1103)

  **Форма вызова [`eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1103):**

  ```lm2
  astro\erfa\eraRy(input_theta input_r)
  ```

  **Реализация C:** [ry.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-3)

  Источник: [erfa.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-454) · [Адаптер LMX: astro.lm2:1097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1097) · [ry.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2878fa4197ef9687).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1093)

  **Форма вызова [`eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1093):**

  ```lm2
  astro\erfa\eraRz(input_psi input_r)
  ```

  **Реализация C:** [rz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-3)

  Источник: [erfa.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-455) · [Адаптер LMX: astro.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1087) · [rz.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7af55ce6e6145a79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3193)

  **Форма вызова [`eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3193):**

  ```lm2
  astro\erfa\eraSetLeapSeconds(input_leapseconds input_count)
  ```

  **Реализация C:** [erfadatextra.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-49)

  Источник: [erfaextra.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-75) · [Адаптер LMX: astro.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3187) · [erfadatextra.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad160e1e554f91c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3203)

  * Возвращает соответствующую версию SOFA, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3203):**

  ```lm2
  astro\erfa\eraSofaVersion()
  ```

  **Реализация C:** [erfaversion.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-40)

  Источник: [erfaextra.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-57) · [Адаптер LMX: astro.lm2:3197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3197) · [erfaextra.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-62) · [Адаптер LMX: astro.lm2:3197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3197)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_829cb52971946b97).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1136)

  **Форма вызова [`eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1136):**

  ```lm2
  astro\erfa\eraSxp(input_s input_p input_sp)
  ```

  **Реализация C:** [sxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-3)

  Источник: [erfa.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-518) · [Адаптер LMX: astro.lm2:1129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1129) · [sxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3e7ffb75bee67400).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1028)

  **Форма вызова [`eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1028):**

  ```lm2
  astro\erfa\eraSxpv(input_s input_pv input_spv)
  ```

  **Реализация C:** [sxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-3)

  Источник: [erfa.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-519) · [Адаптер LMX: astro.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1021) · [sxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_013c165b836e2c08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2339)

  Астрономия/Гномоника

  **Форма вызова [`eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2339):**

  ```lm2
  astro\erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
  ```

  **Реализация C:** [tpors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-3)

  Источник: [erfa.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-430) · [Адаптер LMX: astro.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2321) · [erfa.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-431) · [Адаптер LMX: astro.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2321)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab7954310ea5d9d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1490)

  **Форма вызова [`eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1490):**

  ```lm2
  astro\erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
  ```

  **Реализация C:** [tporv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-3)

  Источник: [erfa.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-433) · [Адаптер LMX: astro.lm2:1480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1480) · [tporv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a55945cd2b0f7321).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2269)

  **Форма вызова [`eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2269):**

  ```lm2
  astro\erfa\eraTpsts(input_xi input_eta input_a0 input_b0 input_a input_b)
  ```

  **Реализация C:** [tpsts.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-3)

  Источник: [erfa.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-435) · [Адаптер LMX: astro.lm2:2259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2259) · [tpsts.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_199e0fdcff3ffb67).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1503)

  **Форма вызова [`eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1503):**

  ```lm2
  astro\erfa\eraTpstv(input_xi input_eta input_v0 input_v)
  ```

  **Реализация C:** [tpstv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-3)

  Источник: [erfa.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-437) · [Адаптер LMX: astro.lm2:1495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1495) · [tpstv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a3f84e6700c045c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2184)

  **Форма вызова [`eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2184):**

  ```lm2
  astro\erfa\eraTpxes(input_a input_b input_a0 input_b0 input_xi input_eta)
  ```

  **Реализация C:** [tpxes.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-3)

  Источник: [erfa.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-438) · [Адаптер LMX: astro.lm2:2171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2171) · [tpxes.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fccf0ba41cb92f11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L952)

  **Форма вызова [`eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L952):**

  ```lm2
  astro\erfa\eraTpxev(input_v input_v0 input_xi input_eta)
  ```

  **Реализация C:** [tpxev.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-3)

  Источник: [erfa.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-440) · [Адаптер LMX: astro.lm2:943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-943) · [tpxev.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2748d3262367a39b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L395)

  **Форма вызова [`eraTr`](../../docs/core_catalog/bindings/astro.lm2#L395):**

  ```lm2
  astro\erfa\eraTr(input_r input_rt)
  ```

  **Реализация C:** [tr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-3)

  Источник: [erfa.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-472) · [Адаптер LMX: astro.lm2:390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-390) · [tr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fe6e091c5096977d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L847)

  **Форма вызова [`eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L847):**

  ```lm2
  astro\erfa\eraTrxp(input_r input_p input_trp)
  ```

  **Реализация C:** [trxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-3)

  Источник: [erfa.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-477) · [Адаптер LMX: astro.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-840) · [trxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e40fc85faea00690).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L801)

  **Форма вызова [`eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L801):**

  ```lm2
  astro\erfa\eraTrxpv(input_r input_pv input_trpv)
  ```

  **Реализация C:** [trxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-3)

  Источник: [erfa.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-478) · [Адаптер LMX: astro.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-795) · [trxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_39e7252d42c6300e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3209)

  * Возвращает версию пакета, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3209):**

  ```lm2
  astro\erfa\eraVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  config.h определяет макросы информации о версии; он автоматически генерируется в процессе сборки autotools.
  без него макросы придется определять явно при вызове compiler.

  </details>

  **Реализация C:** [erfaversion.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-20)

  Источник: [erfaversion.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-9) · [erfaextra.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-29) · [Адаптер LMX: astro.lm2:3197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3197)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a3fc426a4cda2cba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3218)

  * Возвращает основную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3218):**

  ```lm2
  astro\erfa\eraVersionMajor()
  ```

  **Реализация C:** [erfaversion.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-25)

  Источник: [erfaextra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-36) · [Адаптер LMX: astro.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3212) · [erfaextra.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-41) · [Адаптер LMX: astro.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3212)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b4865be6302a62a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3224)

  * Возвращает микроверсию пакета * как определено в configure.ac * как integer

  **Форма вызова [`eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3224):**

  ```lm2
  astro\erfa\eraVersionMicro()
  ```

  **Реализация C:** [erfaversion.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-35)

  Источник: [erfaextra.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-50) · [Адаптер LMX: astro.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3212) · [erfaextra.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-55) · [Адаптер LMX: astro.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3212)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fdd537f651c29220).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3230)

  * Возвращает дополнительную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3230):**

  ```lm2
  astro\erfa\eraVersionMinor()
  ```

  **Реализация C:** [erfaversion.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-30)

  Источник: [erfaextra.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-43) · [Адаптер LMX: astro.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3212) · [erfaextra.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-48) · [Адаптер LMX: astro.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3212)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1912fd28910e6539).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L490)

  **Форма вызова [`eraZp`](../../docs/core_catalog/bindings/astro.lm2#L490):**

  ```lm2
  astro\erfa\eraZp(input_p)
  ```

  **Реализация C:** [zp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-3)

  Источник: [erfa.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-466) · [Адаптер LMX: astro.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-486) · [zp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4066e082bc59350a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L374)

  **Форма вызова [`eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L374):**

  ```lm2
  astro\erfa\eraZpv(input_pv)
  ```

  **Реализация C:** [zpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-3)

  Источник: [erfa.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-467) · [Адаптер LMX: astro.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-370) · [zpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5d0bd9d99c1e60d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L409)

  **Форма вызова [`eraZr`](../../docs/core_catalog/bindings/astro.lm2#L409):**

  ```lm2
  astro\erfa\eraZr(input_r)
  ```

  **Реализация C:** [zr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-3)

  Источник: [erfa.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-468) · [Адаптер LMX: astro.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399) · [zr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b944969d956b00fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

[Все группы операторов](../operators.ru.md)
