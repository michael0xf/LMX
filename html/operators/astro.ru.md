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

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3671)

  **Форма вызова [`eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3671):**

  ```lm2
  astro\erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
  ```

  **Реализация C:** [a2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-4)

  Источник: [erfa.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-444) · [Адаптер LMX: astro.lm2:3661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3661) · [a2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ea308b92df3baa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3739)

  Астрономия/Календари

  **Форма вызова [`eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3739):**

  ```lm2
  astro\erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
  ```

  **Реализация C:** [cal2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=ru#line-4)

  Источник: [erfa.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-50) · [Адаптер LMX: astro.lm2:3725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3725) · [erfa.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-51) · [Адаптер LMX: astro.lm2:3725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3725)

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
          double: base
          double: day
          double: fraction
          int: year
          int: month
          int: date
          Standard\assert(astro\eraCal2jd(2000 1 1 @base @day) = 0)
          Standard\assert(base + day = 2451544.5)
          Standard\assert(astro\eraJd2cal(base day @year @month @date @fraction) = 0)
          Standard\assert(year = 2000 && month = 1 && date = 1 && fraction = 0)
          Standard\puts("2000-01-01 00:00 = JD 2451544.5; calendar round trip passed")
          return: 0
  ```

  Сумма частей равна 2451544.5; обратное преобразование даёт 2000-01-01 и нулевую долю суток.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.lm3&lang=ru&ref=main#line-1)

- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L750)

  Астрономия/Временные шкалы

  **Форма вызова [`eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L750):**

  ```lm2
  astro\erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
  ```

  **Реализация C:** [d2dtf.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=ru#line-5)

  Источник: [erfa.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-390) · [Адаптер LMX: astro.lm2:730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-730) · [erfa.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-391) · [Адаптер LMX: astro.lm2:730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-730)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_84563a7958ef2fa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3685)

  **Форма вызова [`eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3685):**

  ```lm2
  astro\erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
  ```

  **Реализация C:** [d2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-4)

  Источник: [erfa.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-448) · [Адаптер LMX: astro.lm2:3675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3675) · [d2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cc8390b8546f6d6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3720)

  **Форма вызова [`eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3720):**

  ```lm2
  astro\erfa\eraDat(input_iy input_im input_id input_fd input_deltat)
  ```

  **Реализация C:** [dat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-4)

  Источник: [erfa.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-393) · [Адаптер LMX: astro.lm2:3707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3707) · [dat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=ru#line-51)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1672d6a71f0d69de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L152)

  **Форма вызова [`eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L152):**

  ```lm2
  astro\erfa\eraDtdb(input_date1 input_date2 input_ut input_elong input_u input_v)
  ```

  **Реализация C:** [dtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-4)

  Источник: [erfa.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-394) · [Адаптер LMX: astro.lm2:137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-137) · [dtdb.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_491474806ca8e7d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L776)

  **Форма вызова [`eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L776):**

  ```lm2
  astro\erfa\eraDtf2d(input_scale input_iy input_im input_id input_ihr input_imn input_sec input_d1 input_d2)
  ```

  **Реализация C:** [dtf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-5)

  Источник: [erfa.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-396) · [Адаптер LMX: astro.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-755) · [dtf2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14e353024bc3ffa7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L186)

  **Форма вызова [`eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L186):**

  ```lm2
  astro\erfa\eraEpb(input_dj1 input_dj2)
  ```

  <a id="worked-capi_cff463e139ba6d73"></a>
  **Пример на LMX · `eraEpb`**

  Передадим юлианскую дату эпохи J2000.0 двумя частями.

  ```lm2
  double: day := 2451545.0
  double: fraction := 0.0
  double: measured := astro\erfa\eraEpb(day fraction)
  ```

  Для другого времени того же дня достаточно изменить дробную часть даты.

  **Реализация C:** [epb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-4)

  Источник: [erfa.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-52) · [Адаптер LMX: astro.lm2:179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [epb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cff463e139ba6d73).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3566)

  **Форма вызова [`eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3566):**

  ```lm2
  astro\erfa\eraEpb2jd(input_epb input_djm0 input_djm)
  ```

  **Реализация C:** [epb2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-4)

  Источник: [erfa.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-53) · [Адаптер LMX: astro.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3558) · [epb2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1e81448e2b4dbbc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L192)

  **Форма вызова [`eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L192):**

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
          double: day := 2451545.0
          double: fraction := 0.0
          return: astro\erfa\eraEpj(day fraction)
  ```

  Результат 2000,0 соответствует эпохе J2000.0.

  **Реализация C:** [epj.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-4)

  Источник: [erfa.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-54) · [Адаптер LMX: astro.lm2:179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [epj.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2d019c8fcddcccef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3578)

  **Форма вызова [`eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3578):**

  ```lm2
  astro\erfa\eraEpj2jd(input_epj input_djm0 input_djm)
  ```

  **Реализация C:** [epj2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-4)

  Источник: [erfa.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-55) · [Адаптер LMX: astro.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3570) · [epj2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6020d808bfe2a7d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L3553)

  **Форма вызова [`eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L3553):**

  ```lm2
  astro\erfa\eraJd2cal(input_dj1 input_dj2 input_iy input_im input_id input_fd)
  ```

  **Реализация C:** [jd2cal.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-5)

  Источник: [erfa.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-56) · [Адаптер LMX: astro.lm2:3538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3538) · [jd2cal.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_306e36455a585a81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3641)

  **Форма вызова [`eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3641):**

  ```lm2
  astro\erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
  ```

  **Реализация C:** [jdcalf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-4)

  Источник: [erfa.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-58) · [Адаптер LMX: astro.lm2:3630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3630) · [jdcalf.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9ddad21dc7040360).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L3143)

  **Форма вызова [`eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L3143):**

  ```lm2
  astro\erfa\eraTaitt(input_tai1 input_tai2 input_tt1 input_tt2)
  ```

  **Реализация C:** [taitt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-4)

  Источник: [erfa.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-398) · [Адаптер LMX: astro.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3132) · [taitt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_720b0ecd03d398dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2874)

  **Форма вызова [`eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2874):**

  ```lm2
  astro\erfa\eraTaiut1(input_tai1 input_tai2 input_dta input_ut11 input_ut12)
  ```

  **Реализация C:** [taiut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-4)

  Источник: [erfa.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-399) · [Адаптер LMX: astro.lm2:2861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2861) · [taiut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_69e08451d8750d34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L3158)

  **Форма вызова [`eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L3158):**

  ```lm2
  astro\erfa\eraTaiutc(input_tai1 input_tai2 input_utc1 input_utc2)
  ```

  **Реализация C:** [taiutc.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-3)

  Источник: [erfa.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-401) · [Адаптер LMX: astro.lm2:3147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3147) · [taiutc.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da4fad6d481de084).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L3173)

  **Форма вызова [`eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L3173):**

  ```lm2
  astro\erfa\eraTcbtdb(input_tcb1 input_tcb2 input_tdb1 input_tdb2)
  ```

  **Реализация C:** [tcbtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-4)

  Источник: [erfa.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-402) · [Адаптер LMX: astro.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3162) · [tcbtdb.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2bf88bd9a8ffa433).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L3188)

  **Форма вызова [`eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L3188):**

  ```lm2
  astro\erfa\eraTcgtt(input_tcg1 input_tcg2 input_tt1 input_tt2)
  ```

  **Реализация C:** [tcgtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-4)

  Источник: [erfa.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-403) · [Адаптер LMX: astro.lm2:3177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3177) · [tcgtt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_100cca20ceb1c1db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L3203)

  **Форма вызова [`eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L3203):**

  ```lm2
  astro\erfa\eraTdbtcb(input_tdb1 input_tdb2 input_tcb1 input_tcb2)
  ```

  **Реализация C:** [tdbtcb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-4)

  Источник: [erfa.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-404) · [Адаптер LMX: astro.lm2:3192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3192) · [tdbtcb.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_77b21084c415350d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2891)

  **Форма вызова [`eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2891):**

  ```lm2
  astro\erfa\eraTdbtt(input_tdb1 input_tdb2 input_dtr input_tt1 input_tt2)
  ```

  **Реализация C:** [tdbtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-4)

  Источник: [erfa.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-405) · [Адаптер LMX: astro.lm2:2878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2878) · [tdbtt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9114d3b4d1f7bdd8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L623)

  **Форма вызова [`eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L623):**

  ```lm2
  astro\erfa\eraTf2a(input_s input_ihour input_imin input_sec input_rad)
  ```

  **Реализация C:** [tf2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-5)

  Источник: [erfa.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-449) · [Адаптер LMX: astro.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-610) · [tf2a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1466c81d2dad6cc5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L606)

  **Форма вызова [`eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L606):**

  ```lm2
  astro\erfa\eraTf2d(input_s input_ihour input_imin input_sec input_days)
  ```

  **Реализация C:** [tf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-5)

  Источник: [erfa.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-450) · [Адаптер LMX: astro.lm2:593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-593) · [tf2d.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6a25e7f41335fe72).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L3218)

  **Форма вызова [`eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L3218):**

  ```lm2
  astro\erfa\eraTttai(input_tt1 input_tt2 input_tai1 input_tai2)
  ```

  **Реализация C:** [tttai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-4)

  Источник: [erfa.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-407) · [Адаптер LMX: astro.lm2:3207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3207) · [tttai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4b2d637c0c9698ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L3233)

  **Форма вызова [`eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L3233):**

  ```lm2
  astro\erfa\eraTttcg(input_tt1 input_tt2 input_tcg1 input_tcg2)
  ```

  **Реализация C:** [tttcg.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-4)

  Источник: [erfa.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-408) · [Адаптер LMX: astro.lm2:3222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3222) · [tttcg.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1226554e9e2cfe1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2925)

  **Форма вызова [`eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2925):**

  ```lm2
  astro\erfa\eraTttdb(input_tt1 input_tt2 input_dtr input_tdb1 input_tdb2)
  ```

  **Реализация C:** [tttdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-4)

  Источник: [erfa.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-409) · [Адаптер LMX: astro.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2912) · [tttdb.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1cb9cb9f27cba9bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2908)

  **Форма вызова [`eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2908):**

  ```lm2
  astro\erfa\eraTtut1(input_tt1 input_tt2 input_dt input_ut11 input_ut12)
  ```

  **Реализация C:** [ttut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-4)

  Источник: [erfa.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-411) · [Адаптер LMX: astro.lm2:2895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2895) · [ttut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0544b8941b15bf93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2959)

  **Форма вызова [`eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2959):**

  ```lm2
  astro\erfa\eraUt1tai(input_ut11 input_ut12 input_dta input_tai1 input_tai2)
  ```

  **Реализация C:** [ut1tai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-4)

  Источник: [erfa.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-413) · [Адаптер LMX: astro.lm2:2946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2946) · [ut1tai.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f9f4c81d988afe20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2942)

  **Форма вызова [`eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2942):**

  ```lm2
  astro\erfa\eraUt1tt(input_ut11 input_ut12 input_dt input_tt1 input_tt2)
  ```

  **Реализация C:** [ut1tt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-4)

  Источник: [erfa.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-415) · [Адаптер LMX: astro.lm2:2929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2929) · [ut1tt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d352980bb2e0c9e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2976)

  **Форма вызова [`eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2976):**

  ```lm2
  astro\erfa\eraUt1utc(input_ut11 input_ut12 input_dut1 input_utc1 input_utc2)
  ```

  **Реализация C:** [ut1utc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-4)

  Источник: [erfa.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-417) · [Адаптер LMX: astro.lm2:2963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2963) · [ut1utc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f3b8a0f419dad119).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L3248)

  **Форма вызова [`eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L3248):**

  ```lm2
  astro\erfa\eraUtctai(input_utc1 input_utc2 input_tai1 input_tai2)
  ```

  **Реализация C:** [utctai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-4)

  Источник: [erfa.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-419) · [Адаптер LMX: astro.lm2:3237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3237) · [utctai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_43b09af049d9ef69).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2993)

  **Форма вызова [`eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2993):**

  ```lm2
  astro\erfa\eraUtcut1(input_utc1 input_utc2 input_dut1 input_ut11 input_ut12)
  ```

  **Реализация C:** [utcut1.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-3)

  Источник: [erfa.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-420) · [Адаптер LMX: astro.lm2:2980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2980) · [utcut1.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=ru#line-15)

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

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3657)

  VectorMatrix/AngleOps

  **Форма вызова [`eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3657):**

  ```lm2
  astro\erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
  ```

  **Реализация C:** [a2af.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=ru#line-4)

  Источник: [erfa.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-442) · [Адаптер LMX: astro.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3646) · [erfa.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-443) · [Адаптер LMX: astro.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3646)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bde448c0023b3706).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2793)

  Astronomy/HorizonEquatorial

  **Форма вызова [`eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2793):**

  ```lm2
  astro\erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
  ```

  **Реализация C:** [ae2hd.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=ru#line-3)

  Источник: [erfa.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-423) · [Адаптер LMX: astro.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2780) · [erfa.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-424) · [Адаптер LMX: astro.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2780)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f1f961242d064650).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L589)

  **Форма вызова [`eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L589):**

  ```lm2
  astro\erfa\eraAf2a(input_s input_ideg input_iamin input_asec input_rad)
  ```

  **Реализация C:** [af2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-5)

  Источник: [erfa.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-445) · [Адаптер LMX: astro.lm2:576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-576) · [af2a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=ru#line-17)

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
  double: observed := astro\erfa\eraAnpm(a)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [anpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-4)

  Источник: [erfa.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-447) · [Адаптер LMX: astro.lm2:7](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-7) · [anpm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f8c98d4361137977).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L277)

  **Форма вызова [`eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L277):**

  ```lm2
  astro\erfa\eraFapa03(input_t)
  ```

  **Реализация C:** [fapa03.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-3)

  Источник: [erfa.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-189) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fapa03.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_655d1eda1c937779).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2841)

  **Форма вызова [`eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2841):**

  ```lm2
  astro\erfa\eraHd2ae(input_ha input_dec input_phi input_az input_el)
  ```

  **Реализация C:** [hd2ae.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-4)

  Источник: [erfa.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-426) · [Адаптер LMX: astro.lm2:2829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2829) · [hd2ae.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c1d9a23f88e92484).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L217)

  **Форма вызова [`eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L217):**

  ```lm2
  astro\erfa\eraHd2pa(input_ha input_dec input_phi)
  ```

  **Реализация C:** [hd2pa.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-3)

  Источник: [erfa.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-428) · [Адаптер LMX: astro.lm2:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-208) · [hd2pa.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ce86a33a043a00e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L500)

  VectorMatrix/SeparationAndAngle

  **Форма вызова [`eraPap`](../../docs/core_catalog/bindings/astro.lm2#L500):**

  ```lm2
  astro\erfa\eraPap(input_a input_b)
  ```

  **Реализация C:** [pap.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=ru#line-3)

  Источник: [erfa.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-484) · [Адаптер LMX: astro.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [erfa.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-485) · [Адаптер LMX: astro.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a0caf67b36370b1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L32)

  **Форма вызова [`eraPas`](../../docs/core_catalog/bindings/astro.lm2#L32):**

  ```lm2
  astro\erfa\eraPas(input_al input_ap input_bl input_bp)
  ```

  **Реализация C:** [pas.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-3)

  Источник: [erfa.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-486) · [Адаптер LMX: astro.lm2:21](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-21) · [pas.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_55eb6951dec08043).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2647)

  **Форма вызова [`eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2647):**

  ```lm2
  astro\erfa\eraRefco(input_phpa input_tc input_rh input_wl input_refa input_refb)
  ```

  **Реализация C:** [refco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-4)

  Источник: [erfa.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-169) · [Адаптер LMX: astro.lm2:2633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2633) · [refco.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b00c1b2a57321d9b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L513)

  **Форма вызова [`eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L513):**

  ```lm2
  astro\erfa\eraSepp(input_a input_b)
  ```

  **Реализация C:** [sepp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-3)

  Источник: [erfa.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-487) · [Адаптер LMX: astro.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [sepp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_790e032e5187fc2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L40)

  **Форма вызова [`eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L40):**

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

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1410)

  **Форма вызова [`eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1410):**

  ```lm2
  astro\erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
  ```

  **Реализация C:** [apcg.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-3)

  Источник: [erfa.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-63) · [Адаптер LMX: astro.lm2:1398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1398) · [apcg.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9641288de014e81e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L3429)

  **Форма вызова [`eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L3429):**

  ```lm2
  astro\erfa\eraApcg13(input_date1 input_date2 input_astrom)
  ```

  **Реализация C:** [apcg13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-3)

  Источник: [erfa.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-66) · [Адаптер LMX: astro.lm2:3421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3421) · [apcg13.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c18a7e65781cbb04).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1393)

  **Форма вызова [`eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1393):**

  ```lm2
  astro\erfa\eraApci(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_astrom)
  ```

  **Реализация C:** [apci.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-3)

  Источник: [erfa.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-67) · [Адаптер LMX: astro.lm2:1375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1375) · [apci.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b1ce12b61a28f528).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L3477)

  **Форма вызова [`eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L3477):**

  ```lm2
  astro\erfa\eraApci13(input_date1 input_date2 input_astrom input_eo)
  ```

  **Реализация C:** [apci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-3)

  Источник: [erfa.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-71) · [Адаптер LMX: astro.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3467) · [apci13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f752eef5efb3ff57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1370)

  **Форма вызова [`eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1370):**

  ```lm2
  astro\erfa\eraApco(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_theta input_elong input_phi input_hm input_xp input_yp input_sp input_refa input_refb input_astrom)
  ```

  **Реализация C:** [apco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-4)

  Источник: [erfa.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-73) · [Адаптер LMX: astro.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1334) · [apco.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2cabe8723cb5562f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L2130)

  **Форма вызова [`eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L2130):**

  ```lm2
  astro\erfa\eraApco13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom input_eo)
  ```

  **Реализация C:** [apco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-4)

  Источник: [erfa.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-80) · [Адаптер LMX: astro.lm2:2099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2099) · [apco13.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6392f7b04d673f98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1298)

  **Форма вызова [`eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1298):**

  ```lm2
  astro\erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
  ```

  **Реализация C:** [apcs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-4)

  Источник: [erfa.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-84) · [Адаптер LMX: astro.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1284) · [apcs.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_11f913ec19c559ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1425)

  **Форма вызова [`eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1425):**

  ```lm2
  astro\erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
  ```

  **Реализация C:** [apcs13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-3)

  Источник: [erfa.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-87) · [Адаптер LMX: astro.lm2:1415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1415) · [apcs13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b997d9b7d2b39929).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L2247)

  **Форма вызова [`eraApio`](../../docs/core_catalog/bindings/astro.lm2#L2247):**

  ```lm2
  astro\erfa\eraApio(input_sp input_theta input_elong input_phi input_hm input_xp input_yp input_refa input_refb input_astrom)
  ```

  **Реализация C:** [apio.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-4)

  Источник: [erfa.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-91) · [Адаптер LMX: astro.lm2:2225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2225) · [apio.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1b652591afe78167).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L2220)

  **Форма вызова [`eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L2220):**

  ```lm2
  astro\erfa\eraApio13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom)
  ```

  **Реализация C:** [apio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-4)

  Источник: [erfa.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-95) · [Адаптер LMX: astro.lm2:2191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2191) · [apio13.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7d16dc7a278e65c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L2276)

  **Форма вызова [`eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L2276):**

  ```lm2
  astro\erfa\eraAtci13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ri input_di input_eo)
  ```

  **Реализация C:** [atci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-3)

  Источник: [erfa.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-106) · [Адаптер LMX: astro.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2252) · [atci13.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9b9506036c1f2dc4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2511)

  **Форма вызова [`eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2511):**

  ```lm2
  astro\erfa\eraAtciq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ri input_di)
  ```

  **Реализация C:** [atciq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-3)

  Источник: [erfa.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-110) · [Адаптер LMX: astro.lm2:2491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2491) · [atciq.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6de117ee0c709430).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2462)

  **Форма вызова [`eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2462):**

  ```lm2
  astro\erfa\eraAtciqn(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_n input_b input_ri input_di)
  ```

  **Реализация C:** [atciqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-3)

  Источник: [erfa.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-113) · [Адаптер LMX: astro.lm2:2438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2438) · [atciqn.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e79a904e5f5a16e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L3494)

  **Форма вызова [`eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L3494):**

  ```lm2
  astro\erfa\eraAtciqz(input_rc input_dc input_astrom input_ri input_di)
  ```

  **Реализация C:** [atciqz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-3)

  Источник: [erfa.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-116) · [Адаптер LMX: astro.lm2:3482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3482) · [atciqz.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e2f7313009c21a01).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L2186)

  **Форма вызова [`eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L2186):**

  ```lm2
  astro\erfa\eraAtco13(input_rc input_dc input_pr input_pd input_px input_rv input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob input_eo)
  ```

  **Реализация C:** [atco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-4)

  Источник: [erfa.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-118) · [Адаптер LMX: astro.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2135) · [atco13.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff2ea1a979a80e1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2724)

  **Форма вызова [`eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2724):**

  ```lm2
  astro\erfa\eraAtic13(input_ri input_di input_date1 input_date2 input_rc input_dc input_eo)
  ```

  **Реализация C:** [atic13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-3)

  Источник: [erfa.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-125) · [Адаптер LMX: astro.lm2:2708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2708) · [atic13.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3697f0fcb511338c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L3510)

  **Форма вызова [`eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L3510):**

  ```lm2
  astro\erfa\eraAticq(input_ri input_di input_astrom input_rc input_dc)
  ```

  **Реализация C:** [aticq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-3)

  Источник: [erfa.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-128) · [Адаптер LMX: astro.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3498) · [aticq.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7e1fa7c37acdbbbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L3462)

  **Форма вызова [`eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L3462):**

  ```lm2
  astro\erfa\eraAticqn(input_ri input_di input_astrom input_n input_b input_rc input_dc)
  ```

  **Реализация C:** [aticqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-3)

  Источник: [erfa.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-130) · [Адаптер LMX: astro.lm2:3446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3446) · [aticqn.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_677019739754799e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L2094)

  **Форма вызова [`eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L2094):**

  ```lm2
  astro\erfa\eraAtio13(input_ri input_di input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob)
  ```

  **Реализация C:** [atio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-4)

  Источник: [erfa.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-132) · [Адаптер LMX: astro.lm2:2053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2053) · [atio13.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=ru#line-34)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eca2081316433be3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L3533)

  **Форма вызова [`eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L3533):**

  ```lm2
  astro\erfa\eraAtioq(input_ri input_di input_astrom input_aob input_zob input_hob input_dob input_rob)
  ```

  **Реализация C:** [atioq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-3)

  Источник: [erfa.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-138) · [Адаптер LMX: astro.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3515) · [atioq.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=ru#line-40)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3f2da91d5d49571).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L706)

  **Форма вызова [`eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L706):**

  ```lm2
  astro\erfa\eraAtoi13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_ri input_di)
  ```

  **Реализация C:** [atoi13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-4)

  Источник: [erfa.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-146) · [Адаптер LMX: astro.lm2:669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-669) · [atoi13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4bc39aa12870d107).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L725)

  **Форма вызова [`eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L725):**

  ```lm2
  astro\erfa\eraAtoiq(input_type input_ob1 input_ob2 input_astrom input_ri input_di)
  ```

  **Реализация C:** [atoiq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-3)

  Источник: [erfa.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-151) · [Адаптер LMX: astro.lm2:711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-711) · [atoiq.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d852a2cf08b186c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1476)

  **Форма вызова [`eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1476):**

  ```lm2
  astro\erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-3)

  Источник: [erfa.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-201) · [Адаптер LMX: astro.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1468) · [c2i00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0d6bcb59a4b60397).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1483)

  **Форма вызова [`eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1483):**

  ```lm2
  astro\erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-3)

  Источник: [erfa.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-202) · [Адаптер LMX: astro.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1468) · [c2i00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b926a4079219f0dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1490)

  **Форма вызова [`eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1490):**

  ```lm2
  astro\erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
  ```

  **Реализация C:** [c2i06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-3)

  Источник: [erfa.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-203) · [Адаптер LMX: astro.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1468) · [c2i06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a604c98d74210608).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1586)

  **Форма вызова [`eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1586):**

  ```lm2
  astro\erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
  ```

  **Реализация C:** [c2ibpn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-3)

  Источник: [erfa.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-204) · [Адаптер LMX: astro.lm2:1576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1576) · [c2ibpn.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eefcf8047ca96e1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1753)

  **Форма вызова [`eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1753):**

  ```lm2
  astro\erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
  ```

  **Реализация C:** [c2ixy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-3)

  Источник: [erfa.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-206) · [Адаптер LMX: astro.lm2:1741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1741) · [c2ixy.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bd77b5e2a75decb6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1707)

  **Форма вызова [`eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1707):**

  ```lm2
  astro\erfa\eraC2ixys(input_x input_y input_s input_rc2i)
  ```

  **Реализация C:** [c2ixys.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-3)

  Источник: [erfa.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-208) · [Адаптер LMX: astro.lm2:1697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1697) · [c2ixys.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3985e7f0805b1e70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L1096)

  VectorMatrix/SphericalCartesian

  **Форма вызова [`eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L1096):**

  ```lm2
  astro\erfa\eraC2s(input_p input_theta input_phi)
  ```

  **Реализация C:** [c2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=ru#line-3)

  Источник: [erfa.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-490) · [Адаптер LMX: astro.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1087) · [erfa.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-491) · [Адаптер LMX: astro.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1087)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e197142b743eb051).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1869)

  **Форма вызова [`eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1869):**

  ```lm2
  astro\erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-3)

  Источник: [erfa.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-209) · [Адаптер LMX: astro.lm2:1853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1853) · [c2t00a.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d026b92b33e5e607).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1880)

  **Форма вызова [`eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1880):**

  ```lm2
  astro\erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-3)

  Источник: [erfa.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-211) · [Адаптер LMX: astro.lm2:1853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1853) · [c2t00b.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80cce4532c2f5aa0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1891)

  **Форма вызова [`eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1891):**

  ```lm2
  astro\erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2t06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-3)

  Источник: [erfa.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-213) · [Адаптер LMX: astro.lm2:1853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1853) · [c2t06a.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_322d0f7f73d34ac8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L970)

  **Форма вызова [`eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L970):**

  ```lm2
  astro\erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
  ```

  **Реализация C:** [c2tcio.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-3)

  Источник: [erfa.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-215) · [Адаптер LMX: astro.lm2:960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-960) · [c2tcio.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20856b3514f7a915).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L956)

  **Форма вызова [`eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L956):**

  ```lm2
  astro\erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
  ```

  **Реализация C:** [c2teqx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-3)

  Источник: [erfa.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-217) · [Адаптер LMX: astro.lm2:946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-946) · [c2teqx.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffbb72c297b40898).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1964)

  **Форма вызова [`eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1964):**

  ```lm2
  astro\erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2tpe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-3)

  Источник: [erfa.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-219) · [Адаптер LMX: astro.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1944) · [c2tpe.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8e722688b787874).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1988)

  **Форма вызова [`eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1988):**

  ```lm2
  astro\erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
  ```

  **Реализация C:** [c2txy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-3)

  Источник: [erfa.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-222) · [Адаптер LMX: astro.lm2:1968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1968) · [c2txy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aaa8b17238543440).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3754)

  Astronomy/GeodeticGeocentric

  **Форма вызова [`eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3754):**

  ```lm2
  astro\erfa\eraEform(input_n input_a input_f)
  ```

  **Реализация C:** [eform.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=ru#line-4)

  Источник: [erfa.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-379) · [Адаптер LMX: astro.lm2:3744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3744) · [erfa.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-380) · [Адаптер LMX: astro.lm2:3744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3744)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c754ba51202fdf5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2339)

  Astronomy/StarCatalogs

  **Форма вызова [`eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2339):**

  ```lm2
  astro\erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
  ```

  **Реализация C:** [fk425.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=ru#line-4)

  Источник: [erfa.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-328) · [Адаптер LMX: astro.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2308) · [erfa.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-329) · [Адаптер LMX: astro.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2308)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80a86ba93eaa0b89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2857)

  **Форма вызова [`eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2857):**

  ```lm2
  astro\erfa\eraFk45z(input_r1950 input_d1950 input_bepoch input_r2000 input_d2000)
  ```

  **Реализация C:** [fk45z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-4)

  Источник: [erfa.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-335) · [Адаптер LMX: astro.lm2:2845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2845) · [fk45z.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b68a9880a1b134c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2373)

  **Форма вызова [`eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2373):**

  ```lm2
  astro\erfa\eraFk524(input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000 input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950)
  ```

  **Реализация C:** [fk524.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-4)

  Источник: [erfa.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-337) · [Адаптер LMX: astro.lm2:2343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2343) · [fk524.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cdacf2dd329e4716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2403)

  **Форма вызова [`eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2403):**

  ```lm2
  astro\erfa\eraFk52h(input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5 input_rh input_dh input_drh input_ddh input_pxh input_rvh)
  ```

  **Реализация C:** [fk52h.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-3)

  Источник: [erfa.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-343) · [Адаптер LMX: astro.lm2:2377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2377) · [fk52h.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aedb50d0e2d979ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L3016)

  **Форма вызова [`eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L3016):**

  ```lm2
  astro\erfa\eraFk54z(input_r2000 input_d2000 input_bepoch input_r1950 input_d1950 input_dr1950 input_dd1950)
  ```

  **Реализация C:** [fk54z.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-3)

  Источник: [erfa.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-347) · [Адаптер LMX: astro.lm2:2998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2998) · [fk54z.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61666c86b501ed2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L904)

  **Форма вызова [`eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L904):**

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

  Источник: [erfa.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-350) · [Адаптер LMX: astro.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-898) · [fk5hip.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e7131031ffefe61).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2665)

  **Форма вызова [`eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2665):**

  ```lm2
  astro\erfa\eraFk5hz(input_r5 input_d5 input_date1 input_date2 input_rh input_dh)
  ```

  **Реализация C:** [fk5hz.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-4)

  Источник: [erfa.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-351) · [Адаптер LMX: astro.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2651) · [fk5hz.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9e7dcf4d5f6e6ec4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L3114)

  Astronomy/GalacticCoordinates

  **Форма вызова [`eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L3114):**

  ```lm2
  astro\erfa\eraG2icrs(input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [g2icrs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=ru#line-4)

  Источник: [erfa.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-375) · [Адаптер LMX: astro.lm2:3103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3103) · [erfa.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-376) · [Адаптер LMX: astro.lm2:3103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3103)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a89ac616fdf1860).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3607)

  **Форма вызова [`eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3607):**

  ```lm2
  astro\erfa\eraGc2gd(input_n input_xyz input_elong input_phi input_height)
  ```

  **Реализация C:** [gc2gd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-4)

  Источник: [erfa.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-381) · [Адаптер LMX: astro.lm2:3594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3594) · [gc2gd.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9319bd88f71867a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1678)

  **Форма вызова [`eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1678):**

  ```lm2
  astro\erfa\eraGc2gde(input_a input_f input_xyz input_elong input_phi input_height)
  ```

  **Реализация C:** [gc2gde.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-4)

  Источник: [erfa.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-383) · [Адаптер LMX: astro.lm2:1663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1663) · [gc2gde.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38e80c6131081f35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3625)

  **Форма вызова [`eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3625):**

  ```lm2
  astro\erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
  ```

  **Реализация C:** [gd2gc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-4)

  Источник: [erfa.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-385) · [Адаптер LMX: astro.lm2:3612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3612) · [gd2gc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_001e11d2b327849b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1806)

  **Форма вызова [`eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1806):**

  ```lm2
  astro\erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
  ```

  **Реализация C:** [gd2gce.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-4)

  Источник: [erfa.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-387) · [Адаптер LMX: astro.lm2:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1791) · [gd2gce.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a269af365036b05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2433)

  **Форма вызова [`eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2433):**

  ```lm2
  astro\erfa\eraH2fk5(input_rh input_dh input_drh input_ddh input_pxh input_rvh input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5)
  ```

  **Реализация C:** [h2fk5.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-3)

  Источник: [erfa.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-353) · [Адаптер LMX: astro.lm2:2407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2407) · [h2fk5.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c42ee8ccb204c2c7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2747)

  **Форма вызова [`eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2747):**

  ```lm2
  astro\erfa\eraHfk5z(input_rh input_dh input_date1 input_date2 input_r5 input_d5 input_dr5 input_dd5)
  ```

  **Реализация C:** [hfk5z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-4)

  Источник: [erfa.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-357) · [Адаптер LMX: astro.lm2:2729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2729) · [hfk5z.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9cf81620e119b33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L3128)

  **Форма вызова [`eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L3128):**

  ```lm2
  astro\erfa\eraIcrs2g(input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [icrs2g.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-3)

  Источник: [erfa.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-377) · [Адаптер LMX: astro.lm2:3118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3118) · [icrs2g.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d0f1c8dab6ba3b1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1625)

  **Форма вызова [`eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1625):**

  ```lm2
  astro\erfa\eraS2c(input_theta input_phi input_c)
  ```

  **Реализация C:** [s2c.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-3)

  Источник: [erfa.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-496) · [Адаптер LMX: astro.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1617) · [s2c.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_00e949a4d10d7562).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1736)

  **Форма вызова [`eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1736):**

  ```lm2
  astro\erfa\eraS2p(input_theta input_phi input_r input_p)
  ```

  **Реализация C:** [s2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-3)

  Источник: [erfa.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-497) · [Адаптер LMX: astro.lm2:1726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1726) · [s2p.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3c83e5d66dd6caa0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1848)

  **Форма вызова [`eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1848):**

  ```lm2
  astro\erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
  ```

  **Реализация C:** [s2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-3)

  Источник: [erfa.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-498) · [Адаптер LMX: astro.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1832) · [s2pv.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b60d234589f2793a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1329)

  **Форма вызова [`eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1329):**

  ```lm2
  astro\erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
  ```

  **Реализация C:** [s2xpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-3)

  Источник: [erfa.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-517) · [Адаптер LMX: astro.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1319) · [s2xpv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=ru#line-14)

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

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1603)

  **Форма вызова [`eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1603):**

  ```lm2
  astro\erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **Реализация C:** [bp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-4)

  Источник: [erfa.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-196) · [Адаптер LMX: astro.lm2:1591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1591) · [bp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0f1392ca24809929).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1612)

  **Форма вызова [`eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1612):**

  ```lm2
  astro\erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **Реализация C:** [bp06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-4)

  Источник: [erfa.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-198) · [Адаптер LMX: astro.lm2:1591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1591) · [bp06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cae8a0298ff8d917).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L983)

  **Форма вызова [`eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L983):**

  ```lm2
  astro\erfa\eraBpn2xy(input_rbpn input_x input_y)
  ```

  **Реализация C:** [bpn2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-3)

  Источник: [erfa.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-200) · [Адаптер LMX: astro.lm2:975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-975) · [bpn2xy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e6cd1feb1ba521aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L133)

  Астрономия/RotationAndTime

  **Форма вызова [`eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L133):**

  ```lm2
  astro\erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
  ```

  **Реализация C:** [ee00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=ru#line-3)

  Источник: [erfa.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-303) · [Адаптер LMX: astro.lm2:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-121) · [erfa.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-304) · [Адаптер LMX: astro.lm2:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22796729158b9a98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L51)

  **Форма вызова [`eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L51):**

  ```lm2
  astro\erfa\eraEe00a(input_date1 input_date2)
  ```

  **Реализация C:** [ee00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-3)

  Источник: [erfa.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-305) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [ee00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7b97cc4d4fbe88d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L57)

  **Форма вызова [`eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L57):**

  ```lm2
  astro\erfa\eraEe00b(input_date1 input_date2)
  ```

  **Реализация C:** [ee00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-3)

  Источник: [erfa.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-306) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [ee00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_15fdbada9272dd7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L63)

  **Форма вызова [`eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L63):**

  ```lm2
  astro\erfa\eraEe06a(input_date1 input_date2)
  ```

  **Реализация C:** [ee06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-3)

  Источник: [erfa.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-307) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [ee06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_886720143bbb84d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L69)

  **Форма вызова [`eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L69):**

  ```lm2
  astro\erfa\eraEect00(input_date1 input_date2)
  ```

  **Реализация C:** [eect00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-4)

  Источник: [erfa.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-308) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [eect00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_168114aa60da3dfd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L75)

  **Форма вызова [`eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L75):**

  ```lm2
  astro\erfa\eraEo06a(input_date1 input_date2)
  ```

  **Реализация C:** [eo06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-3)

  Источник: [erfa.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-225) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [eo06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5bb57e8fb25c33c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L868)

  **Форма вызова [`eraEors`](../../docs/core_catalog/bindings/astro.lm2#L868):**

  ```lm2
  astro\erfa\eraEors(input_rnpb input_s)
  ```

  **Реализация C:** [eors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-3)

  Источник: [erfa.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-226) · [Адаптер LMX: astro.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-861) · [eors.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c424759edced09b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L198)

  **Форма вызова [`eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L198):**

  ```lm2
  astro\erfa\eraEra00(input_dj1 input_dj2)
  ```

  **Реализация C:** [era00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-4)

  Источник: [erfa.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-310) · [Адаптер LMX: astro.lm2:179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [era00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0dc6ed437c19e835).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L324)

  **Форма вызова [`eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L324):**

  ```lm2
  astro\erfa\eraGmst00(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gmst00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-4)

  Источник: [erfa.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-311) · [Адаптер LMX: astro.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gmst00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_935565e21b67b9de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L332)

  **Форма вызова [`eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L332):**

  ```lm2
  astro\erfa\eraGmst06(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gmst06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-4)

  Источник: [erfa.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-312) · [Адаптер LMX: astro.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gmst06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53e5e20ffcb5d3f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L204)

  **Форма вызова [`eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L204):**

  ```lm2
  astro\erfa\eraGmst82(input_dj1 input_dj2)
  ```

  **Реализация C:** [gmst82.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-4)

  Источник: [erfa.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-313) · [Адаптер LMX: astro.lm2:179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-179) · [gmst82.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eda3c471c61a9754).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L340)

  **Форма вызова [`eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L340):**

  ```lm2
  astro\erfa\eraGst00a(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gst00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-3)

  Источник: [erfa.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-314) · [Адаптер LMX: astro.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gst00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20d4792532a4304b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L303)

  **Форма вызова [`eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L303):**

  ```lm2
  astro\erfa\eraGst00b(input_uta input_utb)
  ```

  **Реализация C:** [gst00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-3)

  Источник: [erfa.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-315) · [Адаптер LMX: astro.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-296) · [gst00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_36a43bea025a80f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1786)

  **Форма вызова [`eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1786):**

  ```lm2
  astro\erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
  ```

  **Реализация C:** [gst06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-3)

  Источник: [erfa.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-316) · [Адаптер LMX: astro.lm2:1773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1773) · [gst06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8489185266070a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L348)

  **Форма вызова [`eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L348):**

  ```lm2
  astro\erfa\eraGst06a(input_uta input_utb input_tta input_ttb)
  ```

  **Реализация C:** [gst06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-3)

  Источник: [erfa.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-318) · [Адаптер LMX: astro.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-313) · [gst06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7ff690c64216005a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L309)

  **Форма вызова [`eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L309):**

  ```lm2
  astro\erfa\eraGst94(input_uta input_utb)
  ```

  **Реализация C:** [gst94.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-3)

  Источник: [erfa.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-319) · [Адаптер LMX: astro.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-296) · [gst94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a1706a175bf5c7d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L3047)

  **Форма вызова [`eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L3047):**

  ```lm2
  astro\erfa\eraNut00a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut00a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-4)

  Источник: [erfa.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-239) · [Адаптер LMX: astro.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_65927e5a5251823d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L3055)

  **Форма вызова [`eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L3055):**

  ```lm2
  astro\erfa\eraNut00b(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut00b.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-4)

  Источник: [erfa.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-240) · [Адаптер LMX: astro.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_44ac6eb22c3f483c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L3063)

  **Форма вызова [`eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L3063):**

  ```lm2
  astro\erfa\eraNut06a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut06a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-4)

  Источник: [erfa.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-241) · [Адаптер LMX: astro.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_993933c37341d545).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L3071)

  **Форма вызова [`eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L3071):**

  ```lm2
  astro\erfa\eraNut80(input_date1 input_date2 input_dpsi input_deps)
  ```

  **Реализация C:** [nut80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-4)

  Источник: [erfa.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-242) · [Адаптер LMX: astro.lm2:3037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3037) · [nut80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2c18d5b542494ebb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1535)

  **Форма вызова [`eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1535):**

  ```lm2
  astro\erfa\eraNutm80(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [nutm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-3)

  Источник: [erfa.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-243) · [Адаптер LMX: astro.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [nutm80.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bcd9d64dcb182e0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L87)

  **Форма вызова [`eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L87):**

  ```lm2
  astro\erfa\eraObl06(input_date1 input_date2)
  ```

  **Реализация C:** [obl06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-4)

  Источник: [erfa.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-244) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [obl06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cf96cef6d16df9e8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L93)

  **Форма вызова [`eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L93):**

  ```lm2
  astro\erfa\eraObl80(input_date1 input_date2)
  ```

  **Реализация C:** [obl80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-4)

  Источник: [erfa.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-245) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [obl80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d5faa0c84fc2ba63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L1082)

  **Форма вызова [`eraPn`](../../docs/core_catalog/bindings/astro.lm2#L1082):**

  ```lm2
  astro\erfa\eraPn(input_p input_r input_u)
  ```

  **Реализация C:** [pn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-3)

  Источник: [erfa.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-506) · [Адаптер LMX: astro.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1074) · [pn.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_58a213635e1f3c33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2538)

  **Форма вызова [`eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2538):**

  ```lm2
  astro\erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-3)

  Источник: [erfa.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-259) · [Адаптер LMX: astro.lm2:2516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2516) · [pn00.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_31173781bb289bc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L3326)

  **Форма вызова [`eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L3326):**

  ```lm2
  astro\erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-3)

  Источник: [erfa.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-263) · [Адаптер LMX: astro.lm2:3304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3304) · [pn00a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_dd5b54774aeb471d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L3340)

  **Форма вызова [`eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L3340):**

  ```lm2
  astro\erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-3)

  Источник: [erfa.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-267) · [Адаптер LMX: astro.lm2:3304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3304) · [pn00b.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bbfb71eb1e1cf729).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2552)

  **Форма вызова [`eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2552):**

  ```lm2
  astro\erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-4)

  Источник: [erfa.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-271) · [Адаптер LMX: astro.lm2:2516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2516) · [pn06.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2b0c4287886e31d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L3354)

  **Форма вызова [`eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L3354):**

  ```lm2
  astro\erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **Реализация C:** [pn06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-3)

  Источник: [erfa.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-275) · [Адаптер LMX: astro.lm2:3304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3304) · [pn06a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f31af7d836933260).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1457)

  **Форма вызова [`eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1457):**

  ```lm2
  astro\erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
  ```

  **Реализация C:** [pnm00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-3)

  Источник: [erfa.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-279) · [Адаптер LMX: astro.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1449) · [pnm00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3a564a5b0ac52a3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1464)

  **Форма вызова [`eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1464):**

  ```lm2
  astro\erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
  ```

  **Реализация C:** [pnm00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-3)

  Источник: [erfa.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-280) · [Адаптер LMX: astro.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1449) · [pnm00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3b1c88c57b0326e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1571)

  **Форма вызова [`eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1571):**

  ```lm2
  astro\erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
  ```

  **Реализация C:** [pnm06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-3)

  Источник: [erfa.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-281) · [Адаптер LMX: astro.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1563) · [pnm06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_467676fb91f33166).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1559)

  **Форма вызова [`eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1559):**

  ```lm2
  astro\erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
  ```

  **Реализация C:** [pnm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-3)

  Источник: [erfa.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-282) · [Адаптер LMX: astro.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1551) · [pnm80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bb18df9a705af6c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1721)

  **Форма вызова [`eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1721):**

  ```lm2
  astro\erfa\eraPom00(input_xp input_yp input_sp input_rpom)
  ```

  **Реализация C:** [pom00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-3)

  Источник: [erfa.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-283) · [Адаптер LMX: astro.lm2:1711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1711) · [pom00.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_630ad5a4c70b413d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2704)

  **Форма вызова [`eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2704):**

  ```lm2
  astro\erfa\eraPrec76(input_date01 input_date02 input_date11 input_date12 input_zeta input_z input_theta)
  ```

  **Реализация C:** [prec76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-4)

  Источник: [erfa.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-286) · [Адаптер LMX: astro.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2688) · [prec76.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53ae70c91e9d5979).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L167)

  **Форма вызова [`eraS00`](../../docs/core_catalog/bindings/astro.lm2#L167):**

  ```lm2
  astro\erfa\eraS00(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [s00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-4)

  Источник: [erfa.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-289) · [Адаптер LMX: astro.lm2:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-156) · [s00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_621d64311cdf694a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L99)

  **Форма вызова [`eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L99):**

  ```lm2
  astro\erfa\eraS00a(input_date1 input_date2)
  ```

  <a id="worked-capi_0afe551e5626306b"></a>
  **Пример на LMX · `eraS00a`**

  Передадим юлианскую дату эпохи J2000.0 двумя частями.

  ```lm2
  double: day := 2451545.0
  double: fraction := 0.0
  double: measured := astro\erfa\eraS00a(day fraction)
  ```

  Для другого времени того же дня достаточно изменить дробную часть даты.

  **Реализация C:** [s00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-3)

  Источник: [erfa.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-290) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [s00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0afe551e5626306b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L105)

  **Форма вызова [`eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L105):**

  ```lm2
  astro\erfa\eraS00b(input_date1 input_date2)
  ```

  **Реализация C:** [s00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-3)

  Источник: [erfa.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-291) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [s00b.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ff6f16c46bab0df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L175)

  **Форма вызова [`eraS06`](../../docs/core_catalog/bindings/astro.lm2#L175):**

  ```lm2
  astro\erfa\eraS06(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [s06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-4)

  Источник: [erfa.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-292) · [Адаптер LMX: astro.lm2:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-156) · [s06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7dfbcb94d5e76607).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L111)

  **Форма вызова [`eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L111):**

  ```lm2
  astro\erfa\eraS06a(input_date1 input_date2)
  ```

  **Реализация C:** [s06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-3)

  Источник: [erfa.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-293) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [s06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0ca2aeb745da2c50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L117)

  **Форма вызова [`eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L117):**

  ```lm2
  astro\erfa\eraSp00(input_date1 input_date2)
  ```

  **Реализация C:** [sp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-4)

  Источник: [erfa.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-294) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [sp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad401db7ee77dc28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L3099)

  **Форма вызова [`eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L3099):**

  ```lm2
  astro\erfa\eraXy06(input_date1 input_date2 input_x input_y)
  ```

  **Реализация C:** [xy06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-4)

  Источник: [erfa.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-295) · [Адаптер LMX: astro.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3089) · [xy06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9a2cc0853c4b5fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L3281)

  **Форма вызова [`eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L3281):**

  ```lm2
  astro\erfa\eraXys00a(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-3)

  Источник: [erfa.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-296) · [Адаптер LMX: astro.lm2:3269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3269) · [xys00a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13024ac1d68b8a86).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L3290)

  **Форма вызова [`eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L3290):**

  ```lm2
  astro\erfa\eraXys00b(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-3)

  Источник: [erfa.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-298) · [Адаптер LMX: astro.lm2:3269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3269) · [xys00b.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab74c5ba44fee39c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L3299)

  **Форма вызова [`eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L3299):**

  ```lm2
  astro\erfa\eraXys06a(input_date1 input_date2 input_x input_y input_s)
  ```

  **Реализация C:** [xys06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-3)

  Источник: [erfa.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-300) · [Адаптер LMX: astro.lm2:3269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3269) · [xys06a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=ru#line-15)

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

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1315)

  Астрономия/Эфемериды

  **Форма вызова [`eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1315):**

  ```lm2
  astro\erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
  ```

  <a id="worked-capi_a181ee2fab5178d3"></a>
  **Пример на LMX · `eraEpv00`**

  Сверим ответ `eraEpv00` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := astro\erfa\eraEpv00(date1 date2 pvh pvb)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [epv00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=ru#line-4)

  Источник: [erfa.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-172) · [Адаптер LMX: astro.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1303) · [erfa.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-173) · [Адаптер LMX: astro.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1303)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a181ee2fab5178d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1266)

  **Форма вызова [`eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1266):**

  ```lm2
  astro\erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
  ```

  **Реализация C:** [ld.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-4)

  Источник: [erfa.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-154) · [Адаптер LMX: astro.lm2:1250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1250) · [ld.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5e07e6896ff9648).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3702)

  **Форма вызова [`eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3702):**

  ```lm2
  astro\erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
  ```

  **Реализация C:** [ldn.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-4)

  Источник: [erfa.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-156) · [Адаптер LMX: astro.lm2:3690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3690) · [ldn.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_60fe4944af12c910).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L1038)

  **Форма вызова [`eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L1038):**

  ```lm2
  astro\erfa\eraLdsun(input_p input_e input_em input_p1)
  ```

  **Реализация C:** [ldsun.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-3)

  Источник: [erfa.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-158) · [Адаптер LMX: astro.lm2:1028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1028) · [ldsun.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_10be2e4f54b9597d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1279)

  **Форма вызова [`eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1279):**

  ```lm2
  astro\erfa\eraMoon98(input_date1 input_date2 input_pv)
  ```

  **Реализация C:** [moon98.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-5)

  Источник: [erfa.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-175) · [Адаптер LMX: astro.lm2:1271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1271) · [moon98.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_efc8851b3578c9d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L3032)

  **Форма вызова [`eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L3032):**

  ```lm2
  astro\erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
  ```

  **Реализация C:** [plan94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-4)

  Источник: [erfa.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-176) · [Адаптер LMX: astro.lm2:3021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3021) · [plan94.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2e4a79ca59c0ab83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1939)

  **Форма вызова [`eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1939):**

  ```lm2
  astro\erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
  ```

  **Реализация C:** [pmpx.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-4)

  Источник: [erfa.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-159) · [Адаптер LMX: astro.lm2:1919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1919) · [pmpx.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9146216701150a2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L2028)

  **Форма вызова [`eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L2028):**

  ```lm2
  astro\erfa\eraPmsafe(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **Реализация C:** [pmsafe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-3)

  Источник: [erfa.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-162) · [Адаптер LMX: astro.lm2:1993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1993) · [pmsafe.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a03069dffbf7f552).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L836)

  Astronomy/SpaceMotion

  **Форма вызова [`eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L836):**

  ```lm2
  astro\erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
  ```

  **Реализация C:** [pvstar.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=ru#line-4)

  Источник: [erfa.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-321) · [Адаптер LMX: astro.lm2:818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-818) · [erfa.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-322) · [Адаптер LMX: astro.lm2:818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-818)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_247e308844c15175).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L2048)

  **Форма вызова [`eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L2048):**

  ```lm2
  astro\erfa\eraStarpm(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **Реализация C:** [starpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-4)

  Источник: [erfa.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-359) · [Адаптер LMX: astro.lm2:1993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1993) · [starpm.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03ba7de34033ed33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1828)

  **Форма вызова [`eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1828):**

  ```lm2
  astro\erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
  ```

  **Реализация C:** [starpv.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-4)

  Источник: [erfa.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-324) · [Адаптер LMX: astro.lm2:1811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1811) · [starpv.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=ru#line-16)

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

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L1023)

  Астрономия/Астрометрия

  **Форма вызова [`eraAb`](../../docs/core_catalog/bindings/astro.lm2#L1023):**

  ```lm2
  astro\erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
  ```

  **Реализация C:** [ab.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=ru#line-4)

  Источник: [erfa.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-60) · [Адаптер LMX: astro.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1010) · [erfa.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-61) · [Адаптер LMX: astro.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1010)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff365e3a0423b5da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3589)

  **Форма вызова [`eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3589):**

  ```lm2
  astro\erfa\eraAper(input_theta input_astrom)
  ```

  **Реализация C:** [aper.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-3)

  Источник: [erfa.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-89) · [Адаптер LMX: astro.lm2:3583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3583) · [aper.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b994973c0d659b75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L3441)

  **Форма вызова [`eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L3441):**

  ```lm2
  astro\erfa\eraAper13(input_ut11 input_ut12 input_astrom)
  ```

  **Реализация C:** [aper13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-3)

  Источник: [erfa.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-90) · [Адаптер LMX: astro.lm2:3433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3433) · [aper13.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da0fc0d436c2e8a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L2303)

  **Форма вызова [`eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L2303):**

  ```lm2
  astro\erfa\eraAtcc13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ra input_da)
  ```

  **Реализация C:** [atcc13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-3)

  Источник: [erfa.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-99) · [Адаптер LMX: astro.lm2:2281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2281) · [atcc13.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=ru#line-26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_35e679a3d0933544).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2487)

  **Форма вызова [`eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2487):**

  ```lm2
  astro\erfa\eraAtccq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ra input_da)
  ```

  **Реализация C:** [atccq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-3)

  Источник: [erfa.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-103) · [Адаптер LMX: astro.lm2:2467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2467) · [atccq.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f36dfcc0cef4539).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L665)

  **Форма вызова [`eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L665):**

  ```lm2
  astro\erfa\eraAtoc13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_rc input_dc)
  ```

  **Реализация C:** [atoc13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-4)

  Источник: [erfa.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-141) · [Адаптер LMX: astro.lm2:628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-628) · [atoc13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38f8cab91a6cb835).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3816)

  Астрономия/PrecNutPolar

  **Форма вызова [`eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3816):**

  ```lm2
  astro\erfa\eraBi00(input_dpsibi input_depsbi input_dra)
  ```

  **Реализация C:** [bi00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=ru#line-4)

  Источник: [erfa.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-194) · [Адаптер LMX: astro.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3807) · [erfa.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-195) · [Адаптер LMX: astro.lm2:3807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3807)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1382de5cd58da2b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L541)

  VectorMatrix/CopyExtendExtract

  **Форма вызова [`eraCp`](../../docs/core_catalog/bindings/astro.lm2#L541):**

  ```lm2
  astro\erfa\eraCp(input_p input_c)
  ```

  **Реализация C:** [cp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=ru#line-3)

  Источник: [erfa.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-457) · [Адаптер LMX: astro.lm2:534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-534) · [erfa.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-458) · [Адаптер LMX: astro.lm2:534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-534)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f257df4a71838d8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L395)

  **Форма вызова [`eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L395):**

  ```lm2
  astro\erfa\eraCpv(input_pv input_c)
  ```

  **Реализация C:** [cpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-3)

  Источник: [erfa.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-459) · [Адаптер LMX: astro.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-389) · [cpv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a7bf4f302bc16f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L451)

  **Форма вызова [`eraCr`](../../docs/core_catalog/bindings/astro.lm2#L451):**

  ```lm2
  astro\erfa\eraCr(input_r input_c)
  ```

  **Реализация C:** [cr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-3)

  Источник: [erfa.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-460) · [Адаптер LMX: astro.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-445) · [cr.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c4ddeb7a8f5c811).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2593)

  Astronomy/EclipticCoordinates

  **Форма вызова [`eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2593):**

  ```lm2
  astro\erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [eceq06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=ru#line-3)

  Источник: [erfa.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-365) · [Адаптер LMX: astro.lm2:2578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2578) · [erfa.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-366) · [Адаптер LMX: astro.lm2:2578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2578)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5795082fb0d9b156).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1502)

  **Форма вызова [`eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1502):**

  ```lm2
  astro\erfa\eraEcm06(input_date1 input_date2 input_rm)
  ```

  **Реализация C:** [ecm06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-3)

  Источник: [erfa.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-368) · [Адаптер LMX: astro.lm2:1494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1494) · [ecm06.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a140c0a9261f6966).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2611)

  **Форма вызова [`eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2611):**

  ```lm2
  astro\erfa\eraEqec06(input_date1 input_date2 input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [eqec06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-3)

  Источник: [erfa.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-369) · [Адаптер LMX: astro.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2597) · [eqec06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22ac651c50c352a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L81)

  **Форма вызова [`eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L81):**

  ```lm2
  astro\erfa\eraEqeq94(input_date1 input_date2)
  ```

  **Реализация C:** [eqeq94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-4)

  Источник: [erfa.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-309) · [Адаптер LMX: astro.lm2:44](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-44) · [eqeq94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9de21b86113e84d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L227)

  Astronomy/FundamentalArgs

  **Форма вызова [`eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L227):**

  ```lm2
  astro\erfa\eraFad03(input_t)
  ```

  <a id="worked-capi_22047e155dbb40be"></a>
  **Пример на LMX · `eraFad03`**

  Измерим отклонение результата `eraFad03` от опорного значения `reference`.

  ```lm2
  double: observed := astro\erfa\eraFad03(t)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [fad03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=ru#line-4)

  Источник: [erfa.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-178) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [erfa.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-179) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22047e155dbb40be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L232)

  **Форма вызова [`eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L232):**

  ```lm2
  astro\erfa\eraFae03(input_t)
  ```

  **Реализация C:** [fae03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-4)

  Источник: [erfa.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-180) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fae03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5bf2fc2cec699fa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L237)

  **Форма вызова [`eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L237):**

  ```lm2
  astro\erfa\eraFaf03(input_t)
  ```

  **Реализация C:** [faf03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-4)

  Источник: [erfa.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-181) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faf03.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f8c48e8a8d6b6e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L242)

  **Форма вызова [`eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L242):**

  ```lm2
  astro\erfa\eraFaju03(input_t)
  ```

  **Реализация C:** [faju03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-4)

  Источник: [erfa.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-182) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faju03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eb8db714fce43f5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L247)

  **Форма вызова [`eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L247):**

  ```lm2
  astro\erfa\eraFal03(input_t)
  ```

  **Реализация C:** [fal03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-4)

  Источник: [erfa.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-183) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fal03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d3fbc4ea010dd6ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L252)

  **Форма вызова [`eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L252):**

  ```lm2
  astro\erfa\eraFalp03(input_t)
  ```

  **Реализация C:** [falp03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-4)

  Источник: [erfa.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-184) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [falp03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_464f30d393b4fe0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L257)

  **Форма вызова [`eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L257):**

  ```lm2
  astro\erfa\eraFama03(input_t)
  ```

  **Реализация C:** [fama03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-4)

  Источник: [erfa.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-185) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fama03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3356a2b1cb73824a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L262)

  **Форма вызова [`eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L262):**

  ```lm2
  astro\erfa\eraFame03(input_t)
  ```

  **Реализация C:** [fame03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-4)

  Источник: [erfa.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-186) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fame03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d240f645b1163ca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L267)

  **Форма вызова [`eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L267):**

  ```lm2
  astro\erfa\eraFane03(input_t)
  ```

  **Реализация C:** [fane03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-4)

  Источник: [erfa.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-187) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fane03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff8d4cffa8328b35).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L272)

  **Форма вызова [`eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L272):**

  ```lm2
  astro\erfa\eraFaom03(input_t)
  ```

  **Реализация C:** [faom03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-4)

  Источник: [erfa.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-188) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faom03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b61a57aed52c8178).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L282)

  **Форма вызова [`eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L282):**

  ```lm2
  astro\erfa\eraFasa03(input_t)
  ```

  **Реализация C:** [fasa03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-4)

  Источник: [erfa.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-190) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fasa03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fb7d125a0bace9bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L287)

  **Форма вызова [`eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L287):**

  ```lm2
  astro\erfa\eraFaur03(input_t)
  ```

  **Реализация C:** [faur03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-4)

  Источник: [erfa.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-191) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [faur03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a40e58ed44e8337f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L292)

  **Форма вызова [`eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L292):**

  ```lm2
  astro\erfa\eraFave03(input_t)
  ```

  **Реализация C:** [fave03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-4)

  Источник: [erfa.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-192) · [Адаптер LMX: astro.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-221) · [fave03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a61f8622bd5a590f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1769)

  **Форма вызова [`eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1769):**

  ```lm2
  astro\erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
  ```

  **Реализация C:** [fw2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-3)

  Источник: [erfa.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-227) · [Адаптер LMX: astro.lm2:1757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1757) · [fw2m.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4309205f39b217ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2629)

  **Форма вызова [`eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2629):**

  ```lm2
  astro\erfa\eraFw2xy(input_gamb input_phib input_psi input_eps input_x input_y)
  ```

  **Реализация C:** [fw2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-3)

  Источник: [erfa.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-229) · [Адаптер LMX: astro.lm2:2615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2615) · [fw2xy.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61da7f64009d3585).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3826)

  **Форма вызова [`eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3826):**

  ```lm2
  astro\erfa\eraGetLeapSeconds(input_leapseconds)
  ```

  **Реализация C:** [erfadatextra.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-25)

  Источник: [erfaextra.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-74) · [Адаптер LMX: astro.lm2:3821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3821) · [erfadatextra.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8c0d5ac95784893).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L436)

  VectorMatrix/Initialization

  **Форма вызова [`eraIr`](../../docs/core_catalog/bindings/astro.lm2#L436):**

  ```lm2
  astro\erfa\eraIr(input_r)
  ```

  **Реализация C:** [ir.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=ru#line-3)

  Источник: [erfa.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-464) · [Адаптер LMX: astro.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-431) · [erfa.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-465) · [Адаптер LMX: astro.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-431)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7448f064615586d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2809)

  **Форма вызова [`eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2809):**

  ```lm2
  astro\erfa\eraLteceq(input_epj input_dl input_db input_dr input_dd)
  ```

  **Реализация C:** [lteceq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-3)

  Источник: [erfa.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-371) · [Адаптер LMX: astro.lm2:2797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2797) · [lteceq.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_07ff2b10d45d65c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1160)

  **Форма вызова [`eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1160):**

  ```lm2
  astro\erfa\eraLtecm(input_epj input_rm)
  ```

  **Реализация C:** [ltecm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-4)

  Источник: [erfa.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-372) · [Адаптер LMX: astro.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1154) · [ltecm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b0646f3beb0ed6da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2825)

  **Форма вызова [`eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2825):**

  ```lm2
  astro\erfa\eraLteqec(input_epj input_dr input_dd input_dl input_db)
  ```

  **Реализация C:** [lteqec.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-3)

  Источник: [erfa.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-373) · [Адаптер LMX: astro.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2813) · [lteqec.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bc07d0569f2bfc6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1170)

  **Форма вызова [`eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1170):**

  ```lm2
  astro\erfa\eraLtp(input_epj input_rp)
  ```

  **Реализация C:** [ltp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-3)

  Источник: [erfa.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-231) · [Адаптер LMX: astro.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1164) · [ltp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b7f2f61b98cebd22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1180)

  **Форма вызова [`eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1180):**

  ```lm2
  astro\erfa\eraLtpb(input_epj input_rpb)
  ```

  **Реализация C:** [ltpb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-4)

  Источник: [erfa.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-232) · [Адаптер LMX: astro.lm2:1174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1174) · [ltpb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e021044852681f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1222)

  **Форма вызова [`eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1222):**

  ```lm2
  astro\erfa\eraLtpecl(input_epj input_vec)
  ```

  **Реализация C:** [ltpecl.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-4)

  Источник: [erfa.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-233) · [Адаптер LMX: astro.lm2:1216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1216) · [ltpecl.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d686904272bfb00e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1232)

  **Форма вызова [`eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1232):**

  ```lm2
  astro\erfa\eraLtpequ(input_epj input_veq)
  ```

  **Реализация C:** [ltpequ.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-4)

  Источник: [erfa.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-234) · [Адаптер LMX: astro.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1226) · [ltpequ.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c98496e6d1d2fc6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1514)

  **Форма вызова [`eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1514):**

  ```lm2
  astro\erfa\eraNum00a(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-3)

  Источник: [erfa.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-235) · [Адаптер LMX: astro.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [num00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_04dbe3231e82a72c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1521)

  **Форма вызова [`eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1521):**

  ```lm2
  astro\erfa\eraNum00b(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-3)

  Источник: [erfa.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-236) · [Адаптер LMX: astro.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [num00b.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46e1a617821dc77c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1528)

  **Форма вызова [`eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1528):**

  ```lm2
  astro\erfa\eraNum06a(input_date1 input_date2 input_rmatn)
  ```

  **Реализация C:** [num06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-3)

  Источник: [erfa.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-237) · [Адаптер LMX: astro.lm2:1506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1506) · [num06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7fb9df4aa33a644a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1693)

  **Форма вызова [`eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1693):**

  ```lm2
  astro\erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
  ```

  **Реализация C:** [numat.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-3)

  Источник: [erfa.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-238) · [Адаптер LMX: astro.lm2:1683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1683) · [numat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f7e99c4c45207030).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L3416)

  **Форма вызова [`eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L3416):**

  ```lm2
  astro\erfa\eraP06e(input_date1 input_date2 input_eps0 input_psia input_oma input_bpa input_bqa input_pia input_bpia input_epsa input_chia input_za input_zetaa input_thetaa input_pa input_gam input_phi input_psi)
  ```

  **Реализация C:** [p06e.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-4)

  Источник: [erfa.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-246) · [Адаптер LMX: astro.lm2:3378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3378) · [p06e.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e73dd73718b7d56b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L994)

  **Форма вызова [`eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L994):**

  ```lm2
  astro\erfa\eraP2pv(input_p input_pv)
  ```

  **Реализация C:** [p2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-3)

  Источник: [erfa.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-461) · [Адаптер LMX: astro.lm2:988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-988) · [p2pv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03f0bbbee1018129).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L1111)

  **Форма вызова [`eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L1111):**

  ```lm2
  astro\erfa\eraP2s(input_p input_theta input_phi input_r)
  ```

  **Реализация C:** [p2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-3)

  Источник: [erfa.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-492) · [Адаптер LMX: astro.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1101) · [p2s.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fddd09db243795cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L3265)

  **Форма вызова [`eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L3265):**

  ```lm2
  astro\erfa\eraPb06(input_date1 input_date2 input_bzeta input_bz input_btheta)
  ```

  **Реализация C:** [pb06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-3)

  Источник: [erfa.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-252) · [Адаптер LMX: astro.lm2:3253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3253) · [pb06.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0617d01ad64e9ba2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L507)

  VectorMatrix/VectorOps

  **Форма вызова [`eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L507):**

  ```lm2
  astro\erfa\eraPdp(input_a input_b)
  ```

  **Реализация C:** [pdp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=ru#line-3)

  Источник: [erfa.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-502) · [Адаптер LMX: astro.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492) · [erfa.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-503) · [Адаптер LMX: astro.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-492)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46012da0a9b23792).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L3373)

  **Форма вызова [`eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L3373):**

  ```lm2
  astro\erfa\eraPfw06(input_date1 input_date2 input_gamb input_phib input_psib input_epsa)
  ```

  **Реализация C:** [pfw06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-4)

  Источник: [erfa.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-254) · [Адаптер LMX: astro.lm2:3359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3359) · [pfw06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a9fed392bd892dfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L522)

  **Форма вызова [`eraPm`](../../docs/core_catalog/bindings/astro.lm2#L522):**

  ```lm2
  astro\erfa\eraPm(input_p)
  ```

  **Реализация C:** [pm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-3)

  Источник: [erfa.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-504) · [Адаптер LMX: astro.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-517) · [pm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1211587f2ddd1f98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1438)

  **Форма вызова [`eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1438):**

  ```lm2
  astro\erfa\eraPmat00(input_date1 input_date2 input_rbp)
  ```

  **Реализация C:** [pmat00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-3)

  Источник: [erfa.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-256) · [Адаптер LMX: astro.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1430) · [pmat00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_725fd345760f7b12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1445)

  **Форма вызова [`eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1445):**

  ```lm2
  astro\erfa\eraPmat06(input_date1 input_date2 input_rbp)
  ```

  **Реализация C:** [pmat06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-3)

  Источник: [erfa.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-257) · [Адаптер LMX: astro.lm2:1430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1430) · [pmat06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e13128b09ebee9e1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1547)

  **Форма вызова [`eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1547):**

  ```lm2
  astro\erfa\eraPmat76(input_date1 input_date2 input_rmatp)
  ```

  **Реализация C:** [pmat76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-4)

  Источник: [erfa.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-258) · [Адаптер LMX: astro.lm2:1539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1539) · [pmat76.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_431601e72cc80bd3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L464)

  **Форма вызова [`eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L464):**

  ```lm2
  astro\erfa\eraPmp(input_a input_b input_amb)
  ```

  **Реализация C:** [pmp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-3)

  Источник: [erfa.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-505) · [Адаптер LMX: astro.lm2:456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-456) · [pmp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_89c0a274ef433bf9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L476)

  **Форма вызова [`eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L476):**

  ```lm2
  astro\erfa\eraPpp(input_a input_b input_apb)
  ```

  **Реализация C:** [ppp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-3)

  Источник: [erfa.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-507) · [Адаптер LMX: astro.lm2:468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-468) · [ppp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5aea49dd05f0f6a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L1069)

  **Форма вызова [`eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L1069):**

  ```lm2
  astro\erfa\eraPpsp(input_a input_s input_b input_apsb)
  ```

  **Реализация C:** [ppsp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-3)

  Источник: [erfa.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-508) · [Адаптер LMX: astro.lm2:1059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1059) · [ppsp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14a5de8fcc65b38e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L3085)

  **Форма вызова [`eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L3085):**

  ```lm2
  astro\erfa\eraPr00(input_date1 input_date2 input_dpsipr input_depspr)
  ```

  **Реализация C:** [pr00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-4)

  Источник: [erfa.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-284) · [Адаптер LMX: astro.lm2:3075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3075) · [pr00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b711333f615992c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L800)

  **Форма вызова [`eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L800):**

  ```lm2
  astro\erfa\eraPv2p(input_pv input_p)
  ```

  **Реализация C:** [pv2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-3)

  Источник: [erfa.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-462) · [Адаптер LMX: astro.lm2:794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-794) · [pv2p.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ccea65c4d349e75f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L856)

  **Форма вызова [`eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L856):**

  ```lm2
  astro\erfa\eraPv2s(input_pv input_theta input_phi input_r input_td input_pd input_rd)
  ```

  **Реализация C:** [pv2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-3)

  Источник: [erfa.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-493) · [Адаптер LMX: astro.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-840) · [pv2s.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72c52fa57a85e345).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L789)

  **Форма вызова [`eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L789):**

  ```lm2
  astro\erfa\eraPvdpv(input_a input_b input_adb)
  ```

  **Реализация C:** [pvdpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-3)

  Источник: [erfa.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-509) · [Адаптер LMX: astro.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-781) · [pvdpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_924e83b3e06c27a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L813)

  **Форма вызова [`eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L813):**

  ```lm2
  astro\erfa\eraPvm(input_pv input_r input_s)
  ```

  **Реализация C:** [pvm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-3)

  Источник: [erfa.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-510) · [Адаптер LMX: astro.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-805) · [pvm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f30f3d104f504308).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L361)

  **Форма вызова [`eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L361):**

  ```lm2
  astro\erfa\eraPvmpv(input_a input_b input_amb)
  ```

  **Реализация C:** [pvmpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-3)

  Источник: [erfa.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-511) · [Адаптер LMX: astro.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-353) · [pvmpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1650c429e91e1fce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L373)

  **Форма вызова [`eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L373):**

  ```lm2
  astro\erfa\eraPvppv(input_a input_b input_apb)
  ```

  **Реализация C:** [pvppv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-3)

  Источник: [erfa.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-512) · [Адаптер LMX: astro.lm2:365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-365) · [pvppv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fc091eb467fb53e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1914)

  **Форма вызова [`eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1914):**

  ```lm2
  astro\erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
  ```

  **Реализация C:** [pvtob.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-4)

  Источник: [erfa.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-167) · [Адаптер LMX: astro.lm2:1896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1896) · [pvtob.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6f80fdd849af0442).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1124)

  **Форма вызова [`eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1124):**

  ```lm2
  astro\erfa\eraPvu(input_dt input_pv input_upv)
  ```

  **Реализация C:** [pvu.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-3)

  Источник: [erfa.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-513) · [Адаптер LMX: astro.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1116) · [pvu.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6255a08c7a492a19).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1149)

  **Форма вызова [`eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1149):**

  ```lm2
  astro\erfa\eraPvup(input_dt input_pv input_p)
  ```

  **Реализация C:** [pvup.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-3)

  Источник: [erfa.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-514) · [Адаптер LMX: astro.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1141) · [pvup.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_173cbac2f675ecbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L385)

  **Форма вызова [`eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L385):**

  ```lm2
  astro\erfa\eraPvxpv(input_a input_b input_axb)
  ```

  **Реализация C:** [pvxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-3)

  Источник: [erfa.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-515) · [Адаптер LMX: astro.lm2:377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-377) · [pvxpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_62a289c32c42fc7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L488)

  **Форма вызова [`eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L488):**

  ```lm2
  astro\erfa\eraPxp(input_a input_b input_axb)
  ```

  **Реализация C:** [pxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-3)

  Источник: [erfa.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-516) · [Адаптер LMX: astro.lm2:480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-480) · [pxp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_914b5519b824f9c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L915)

  VectorMatrix/RotationVectors

  **Форма вызова [`eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L915):**

  ```lm2
  astro\erfa\eraRm2v(input_r input_w)
  ```

  **Реализация C:** [rm2v.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=ru#line-3)

  Источник: [erfa.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-480) · [Адаптер LMX: astro.lm2:908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-908) · [erfa.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-481) · [Адаптер LMX: astro.lm2:908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-908)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0003c13aa1446c24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L1005)

  **Форма вызова [`eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L1005):**

  ```lm2
  astro\erfa\eraRv2m(input_w input_r)
  ```

  **Реализация C:** [rv2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-3)

  Источник: [erfa.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-482) · [Адаптер LMX: astro.lm2:999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-999) · [rv2m.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1aad26e2bf9fe3b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1191)

  VectorMatrix/BuildRotations

  **Форма вызова [`eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1191):**

  ```lm2
  astro\erfa\eraRx(input_phi input_r)
  ```

  **Реализация C:** [rx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=ru#line-3)

  Источник: [erfa.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-452) · [Адаптер LMX: astro.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1184) · [erfa.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-453) · [Адаптер LMX: astro.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1184)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffafccf0aa489ca5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L929)

  VectorMatrix/MatrixVectorProducts

  **Форма вызова [`eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L929):**

  ```lm2
  astro\erfa\eraRxp(input_r input_p input_rp)
  ```

  **Реализация C:** [rxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=ru#line-3)

  Источник: [erfa.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-474) · [Адаптер LMX: astro.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-920) · [erfa.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-475) · [Адаптер LMX: astro.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-920)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13a0b2a5781299af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L881)

  **Форма вызова [`eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L881):**

  ```lm2
  astro\erfa\eraRxpv(input_r input_pv input_rpv)
  ```

  **Реализация C:** [rxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-3)

  Источник: [erfa.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-476) · [Адаптер LMX: astro.lm2:873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-873) · [rxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4b1dfb196dac001).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L417)

  VectorMatrix/MatrixOps

  **Форма вызова [`eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L417):**

  ```lm2
  astro\erfa\eraRxr(input_a input_b input_atb)
  ```

  **Реализация C:** [rxr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=ru#line-3)

  Источник: [erfa.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-470) · [Адаптер LMX: astro.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-408) · [erfa.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-471) · [Адаптер LMX: astro.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-408)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9d724135dc16fb82).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1211)

  **Форма вызова [`eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1211):**

  ```lm2
  astro\erfa\eraRy(input_theta input_r)
  ```

  **Реализация C:** [ry.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-3)

  Источник: [erfa.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-454) · [Адаптер LMX: astro.lm2:1205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1205) · [ry.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2878fa4197ef9687).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1201)

  **Форма вызова [`eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1201):**

  ```lm2
  astro\erfa\eraRz(input_psi input_r)
  ```

  **Реализация C:** [rz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-3)

  Источник: [erfa.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-455) · [Адаптер LMX: astro.lm2:1195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1195) · [rz.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7af55ce6e6145a79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3765)

  **Форма вызова [`eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3765):**

  ```lm2
  astro\erfa\eraSetLeapSeconds(input_leapseconds input_count)
  ```

  **Реализация C:** [erfadatextra.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-49)

  Источник: [erfaextra.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-75) · [Адаптер LMX: astro.lm2:3759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3759) · [erfadatextra.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad160e1e554f91c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3775)

  * Возвращает соответствующую версию SOFA, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3775):**

  ```lm2
  astro\erfa\eraSofaVersion()
  ```

  **Реализация C:** [erfaversion.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-40)

  Источник: [erfaextra.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-57) · [Адаптер LMX: astro.lm2:3769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3769) · [erfaextra.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-62) · [Адаптер LMX: astro.lm2:3769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3769)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_829cb52971946b97).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1245)

  **Форма вызова [`eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1245):**

  ```lm2
  astro\erfa\eraSxp(input_s input_p input_sp)
  ```

  **Реализация C:** [sxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-3)

  Источник: [erfa.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-518) · [Адаптер LMX: astro.lm2:1237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1237) · [sxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3e7ffb75bee67400).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1136)

  **Форма вызова [`eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1136):**

  ```lm2
  astro\erfa\eraSxpv(input_s input_pv input_spv)
  ```

  **Реализация C:** [sxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-3)

  Источник: [erfa.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-519) · [Адаптер LMX: astro.lm2:1128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1128) · [sxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_013c165b836e2c08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2775)

  Астрономия/Гномоника

  **Форма вызова [`eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2775):**

  ```lm2
  astro\erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
  ```

  **Реализация C:** [tpors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=ru#line-3)

  Источник: [erfa.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-430) · [Адаптер LMX: astro.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2751) · [erfa.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-431) · [Адаптер LMX: astro.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2751)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab7954310ea5d9d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1643)

  **Форма вызова [`eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1643):**

  ```lm2
  astro\erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
  ```

  **Реализация C:** [tporv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-3)

  Источник: [erfa.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-433) · [Адаптер LMX: astro.lm2:1630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1630) · [tporv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a55945cd2b0f7321).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2683)

  **Форма вызова [`eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2683):**

  ```lm2
  astro\erfa\eraTpsts(input_xi input_eta input_a0 input_b0 input_a input_b)
  ```

  **Реализация C:** [tpsts.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-3)

  Источник: [erfa.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-435) · [Адаптер LMX: astro.lm2:2669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2669) · [tpsts.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_199e0fdcff3ffb67).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1658)

  **Форма вызова [`eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1658):**

  ```lm2
  astro\erfa\eraTpstv(input_xi input_eta input_v0 input_v)
  ```

  **Реализация C:** [tpstv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-3)

  Источник: [erfa.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-437) · [Адаптер LMX: astro.lm2:1648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1648) · [tpstv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a3f84e6700c045c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2574)

  **Форма вызова [`eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2574):**

  ```lm2
  astro\erfa\eraTpxes(input_a input_b input_a0 input_b0 input_xi input_eta)
  ```

  **Реализация C:** [tpxes.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-3)

  Источник: [erfa.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-438) · [Адаптер LMX: astro.lm2:2557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-2557) · [tpxes.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=ru#line-15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fccf0ba41cb92f11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L1054)

  **Форма вызова [`eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L1054):**

  ```lm2
  astro\erfa\eraTpxev(input_v input_v0 input_xi input_eta)
  ```

  **Реализация C:** [tpxev.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-3)

  Источник: [erfa.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-440) · [Адаптер LMX: astro.lm2:1043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-1043) · [tpxev.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2748d3262367a39b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L427)

  **Форма вызова [`eraTr`](../../docs/core_catalog/bindings/astro.lm2#L427):**

  ```lm2
  astro\erfa\eraTr(input_r input_rt)
  ```

  **Реализация C:** [tr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-3)

  Источник: [erfa.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-472) · [Адаптер LMX: astro.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-421) · [tr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fe6e091c5096977d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L941)

  **Форма вызова [`eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L941):**

  ```lm2
  astro\erfa\eraTrxp(input_r input_p input_trp)
  ```

  **Реализация C:** [trxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-3)

  Источник: [erfa.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-477) · [Адаптер LMX: astro.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-933) · [trxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e40fc85faea00690).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L893)

  **Форма вызова [`eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L893):**

  ```lm2
  astro\erfa\eraTrxpv(input_r input_pv input_trpv)
  ```

  **Реализация C:** [trxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-3)

  Источник: [erfa.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-478) · [Адаптер LMX: astro.lm2:885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-885) · [trxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_39e7252d42c6300e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3781)

  * Возвращает версию пакета, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3781):**

  ```lm2
  astro\erfa\eraVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  config.h определяет макросы информации о версии; он автоматически генерируется в процессе сборки autotools.
  без него макросы придется определять явно при вызове compiler.

  </details>

  **Реализация C:** [erfaversion.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-20)

  Источник: [erfaversion.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-9) · [erfaextra.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-29) · [Адаптер LMX: astro.lm2:3769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3769)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a3fc426a4cda2cba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3790)

  * Возвращает основную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3790):**

  ```lm2
  astro\erfa\eraVersionMajor()
  ```

  **Реализация C:** [erfaversion.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-25)

  Источник: [erfaextra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-36) · [Адаптер LMX: astro.lm2:3784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784) · [erfaextra.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-41) · [Адаптер LMX: astro.lm2:3784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b4865be6302a62a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3796)

  * Возвращает микроверсию пакета * как определено в configure.ac * как integer

  **Форма вызова [`eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3796):**

  ```lm2
  astro\erfa\eraVersionMicro()
  ```

  **Реализация C:** [erfaversion.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-35)

  Источник: [erfaextra.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-50) · [Адаптер LMX: astro.lm2:3784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784) · [erfaextra.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-55) · [Адаптер LMX: astro.lm2:3784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fdd537f651c29220).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3802)

  * Возвращает дополнительную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3802):**

  ```lm2
  astro\erfa\eraVersionMinor()
  ```

  **Реализация C:** [erfaversion.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=ru#line-30)

  Источник: [erfaextra.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-43) · [Адаптер LMX: astro.lm2:3784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784) · [erfaextra.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=ru#line-48) · [Адаптер LMX: astro.lm2:3784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-3784)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1912fd28910e6539).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L530)

  **Форма вызова [`eraZp`](../../docs/core_catalog/bindings/astro.lm2#L530):**

  ```lm2
  astro\erfa\eraZp(input_p)
  ```

  **Реализация C:** [zp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-3)

  Источник: [erfa.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-466) · [Адаптер LMX: astro.lm2:526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-526) · [zp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4066e082bc59350a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L403)

  **Форма вызова [`eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L403):**

  ```lm2
  astro\erfa\eraZpv(input_pv)
  ```

  **Реализация C:** [zpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-3)

  Источник: [erfa.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-467) · [Адаптер LMX: astro.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-399) · [zpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5d0bd9d99c1e60d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L441)

  **Форма вызова [`eraZr`](../../docs/core_catalog/bindings/astro.lm2#L441):**

  ```lm2
  astro\erfa\eraZr(input_r)
  ```

  **Реализация C:** [zr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-3)

  Источник: [erfa.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=ru#line-468) · [Адаптер LMX: astro.lm2:431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=ru#line-431) · [zr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=ru#line-12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b944969d956b00fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Астрономия](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%BD%D0%BE%D0%BC%D0%B8%D1%8F) · [Репозиторий: erfa](https://github.com/liberfa/erfa)

[Все группы операторов](../operators.ru.md)
