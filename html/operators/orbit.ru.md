# Орбиты

Орбиты — библиотека SGP4.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `orbit`.

Пара строк TLE задаёт элементы орбиты и эпоху. После разбора и инициализации SGP4 вычисляет положение и скорость для нужного времени; функции календаря и звёздного времени подготавливают временные аргументы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SGP4 | [Справка](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/orbit.lm2#L4) | Расчёт движения спутников и вспомогательные операции, включая гринвичское звёздное время по юлианской дате UT1. |

## Содержание

- [Расчёт положения на орбите](#purpose-propagation)
- [Элементы орбиты и время](#purpose-elements)

<a id="purpose-propagation"></a>
## Расчёт положения на орбите

| Аргументы | Назначение и использование |
| --- | --- |
| `rec`, `satrec` | Подготовленное состояние SGP4 с элементами орбиты и выбранными гравитационными константами; вычисление обновляет рабочие поля. |
| `tsince`, `tc` | Время относительно эпохи орбиты в минутах в процедурах распространения. |
| `r`, `v` | Выходные массивы по три координаты: положение в km, скорость в km/s. |
| `epoch`, `opsmode` | Эпоха и выбранный режим SGP4 при инициализации. |

- [`orbit\dpper`](../../docs/core_catalog/bindings/orbit.lm2#L104)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\dpper(e3 := input_e3; ee2 := input_ee2; peo := input_peo; pgho := input_pgho; pho := input_pho; pinco := input_pinco; plo := input_plo; se2 := input_se2; se3 := input_se3; sgh2 := input_sgh2; sgh3 := input_sgh3; sgh4 := input_sgh4; sh2 := input_sh2; sh3 := input_sh3; si2 := input_si2; si3 := input_si3; sl2 := input_sl2; sl3 := input_sl3; sl4 := input_sl4; t := input_t; xgh2 := input_xgh2; xgh3 := input_xgh3; xgh4 := input_xgh4; xh2 := input_xh2; xh3 := input_xh3; xi2 := input_xi2; xi3 := input_xi3; xl2 := input_xl2; xl3 := input_xl3; xl4 := input_xl4; zmol := input_zmol; zmos := input_zmos; init := input_init; rec := input_rec; opsmode := input_opsmode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:63](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L63) · [SGP4.h:251](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_e5b083b5177ef7f8).

- [`orbit\dscom`](../../docs/core_catalog/bindings/orbit.lm2#L128)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\dscom(epoch := input_epoch; ep := input_ep; argpp := input_argpp; tc := input_tc; inclp := input_inclp; nodep := input_nodep; np := input_np; rec := input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L263) · [SGP4.h:260](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_9b9904d9db6a9cfc).

- [`orbit\dsinit`](../../docs/core_catalog/bindings/orbit.lm2#L142)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\dsinit(tc := input_tc; xpidot := input_xpidot; rec := input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:513](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L513) · [SGP4.h:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_fb4d76cc4ddbd5fc).

- [`orbit\dspace`](../../docs/core_catalog/bindings/orbit.lm2#L165)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\dspace(tc := input_tc; rec := input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:801](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L801) · [SGP4.h:265](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_3ed810363f5a1837).

- [`orbit\getgravconst`](../../docs/core_catalog/bindings/orbit.lm2#L201)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\getgravconst(whichconst := input_whichconst; rec := input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:1829](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1829) · [SGP4.h:273](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_335838512bf0a658).

- [`orbit\gstime`](../../docs/core_catalog/bindings/orbit.lm2#L13)

  -----------------------------------------------------------------------------

  **Пример LMX:**

  ```lm2
  orbit\sgp4\gstime(2451545.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4.894961212823059. Пример не запускался (NOT_RUN).

  Источник: [SGP4.c:1902](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1902) · [SGP4.h:275](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_321d925afa0ec545).

- [`orbit\initl`](../../docs/core_catalog/bindings/orbit.lm2#L154)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\initl(epoch := input_epoch; rec := input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:1013](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1013) · [SGP4.h:267](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_c8c3fa1d86f6a2b3).

- [`orbit\jday`](../../docs/core_catalog/bindings/orbit.lm2#L189)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\jday(year := input_year; mon := input_mon; day := input_day; hr := input_hr; minute := input_minute; sec := input_sec; jd := input_jd; jdfrac := input_jdfrac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:1944](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1944) · [SGP4.h:277](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_66143cc0ee8ca1e7).

- [`orbit\sgp4_call`](../../docs/core_catalog/bindings/orbit.lm2#L218)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\sgp4(satrec := input_satrec; tsince := input_tsince; r := input_r; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:1456](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1456) · [SGP4.h:271](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_8d2e944f9c998fbb).

- [`orbit\sgp4init`](../../docs/core_catalog/bindings/orbit.lm2#L26)

  -----------------------------------------------------------------------------

  **Форма вызова:**

  ```lm2
  orbit\sgp4\sgp4init(opsmode := input_opsmode; satrec := input_satrec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SGP4.c:1129](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1129) · [SGP4.h:269](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_e57a6d2055f8f964).

<a id="example-capi_321d925afa0ec545"></a>
### Пример: `orbit\gstime`

Вычисление гринвичского звёздного угла в радианах для юлианской даты 2451545.0.

```lm2
Examples:
    usage:
        double: jdut1 2451545.0
        return: double
        run:
            return: orbit\gstime(jdut1 := jdut1)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_orbits_sgp4\Examples\usage\run()
```

Условия этого примера:

- The input is a UT1 Julian date, not a Unix timestamp or UTC date string.

Проверка ожидает нативный результат: `4.894961212823059 ± 0.000000000001`.

[Пример LMX](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-elements"></a>
## Элементы орбиты и время

| Аргументы | Назначение и использование |
| --- | --- |
| `tle`, `line1`, `line2` | Структура орбиты и две строки TLE, из которых она заполняется. |
| `minutesAfterEpoch`, `millisSince1970` | Момент вычисления: минуты после эпохи TLE либо миллисекунды после Unix epoch. |
| `r`, `v` | Выходные массивы из трёх координат: km и km/s. |
| `rec`, `str` | Состояние орбиты и текст эпохи TLE для `parseEpoch`. |

- [`orbit\getRV`](../../docs/core_catalog/bindings/orbit.lm2#L260)

  **Форма вызова:**

  ```lm2
  orbit\sgp4\getRV(tle := input_tle; minutesAfterEpoch := input_minutesAfterEpoch; r := input_r; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [TLE.h:34](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_140d403250088d3c).

- [`orbit\getRVForDate`](../../docs/core_catalog/bindings/orbit.lm2#L245)

  **Форма вызова:**

  ```lm2
  orbit\sgp4\getRVForDate(tle := input_tle; millisSince1970 := input_millisSince1970; r := input_r; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [TLE.h:32](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_11f80119cd8d76ac).

- [`orbit\parseEpoch`](../../docs/core_catalog/bindings/orbit.lm2#L230)

  **Форма вызова:**

  ```lm2
  orbit\sgp4\parseEpoch(rec := input_rec; str := input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [TLE.h:30](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_0a7762e8915ff483).

- [`orbit\parseLines`](../../docs/core_catalog/bindings/orbit.lm2#L273)

  **Форма вызова:**

  ```lm2
  orbit\sgp4\parseLines(tle := input_tle; line1 := input_line1; line2 := input_line2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [TLE.h:28](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_d70ec05929b7d3cb).

[Все группы операторов](../operators.ru.md)
