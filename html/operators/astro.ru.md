# Астрономические вычисления

Астрономические вычисления — библиотека ERFA.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `astro`.

Задача начинается с выбора шкалы времени и системы координат. Затем вычисляются параметры наблюдателя или преобразования, а по ним — положение объекта. Операции с углами, векторами и матрицами служат отдельными строительными блоками этих расчётов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ERFA | [Справка](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/astro.lm2#L4) | Астрономические эталонные алгоритмы, включая приведение углов к стандартным диапазонам. |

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

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3642)

  **Форма вызова [`eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3642):**

  ```lm2
  astro\erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L444) · [a2tf.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/a2tf.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ea308b92df3baa5).

- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3693)

  Астрономия/Календари

  **Форма вызова [`eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3693):**

  ```lm2
  astro\erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L50) · [erfa.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d862494f7b336d95).

- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L1003)

  Астрономия/Временные шкалы

  **Форма вызова [`eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L1003):**

  ```lm2
  astro\erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L390) · [erfa.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_84563a7958ef2fa5).

- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3656)

  **Форма вызова [`eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3656):**

  ```lm2
  astro\erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L448) · [d2tf.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/d2tf.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cc8390b8546f6d6f).

- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3674)

  **Форма вызова [`eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3674):**

  ```lm2
  astro\erfa\eraDat(input_iy input_im input_id input_fd input_deltat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L393) · [dat.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dat.c#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1672d6a71f0d69de).

- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L345)

  **Форма вызова [`eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L345):**

  ```lm2
  astro\erfa\eraDtdb(input_date1 input_date2 input_ut input_elong input_u input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L394) · [dtdb.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtdb.c#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_491474806ca8e7d9).

- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L1029)

  **Форма вызова [`eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L1029):**

  ```lm2
  astro\erfa\eraDtf2d(input_scale input_iy input_im input_id input_ihr input_imn input_sec input_d1 input_d2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L396) · [dtf2d.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/dtf2d.c#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14e353024bc3ffa7).

- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L379)

  **Форма вызова [`eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L379):**

  ```lm2
  astro\erfa\eraEpb(input_dj1 input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L52) · [epb.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epb.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cff463e139ba6d73).

- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3531)

  **Форма вызова [`eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3531):**

  ```lm2
  astro\erfa\eraEpb2jd(input_epb input_djm0 input_djm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L53) · [epb2jd.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epb2jd.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1e81448e2b4dbbc3).

- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L385)

  **Форма вызова [`eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L385):**

  ```lm2
  astro\erfa\eraEpj(input_dj1 input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L54) · [epj.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epj.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2d019c8fcddcccef).

- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3543)

  **Форма вызова [`eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3543):**

  ```lm2
  astro\erfa\eraEpj2jd(input_epj input_djm0 input_djm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L55) · [epj2jd.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/epj2jd.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6020d808bfe2a7d3).

- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L3507)

  **Форма вызова [`eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L3507):**

  ```lm2
  astro\erfa\eraJd2cal(input_dj1 input_dj2 input_iy input_im input_id input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L56) · [jd2cal.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jd2cal.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_306e36455a585a81).

- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3594)

  **Форма вызова [`eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3594):**

  ```lm2
  astro\erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L58) · [jdcalf.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/jdcalf.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9ddad21dc7040360).

- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L3214)

  **Форма вызова [`eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L3214):**

  ```lm2
  astro\erfa\eraTaitt(input_tai1 input_tai2 input_tt1 input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L398) · [taitt.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taitt.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_720b0ecd03d398dd).

- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2830)

  **Форма вызова [`eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2830):**

  ```lm2
  astro\erfa\eraTaiut1(input_tai1 input_tai2 input_dta input_ut11 input_ut12)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L399) · [taiut1.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taiut1.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_69e08451d8750d34).

- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L3229)

  **Форма вызова [`eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L3229):**

  ```lm2
  astro\erfa\eraTaiutc(input_tai1 input_tai2 input_utc1 input_utc2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L401) · [taiutc.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/taiutc.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da4fad6d481de084).

- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L3244)

  **Форма вызова [`eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L3244):**

  ```lm2
  astro\erfa\eraTcbtdb(input_tcb1 input_tcb2 input_tdb1 input_tdb2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L402) · [tcbtdb.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tcbtdb.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2bf88bd9a8ffa433).

- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L3259)

  **Форма вызова [`eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L3259):**

  ```lm2
  astro\erfa\eraTcgtt(input_tcg1 input_tcg2 input_tt1 input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L403) · [tcgtt.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tcgtt.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_100cca20ceb1c1db).

- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L3274)

  **Форма вызова [`eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L3274):**

  ```lm2
  astro\erfa\eraTdbtcb(input_tdb1 input_tdb2 input_tcb1 input_tcb2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L404) · [tdbtcb.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tdbtcb.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_77b21084c415350d).

- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2847)

  **Форма вызова [`eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2847):**

  ```lm2
  astro\erfa\eraTdbtt(input_tdb1 input_tdb2 input_dtr input_tt1 input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L405) · [tdbtt.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tdbtt.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9114d3b4d1f7bdd8).

- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L1081)

  **Форма вызова [`eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L1081):**

  ```lm2
  astro\erfa\eraTf2a(input_s input_ihour input_imin input_sec input_rad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L449) · [tf2a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2a.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1466c81d2dad6cc5).

- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L1064)

  **Форма вызова [`eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L1064):**

  ```lm2
  astro\erfa\eraTf2d(input_s input_ihour input_imin input_sec input_days)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L450) · [tf2d.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tf2d.c#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6a25e7f41335fe72).

- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L3289)

  **Форма вызова [`eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L3289):**

  ```lm2
  astro\erfa\eraTttai(input_tt1 input_tt2 input_tai1 input_tai2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L407) · [tttai.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttai.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4b2d637c0c9698ed).

- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L3304)

  **Форма вызова [`eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L3304):**

  ```lm2
  astro\erfa\eraTttcg(input_tt1 input_tt2 input_tcg1 input_tcg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L408) · [tttcg.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttcg.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1226554e9e2cfe1).

- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2881)

  **Форма вызова [`eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2881):**

  ```lm2
  astro\erfa\eraTttdb(input_tt1 input_tt2 input_dtr input_tdb1 input_tdb2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L409) · [tttdb.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tttdb.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1cb9cb9f27cba9bc).

- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2864)

  **Форма вызова [`eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2864):**

  ```lm2
  astro\erfa\eraTtut1(input_tt1 input_tt2 input_dt input_ut11 input_ut12)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L411) · [ttut1.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ttut1.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0544b8941b15bf93).

- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2915)

  **Форма вызова [`eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2915):**

  ```lm2
  astro\erfa\eraUt1tai(input_ut11 input_ut12 input_dta input_tai1 input_tai2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L413) · [ut1tai.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tai.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f9f4c81d988afe20).

- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2898)

  **Форма вызова [`eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2898):**

  ```lm2
  astro\erfa\eraUt1tt(input_ut11 input_ut12 input_dt input_tt1 input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L415) · [ut1tt.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1tt.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d352980bb2e0c9e8).

- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2932)

  **Форма вызова [`eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2932):**

  ```lm2
  astro\erfa\eraUt1utc(input_ut11 input_ut12 input_dut1 input_utc1 input_utc2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L417) · [ut1utc.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ut1utc.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f3b8a0f419dad119).

- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L3319)

  **Форма вызова [`eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L3319):**

  ```lm2
  astro\erfa\eraUtctai(input_utc1 input_utc2 input_tai1 input_tai2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L419) · [utctai.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/utctai.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_43b09af049d9ef69).

- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2949)

  **Форма вызова [`eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2949):**

  ```lm2
  astro\erfa\eraUtcut1(input_utc1 input_utc2 input_dut1 input_ut11 input_ut12)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L420) · [utcut1.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/utcut1.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4f8240129e0d054).

