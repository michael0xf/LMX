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

  **Форма вызова:**

  ```lm2
  astro\erfa\eraA2tf(ndp := input_ndp; angle := input_angle; sign := input_sign; ihmsf := input_ihmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ea308b92df3baa5).

- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3693)

  Астрономия/Календари

  **Форма вызова:**

  ```lm2
  astro\erfa\eraCal2jd(iy := input_iy; im := input_im; id := input_id; djm0 := input_djm0; djm := input_djm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L50) · [erfa.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d862494f7b336d95).

- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L1003)

  Астрономия/Временные шкалы

  **Форма вызова:**

  ```lm2
  astro\erfa\eraD2dtf(scale := input_scale; ndp := input_ndp; d1 := input_d1; d2 := input_d2; iy := input_iy; im := input_im; id := input_id; ihmsf := input_ihmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L390) · [erfa.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_84563a7958ef2fa5).

- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3656)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraD2tf(ndp := input_ndp; days := input_days; sign := input_sign; ihmsf := input_ihmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cc8390b8546f6d6f).

- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3674)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraDat(iy := input_iy; im := input_im; id := input_id; fd := input_fd; deltat := input_deltat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1672d6a71f0d69de).

- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L345)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraDtdb(date1 := input_date1; date2 := input_date2; ut := input_ut; elong := input_elong; u := input_u; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_491474806ca8e7d9).

- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L1029)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraDtf2d(scale := input_scale; iy := input_iy; im := input_im; id := input_id; ihr := input_ihr; imn := input_imn; sec := input_sec; d1 := input_d1; d2 := input_d2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14e353024bc3ffa7).

- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L379)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEpb(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cff463e139ba6d73).

- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3531)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEpb2jd(epb := input_epb; djm0 := input_djm0; djm := input_djm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1e81448e2b4dbbc3).

- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L385)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEpj(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2d019c8fcddcccef).

- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3543)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEpj2jd(epj := input_epj; djm0 := input_djm0; djm := input_djm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6020d808bfe2a7d3).

- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L3507)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraJd2cal(dj1 := input_dj1; dj2 := input_dj2; iy := input_iy; im := input_im; id := input_id; fd := input_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_306e36455a585a81).

- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3594)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraJdcalf(ndp := input_ndp; dj1 := input_dj1; dj2 := input_dj2; iymdf := input_iymdf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9ddad21dc7040360).

- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L3214)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTaitt(tai1 := input_tai1; tai2 := input_tai2; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_720b0ecd03d398dd).

- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2830)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTaiut1(tai1 := input_tai1; tai2 := input_tai2; dta := input_dta; ut11 := input_ut11; ut12 := input_ut12)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_69e08451d8750d34).

- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L3229)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTaiutc(tai1 := input_tai1; tai2 := input_tai2; utc1 := input_utc1; utc2 := input_utc2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da4fad6d481de084).

- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L3244)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTcbtdb(tcb1 := input_tcb1; tcb2 := input_tcb2; tdb1 := input_tdb1; tdb2 := input_tdb2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2bf88bd9a8ffa433).

- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L3259)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTcgtt(tcg1 := input_tcg1; tcg2 := input_tcg2; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_100cca20ceb1c1db).

- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L3274)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTdbtcb(tdb1 := input_tdb1; tdb2 := input_tdb2; tcb1 := input_tcb1; tcb2 := input_tcb2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_77b21084c415350d).

- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2847)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTdbtt(tdb1 := input_tdb1; tdb2 := input_tdb2; dtr := input_dtr; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9114d3b4d1f7bdd8).

- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L1081)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTf2a(s := input_s; ihour := input_ihour; imin := input_imin; sec := input_sec; rad := input_rad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1466c81d2dad6cc5).

- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L1064)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTf2d(s := input_s; ihour := input_ihour; imin := input_imin; sec := input_sec; days := input_days)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6a25e7f41335fe72).

- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L3289)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTttai(tt1 := input_tt1; tt2 := input_tt2; tai1 := input_tai1; tai2 := input_tai2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4b2d637c0c9698ed).

- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L3304)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTttcg(tt1 := input_tt1; tt2 := input_tt2; tcg1 := input_tcg1; tcg2 := input_tcg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e1226554e9e2cfe1).

- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2881)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTttdb(tt1 := input_tt1; tt2 := input_tt2; dtr := input_dtr; tdb1 := input_tdb1; tdb2 := input_tdb2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1cb9cb9f27cba9bc).

- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2864)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTtut1(tt1 := input_tt1; tt2 := input_tt2; dt := input_dt; ut11 := input_ut11; ut12 := input_ut12)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0544b8941b15bf93).

- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2915)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraUt1tai(ut11 := input_ut11; ut12 := input_ut12; dta := input_dta; tai1 := input_tai1; tai2 := input_tai2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f9f4c81d988afe20).

- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2898)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraUt1tt(ut11 := input_ut11; ut12 := input_ut12; dt := input_dt; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d352980bb2e0c9e8).

- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2932)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraUt1utc(ut11 := input_ut11; ut12 := input_ut12; dut1 := input_dut1; utc1 := input_utc1; utc2 := input_utc2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f3b8a0f419dad119).

- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L3319)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraUtctai(utc1 := input_utc1; utc2 := input_utc2; tai1 := input_tai1; tai2 := input_tai2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_43b09af049d9ef69).

- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2949)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraUtcut1(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; ut11 := input_ut11; ut12 := input_ut12)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L420)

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

  **Форма вызова:**

  ```lm2
  astro\erfa\eraA2af(ndp := input_ndp; angle := input_angle; sign := input_sign; idmsf := input_idmsf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L442) · [erfa.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bde448c0023b3706).

- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2749)

  Astronomy/HorizonEquatorial

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAe2hd(az := input_az; el := input_el; phi := input_phi; ha := input_ha; dec := input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L423) · [erfa.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f1f961242d064650).

- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L1047)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAf2a(s := input_s; ideg := input_ideg; iamin := input_iamin; asec := input_asec; rad := input_rad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4129ce2fef72493d).

- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L205)

  **Пример LMX:**

  ```lm2
  astro\erfa\eraAnp(-0.1)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 6.183185307179587. Пример не запускался (NOT_RUN).

  Источник: [erfa.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d75e5c4f7bf302fb).

- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L210)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAnpm(a := input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f8c98d4361137977).

- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L470)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFapa03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_655d1eda1c937779).

- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2797)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraHd2ae(ha := input_ha; dec := input_dec; phi := input_phi; az := input_az; el := input_el)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c1d9a23f88e92484).

- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L410)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraHd2pa(ha := input_ha; dec := input_dec; phi := input_phi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ce86a33a043a00e4).

- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L154)

  VectorMatrix/SeparationAndAngle

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPap(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L484) · [erfa.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a0caf67b36370b1e).

- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L225)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPas(al := input_al; ap := input_ap; bl := input_bl; bp := input_bp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L486)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_55eb6951dec08043).

- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2607)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRefco(phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; refa := input_refa; refb := input_refb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b00c1b2a57321d9b).

- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L167)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraSepp(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_790e032e5187fc2c).

- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L233)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraSeps(al := input_al; ap := input_ap; bl := input_bl; bp := input_bp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L488)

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
            return: astro\eraAnp(a := a)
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

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApcg(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9641288de014e81e).

- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2999)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApcg13(date1 := input_date1; date2 := input_date2; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c18a7e65781cbb04).

- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1380)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApci(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; x := input_x; y := input_y; s := input_s; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b1ce12b61a28f528).

- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L3047)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApci13(date1 := input_date1; date2 := input_date2; astrom := input_astrom; eo := input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f752eef5efb3ff57).

- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1357)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApco(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; x := input_x; y := input_y; s := input_s; theta := input_theta; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; sp := input_sp; refa := input_refa; refb := input_refb; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2cabe8723cb5562f).

- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1994)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApco13(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; astrom := input_astrom; eo := input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6392f7b04d673f98).

- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1299)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApcs(date1 := input_date1; date2 := input_date2; pv := input_pv; ebpv := input_ebpv; ehp := input_ehp; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_11f913ec19c559ef).

- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1395)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApcs13(date1 := input_date1; date2 := input_date2; pv := input_pv; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b997d9b7d2b39929).

- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L2217)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApio(sp := input_sp; theta := input_theta; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; refa := input_refa; refb := input_refb; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1b652591afe78167).

- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L2134)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraApio13(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7d16dc7a278e65c0).

- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L2246)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtci13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; date1 := input_date1; date2 := input_date2; ri := input_ri; di := input_di; eo := input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9b9506036c1f2dc4).

- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2351)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtciq(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; ri := input_ri; di := input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6de117ee0c709430).

- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2302)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtciqn(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; n := input_n; b := input_b; ri := input_ri; di := input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e79a904e5f5a16e2).

- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L3064)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtciqz(rc := input_rc; dc := input_dc; astrom := input_astrom; ri := input_ri; di := input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e2f7313009c21a01).

- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L2190)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtco13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob; eo := input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff2ea1a979a80e1f).

- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2684)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtic13(ri := input_ri; di := input_di; date1 := input_date1; date2 := input_date2; rc := input_rc; dc := input_dc; eo := input_eo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3697f0fcb511338c).

- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L3080)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAticq(ri := input_ri; di := input_di; astrom := input_astrom; rc := input_rc; dc := input_dc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7e1fa7c37acdbbbe).

- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L3032)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAticqn(ri := input_ri; di := input_di; astrom := input_astrom; n := input_n; b := input_b; rc := input_rc; dc := input_dc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_677019739754799e).

- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L2100)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtio13(ri := input_ri; di := input_di; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eca2081316433be3).

- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L3103)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtioq(ri := input_ri; di := input_di; astrom := input_astrom; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3f2da91d5d49571).

- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L978)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtoi13(type := input_type; ob1 := input_ob1; ob2 := input_ob2; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; ri := input_ri; di := input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4bc39aa12870d107).

- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L895)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtoiq(type := input_type; ob1 := input_ob1; ob2 := input_ob2; astrom := input_astrom; ri := input_ri; di := input_di)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d852a2cf08b186c0).

- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1446)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2i00a(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0d6bcb59a4b60397).

- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1453)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2i00b(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b926a4079219f0dd).

- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1460)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2i06a(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a604c98d74210608).

- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1556)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2ibpn(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn; rc2i := input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eefcf8047ca96e1b).

- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1723)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2ixy(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; rc2i := input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bd77b5e2a75decb6).

- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1677)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2ixys(x := input_x; y := input_y; s := input_s; rc2i := input_rc2i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3985e7f0805b1e70).

- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L861)

  VectorMatrix/SphericalCartesian

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2s(p := input_p; theta := input_theta; phi := input_phi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L490) · [erfa.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e197142b743eb051).

- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1839)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2t00a(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d026b92b33e5e607).

- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1850)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2t00b(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80cce4532c2f5aa0).

- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1861)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2t06a(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_322d0f7f73d34ac8).

- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L735)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2tcio(rc2i := input_rc2i; era := input_era; rpom := input_rpom; rc2t := input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20856b3514f7a915).

- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L721)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2teqx(rbpn := input_rbpn; gst := input_gst; rpom := input_rpom; rc2t := input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffbb72c297b40898).

- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1934)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2tpe(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; dpsi := input_dpsi; deps := input_deps; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8e722688b787874).

- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1958)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraC2txy(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; x := input_x; y := input_y; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aaa8b17238543440).

- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3708)

  Astronomy/GeodeticGeocentric

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEform(n := input_n; a := input_a; f := input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L379) · [erfa.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c754ba51202fdf5).

- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2383)

  Astronomy/StarCatalogs

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFk425(r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950; p1950 := input_p1950; v1950 := input_v1950; r2000 := input_r2000; d2000 := input_d2000; dr2000 := input_dr2000; dd2000 := input_dd2000; p2000 := input_p2000; v2000 := input_v2000)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L328) · [erfa.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_80a86ba93eaa0b89).

- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2813)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFk45z(r1950 := input_r1950; d1950 := input_d1950; bepoch := input_bepoch; r2000 := input_r2000; d2000 := input_d2000)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b68a9880a1b134c6).

- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2413)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFk524(r2000 := input_r2000; d2000 := input_d2000; dr2000 := input_dr2000; dd2000 := input_dd2000; p2000 := input_p2000; v2000 := input_v2000; r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950; p1950 := input_p1950; v1950 := input_v1950)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cdacf2dd329e4716).

- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2443)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFk52h(r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5; px5 := input_px5; rv5 := input_rv5; rh := input_rh; dh := input_dh; drh := input_drh; ddh := input_ddh; pxh := input_pxh; rvh := input_rvh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_aedb50d0e2d979ca).

- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2970)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFk54z(r2000 := input_r2000; d2000 := input_d2000; bepoch := input_bepoch; r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61666c86b501ed2e).

- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L632)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFk5hip(r5h := input_r5h; s5h := input_s5h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e7131031ffefe61).

- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2625)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFk5hz(r5 := input_r5; d5 := input_d5; date1 := input_date1; date2 := input_date2; rh := input_rh; dh := input_dh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9e7dcf4d5f6e6ec4).

- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L3185)

  Astronomy/GalacticCoordinates

  **Форма вызова:**

  ```lm2
  astro\erfa\eraG2icrs(dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L375) · [erfa.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L376)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a89ac616fdf1860).

- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3561)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGc2gd(n := input_n; xyz := input_xyz; elong := input_elong; phi := input_phi; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9319bd88f71867a4).

- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1648)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGc2gde(a := input_a; f := input_f; xyz := input_xyz; elong := input_elong; phi := input_phi; height := input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38e80c6131081f35).

- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3612)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGd2gc(n := input_n; elong := input_elong; phi := input_phi; height := input_height; xyz := input_xyz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_001e11d2b327849b).

- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1776)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGd2gce(a := input_a; f := input_f; elong := input_elong; phi := input_phi; height := input_height; xyz := input_xyz)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8a269af365036b05).

- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2473)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraH2fk5(rh := input_rh; dh := input_dh; drh := input_drh; ddh := input_ddh; pxh := input_pxh; rvh := input_rvh; r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5; px5 := input_px5; rv5 := input_rv5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L353)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c42ee8ccb204c2c7).

- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2707)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraHfk5z(rh := input_rh; dh := input_dh; date1 := input_date1; date2 := input_date2; r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9cf81620e119b33).

- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L3199)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraIcrs2g(dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d0f1c8dab6ba3b1b).

- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1595)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS2c(theta := input_theta; phi := input_phi; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_00e949a4d10d7562).

- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1706)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS2p(theta := input_theta; phi := input_phi; r := input_r; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3c83e5d66dd6caa0).

- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1818)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS2pv(theta := input_theta; phi := input_phi; r := input_r; td := input_td; pd := input_pd; rd := input_rd; pv := input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b60d234589f2793a).

- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1280)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS2xpv(s1 := input_s1; s2 := input_s2; pv := input_pv; spv := input_spv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L517)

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

  **Форма вызова:**

  ```lm2
  astro\erfa\eraBp00(date1 := input_date1; date2 := input_date2; rb := input_rb; rp := input_rp; rbp := input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0f1392ca24809929).

- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1582)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraBp06(date1 := input_date1; date2 := input_date2; rb := input_rb; rp := input_rp; rbp := input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cae8a0298ff8d917).

- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L748)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraBpn2xy(rbpn := input_rbpn; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e6cd1feb1ba521aa).

- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L326)

  Астрономия/RotationAndTime

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEe00(date1 := input_date1; date2 := input_date2; epsa := input_epsa; dpsi := input_dpsi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L303) · [erfa.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22796729158b9a98).

- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L244)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEe00a(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7b97cc4d4fbe88d2).

- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L250)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEe00b(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_15fdbada9272dd7e).

- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L256)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEe06a(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_886720143bbb84d1).

- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L262)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEect00(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_168114aa60da3dfd).

- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L268)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEo06a(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5bb57e8fb25c33c).

- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L706)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEors(rnpb := input_rnpb; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c424759edced09b1).

- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L391)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEra00(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0dc6ed437c19e835).

- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L517)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGmst00(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_935565e21b67b9de).

- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L525)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGmst06(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53e5e20ffcb5d3f3).

- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L397)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGmst82(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eda3c471c61a9754).

- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L533)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGst00a(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_20d4792532a4304b).

- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L496)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGst00b(uta := input_uta; utb := input_utb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_36a43bea025a80f9).

- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1756)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGst06(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb; rnpb := input_rnpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8489185266070a3).

- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L541)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGst06a(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7ff690c64216005a).

- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L502)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGst94(uta := input_uta; utb := input_utb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a1706a175bf5c7d5).

- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L3118)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNut00a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_65927e5a5251823d).

- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L3126)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNut00b(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_44ac6eb22c3f483c).

- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L3134)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNut06a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_993933c37341d545).

- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L3142)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNut80(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2c18d5b542494ebb).

- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1505)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNutm80(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bcd9d64dcb182e0b).

- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L280)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraObl06(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_cf96cef6d16df9e8).

- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L286)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraObl80(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d5faa0c84fc2ba63).

- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L847)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPn(p := input_p; r := input_r; u := input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_58a213635e1f3c33).

- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2500)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPn00(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_31173781bb289bc3).

- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L3397)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPn00a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_dd5b54774aeb471d).

- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L3411)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPn00b(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bbfb71eb1e1cf729).

- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2514)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPn06(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2b0c4287886e31d5).

- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L3425)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPn06a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f31af7d836933260).

- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1427)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPnm00a(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3a564a5b0ac52a3a).

- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1434)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPnm00b(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c3b1c88c57b0326e).

- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1541)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPnm06a(date1 := input_date1; date2 := input_date2; rnpb := input_rnpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_467676fb91f33166).

- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1529)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPnm80(date1 := input_date1; date2 := input_date2; rmatpn := input_rmatpn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bb18df9a705af6c8).

- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1691)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPom00(xp := input_xp; yp := input_yp; sp := input_sp; rpom := input_rpom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_630ad5a4c70b413d).

- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2664)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPrec76(date01 := input_date01; date02 := input_date02; date11 := input_date11; date12 := input_date12; zeta := input_zeta; z := input_z; theta := input_theta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_53ae70c91e9d5979).

- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L360)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS00(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_621d64311cdf694a).

- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L292)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS00a(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0afe551e5626306b).

- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L298)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS00b(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3ff6f16c46bab0df).

- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L368)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS06(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7dfbcb94d5e76607).

- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L304)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraS06a(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0ca2aeb745da2c50).

- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L310)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraSp00(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad401db7ee77dc28).

- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L3170)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraXy06(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d9a2cc0853c4b5fc).

- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L3352)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraXys00a(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13024ac1d68b8a86).

- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L3361)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraXys00b(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab74c5ba44fee39c).

- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L3370)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraXys06a(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L300)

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

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEpv00(date1 := input_date1; date2 := input_date2; pvh := input_pvh; pvb := input_pvb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L172) · [erfa.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a181ee2fab5178d3).

- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1223)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLd(bm := input_bm; p := input_p; q := input_q; e := input_e; em := input_em; dlim := input_dlim; p1 := input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e5e07e6896ff9648).

- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3578)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLdn(n := input_n; b := input_b; ob := input_ob; sc := input_sc; sn := input_sn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_60fe4944af12c910).

- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L792)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLdsun(p := input_p; e := input_e; em := input_em; p1 := input_p1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_10be2e4f54b9597d).

- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1249)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraMoon98(date1 := input_date1; date2 := input_date2; pv := input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_efc8851b3578c9d6).

- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2986)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPlan94(date1 := input_date1; date2 := input_date2; np := input_np; pv := input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2e4a79ca59c0ab83).

- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1909)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPmpx(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; pmt := input_pmt; pob := input_pob; pco := input_pco)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9146216701150a2b).

- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L2034)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPmsafe(ra1 := input_ra1; dec1 := input_dec1; pmr1 := input_pmr1; pmd1 := input_pmd1; px1 := input_px1; rv1 := input_rv1; ep1a := input_ep1a; ep1b := input_ep1b; ep2a := input_ep2a; ep2b := input_ep2b; ra2 := input_ra2; dec2 := input_dec2; pmr2 := input_pmr2; pmd2 := input_pmd2; px2 := input_px2; rv2 := input_rv2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a03069dffbf7f552).

- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L588)

  Astronomy/SpaceMotion

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvstar(pv := input_pv; ra := input_ra; dec := input_dec; pmr := input_pmr; pmd := input_pmd; px := input_px; rv := input_rv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L321) · [erfa.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_247e308844c15175).

- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L2054)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraStarpm(ra1 := input_ra1; dec1 := input_dec1; pmr1 := input_pmr1; pmd1 := input_pmd1; px1 := input_px1; rv1 := input_rv1; ep1a := input_ep1a; ep1b := input_ep1b; ep2a := input_ep2a; ep2b := input_ep2b; ra2 := input_ra2; dec2 := input_dec2; pmr2 := input_pmr2; pmd2 := input_pmd2; px2 := input_px2; rv2 := input_rv2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03ba7de34033ed33).

- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1798)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraStarpv(ra := input_ra; dec := input_dec; pmr := input_pmr; pmd := input_pmd; px := input_px; rv := input_rv; pv := input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L324)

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

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAb(pnat := input_pnat; v := input_v; s := input_s; bm1 := input_bm1; ppr := input_ppr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L60) · [erfa.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff365e3a0423b5da).

- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3518)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAper(theta := input_theta; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b994973c0d659b75).

- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L3011)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAper13(ut11 := input_ut11; ut12 := input_ut12; astrom := input_astrom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_da0fc0d436c2e8a7).

- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L2273)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtcc13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; date1 := input_date1; date2 := input_date2; ra := input_ra; da := input_da)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_35e679a3d0933544).

- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2327)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtccq(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; ra := input_ra; da := input_da)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f36dfcc0cef4539).

- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L937)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraAtoc13(type := input_type; ob1 := input_ob1; ob2 := input_ob2; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; rc := input_rc; dc := input_dc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_38f8cab91a6cb835).

- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3770)

  Астрономия/PrecNutPolar

  **Форма вызова:**

  ```lm2
  astro\erfa\eraBi00(dpsibi := input_dpsibi; depsbi := input_depsbi; dra := input_dra)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L194) · [erfa.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1382de5cd58da2b9).

- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L195)

  VectorMatrix/CopyExtendExtract

  **Форма вызова:**

  ```lm2
  astro\erfa\eraCp(p := input_p; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L457) · [erfa.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L458)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f257df4a71838d8e).

- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L49)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraCpv(pv := input_pv; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a7bf4f302bc16f0).

- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L105)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraCr(r := input_r; c := input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0c4ddeb7a8f5c811).

- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2553)

  Astronomy/EclipticCoordinates

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEceq06(date1 := input_date1; date2 := input_date2; dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L365) · [erfa.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5795082fb0d9b156).

- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1472)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEcm06(date1 := input_date1; date2 := input_date2; rm := input_rm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a140c0a9261f6966).

- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2571)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEqec06(date1 := input_date1; date2 := input_date2; dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22ac651c50c352a5).

- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L274)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraEqeq94(date1 := input_date1; date2 := input_date2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9de21b86113e84d5).

- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L420)

  Astronomy/FundamentalArgs

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFad03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L178) · [erfa.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_22047e155dbb40be).

- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L425)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFae03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5bf2fc2cec699fa1).

- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L430)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFaf03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5f8c48e8a8d6b6e7).

- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L435)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFaju03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_eb8db714fce43f5c).

- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L440)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFal03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d3fbc4ea010dd6ef).

- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L445)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFalp03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_464f30d393b4fe0d).

- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L450)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFama03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3356a2b1cb73824a).

- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L455)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFame03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L186)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d240f645b1163ca6).

- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L460)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFane03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ff8d4cffa8328b35).

- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L465)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFaom03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b61a57aed52c8178).

- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L475)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFasa03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fb7d125a0bace9bc).

- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L480)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFaur03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a40e58ed44e8337f).

- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L485)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFave03(t := input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a61f8622bd5a590f).

- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1739)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFw2m(gamb := input_gamb; phib := input_phib; psi := input_psi; eps := input_eps; r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4309205f39b217ca).

- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2589)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraFw2xy(gamb := input_gamb; phib := input_phib; psi := input_psi; eps := input_eps; x := input_x; y := input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_61da7f64009d3585).

- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3780)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraGetLeapSeconds(leapseconds := input_leapseconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfaextra.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a8c0d5ac95784893).

- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L90)

  VectorMatrix/Initialization

  **Форма вызова:**

  ```lm2
  astro\erfa\eraIr(r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L464) · [erfa.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7448f064615586d6).

- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2765)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLteceq(epj := input_epj; dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_07ff2b10d45d65c3).

- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1130)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLtecm(epj := input_epj; rm := input_rm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b0646f3beb0ed6da).

- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2781)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLteqec(epj := input_epj; dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_bc07d0569f2bfc6b).

- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1140)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLtp(epj := input_epj; rp := input_rp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b7f2f61b98cebd22).

- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1150)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLtpb(epj := input_epj; rpb := input_rpb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_8e021044852681f3).

- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1192)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLtpecl(epj := input_epj; vec := input_vec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d686904272bfb00e).

- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1202)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraLtpequ(epj := input_epj; veq := input_veq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_c98496e6d1d2fc6d).

- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1484)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNum00a(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_04dbe3231e82a72c).

- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1491)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNum00b(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46e1a617821dc77c).

- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1498)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNum06a(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7fb9df4aa33a644a).

- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1663)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraNumat(epsa := input_epsa; dpsi := input_dpsi; deps := input_deps; rmatn := input_rmatn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f7e99c4c45207030).

- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L3487)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraP06e(date1 := input_date1; date2 := input_date2; eps0 := input_eps0; psia := input_psia; oma := input_oma; bpa := input_bpa; bqa := input_bqa; pia := input_pia; bpia := input_bpia; epsa := input_epsa; chia := input_chia; za := input_za; zetaa := input_zetaa; thetaa := input_thetaa; pa := input_pa; gam := input_gam; phi := input_phi; psi := input_psi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e73dd73718b7d56b).

- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L819)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraP2pv(p := input_p; pv := input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_03f0bbbee1018129).

- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L876)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraP2s(p := input_p; theta := input_theta; phi := input_phi; r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fddd09db243795cd).

- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L3336)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPb06(date1 := input_date1; date2 := input_date2; bzeta := input_bzeta; bz := input_bz; btheta := input_btheta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0617d01ad64e9ba2).

- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L161)

  VectorMatrix/VectorOps

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPdp(a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L502) · [erfa.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_46012da0a9b23792).

- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L3444)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPfw06(date1 := input_date1; date2 := input_date2; gamb := input_gamb; phib := input_phib; psib := input_psib; epsa := input_epsa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a9fed392bd892dfa).

- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L176)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPm(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1211587f2ddd1f98).

- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1408)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPmat00(date1 := input_date1; date2 := input_date2; rbp := input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_725fd345760f7b12).

- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1415)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPmat06(date1 := input_date1; date2 := input_date2; rbp := input_rbp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e13128b09ebee9e1).

- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1517)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPmat76(date1 := input_date1; date2 := input_date2; rmatp := input_rmatp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_431601e72cc80bd3).

- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L118)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPmp(a := input_a; b := input_b; amb := input_amb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_89c0a274ef433bf9).

- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L130)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPpp(a := input_a; b := input_b; apb := input_apb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5aea49dd05f0f6a2).

- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L834)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPpsp(a := input_a; s := input_s; b := input_b; apsb := input_apsb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_14a5de8fcc65b38e).

- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L3156)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPr00(date1 := input_date1; date2 := input_date2; dpsipr := input_dpsipr; depspr := input_depspr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b711333f615992c4).

- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L552)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPv2p(pv := input_pv; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ccea65c4d349e75f).

- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L608)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPv2s(pv := input_pv; theta := input_theta; phi := input_phi; r := input_r; td := input_td; pd := input_pd; rd := input_rd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_72c52fa57a85e345).

- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L565)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvdpv(a := input_a; b := input_b; adb := input_adb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_924e83b3e06c27a0).

- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L621)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvm(pv := input_pv; r := input_r; s := input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_f30f3d104f504308).

- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L15)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvmpv(a := input_a; b := input_b; amb := input_amb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1650c429e91e1fce).

- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L27)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvppv(a := input_a; b := input_b; apb := input_apb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fc091eb467fb53e6).

- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1884)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvtob(elong := input_elong; phi := input_phi; height := input_height; xp := input_xp; yp := input_yp; sp := input_sp; theta := input_theta; pv := input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6f80fdd849af0442).

- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1107)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvu(dt := input_dt; pv := input_pv; upv := input_upv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_6255a08c7a492a19).

- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1094)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvup(dt := input_dt; pv := input_pv; p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_173cbac2f675ecbe).

- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L39)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPvxpv(a := input_a; b := input_b; axb := input_axb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_62a289c32c42fc7f).

- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L142)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraPxp(a := input_a; b := input_b; axb := input_axb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_914b5519b824f9c3).

- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L643)

  VectorMatrix/RotationVectors

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRm2v(r := input_r; w := input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L480) · [erfa.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_0003c13aa1446c24).

- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L759)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRv2m(w := input_w; r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1aad26e2bf9fe3b5).

- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1161)

  VectorMatrix/BuildRotations

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRx(phi := input_phi; r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L452) · [erfa.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ffafccf0aa489ca5).

- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L682)

  VectorMatrix/MatrixVectorProducts

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRxp(r := input_r; p := input_p; rp := input_rp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L474) · [erfa.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_13a0b2a5781299af).

- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L656)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRxpv(r := input_r; pv := input_pv; rpv := input_rpv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_d4b1dfb196dac001).

- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L71)

  VectorMatrix/MatrixOps

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRxr(a := input_a; b := input_b; atb := input_atb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L470) · [erfa.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_9d724135dc16fb82).

- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1181)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRy(theta := input_theta; r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2878fa4197ef9687).

- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1171)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraRz(psi := input_psi; r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_7af55ce6e6145a79).

- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3719)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraSetLeapSeconds(leapseconds := input_leapseconds; count := input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfaextra.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ad160e1e554f91c6).

- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3729)

  * Возвращает соответствующую версию SOFA, * как определено в configure.ac * в строковом format.

  **Форма вызова:**

  ```lm2
  astro\erfa\eraSofaVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L57) · [erfaextra.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_829cb52971946b97).

- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1236)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraSxp(s := input_s; p := input_p; sp := input_sp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_3e7ffb75bee67400).

- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1119)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraSxpv(s := input_s; pv := input_pv; spv := input_spv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_013c165b836e2c08).

- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2731)

  Астрономия/Гномоника

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTpors(xi := input_xi; eta := input_eta; a := input_a; b := input_b; a01 := input_a01; b01 := input_b01; a02 := input_a02; b02 := input_b02)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L430) · [erfa.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_ab7954310ea5d9d6).

- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1613)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTporv(xi := input_xi; eta := input_eta; v := input_v; v01 := input_v01; v02 := input_v02)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L433)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a55945cd2b0f7321).

- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2643)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTpsts(xi := input_xi; eta := input_eta; a0 := input_a0; b0 := input_b0; a := input_a; b := input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_199e0fdcff3ffb67).

- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1628)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTpstv(xi := input_xi; eta := input_eta; v0 := input_v0; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1a3f84e6700c045c).

- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2534)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTpxes(a := input_a; b := input_b; a0 := input_a0; b0 := input_b0; xi := input_xi; eta := input_eta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fccf0ba41cb92f11).

- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L808)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTpxev(v := input_v; v0 := input_v0; xi := input_xi; eta := input_eta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_2748d3262367a39b).

- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L81)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTr(r := input_r; rt := input_rt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fe6e091c5096977d).

- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L694)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTrxp(r := input_r; p := input_p; trp := input_trp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_e40fc85faea00690).

- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L668)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraTrxpv(r := input_r; pv := input_pv; trpv := input_trpv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_39e7252d42c6300e).

- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3735)

  * Возвращает версию пакета, * как определено в configure.ac * в строковом format.

  **Форма вызова:**

  ```lm2
  astro\erfa\eraVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaversion.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaversion.c#L9) · [erfaextra.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_a3fc426a4cda2cba).

- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3744)

  * Возвращает основную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова:**

  ```lm2
  astro\erfa\eraVersionMajor()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L36) · [erfaextra.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b4865be6302a62a2).

- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3750)

  * Возвращает микроверсию пакета * как определено в configure.ac * как integer

  **Форма вызова:**

  ```lm2
  astro\erfa\eraVersionMicro()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L50) · [erfaextra.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_fdd537f651c29220).

- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3756)

  * Возвращает дополнительную версию пакета, * как определено в configure.ac * как integer.

  **Форма вызова:**

  ```lm2
  astro\erfa\eraVersionMinor()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [erfaextra.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L43) · [erfaextra.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_1912fd28910e6539).

- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L184)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraZp(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_4066e082bc59350a).

- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L57)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraZpv(pv := input_pv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_5d0bd9d99c1e60d3).

- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L95)

  **Форма вызова:**

  ```lm2
  astro\erfa\eraZr(r := input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [erfa.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#method-capi_b944969d956b00fb).

[Все группы операторов](../operators.ru.md)
