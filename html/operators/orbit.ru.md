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

- [`orbit\dpper`](../../docs/core_catalog/bindings/orbit.lm2#L124)

  -----------------------------------------------------------------------------

  **Форма вызова [`dpper`](../../docs/core_catalog/bindings/orbit.lm2#L124):**

  ```lm2
  orbit\sgp4\dpper(input_e3 input_ee2 input_peo input_pgho input_pho input_pinco input_plo input_se2 input_se3 input_sgh2 input_sgh3 input_sgh4 input_sh2 input_sh3 input_si2 input_si3 input_sl2 input_sl3 input_sl4 input_t input_xgh2 input_xgh3 input_xgh4 input_xh2 input_xh3 input_xi2 input_xi3 input_xl2 input_xl3 input_xl4 input_zmol input_zmos input_init input_rec input_opsmode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-130)

  Источник: [SGP4.c:63](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L63) · [SGP4.h:251](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_e5b083b5177ef7f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: dpper](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L251)

- [`orbit\dscom`](../../docs/core_catalog/bindings/orbit.lm2#L148)

  -----------------------------------------------------------------------------

  **Форма вызова [`dscom`](../../docs/core_catalog/bindings/orbit.lm2#L148):**

  ```lm2
  orbit\sgp4\dscom(input_epoch input_ep input_argpp input_tc input_inclp input_nodep input_np input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-331)

  Источник: [SGP4.c:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L263) · [SGP4.h:260](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_9b9904d9db6a9cfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: dscom](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L260)

- [`orbit\dsinit`](../../docs/core_catalog/bindings/orbit.lm2#L162)

  -----------------------------------------------------------------------------

  **Форма вызова [`dsinit`](../../docs/core_catalog/bindings/orbit.lm2#L162):**

  ```lm2
  orbit\sgp4\dsinit(input_tc input_xpidot input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-594)

  Источник: [SGP4.c:513](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L513) · [SGP4.h:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_fb4d76cc4ddbd5fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: dsinit](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L263)

- [`orbit\dspace`](../../docs/core_catalog/bindings/orbit.lm2#L185)

  -----------------------------------------------------------------------------

  **Форма вызова [`dspace`](../../docs/core_catalog/bindings/orbit.lm2#L185):**

  ```lm2
  orbit\sgp4\dspace(input_tc input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-874)

  Источник: [SGP4.c:801](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L801) · [SGP4.h:265](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_3ed810363f5a1837).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: dspace](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L265)

- [`orbit\getgravconst`](../../docs/core_catalog/bindings/orbit.lm2#L221)

  -----------------------------------------------------------------------------

  **Форма вызова [`getgravconst`](../../docs/core_catalog/bindings/orbit.lm2#L221):**

  ```lm2
  orbit\sgp4\getgravconst(input_whichconst input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1859)

  Источник: [SGP4.c:1829](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1829) · [SGP4.h:273](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_335838512bf0a658).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: getgravconst](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L273)

- [`orbit\gstime`](../../docs/core_catalog/bindings/orbit.lm2#L33)

  -----------------------------------------------------------------------------

  **Пример LMX:**

  ```lm2
  orbit\sgp4\gstime(2451545.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4.894961212823059. Пример не запускался (NOT_RUN).

  **Форма вызова [`gstime`](../../docs/core_catalog/bindings/orbit.lm2#L33):**

  ```lm2
  orbit\sgp4\gstime(input_jdut1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1928)

  Источник: [SGP4.c:1902](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1902) · [SGP4.h:275](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_321d925afa0ec545).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: gstime](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L275)

- [`orbit\initl`](../../docs/core_catalog/bindings/orbit.lm2#L174)

  -----------------------------------------------------------------------------

  **Форма вызова [`initl`](../../docs/core_catalog/bindings/orbit.lm2#L174):**

  ```lm2
  orbit\sgp4\initl(input_epoch input_rec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1066)

  Источник: [SGP4.c:1013](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1013) · [SGP4.h:267](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_c8c3fa1d86f6a2b3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: initl](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L267)

- [`orbit\jday`](../../docs/core_catalog/bindings/orbit.lm2#L209)

  -----------------------------------------------------------------------------

  **Форма вызова [`jday`](../../docs/core_catalog/bindings/orbit.lm2#L209):**

  ```lm2
  orbit\sgp4\jday(input_year input_mon input_day input_hr input_minute input_sec input_jd input_jdfrac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1977)

  Источник: [SGP4.c:1944](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1944) · [SGP4.h:277](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_66143cc0ee8ca1e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: jday](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L277)

- [`orbit\sgp4_call`](../../docs/core_catalog/bindings/orbit.lm2#L238)

  -----------------------------------------------------------------------------

  **Форма вызова [`sgp4`](../../docs/core_catalog/bindings/orbit.lm2#L238):**

  ```lm2
  orbit\sgp4\sgp4(input_satrec input_tsince input_r input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1543)

  Источник: [SGP4.c:1456](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1456) · [SGP4.h:271](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_8d2e944f9c998fbb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: sgp4](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L271)

- [`orbit\sgp4init`](../../docs/core_catalog/bindings/orbit.lm2#L46)

  -----------------------------------------------------------------------------

  **Форма вызова [`sgp4init`](../../docs/core_catalog/bindings/orbit.lm2#L46):**

  ```lm2
  orbit\sgp4\sgp4init(input_opsmode input_satrec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [SGP4.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1211)

  Источник: [SGP4.c:1129](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1129) · [SGP4.h:269](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_e57a6d2055f8f964).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: sgp4init](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L269)

<a id="example-capi_321d925afa0ec545"></a>
### Пример: `orbit\gstime`

Вычисление гринвичского звёздного угла в радианах для юлианской даты 2451545.0.

```lm2
Examples:
    usage:
        double: jdut1 2451545.0
        return: double
        run:
            return: orbit\gstime(jdut1)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_orbits_sgp4\Examples\usage\run()
```

Условия этого примера:

- The input is a UT1 Julian date, not a Unix timestamp or UTC date string.

Проверка ожидает нативный результат: `4.894961212823059 ± 0.000000000001`.

[Пример LMX](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2#L43) · [Проверка LMX](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2#L55)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-elements"></a>
## Элементы орбиты и время

| Аргументы | Назначение и использование |
| --- | --- |
| `tle`, `line1`, `line2` | Структура орбиты и две строки TLE, из которых она заполняется. |
| `minutesAfterEpoch`, `millisSince1970` | Момент вычисления: минуты после эпохи TLE либо миллисекунды после Unix epoch. |
| `r`, `v` | Выходные массивы из трёх координат: km и km/s. |
| `rec`, `str` | Состояние орбиты и текст эпохи TLE для `parseEpoch`. |

- [`orbit\getRV`](../../docs/core_catalog/bindings/orbit.lm2#L265)

  **Форма вызова [`getRV`](../../docs/core_catalog/bindings/orbit.lm2#L265):**

  ```lm2
  orbit\sgp4\getRV(input_tle input_minutesAfterEpoch input_r input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [TLE.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-173)

  Источник: [TLE.h:34](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_140d403250088d3c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: getRV](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L34)

- [`orbit\getRVForDate`](../../docs/core_catalog/bindings/orbit.lm2#L280)

  **Форма вызова [`getRVForDate`](../../docs/core_catalog/bindings/orbit.lm2#L280):**

  ```lm2
  orbit\sgp4\getRVForDate(input_tle input_millisSince1970 input_r input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [TLE.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-166)

  Источник: [TLE.h:32](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_11f80119cd8d76ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: getRVForDate](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L32)

- [`orbit\parseEpoch`](../../docs/core_catalog/bindings/orbit.lm2#L250)

  **Форма вызова [`parseEpoch`](../../docs/core_catalog/bindings/orbit.lm2#L250):**

  ```lm2
  orbit\sgp4\parseEpoch(input_rec input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [TLE.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-90)

  Источник: [TLE.h:30](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_0a7762e8915ff483).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: parseEpoch](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L30)

- [`orbit\parseLines`](../../docs/core_catalog/bindings/orbit.lm2#L293)

  **Форма вызова [`parseLines`](../../docs/core_catalog/bindings/orbit.lm2#L293):**

  ```lm2
  orbit\sgp4\parseLines(input_tle input_line1 input_line2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [TLE.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-16)

  Источник: [TLE.h:28](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#method-capi_d70ec05929b7d3cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Репозиторий: sgp4: parseLines](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L28)

[Все группы операторов](../operators.ru.md)