<a id="purpose-angles"></a>
## Углы и атмосферная рефракция

Нормализация приводит угол к заданному диапазону; преобразование в часы, градусы, минуты и секунды меняет его представление. В примере ниже `eraAnp` возвращает угол в диапазоне `[0, 2π)`.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Углы в радианах: широта, часовой угол, склонение, азимут/высота либо координаты двух направлений. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Градусы/угловые минуты/секунды, знак и выходное разложение угла; `ndp` — знаки дробной части секунд. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | Для рефракции: давление hPa, температура °C, влажность 0–1 и длина волны µm; `refa`/`refb` получают коэффициенты. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3628)

  VectorMatrix/AngleOps

  **Форма вызова [`eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3628):**

  ```lm2
  astro\erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L442) · [erfa.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bde448c0023b3706).

- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2749)

  Astronomy/HorizonEquatorial

  **Форма вызова [`eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2749):**

  ```lm2
  astro\erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L423) · [erfa.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f1f961242d064650).

- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L1047)

  **Форма вызова [`eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L1047):**

  ```lm2
  astro\erfa\eraAf2a(input_s input_ideg input_iamin input_asec input_rad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L445) · [af2a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/af2a.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4129ce2fef72493d).

- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L205)

  **Пример LMX:**

  ```lm2
  astro\erfa\eraAnp(-0.1)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 6.183185307179587. Пример не запускался (NOT_RUN).

  **Форма вызова [`eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L205):**

  ```lm2
  astro\erfa\eraAnp(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L446) · [anp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/anp.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d75e5c4f7bf302fb).

- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L210)

  **Форма вызова [`eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L210):**

  ```lm2
  astro\erfa\eraAnpm(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L447) · [anpm.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/anpm.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f8c98d4361137977).

- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L470)

  **Форма вызова [`eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L470):**

  ```lm2
  astro\erfa\eraFapa03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L189) · [fapa03.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fapa03.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_655d1eda1c937779).

- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2797)

  **Форма вызова [`eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2797):**

  ```lm2
  astro\erfa\eraHd2ae(input_ha input_dec input_phi input_az input_el)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L426) · [hd2ae.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2ae.c#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c1d9a23f88e92484).

- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L410)

  **Форма вызова [`eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L410):**

  ```lm2
  astro\erfa\eraHd2pa(input_ha input_dec input_phi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L428) · [hd2pa.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hd2pa.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ce86a33a043a00e4).

- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L154)

  VectorMatrix/SeparationAndAngle

  **Форма вызова [`eraPap`](../../docs/core_catalog/bindings/astro.lm2#L154):**

  ```lm2
  astro\erfa\eraPap(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L484) · [erfa.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a0caf67b36370b1e).

- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L225)

  **Форма вызова [`eraPas`](../../docs/core_catalog/bindings/astro.lm2#L225):**

  ```lm2
  astro\erfa\eraPas(input_al input_ap input_bl input_bp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L486) · [pas.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pas.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_55eb6951dec08043).

- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2607)

  **Форма вызова [`eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2607):**

  ```lm2
  astro\erfa\eraRefco(input_phpa input_tc input_rh input_wl input_refa input_refb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L169) · [refco.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/refco.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b00c1b2a57321d9b).

- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L167)

  **Форма вызова [`eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L167):**

  ```lm2
  astro\erfa\eraSepp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L487) · [sepp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sepp.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_790e032e5187fc2c).

- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L233)

  **Форма вызова [`eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L233):**

  ```lm2
  astro\erfa\eraSeps(input_al input_ap input_bl input_bp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L488) · [seps.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/seps.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72017a131272651b).

<a id="example-capi_d75e5c4f7bf302fb"></a>
### Пример: `astro\eraAnp`

Приведение -0.1 радиана к диапазону [0, 2*pi).

```lm2
Examples:
    usage:
        double: a -0.1
        return: double
        run:
            return: astro\eraAnp(a)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_science_extra_erfa\Examples\usage\run()
```

Проверка ожидает нативный результат: `6.183185307179587 ± 0.00000000000001`.

[Пример LMX](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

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

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1316)

  **Форма вызова [`eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1316):**

  ```lm2
  astro\erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L63) · [apcg.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg.c#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9641288de014e81e).

- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2999)

  **Форма вызова [`eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2999):**

  ```lm2
  astro\erfa\eraApcg13(input_date1 input_date2 input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L66) · [apcg13.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcg13.c#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c18a7e65781cbb04).

- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1380)

  **Форма вызова [`eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1380):**

  ```lm2
  astro\erfa\eraApci(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L67) · [apci.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci.c#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b1ce12b61a28f528).

- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L3047)

  **Форма вызова [`eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L3047):**

  ```lm2
  astro\erfa\eraApci13(input_date1 input_date2 input_astrom input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L71) · [apci13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apci13.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f752eef5efb3ff57).

- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1357)

  **Форма вызова [`eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1357):**

  ```lm2
  astro\erfa\eraApco(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_theta input_elong input_phi input_hm input_xp input_yp input_sp input_refa input_refb input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L73) · [apco.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco.c#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2cabe8723cb5562f).

- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1994)

  **Форма вызова [`eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1994):**

  ```lm2
  astro\erfa\eraApco13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L80) · [apco13.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apco13.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6392f7b04d673f98).

- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1299)

  **Форма вызова [`eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1299):**

  ```lm2
  astro\erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L84) · [apcs.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs.c#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_11f913ec19c559ef).

- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1395)

  **Форма вызова [`eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1395):**

  ```lm2
  astro\erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L87) · [apcs13.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apcs13.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b997d9b7d2b39929).

- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L2217)

  **Форма вызова [`eraApio`](../../docs/core_catalog/bindings/astro.lm2#L2217):**

  ```lm2
  astro\erfa\eraApio(input_sp input_theta input_elong input_phi input_hm input_xp input_yp input_refa input_refb input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L91) · [apio.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio.c#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1b652591afe78167).

- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L2134)

  **Форма вызова [`eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L2134):**

  ```lm2
  astro\erfa\eraApio13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L95) · [apio13.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/apio13.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7d16dc7a278e65c0).

- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L2246)

  **Форма вызова [`eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L2246):**

  ```lm2
  astro\erfa\eraAtci13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ri input_di input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L106) · [atci13.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atci13.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9b9506036c1f2dc4).

- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2351)

  **Форма вызова [`eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2351):**

  ```lm2
  astro\erfa\eraAtciq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ri input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L110) · [atciq.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciq.c#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6de117ee0c709430).

- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2302)

  **Форма вызова [`eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2302):**

  ```lm2
  astro\erfa\eraAtciqn(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_n input_b input_ri input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L113) · [atciqn.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqn.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e79a904e5f5a16e2).

- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L3064)

  **Форма вызова [`eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L3064):**

  ```lm2
  astro\erfa\eraAtciqz(input_rc input_dc input_astrom input_ri input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L116) · [atciqz.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atciqz.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e2f7313009c21a01).

- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L2190)

  **Форма вызова [`eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L2190):**

  ```lm2
  astro\erfa\eraAtco13(input_rc input_dc input_pr input_pd input_px input_rv input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L118) · [atco13.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atco13.c#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff2ea1a979a80e1f).

- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2684)

  **Форма вызова [`eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2684):**

  ```lm2
  astro\erfa\eraAtic13(input_ri input_di input_date1 input_date2 input_rc input_dc input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L125) · [atic13.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atic13.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3697f0fcb511338c).

- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L3080)

  **Форма вызова [`eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L3080):**

  ```lm2
  astro\erfa\eraAticq(input_ri input_di input_astrom input_rc input_dc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L128) · [aticq.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticq.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7e1fa7c37acdbbbe).

- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L3032)

  **Форма вызова [`eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L3032):**

  ```lm2
  astro\erfa\eraAticqn(input_ri input_di input_astrom input_n input_b input_rc input_dc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L130) · [aticqn.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aticqn.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_677019739754799e).

- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L2100)

  **Форма вызова [`eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L2100):**

  ```lm2
  astro\erfa\eraAtio13(input_ri input_di input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L132) · [atio13.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atio13.c#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eca2081316433be3).

- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L3103)

  **Форма вызова [`eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L3103):**

  ```lm2
  astro\erfa\eraAtioq(input_ri input_di input_astrom input_aob input_zob input_hob input_dob input_rob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L138) · [atioq.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atioq.c#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3f2da91d5d49571).

- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L978)

  **Форма вызова [`eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L978):**

  ```lm2
  astro\erfa\eraAtoi13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_ri input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L146) · [atoi13.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoi13.c#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4bc39aa12870d107).

- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L895)

  **Форма вызова [`eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L895):**

  ```lm2
  astro\erfa\eraAtoiq(input_type input_ob1 input_ob2 input_astrom input_ri input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L151) · [atoiq.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoiq.c#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d852a2cf08b186c0).

- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1446)

  **Форма вызова [`eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1446):**

  ```lm2
  astro\erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L201) · [c2i00a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i00a.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0d6bcb59a4b60397).

- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1453)

  **Форма вызова [`eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1453):**

  ```lm2
  astro\erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L202) · [c2i00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i00b.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b926a4079219f0dd).

- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1460)

  **Форма вызова [`eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1460):**

  ```lm2
  astro\erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L203) · [c2i06a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2i06a.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a604c98d74210608).

- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1556)

  **Форма вызова [`eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1556):**

  ```lm2
  astro\erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L204) · [c2ibpn.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ibpn.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eefcf8047ca96e1b).

- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1723)

  **Форма вызова [`eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1723):**

  ```lm2
  astro\erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L206) · [c2ixy.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixy.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bd77b5e2a75decb6).

- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1677)

  **Форма вызова [`eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1677):**

  ```lm2
  astro\erfa\eraC2ixys(input_x input_y input_s input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L208) · [c2ixys.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2ixys.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3985e7f0805b1e70).

- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L861)

  VectorMatrix/SphericalCartesian

  **Форма вызова [`eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L861):**

  ```lm2
  astro\erfa\eraC2s(input_p input_theta input_phi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L490) · [erfa.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e197142b743eb051).

- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1839)

  **Форма вызова [`eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1839):**

  ```lm2
  astro\erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L209) · [c2t00a.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00a.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d026b92b33e5e607).

- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1850)

  **Форма вызова [`eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1850):**

  ```lm2
  astro\erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L211) · [c2t00b.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t00b.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80cce4532c2f5aa0).

- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1861)

  **Форма вызова [`eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1861):**

  ```lm2
  astro\erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L213) · [c2t06a.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2t06a.c#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_322d0f7f73d34ac8).

- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L735)

  **Форма вызова [`eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L735):**

  ```lm2
  astro\erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L215) · [c2tcio.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tcio.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20856b3514f7a915).

- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L721)

  **Форма вызова [`eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L721):**

  ```lm2
  astro\erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L217) · [c2teqx.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2teqx.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffbb72c297b40898).

- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1934)

  **Форма вызова [`eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1934):**

  ```lm2
  astro\erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L219) · [c2tpe.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2tpe.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8e722688b787874).

- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1958)

  **Форма вызова [`eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1958):**

  ```lm2
  astro\erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L222) · [c2txy.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/c2txy.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aaa8b17238543440).

- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3708)

  Astronomy/GeodeticGeocentric

  **Форма вызова [`eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3708):**

  ```lm2
  astro\erfa\eraEform(input_n input_a input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L379) · [erfa.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c754ba51202fdf5).

- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2383)

  Astronomy/StarCatalogs

  **Форма вызова [`eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2383):**

  ```lm2
  astro\erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L328) · [erfa.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80a86ba93eaa0b89).

- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2813)

  **Форма вызова [`eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2813):**

  ```lm2
  astro\erfa\eraFk45z(input_r1950 input_d1950 input_bepoch input_r2000 input_d2000)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L335) · [fk45z.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk45z.c#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b68a9880a1b134c6).

- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2413)

  **Форма вызова [`eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2413):**

  ```lm2
  astro\erfa\eraFk524(input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000 input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L337) · [fk524.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk524.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cdacf2dd329e4716).

- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2443)

  **Форма вызова [`eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2443):**

  ```lm2
  astro\erfa\eraFk52h(input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5 input_rh input_dh input_drh input_ddh input_pxh input_rvh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L343) · [fk52h.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk52h.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aedb50d0e2d979ca).

- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2970)

  **Форма вызова [`eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2970):**

  ```lm2
  astro\erfa\eraFk54z(input_r2000 input_d2000 input_bepoch input_r1950 input_d1950 input_dr1950 input_dd1950)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L347) · [fk54z.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk54z.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61666c86b501ed2e).

- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L632)

  **Форма вызова [`eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L632):**

  ```lm2
  astro\erfa\eraFk5hip(input_r5h input_s5h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L350) · [fk5hip.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hip.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e7131031ffefe61).

- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2625)

  **Форма вызова [`eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2625):**

  ```lm2
  astro\erfa\eraFk5hz(input_r5 input_d5 input_date1 input_date2 input_rh input_dh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L351) · [fk5hz.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fk5hz.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9e7dcf4d5f6e6ec4).

- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L3185)

  Astronomy/GalacticCoordinates

  **Форма вызова [`eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L3185):**

  ```lm2
  astro\erfa\eraG2icrs(input_dl input_db input_dr input_dd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L375) · [erfa.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a89ac616fdf1860).

- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3561)

  **Форма вызова [`eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3561):**

  ```lm2
  astro\erfa\eraGc2gd(input_n input_xyz input_elong input_phi input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L381) · [gc2gd.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gd.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9319bd88f71867a4).

- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1648)

  **Форма вызова [`eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1648):**

  ```lm2
  astro\erfa\eraGc2gde(input_a input_f input_xyz input_elong input_phi input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L383) · [gc2gde.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gc2gde.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38e80c6131081f35).

- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3612)

  **Форма вызова [`eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3612):**

  ```lm2
  astro\erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L385) · [gd2gc.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gc.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_001e11d2b327849b).

- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1776)

  **Форма вызова [`eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1776):**

  ```lm2
  astro\erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L387) · [gd2gce.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gd2gce.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a269af365036b05).

- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2473)

  **Форма вызова [`eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2473):**

  ```lm2
  astro\erfa\eraH2fk5(input_rh input_dh input_drh input_ddh input_pxh input_rvh input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L353) · [h2fk5.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/h2fk5.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c42ee8ccb204c2c7).

- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2707)

  **Форма вызова [`eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2707):**

  ```lm2
  astro\erfa\eraHfk5z(input_rh input_dh input_date1 input_date2 input_r5 input_d5 input_dr5 input_dd5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L357) · [hfk5z.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/hfk5z.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9cf81620e119b33).

- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L3199)

  **Форма вызова [`eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L3199):**

  ```lm2
  astro\erfa\eraIcrs2g(input_dr input_dd input_dl input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L377) · [icrs2g.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/icrs2g.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d0f1c8dab6ba3b1b).

- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1595)

  **Форма вызова [`eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1595):**

  ```lm2
  astro\erfa\eraS2c(input_theta input_phi input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L496) · [s2c.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2c.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_00e949a4d10d7562).

- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1706)

  **Форма вызова [`eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1706):**

  ```lm2
  astro\erfa\eraS2p(input_theta input_phi input_r input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L497) · [s2p.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2p.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3c83e5d66dd6caa0).

- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1818)

  **Форма вызова [`eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1818):**

  ```lm2
  astro\erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L498) · [s2pv.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2pv.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b60d234589f2793a).

- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1280)

  **Форма вызова [`eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1280):**

  ```lm2
  astro\erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L517) · [s2xpv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s2xpv.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_42e45fe6f38ba8f1).

<a id="purpose-earth"></a>
## Вращение Земли, прецессия и нутация

Матрицы прецессии, нутации, вращения Земли и движения полюса описывают разные части преобразования. Выбор модели и даты задаётся аргументами соответствующей операции.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Двухчастная дата TT для precession/nutation; части суммируются. |
| `uta`, `utb` | Двухчастная дата UT1 для вращения Земли. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Углы nutation, средний наклон и параметры небесного полюса/CIO в радианах. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | Матрицы 3 × 3 для frame bias, precession, nutation и их композиции: построители заполняют их, запросы углов используют готовые матрицы. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1573)

  **Форма вызова [`eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1573):**

  ```lm2
  astro\erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L196) · [bp00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp00.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0f1392ca24809929).

- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1582)

  **Форма вызова [`eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1582):**

  ```lm2
  astro\erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L198) · [bp06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bp06.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cae8a0298ff8d917).

- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L748)

  **Форма вызова [`eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L748):**

  ```lm2
  astro\erfa\eraBpn2xy(input_rbpn input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L200) · [bpn2xy.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/bpn2xy.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e6cd1feb1ba521aa).

- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L326)

  Астрономия/RotationAndTime

  **Форма вызова [`eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L326):**

  ```lm2
  astro\erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L303) · [erfa.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22796729158b9a98).

- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L244)

  **Форма вызова [`eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L244):**

  ```lm2
  astro\erfa\eraEe00a(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L305) · [ee00a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee00a.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7b97cc4d4fbe88d2).

- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L250)

  **Форма вызова [`eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L250):**

  ```lm2
  astro\erfa\eraEe00b(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L306) · [ee00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee00b.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_15fdbada9272dd7e).

- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L256)

  **Форма вызова [`eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L256):**

  ```lm2
  astro\erfa\eraEe06a(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L307) · [ee06a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ee06a.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_886720143bbb84d1).

- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L262)

  **Форма вызова [`eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L262):**

  ```lm2
  astro\erfa\eraEect00(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L308) · [eect00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eect00.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_168114aa60da3dfd).

- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L268)

  **Форма вызова [`eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L268):**

  ```lm2
  astro\erfa\eraEo06a(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L225) · [eo06a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eo06a.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5bb57e8fb25c33c).

- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L706)

  **Форма вызова [`eraEors`](../../docs/core_catalog/bindings/astro.lm2#L706):**

  ```lm2
  astro\erfa\eraEors(input_rnpb input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L226) · [eors.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eors.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c424759edced09b1).

- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L391)

  **Форма вызова [`eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L391):**

  ```lm2
  astro\erfa\eraEra00(input_dj1 input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L310) · [era00.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/era00.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0dc6ed437c19e835).

- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L517)

  **Форма вызова [`eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L517):**

  ```lm2
  astro\erfa\eraGmst00(input_uta input_utb input_tta input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L311) · [gmst00.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst00.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_935565e21b67b9de).

- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L525)

  **Форма вызова [`eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L525):**

  ```lm2
  astro\erfa\eraGmst06(input_uta input_utb input_tta input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L312) · [gmst06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst06.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53e5e20ffcb5d3f3).

- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L397)

  **Форма вызова [`eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L397):**

  ```lm2
  astro\erfa\eraGmst82(input_dj1 input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L313) · [gmst82.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gmst82.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eda3c471c61a9754).

- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L533)

  **Форма вызова [`eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L533):**

  ```lm2
  astro\erfa\eraGst00a(input_uta input_utb input_tta input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L314) · [gst00a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst00a.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20d4792532a4304b).

- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L496)

  **Форма вызова [`eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L496):**

  ```lm2
  astro\erfa\eraGst00b(input_uta input_utb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L315) · [gst00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst00b.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_36a43bea025a80f9).

- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1756)

  **Форма вызова [`eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1756):**

  ```lm2
  astro\erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L316) · [gst06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst06.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8489185266070a3).

- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L541)

  **Форма вызова [`eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L541):**

  ```lm2
  astro\erfa\eraGst06a(input_uta input_utb input_tta input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L318) · [gst06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst06a.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7ff690c64216005a).

- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L502)

  **Форма вызова [`eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L502):**

  ```lm2
  astro\erfa\eraGst94(input_uta input_utb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L319) · [gst94.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/gst94.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a1706a175bf5c7d5).

- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L3118)

  **Форма вызова [`eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L3118):**

  ```lm2
  astro\erfa\eraNut00a(input_date1 input_date2 input_dpsi input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L239) · [nut00a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut00a.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_65927e5a5251823d).

- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L3126)

  **Форма вызова [`eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L3126):**

  ```lm2
  astro\erfa\eraNut00b(input_date1 input_date2 input_dpsi input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L240) · [nut00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut00b.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_44ac6eb22c3f483c).

- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L3134)

  **Форма вызова [`eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L3134):**

  ```lm2
  astro\erfa\eraNut06a(input_date1 input_date2 input_dpsi input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L241) · [nut06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut06a.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_993933c37341d545).

- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L3142)

  **Форма вызова [`eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L3142):**

  ```lm2
  astro\erfa\eraNut80(input_date1 input_date2 input_dpsi input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L242) · [nut80.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nut80.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2c18d5b542494ebb).

- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1505)

  **Форма вызова [`eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1505):**

  ```lm2
  astro\erfa\eraNutm80(input_date1 input_date2 input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L243) · [nutm80.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/nutm80.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bcd9d64dcb182e0b).

- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L280)

  **Форма вызова [`eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L280):**

  ```lm2
  astro\erfa\eraObl06(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L244) · [obl06.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/obl06.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cf96cef6d16df9e8).

- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L286)

  **Форма вызова [`eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L286):**

  ```lm2
  astro\erfa\eraObl80(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L245) · [obl80.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/obl80.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d5faa0c84fc2ba63).

- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L847)

  **Форма вызова [`eraPn`](../../docs/core_catalog/bindings/astro.lm2#L847):**

  ```lm2
  astro\erfa\eraPn(input_p input_r input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L506) · [pn.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_58a213635e1f3c33).

- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2500)

  **Форма вызова [`eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2500):**

  ```lm2
  astro\erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L259) · [pn00.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_31173781bb289bc3).

- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L3397)

  **Форма вызова [`eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L3397):**

  ```lm2
  astro\erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L263) · [pn00a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00a.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_dd5b54774aeb471d).

- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L3411)

  **Форма вызова [`eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L3411):**

  ```lm2
  astro\erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L267) · [pn00b.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn00b.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bbfb71eb1e1cf729).

- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2514)

  **Форма вызова [`eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2514):**

  ```lm2
  astro\erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L271) · [pn06.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2b0c4287886e31d5).

- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L3425)

  **Форма вызова [`eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L3425):**

  ```lm2
  astro\erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L275) · [pn06a.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pn06a.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f31af7d836933260).

- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1427)

  **Форма вызова [`eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1427):**

  ```lm2
  astro\erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L279) · [pnm00a.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm00a.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3a564a5b0ac52a3a).

- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1434)

  **Форма вызова [`eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1434):**

  ```lm2
  astro\erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L280) · [pnm00b.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm00b.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3b1c88c57b0326e).

- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1541)

  **Форма вызова [`eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1541):**

  ```lm2
  astro\erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L281) · [pnm06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm06a.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_467676fb91f33166).

- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1529)

  **Форма вызова [`eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1529):**

  ```lm2
  astro\erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L282) · [pnm80.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pnm80.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bb18df9a705af6c8).

- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1691)

  **Форма вызова [`eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1691):**

  ```lm2
  astro\erfa\eraPom00(input_xp input_yp input_sp input_rpom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L283) · [pom00.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pom00.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_630ad5a4c70b413d).

- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2664)

  **Форма вызова [`eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2664):**

  ```lm2
  astro\erfa\eraPrec76(input_date01 input_date02 input_date11 input_date12 input_zeta input_z input_theta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L286) · [prec76.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/prec76.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53ae70c91e9d5979).

- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L360)

  **Форма вызова [`eraS00`](../../docs/core_catalog/bindings/astro.lm2#L360):**

  ```lm2
  astro\erfa\eraS00(input_date1 input_date2 input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L289) · [s00.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s00.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_621d64311cdf694a).

- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L292)

  **Форма вызова [`eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L292):**

  ```lm2
  astro\erfa\eraS00a(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L290) · [s00a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s00a.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0afe551e5626306b).

- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L298)

  **Форма вызова [`eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L298):**

  ```lm2
  astro\erfa\eraS00b(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L291) · [s00b.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s00b.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ff6f16c46bab0df).

- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L368)

  **Форма вызова [`eraS06`](../../docs/core_catalog/bindings/astro.lm2#L368):**

  ```lm2
  astro\erfa\eraS06(input_date1 input_date2 input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L292) · [s06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s06.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7dfbcb94d5e76607).

- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L304)

  **Форма вызова [`eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L304):**

  ```lm2
  astro\erfa\eraS06a(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L293) · [s06a.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/s06a.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0ca2aeb745da2c50).

- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L310)

  **Форма вызова [`eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L310):**

  ```lm2
  astro\erfa\eraSp00(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L294) · [sp00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sp00.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad401db7ee77dc28).

- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L3170)

  **Форма вызова [`eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L3170):**

  ```lm2
  astro\erfa\eraXy06(input_date1 input_date2 input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L295) · [xy06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xy06.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9a2cc0853c4b5fc).

- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L3352)

  **Форма вызова [`eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L3352):**

  ```lm2
  astro\erfa\eraXys00a(input_date1 input_date2 input_x input_y input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L296) · [xys00a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00a.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13024ac1d68b8a86).

- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L3361)

  **Форма вызова [`eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L3361):**

  ```lm2
  astro\erfa\eraXys00b(input_date1 input_date2 input_x input_y input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L298) · [xys00b.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys00b.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab74c5ba44fee39c).

- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L3370)

  **Форма вызова [`eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L3370):**

  ```lm2
  astro\erfa\eraXys06a(input_date1 input_date2 input_x input_y input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L300) · [xys06a.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/xys06a.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_436c8f93896a53b3).

<a id="purpose-ephemerides"></a>
## Эфемериды и движение тел

Эфемериды связывают дату с положением и скоростью тела. Система координат и шкала времени определяются выбранной моделью.

| Аргументы | Назначение и использование |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Двухчастная дата/пары эпох; для переноса каталожных данных используются даты TDB. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Начальные RA/Dec в радианах, собственные движения rad/year, параллакс arcsec и лучевая скорость km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Выходные каталожные параметры в тех же единицах. |
| `pv`, `pvh`, `pvb` | Массив 2 × 3: положение и скорость. У эфемерид ERFA — au и au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1266)

  Астрономия/Эфемериды

  **Форма вызова [`eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1266):**

  ```lm2
  astro\erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L172) · [erfa.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a181ee2fab5178d3).

- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1223)

  **Форма вызова [`eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1223):**

  ```lm2
  astro\erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L154) · [ld.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ld.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5e07e6896ff9648).

- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3578)

  **Форма вызова [`eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3578):**

  ```lm2
  astro\erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L156) · [ldn.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldn.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_60fe4944af12c910).

- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L792)

  **Форма вызова [`eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L792):**

  ```lm2
  astro\erfa\eraLdsun(input_p input_e input_em input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L158) · [ldsun.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ldsun.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_10be2e4f54b9597d).

- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1249)

  **Форма вызова [`eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1249):**

  ```lm2
  astro\erfa\eraMoon98(input_date1 input_date2 input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L175) · [moon98.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/moon98.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_efc8851b3578c9d6).

- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2986)

  **Форма вызова [`eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2986):**

  ```lm2
  astro\erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L176) · [plan94.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/plan94.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2e4a79ca59c0ab83).

- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1909)

  **Форма вызова [`eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1909):**

  ```lm2
  astro\erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L159) · [pmpx.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmpx.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9146216701150a2b).

- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L2034)

  **Форма вызова [`eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L2034):**

  ```lm2
  astro\erfa\eraPmsafe(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L162) · [pmsafe.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmsafe.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a03069dffbf7f552).

- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L588)

  Astronomy/SpaceMotion

  **Форма вызова [`eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L588):**

  ```lm2
  astro\erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L321) · [erfa.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_247e308844c15175).

- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L2054)

  **Форма вызова [`eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L2054):**

  ```lm2
  astro\erfa\eraStarpm(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L359) · [starpm.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpm.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03ba7de34033ed33).

- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1798)

  **Форма вызова [`eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1798):**

  ```lm2
  astro\erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L324) · [starpv.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/starpv.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1de34387e2598da).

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

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L777)

  Астрономия/Астрометрия

  **Форма вызова [`eraAb`](../../docs/core_catalog/bindings/astro.lm2#L777):**

  ```lm2
  astro\erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L60) · [erfa.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff365e3a0423b5da).

- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3518)

  **Форма вызова [`eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3518):**

  ```lm2
  astro\erfa\eraAper(input_theta input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L89) · [aper.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aper.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b994973c0d659b75).

- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L3011)

  **Форма вызова [`eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L3011):**

  ```lm2
  astro\erfa\eraAper13(input_ut11 input_ut12 input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L90) · [aper13.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/aper13.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da0fc0d436c2e8a7).

- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L2273)

  **Форма вызова [`eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L2273):**

  ```lm2
  astro\erfa\eraAtcc13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ra input_da)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L99) · [atcc13.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atcc13.c#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_35e679a3d0933544).

- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2327)

  **Форма вызова [`eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2327):**

  ```lm2
  astro\erfa\eraAtccq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ra input_da)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L103) · [atccq.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atccq.c#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f36dfcc0cef4539).

- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L937)

  **Форма вызова [`eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L937):**

  ```lm2
  astro\erfa\eraAtoc13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_rc input_dc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L141) · [atoc13.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/atoc13.c#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38f8cab91a6cb835).

- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3770)

  Астрономия/PrecNutPolar

  **Форма вызова [`eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3770):**

  ```lm2
  astro\erfa\eraBi00(input_dpsibi input_depsbi input_dra)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L194) · [erfa.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1382de5cd58da2b9).

- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L195)

  VectorMatrix/CopyExtendExtract

  **Форма вызова [`eraCp`](../../docs/core_catalog/bindings/astro.lm2#L195):**

  ```lm2
  astro\erfa\eraCp(input_p input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L457) · [erfa.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f257df4a71838d8e).

- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L49)

  **Форма вызова [`eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L49):**

  ```lm2
  astro\erfa\eraCpv(input_pv input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L459) · [cpv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cpv.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a7bf4f302bc16f0).

- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L105)

  **Форма вызова [`eraCr`](../../docs/core_catalog/bindings/astro.lm2#L105):**

  ```lm2
  astro\erfa\eraCr(input_r input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L460) · [cr.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/cr.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c4ddeb7a8f5c811).

- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2553)

  Astronomy/EclipticCoordinates

  **Форма вызова [`eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2553):**

  ```lm2
  astro\erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L365) · [erfa.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5795082fb0d9b156).

- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1472)

  **Форма вызова [`eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1472):**

  ```lm2
  astro\erfa\eraEcm06(input_date1 input_date2 input_rm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L368) · [ecm06.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ecm06.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a140c0a9261f6966).

- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2571)

  **Форма вызова [`eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2571):**

  ```lm2
  astro\erfa\eraEqec06(input_date1 input_date2 input_dr input_dd input_dl input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L369) · [eqec06.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eqec06.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22ac651c50c352a5).

- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L274)

  **Форма вызова [`eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L274):**

  ```lm2
  astro\erfa\eraEqeq94(input_date1 input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L309) · [eqeq94.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/eqeq94.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9de21b86113e84d5).

- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L420)

  Astronomy/FundamentalArgs

  **Форма вызова [`eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L420):**

  ```lm2
  astro\erfa\eraFad03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L178) · [erfa.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22047e155dbb40be).

- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L425)

  **Форма вызова [`eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L425):**

  ```lm2
  astro\erfa\eraFae03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L180) · [fae03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fae03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5bf2fc2cec699fa1).

- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L430)

  **Форма вызова [`eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L430):**

  ```lm2
  astro\erfa\eraFaf03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L181) · [faf03.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faf03.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f8c48e8a8d6b6e7).

- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L435)

  **Форма вызова [`eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L435):**

  ```lm2
  astro\erfa\eraFaju03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L182) · [faju03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faju03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eb8db714fce43f5c).

- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L440)

  **Форма вызова [`eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L440):**

  ```lm2
  astro\erfa\eraFal03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L183) · [fal03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fal03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d3fbc4ea010dd6ef).

- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L445)

  **Форма вызова [`eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L445):**

  ```lm2
  astro\erfa\eraFalp03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L184) · [falp03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/falp03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_464f30d393b4fe0d).

- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L450)

  **Форма вызова [`eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L450):**

  ```lm2
  astro\erfa\eraFama03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L185) · [fama03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fama03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3356a2b1cb73824a).

- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L455)

  **Форма вызова [`eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L455):**

  ```lm2
  astro\erfa\eraFame03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L186) · [fame03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fame03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d240f645b1163ca6).

- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L460)

  **Форма вызова [`eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L460):**

  ```lm2
  astro\erfa\eraFane03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L187) · [fane03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fane03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff8d4cffa8328b35).

- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L465)

  **Форма вызова [`eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L465):**

  ```lm2
  astro\erfa\eraFaom03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L188) · [faom03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faom03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b61a57aed52c8178).

- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L475)

  **Форма вызова [`eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L475):**

  ```lm2
  astro\erfa\eraFasa03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L190) · [fasa03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fasa03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fb7d125a0bace9bc).

- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L480)

  **Форма вызова [`eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L480):**

  ```lm2
  astro\erfa\eraFaur03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L191) · [faur03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/faur03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a40e58ed44e8337f).

- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L485)

  **Форма вызова [`eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L485):**

  ```lm2
  astro\erfa\eraFave03(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L192) · [fave03.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fave03.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a61f8622bd5a590f).

- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1739)

  **Форма вызова [`eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1739):**

  ```lm2
  astro\erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L227) · [fw2m.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2m.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4309205f39b217ca).

- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2589)

  **Форма вызова [`eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2589):**

  ```lm2
  astro\erfa\eraFw2xy(input_gamb input_phib input_psi input_eps input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L229) · [fw2xy.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/fw2xy.c#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61da7f64009d3585).

- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3780)

  **Форма вызова [`eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3780):**

  ```lm2
  astro\erfa\eraGetLeapSeconds(input_leapseconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfaextra.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L74) · [erfadatextra.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfadatextra.c#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8c0d5ac95784893).

- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L90)

  VectorMatrix/Initialization

  **Форма вызова [`eraIr`](../../docs/core_catalog/bindings/astro.lm2#L90):**

  ```lm2
  astro\erfa\eraIr(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L464) · [erfa.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7448f064615586d6).

- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2765)

  **Форма вызова [`eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2765):**

  ```lm2
  astro\erfa\eraLteceq(input_epj input_dl input_db input_dr input_dd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L371) · [lteceq.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteceq.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_07ff2b10d45d65c3).

- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1130)

  **Форма вызова [`eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1130):**

  ```lm2
  astro\erfa\eraLtecm(input_epj input_rm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L372) · [ltecm.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltecm.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b0646f3beb0ed6da).

- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2781)

  **Форма вызова [`eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2781):**

  ```lm2
  astro\erfa\eraLteqec(input_epj input_dr input_dd input_dl input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L373) · [lteqec.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/lteqec.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bc07d0569f2bfc6b).

- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1140)

  **Форма вызова [`eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1140):**

  ```lm2
  astro\erfa\eraLtp(input_epj input_rp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L231) · [ltp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltp.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b7f2f61b98cebd22).

- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1150)

  **Форма вызова [`eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1150):**

  ```lm2
  astro\erfa\eraLtpb(input_epj input_rpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L232) · [ltpb.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpb.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e021044852681f3).

- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1192)

  **Форма вызова [`eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1192):**

  ```lm2
  astro\erfa\eraLtpecl(input_epj input_vec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L233) · [ltpecl.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpecl.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d686904272bfb00e).

- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1202)

  **Форма вызова [`eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1202):**

  ```lm2
  astro\erfa\eraLtpequ(input_epj input_veq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L234) · [ltpequ.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ltpequ.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c98496e6d1d2fc6d).

- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1484)

  **Форма вызова [`eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1484):**

  ```lm2
  astro\erfa\eraNum00a(input_date1 input_date2 input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L235) · [num00a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num00a.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_04dbe3231e82a72c).

- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1491)

  **Форма вызова [`eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1491):**

  ```lm2
  astro\erfa\eraNum00b(input_date1 input_date2 input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L236) · [num00b.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num00b.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46e1a617821dc77c).

- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1498)

  **Форма вызова [`eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1498):**

  ```lm2
  astro\erfa\eraNum06a(input_date1 input_date2 input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L237) · [num06a.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/num06a.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7fb9df4aa33a644a).

- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1663)

  **Форма вызова [`eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1663):**

  ```lm2
  astro\erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L238) · [numat.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/numat.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f7e99c4c45207030).

- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L3487)

  **Форма вызова [`eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L3487):**

  ```lm2
  astro\erfa\eraP06e(input_date1 input_date2 input_eps0 input_psia input_oma input_bpa input_bqa input_pia input_bpia input_epsa input_chia input_za input_zetaa input_thetaa input_pa input_gam input_phi input_psi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L246) · [p06e.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p06e.c#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e73dd73718b7d56b).

- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L819)

  **Форма вызова [`eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L819):**

  ```lm2
  astro\erfa\eraP2pv(input_p input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L461) · [p2pv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2pv.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03f0bbbee1018129).

- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L876)

  **Форма вызова [`eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L876):**

  ```lm2
  astro\erfa\eraP2s(input_p input_theta input_phi input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L492) · [p2s.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/p2s.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fddd09db243795cd).

- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L3336)

  **Форма вызова [`eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L3336):**

  ```lm2
  astro\erfa\eraPb06(input_date1 input_date2 input_bzeta input_bz input_btheta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L252) · [pb06.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pb06.c#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0617d01ad64e9ba2).

- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L161)

  VectorMatrix/VectorOps

  **Форма вызова [`eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L161):**

  ```lm2
  astro\erfa\eraPdp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L502) · [erfa.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46012da0a9b23792).

- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L3444)

  **Форма вызова [`eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L3444):**

  ```lm2
  astro\erfa\eraPfw06(input_date1 input_date2 input_gamb input_phib input_psib input_epsa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L254) · [pfw06.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pfw06.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a9fed392bd892dfa).

- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L176)

  **Форма вызова [`eraPm`](../../docs/core_catalog/bindings/astro.lm2#L176):**

  ```lm2
  astro\erfa\eraPm(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L504) · [pm.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pm.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1211587f2ddd1f98).

- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1408)

  **Форма вызова [`eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1408):**

  ```lm2
  astro\erfa\eraPmat00(input_date1 input_date2 input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L256) · [pmat00.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat00.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_725fd345760f7b12).

- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1415)

  **Форма вызова [`eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1415):**

  ```lm2
  astro\erfa\eraPmat06(input_date1 input_date2 input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L257) · [pmat06.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat06.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e13128b09ebee9e1).

- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1517)

  **Форма вызова [`eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1517):**

  ```lm2
  astro\erfa\eraPmat76(input_date1 input_date2 input_rmatp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L258) · [pmat76.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmat76.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_431601e72cc80bd3).

- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L118)

  **Форма вызова [`eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L118):**

  ```lm2
  astro\erfa\eraPmp(input_a input_b input_amb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L505) · [pmp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pmp.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_89c0a274ef433bf9).

- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L130)

  **Форма вызова [`eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L130):**

  ```lm2
  astro\erfa\eraPpp(input_a input_b input_apb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L507) · [ppp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppp.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5aea49dd05f0f6a2).

- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L834)

  **Форма вызова [`eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L834):**

  ```lm2
  astro\erfa\eraPpsp(input_a input_s input_b input_apsb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L508) · [ppsp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ppsp.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14a5de8fcc65b38e).

- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L3156)

  **Форма вызова [`eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L3156):**

  ```lm2
  astro\erfa\eraPr00(input_date1 input_date2 input_dpsipr input_depspr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L284) · [pr00.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pr00.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b711333f615992c4).

- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L552)

  **Форма вызова [`eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L552):**

  ```lm2
  astro\erfa\eraPv2p(input_pv input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L462) · [pv2p.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2p.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ccea65c4d349e75f).

- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L608)

  **Форма вызова [`eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L608):**

  ```lm2
  astro\erfa\eraPv2s(input_pv input_theta input_phi input_r input_td input_pd input_rd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L493) · [pv2s.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pv2s.c#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72c52fa57a85e345).

- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L565)

  **Форма вызова [`eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L565):**

  ```lm2
  astro\erfa\eraPvdpv(input_a input_b input_adb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L509) · [pvdpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvdpv.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_924e83b3e06c27a0).

- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L621)

  **Форма вызова [`eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L621):**

  ```lm2
  astro\erfa\eraPvm(input_pv input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L510) · [pvm.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvm.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f30f3d104f504308).

- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L15)

  **Форма вызова [`eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L15):**

  ```lm2
  astro\erfa\eraPvmpv(input_a input_b input_amb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L511) · [pvmpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvmpv.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1650c429e91e1fce).

- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L27)

  **Форма вызова [`eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L27):**

  ```lm2
  astro\erfa\eraPvppv(input_a input_b input_apb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L512) · [pvppv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvppv.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fc091eb467fb53e6).

- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1884)

  **Форма вызова [`eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1884):**

  ```lm2
  astro\erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L167) · [pvtob.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvtob.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6f80fdd849af0442).

- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1107)

  **Форма вызова [`eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1107):**

  ```lm2
  astro\erfa\eraPvu(input_dt input_pv input_upv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L513) · [pvu.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvu.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6255a08c7a492a19).

- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1094)

  **Форма вызова [`eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1094):**

  ```lm2
  astro\erfa\eraPvup(input_dt input_pv input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L514) · [pvup.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvup.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_173cbac2f675ecbe).

- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L39)

  **Форма вызова [`eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L39):**

  ```lm2
  astro\erfa\eraPvxpv(input_a input_b input_axb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L515) · [pvxpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pvxpv.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_62a289c32c42fc7f).

- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L142)

  **Форма вызова [`eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L142):**

  ```lm2
  astro\erfa\eraPxp(input_a input_b input_axb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L516) · [pxp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/pxp.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_914b5519b824f9c3).

- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L643)

  VectorMatrix/RotationVectors

  **Форма вызова [`eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L643):**

  ```lm2
  astro\erfa\eraRm2v(input_r input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L480) · [erfa.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0003c13aa1446c24).

- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L759)

  **Форма вызова [`eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L759):**

  ```lm2
  astro\erfa\eraRv2m(input_w input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L482) · [rv2m.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rv2m.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1aad26e2bf9fe3b5).

- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1161)

  VectorMatrix/BuildRotations

  **Форма вызова [`eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1161):**

  ```lm2
  astro\erfa\eraRx(input_phi input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L452) · [erfa.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffafccf0aa489ca5).

- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L682)

  VectorMatrix/MatrixVectorProducts

  **Форма вызова [`eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L682):**

  ```lm2
  astro\erfa\eraRxp(input_r input_p input_rp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L474) · [erfa.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13a0b2a5781299af).

- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L656)

  **Форма вызова [`eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L656):**

  ```lm2
  astro\erfa\eraRxpv(input_r input_pv input_rpv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L476) · [rxpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rxpv.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4b1dfb196dac001).

- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L71)

  VectorMatrix/MatrixOps

  **Форма вызова [`eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L71):**

  ```lm2
  astro\erfa\eraRxr(input_a input_b input_atb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L470) · [erfa.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9d724135dc16fb82).

- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1181)

  **Форма вызова [`eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1181):**

  ```lm2
  astro\erfa\eraRy(input_theta input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L454) · [ry.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/ry.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2878fa4197ef9687).

- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1171)

  **Форма вызова [`eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1171):**

  ```lm2
  astro\erfa\eraRz(input_psi input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L455) · [rz.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/rz.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7af55ce6e6145a79).

- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3719)

  **Форма вызова [`eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3719):**

  ```lm2
  astro\erfa\eraSetLeapSeconds(input_leapseconds input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfaextra.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L75) · [erfadatextra.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfadatextra.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad160e1e554f91c6).

- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3729)

  * Возвращает соответствующую версию SOFA, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3729):**

  ```lm2
  astro\erfa\eraSofaVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L57) · [erfaextra.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_829cb52971946b97).

- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1236)

  **Форма вызова [`eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1236):**

  ```lm2
  astro\erfa\eraSxp(input_s input_p input_sp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L518) · [sxp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxp.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3e7ffb75bee67400).

- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1119)

  **Форма вызова [`eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1119):**

  ```lm2
  astro\erfa\eraSxpv(input_s input_pv input_spv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L519) · [sxpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/sxpv.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_013c165b836e2c08).

- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2731)

  Астрономия/Гномоника

  **Форма вызова [`eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2731):**

  ```lm2
  astro\erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L430) · [erfa.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab7954310ea5d9d6).

- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1613)

  **Форма вызова [`eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1613):**

  ```lm2
  astro\erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L433) · [tporv.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tporv.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a55945cd2b0f7321).

- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2643)

  **Форма вызова [`eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2643):**

  ```lm2
  astro\erfa\eraTpsts(input_xi input_eta input_a0 input_b0 input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L435) · [tpsts.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpsts.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_199e0fdcff3ffb67).

- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1628)

  **Форма вызова [`eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1628):**

  ```lm2
  astro\erfa\eraTpstv(input_xi input_eta input_v0 input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L437) · [tpstv.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpstv.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a3f84e6700c045c).

- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2534)

  **Форма вызова [`eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2534):**

  ```lm2
  astro\erfa\eraTpxes(input_a input_b input_a0 input_b0 input_xi input_eta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L438) · [tpxes.c:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxes.c#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fccf0ba41cb92f11).

- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L808)

  **Форма вызова [`eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L808):**

  ```lm2
  astro\erfa\eraTpxev(input_v input_v0 input_xi input_eta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L440) · [tpxev.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tpxev.c#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2748d3262367a39b).

- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L81)

  **Форма вызова [`eraTr`](../../docs/core_catalog/bindings/astro.lm2#L81):**

  ```lm2
  astro\erfa\eraTr(input_r input_rt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L472) · [tr.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/tr.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fe6e091c5096977d).

- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L694)

  **Форма вызова [`eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L694):**

  ```lm2
  astro\erfa\eraTrxp(input_r input_p input_trp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L477) · [trxp.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxp.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e40fc85faea00690).

- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L668)

  **Форма вызова [`eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L668):**

  ```lm2
  astro\erfa\eraTrxpv(input_r input_pv input_trpv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L478) · [trxpv.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/trxpv.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_39e7252d42c6300e).

- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3735)

  * Возвращает версию пакета, * как определено в configure.ac * в строковом format.

  **Форма вызова [`eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3735):**

  ```lm2
  astro\erfa\eraVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaversion.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaversion.c#L9) · [erfaextra.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a3fc426a4cda2cba).

- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3744)

  * Возвращает основную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3744):**

  ```lm2
  astro\erfa\eraVersionMajor()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L36) · [erfaextra.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b4865be6302a62a2).

- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3750)

  * Возвращает микроверсию пакета * как определено в configure.ac * как integer

  **Форма вызова [`eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3750):**

  ```lm2
  astro\erfa\eraVersionMicro()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L50) · [erfaextra.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fdd537f651c29220).

- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3756)

  * Возвращает дополнительную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова [`eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3756):**

  ```lm2
  astro\erfa\eraVersionMinor()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L43) · [erfaextra.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1912fd28910e6539).

- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L184)

  **Форма вызова [`eraZp`](../../docs/core_catalog/bindings/astro.lm2#L184):**

  ```lm2
  astro\erfa\eraZp(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L466) · [zp.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/zp.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4066e082bc59350a).

- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L57)

  **Форма вызова [`eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L57):**

  ```lm2
  astro\erfa\eraZpv(input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L467) · [zpv.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/zpv.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5d0bd9d99c1e60d3).

- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L95)

  **Форма вызова [`eraZr`](../../docs/core_catalog/bindings/astro.lm2#L95):**

  ```lm2
  astro\erfa\eraZr(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L468) · [zr.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/zr.c#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b944969d956b00fb).

[Все группы операторов](../operators.ru.md)
