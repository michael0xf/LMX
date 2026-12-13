# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\bigint`.

Длинные целые и рациональные числа имеют собственное хранилище. Инициализируйте входы и назначение, выполните преобразование или арифметику, затем освободите каждый созданный объект. Размер текстового буфера определяется выбранным основанием записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTomMath | [Справка](../../docs/core_catalog/bindings/base_libtommath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L1776) | Знаковые целые произвольной точности с явной инициализацией и освобождением. |
| imath | [Справка](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L13) | Целая и рациональная арифметика произвольной точности с явной нативной инициализацией и освобождением. |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Делимость, простые числа и комбинаторика](#purpose-number-theory)
- [Случайные числа и распределения](#purpose-random)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-rational"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `Q` | Рациональное число с целым числителем и ненулевым знаменателем. |
| `numer`, `denom`, `num`, `den`, `ipart`, `fpart`, `z` | Числитель/знаменатель либо части десятичной записи; getters копируют требуемую часть в `z`, формы `_ref` возвращают адрес внутреннего числа. |
| `str`, `end`, `radix`, `limit` | Текст, позиция окончания разбора, основание записи и вместимость выходного буфера. |
| `prec`, `round` | Число дробных знаков и режим округления при десятичном представлении. |

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1275)

  Вернуть pointer на знаменатель.

  **Форма вызова [`MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1275):**

  ```lm2
  number\bigint\imath\MP_DENOM_P(input_Q)
  ```

  **Реализация в заголовке:** [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

  Источник: [imrat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-46) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269) · [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6c029f92d5d97c0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:47 (imath: MP_DENOM_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1281)

  Вернуть pointer на числитель.

  **Форма вызова [`MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1281):**

  ```lm2
  number\bigint\imath\MP_NUMER_P(input_Q)
  ```

  **Реализация в заголовке:** [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

  Источник: [imrat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-43) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269) · [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2066ad8a01c5a038).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:44 (imath: MP_NUMER_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [Адаптер LMX: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L633)

  Сообщает длину в byte buffer, необходимого для преобразования `r` с помощью function `mp_rat_to_decimal()` с указанными `radix` и `prec`. Оценка размера buffer может немного превышать фактическую требуемую емкость.

  **Форма вызова [`mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L633):**

  ```lm2
  number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
  ```

  **Реализация C:** [imrat.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-642)

  Источник: [imrat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-622) · [imrat.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-622)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_936f8596980e70a6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:243 (imath: mp_rat_decimal_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-622)

- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L523)

  Устанавливает `ipart` в целую часть `r`, а `fpart` в разность `r - ipart`. Если `r < 0`, то знаки `ipart` и `fpart` также будут отрицательными, если только они не равны нулю.

  **Форма вызова [`mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L523):**

  ```lm2
  number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По крайней мере один из `ipart` и `fpart` не должен быть NULL.
  Если `ipart` равен NULL, целая часть отбрасывается.
  Если `fpart` равен NULL, дробная часть отбрасывается.

  </details>

  **Реализация C:** [imrat.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-359)

  Источник: [imrat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511) · [imrat.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_895d13f9d2c85fec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:175 (imath: mp_rat_decompose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511)

- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L438)

  Устанавливает `z` в копию знаменателя `r`.

  **Форма вызова [`mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L438):**

  ```lm2
  number\bigint\imath\mp_rat_denom(input_r input_z)
  ```

  **Реализация C:** [imrat.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-173)

  Источник: [imrat.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imrat.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b8554b551bafdefc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:112 (imath: mp_rat_denom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)

- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1406)

  Возвращает pointer на знаменатель `r`.

  **Форма вызова [`mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1406):**

  ```lm2
  number\bigint\imath\mp_rat_denom_ref(input_r)
  ```

  **Реализация C:** [imrat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-177)

  Источник: [imrat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400) · [imrat.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_da4c46ca09d72adc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:115 (imath: mp_rat_denom_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)

- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L446)

  Устанавливает `z` в копию числителя `r`.

  **Форма вызова [`mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L446):**

  ```lm2
  number\bigint\imath\mp_rat_numer(input_r input_z)
  ```

  **Реализация C:** [imrat.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-167)

  Источник: [imrat.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imrat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e08e388871cc6a1d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:106 (imath: mp_rat_numer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)

- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1412)

  Возвращает pointer на числитель `r`.

  **Форма вызова [`mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1412):**

  ```lm2
  number\bigint\imath\mp_rat_numer_ref(input_r)
  ```

  <a id="worked-capi_34578fcb3935d52c"></a>
  **Пример на LMX · `mp_rat_numer_ref`**

  Соберём входные данные для `mp_rat_numer_ref` в одном описании метода.

  ```lm2
  ReadMpRatNumerRef:
      number\bigint\imath\mp_rat: r
      return: number\bigint\imath\mp_int
      run:
          return: number\bigint\imath\mp_rat_numer_ref(r)
  ```

  При вызове `run` получим значение типа `mp_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [imrat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-171)

  Источник: [imrat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400) · [imrat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_34578fcb3935d52c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:109 (imath: mp_rat_numer_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)

- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L581)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  **Форма вызова [`mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L581):**

  ```lm2
  number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
  ```

  **Реализация C:** [imrat.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-721)

  Источник: [imrat.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-277) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6324c619a1c48b7e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:282 (imath: mp_rat_read_cdecimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L592)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  **Форма вызова [`mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L592):**

  ```lm2
  number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
  ```

  **Реализация C:** [imrat.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-659)

  Источник: [imrat.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-250) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f1a0b5ecc56967b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:255 (imath: mp_rat_read_cstring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L553)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю.

  **Форма вызова [`mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L553):**

  ```lm2
  number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
  ```

  **Реализация C:** [imrat.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-717)

  Источник: [imrat.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542) · [imrat.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-275) · [Адаптер LMX: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b693b785233c4072).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:275 (imath: mp_rat_read_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-275) · [Адаптер LMX: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)

- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L562)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение.

  **Форма вызова [`mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L562):**

  ```lm2
  number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
  ```

  **Реализация C:** [imrat.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-655)

  Источник: [imrat.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-245) · [Адаптер LMX: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542) · [imrat.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5e217f5e6e1ed70a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:248 (imath: mp_rat_read_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)

- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L602)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str`, имеющей один из следующих format, каждый из которых имеет необязательный flag ведущего знака:

  **Форма вызова [`mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L602):**

  ```lm2
  number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n : integer format, например. "123" n/d : format соотношения, например, "-12/5" z.ffff : десятичный format, например, "1.627"

  Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  Прочитайте string и выясните, в каком она format. Чтобы использовать поведение "default", можно указать нулевое число.

  Эта function принимает либо обозначение a/b, либо десятичное обозначение.

  </details>

  **Реализация C:** [imrat.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-702)

  Источник: [imrat.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-697) · [imrat.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-258) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c21089cb931a2c21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:269 (imath: mp_rat_read_ustring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-269) · [Адаптер LMX: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L464)

  Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L464):**

  ```lm2
  number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По крайней мере один из `numer` и `denom` не должен быть NULL.
  Если `numer` равно NULL, значение `r` установлено на 1 / `denom`.
  . Если `denom` равно NULL, значение `r` установлено на `numer` / 1..

  </details>

  **Реализация C:** [imrat.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-102)

  Источник: [imrat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-82) · [Адаптер LMX: number.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451) · [imrat.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1c8f971181dceefa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:88 (imath: mp_rat_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451)

- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L736)

  Устанавливает значение `r` как отношение unsigned `numer` к unsigned `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L736):**

  ```lm2
  number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
  ```

  **Реализация C:** [imrat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-139)

  Источник: [imrat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-725) · [imrat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-725)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3b166587f8914a12).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:96 (imath: mp_rat_set_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-725)

- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L706)

  Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L706):**

  ```lm2
  number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
  ```

  **Реализация C:** [imrat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-124)

  Источник: [imrat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-695) · [imrat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-92) · [Адаптер LMX: number.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-695)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_bb4bf10c19d0be68).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:92 (imath: mp_rat_set_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-92) · [Адаптер LMX: number.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-695)

- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L537)

  Сообщает минимальное количество символов, необходимое для представления `r` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L537):**

  ```lm2
  number\bigint\imath\mp_rat_string_len(input_r input_radix)
  ```

  **Реализация C:** [imrat.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-626)

  Источник: [imrat.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-235) · [Адаптер LMX: number.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-528) · [imrat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-528)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_399cc43d1c10239e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:238 (imath: mp_rat_string_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-528)

- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L656)

  Преобразует значение `r` в string в формате десятичной точки с указанным основанием, записывая не более `limit` byte данных в заданный output buffer. Он генерирует цифры точности `prec` и требует `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L656):**

  ```lm2
  number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Коэффициенты обычно необходимо округлять при их преобразовании для вывода в виде десятичных значений.  В настоящее время поддерживаются четыре режима округления:

  MP_ROUND_DOWN Усекает значение до нуля.
  Пример: 12.009 до 2dp становится 12.00

  MP_ROUND_UP
   Округляет значение от нуля:
  Пример: 12.001 до 2dp становится 12.01, но 12.000 до 2dp остается 12.00

  MP_ROUND_HALF_DOWN
   Округляет значение до ближайшей цифры, половина стремится к нулю.
  Пример: 12.005 до 2dp становится 12.00, а 12.006 до 2dp становится 12.01

  MP_ROUND_HALF_UP
   Округляет значение до ближайшей цифры, округляя половину вверх.
  Пример: 12.005 в 2dp становится 12.01, а 12.004 в 2dp становится 12.00.

  </details>

  **Реализация C:** [imrat.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-514)

  Источник: [imrat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-638) · [imrat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-638)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d9b61b5273142beb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:232 (imath: mp_rat_to_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-638)

- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L752)

  Сообщает, могут ли числитель и знаменатель `r` быть представлены в виде небольших целых чисел со знаком, и если да, то сохраняет соответствующие значения в `num` и `den`. Он возвращает `MP_RANGE`, если любой из них не может быть представлен таким образом.

  **Форма вызова [`mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L752):**

  ```lm2
  number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
  ```

  **Реализация C:** [imrat.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-477)

  Источник: [imrat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-194) · [Адаптер LMX: number.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-741) · [imrat.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-741)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_70ad8bb14b39f78a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:197 (imath: mp_rat_to_ints)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-741)

- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L675)

  Преобразует `r` в string с нулевым завершением format `"n/d"` с `n` и `d` в указанном основании и записывает не более `limit` byte в заданный output buffer `str`. Выходные данные числителя включают flag знака, если `r` отрицательный. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L675):**

  ```lm2
  number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
  ```

  **Реализация C:** [imrat.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-488)

  Источник: [imrat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-199) · [Адаптер LMX: number.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-661) · [imrat.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-203) · [Адаптер LMX: number.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-661)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b1d2133d4906fdef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:203 (imath: mp_rat_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-203) · [Адаптер LMX: number.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-661)

<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `rop`, `op` | Многоточное число: чтение заполняет его, запись/получение малого целого читает. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Текстовый/двоичный буфер, его вместимость и фактически записанный размер. |
| `radix`, `order`, `endian`, `nails`, `count` | Основание текста либо порядок слов/байтов, пропускаемые старшие биты слова и число слов двоичного представления. |
| `stream` | Поток для чтения или записи текстового представления. |

- [`number\bigint\mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1492)

  Возвращает pointer на короткую, удобочитаемую string с нулевым завершением, описывающую `res`. Возвращаемая string статически выделяется и не может быть освобождена вызывающей стороной.

  **Форма вызова [`mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1492):**

  ```lm2
  number\bigint\imath\mp_error_string(input_res)
  ```

  **Реализация C:** [imath.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1630)

  Источник: [imath.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-414) · [Адаптер LMX: number.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1485) · [imath.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-417) · [Адаптер LMX: number.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_61613ec43d1f13c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:417 (imath: mp_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-417) · [Адаптер LMX: number.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1485)

- [`number\bigint\error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2954)

  error code в string char*

  **Форма вызова [`mp_error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2954):**

  ```lm2
  number\bigint\libtommath\error_to_string(input_code)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть string char * для заданного кода

  </details>

  **Реализация C:** [bn_mp_error_to_string.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=ru#line-7)

  Источник: [bn_mp_error_to_string.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=ru#line-6) · [tommath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-263) · [Адаптер LMX: number.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_55f02c9fae6fb6c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\export`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0fc6532b84edda47)

  экспортировать двоичные данные

  **Форма вызова `mp_export`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-367)

  Источник: [tommath.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-373) · [Описание LMX: base_libtommath.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-91) · [tommath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-374) · [Описание LMX: base_libtommath.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0fc6532b84edda47).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fread`](../../docs/core_catalog/bindings/number.lm2#L2665)

  прочитать bigint из файлового stream в ASCII

  **Форма вызова [`mp_fread`](../../docs/core_catalog/bindings/number.lm2#L2665):**

  ```lm2
  number\bigint\libtommath\fread(input_a input_radix input_stream)
  ```

  **Реализация C:** [bn_mp_fread.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=ru#line-8)

  Источник: [bn_mp_fread.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=ru#line-7) · [tommath.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-759) · [Адаптер LMX: number.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_608cf2ee02bed00d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2492)

  чтение ячейки со знаком, обратный порядок byte, первый byte 0==положительный или 1==отрицательный

  **Форма вызова [`mp_from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2492):**

  ```lm2
  number\bigint\libtommath\from_sbin(input_a input_buf input_size)
  ```

  **Реализация C:** [bn_mp_from_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=ru#line-7)

  Источник: [bn_mp_from_sbin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=ru#line-6) · [tommath.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-749) · [Адаптер LMX: number.lm2:2482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2482)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_426a4324c0e76b23).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2500)

  читает unsigned array char, предполагает, что старший бит сохраняется первым [с прямым порядком байтов]

  **Форма вызова [`mp_from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2500):**

  ```lm2
  number\bigint\libtommath\from_ubin(input_a input_buf input_size)
  ```

  **Реализация C:** [bn_mp_from_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=ru#line-7)

  Источник: [bn_mp_from_ubin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=ru#line-6) · [tommath.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-745) · [Адаптер LMX: number.lm2:2482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2482)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_09b55f04473abaa4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fwrite`](../../docs/core_catalog/bindings/number.lm2#L1825)

  **Форма вызова [`mp_fwrite`](../../docs/core_catalog/bindings/number.lm2#L1825):**

  ```lm2
  number\bigint\libtommath\fwrite(input_a input_radix input_stream)
  ```

  **Реализация C:** [bn_mp_fwrite.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=ru#line-7)

  Источник: [tommath.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-760) · [Адаптер LMX: number.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_925a00adad70bbc7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_bit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_32cab9aadde67e17)

  Проверяет bit в позиции b и возвращает MP_YES, если bit равен 1, MP_NO , если это 0, и MP_VAL в случае ошибки.

  **Форма вызова `mp_get_bit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-7)

  Источник: [tommath.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-444) · [Описание LMX: base_libtommath.lmx:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-103) · [tommath.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-448) · [Описание LMX: base_libtommath.lmx:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_32cab9aadde67e17).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_double`](../../docs/core_catalog/bindings/number.lm2#L3026)

  получить и установить дубли

  **Форма вызова [`mp_get_double`](../../docs/core_catalog/bindings/number.lm2#L3026):**

  ```lm2
  number\bigint\libtommath\get_double(input_a)
  ```

  **Реализация C:** [bn_mp_get_double.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=ru#line-6)

  Источник: [tommath.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-300) · [Адаптер LMX: number.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3020) · [tommath.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-301) · [Адаптер LMX: number.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3020)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7bb8b38fbbb2da64).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i32`](../../docs/core_catalog/bindings/number.lm2#L3052)

  получить integer, установить integer и инициализировать integer (int32_t)

  **Форма вызова [`mp_get_i32`](../../docs/core_catalog/bindings/number.lm2#L3052):**

  ```lm2
  number\bigint\libtommath\get_i32(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3046)

  Источник: [tommath.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-304) · [Адаптер LMX: number.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3046) · [tommath.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-305) · [Адаптер LMX: number.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3046)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e7123a0906c409f3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i64`](../../docs/core_catalog/bindings/number.lm2#L3062)

  получить integer, установить integer и инициализировать integer (int64_t)

  **Форма вызова [`mp_get_i64`](../../docs/core_catalog/bindings/number.lm2#L3062):**

  ```lm2
  number\bigint\libtommath\get_i64(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3056)

  Источник: [tommath.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-314) · [Адаптер LMX: number.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3056) · [tommath.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-315) · [Адаптер LMX: number.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3056)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c9350ec5cc24ef65).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_08da9e5ced56110e)

  получить integer, установить integer и инициализировать integer (устарело)

  **Форма вызова `mp_get_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-179)

  Источник: [tommath.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-354) · [Описание LMX: base_libtommath.lmx:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-107) · [tommath.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-355) · [Описание LMX: base_libtommath.lmx:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_08da9e5ced56110e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_l`](../../docs/core_catalog/bindings/number.lm2#L3072)

  получить integer, установить integer (длинное)

  **Форма вызова [`mp_get_l`](../../docs/core_catalog/bindings/number.lm2#L3072):**

  ```lm2
  number\bigint\libtommath\get_l(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3066)

  Источник: [tommath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-330) · [Адаптер LMX: number.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3066) · [tommath.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-331) · [Адаптер LMX: number.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3066)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_067256a088606b31).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_98c2e1e97bce49da)

  получить integer, установить integer (длинное длинное)

  **Форма вызова `mp_get_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-197) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Описание LMX: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109)

  Источник: [tommath.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-340) · [Описание LMX: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109) · [tommath.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-341) · [Описание LMX: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_98c2e1e97bce49da).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e22a4119a07b9d1e)

  **Форма вызова `mp_get_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-185)

  Источник: [tommath.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-356) · [Описание LMX: base_libtommath.lmx:110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e22a4119a07b9d1e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8e24dc8034caa63)

  **Форма вызова `mp_get_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-191)

  Источник: [tommath.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-357) · [Описание LMX: base_libtommath.lmx:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d8e24dc8034caa63).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3131)

  получить величину

  **Форма вызова [`mp_get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3131):**

  ```lm2
  number\bigint\libtommath\get_mag_u32(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_mag_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:3125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3125)

  Источник: [tommath.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-324) · [Адаптер LMX: number.lm2:3125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3125) · [tommath.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-325) · [Адаптер LMX: number.lm2:3125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2981800eef7812b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3140)

  **Форма вызова [`mp_get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3140):**

  ```lm2
  number\bigint\libtommath\get_mag_u64(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_mag_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3135)

  Источник: [tommath.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-326) · [Адаптер LMX: number.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7f39d6886f66be56).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3149)

  **Форма вызова [`mp_get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3149):**

  ```lm2
  number\bigint\libtommath\get_mag_ul(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_mag_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3144)

  Источник: [tommath.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-327) · [Адаптер LMX: number.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1c72f443e540b268).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_80db944468b6045c)

  **Форма вызова `mp_get_mag_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-200) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Описание LMX: base_libtommath.lmx:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-115)

  Источник: [tommath.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-328) · [Описание LMX: base_libtommath.lmx:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_80db944468b6045c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\import`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c6f34384de7490a4)

  импортировать двоичные данные

  **Форма вызова `mp_import`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-360)

  Источник: [tommath.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-377) · [Описание LMX: base_libtommath.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-121) · [tommath.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-378) · [Описание LMX: base_libtommath.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c6f34384de7490a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1197)

  Возвращает количество byte, представляющих `z` в дополнительном двоичном файле 2.

  **Форма вызова [`mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1197):**

  ```lm2
  number\bigint\imath\mp_int_binary_len(input_z)
  ```

  <a id="worked-capi_4d775b35e5bd191f"></a>
  **Пример на LMX · `mp_int_binary_len`**

  Соберём входные данные для `mp_int_binary_len` в одном описании метода.

  ```lm2
  ReadMpIntBinaryLen:
      number\bigint\imath\mp_int: z
      return: number\bigint\imath\mp_size
      run:
          return: number\bigint\imath\mp_int_binary_len(z)
  ```

  При вызове `run` получим значение типа `mp_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [imath.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1584)

  Источник: [imath.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-391) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_4d775b35e5bd191f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:392 (imath: mp_int_binary_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L385)

  Считывает двоичное значение, дополняющее 2, из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` может быть перезаписано во время обработки, однако оно будет восстановлено при возврате function.

  **Форма вызова [`mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L385):**

  ```lm2
  number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
  ```

  **Реализация C:** [imath.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1555)

  Источник: [imath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-386) · [Адаптер LMX: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373) · [imath.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-389) · [Адаптер LMX: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d847595ac8c9ac00).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:389 (imath: mp_int_read_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-389) · [Адаптер LMX: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)

- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L78)

  Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

  **Форма вызова [`mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L78):**

  ```lm2
  number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

  Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается. Если `end` не равен NULL, `*end` , он указывает на первый неиспользуемый byte входной string (byte NUL, если была использована вся string). Это эмулирует поведение стандартной function C `strtol()`.

  Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  </details>

  **Реализация C:** [imath.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1471)

  Источник: [imath.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-350) · [Адаптер LMX: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63) · [imath.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d6d75c8af1de6e1a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:366 (imath: mp_int_read_cstring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63)

- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L58)

  Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

  **Форма вызова [`mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L58):**

  ```lm2
  number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

  Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается.

  Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  Считать string с нулевым завершением в z

  </details>

  **Реализация C:** [imath.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1467)

  Источник: [imath.c:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1466) · [imath.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-335) · [Адаптер LMX: number.lm2:45](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_84623b25606c0555).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:348 (imath: mp_int_read_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-348) · [Адаптер LMX: number.lm2:45](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-45)

- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L395)

  Считывает unsigned двоичное значение из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` не изменяется во время обработки.

  **Форма вызова [`mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L395):**

  ```lm2
  number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
  ```

  **Реализация C:** [imath.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1606)

  Источник: [imath.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-405) · [Адаптер LMX: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373) · [imath.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-408) · [Адаптер LMX: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0ed53a411b8f7a17).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:408 (imath: mp_int_read_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-408) · [Адаптер LMX: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)

- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L338)

  Устанавливает `z` в значение указанного unsigned `value`.

  **Форма вызова [`mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L338):**

  ```lm2
  number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
  ```

  **Реализация C:** [imath.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-411)

  Источник: [imath.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321) · [imath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f9108b91d68b06c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:140 (imath: mp_int_set_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)

- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L132)

  Устанавливает `z` в значение указанного `value` со знаком.

  **Форма вызова [`mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L132):**

  ```lm2
  number\bigint\imath\mp_int_set_value(input_z input_value)
  ```

  **Реализация C:** [imath.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-403)

  Источник: [imath.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2717fa8493ff6241).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:137 (imath: mp_int_set_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L40)

  Сообщает минимальное количество символов, необходимое для представления `z` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L40):**

  ```lm2
  number\bigint\imath\mp_int_string_len(input_z input_radix)
  ```

  **Реализация C:** [imath.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1454)

  Источник: [imath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-330) · [Адаптер LMX: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30) · [imath.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b80bee1c7d2efbfd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:333 (imath: mp_int_string_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30)

- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L412)

  Преобразует `z` в дополнительный двоичный файл 2, записывая не более byte `limit` в заданный `buf`. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое buf будет фактически мусором, поскольку function использует buffer как scratch space.

  **Форма вызова [`mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L412):**

  ```lm2
  number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).  Старший bit первого byte устанавливается для отрицательных значений и очищается для неотрицательных значений.

  В результате неотрицательные значения будут дополнены начальным нулевым byte, если установлен старший byte базовой величины 256.  Этот дополнительный byte учитывается function `mp_int_binary_len()`.

  </details>

  **Реализация C:** [imath.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1542)

  Источник: [imath.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-371) · [Адаптер LMX: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399) · [imath.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-384) · [Адаптер LMX: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_286a280fb38ca646).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:384 (imath: mp_int_to_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-384) · [Адаптер LMX: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)

- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L353)

  Возвращает `MP_OK`, если `z` можно представить как `mp_small`, иначе `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

  **Форма вызова [`mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L353):**

  ```lm2
  number\bigint\imath\mp_int_to_int(input_z input_out)
  ```

  **Реализация C:** [imath.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1357)

  Источник: [imath.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-314) · [Адаптер LMX: number.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-343) · [imath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_473f2adc8e8f2f24).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:316 (imath: mp_int_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-343)

- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L97)

  Преобразует `z` в string символов с нулевым завершением в указанном `radix`, записывая не более символов `limit` в `str`, включая завершающее значение NUL. Ведущий `-` используется для обозначения отрицательного значения.

  **Форма вызова [`mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L97):**

  ```lm2
  number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `MP_TRUNC`, если `limit` слишком мал для записи всего `z`.
  Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  </details>

  **Реализация C:** [imath.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1405)

  Источник: [imath.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-322) · [Адаптер LMX: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83) · [imath.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-328) · [Адаптер LMX: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_68fcae8ec425509c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:328 (imath: mp_int_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-328) · [Адаптер LMX: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83)

- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L368)

  Возвращает `MP_OK`, если `z` можно представить как `mp_usmall` или `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

  **Форма вызова [`mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L368):**

  ```lm2
  number\bigint\imath\mp_int_to_uint(input_z input_out)
  ```

  **Реализация C:** [imath.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1381)

  Источник: [imath.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-318) · [Адаптер LMX: number.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-358) · [imath.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-320) · [Адаптер LMX: number.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-358)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_369b5a6d6e82f4f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:320 (imath: mp_int_to_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-320) · [Адаптер LMX: number.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-358)

- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L424)

  Преобразует величину `z` в unsigned двоичный формат, записывая не более byte `limit` в заданный `buf`. Знак `z` игнорируется, но `z` не изменяется. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое `buf` будет фактически мусором, поскольку function использует buffer в качестве scratch space во время преобразования.

  **Форма вызова [`mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L424):**

  ```lm2
  number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).

  </details>

  **Реализация C:** [imath.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1598)

  Источник: [imath.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-394) · [Адаптер LMX: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399) · [imath.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-403) · [Адаптер LMX: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_46528c690621ca17).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:403 (imath: mp_int_to_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-403) · [Адаптер LMX: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)

- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1211)

  Возвращает количество byte, необходимое для представления `z` как unsigned двоичного значения в базе 256.

  **Форма вызова [`mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1211):**

  ```lm2
  number\bigint\imath\mp_int_unsigned_len(input_z)
  ```

  **Реализация C:** [imath.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1624)

  Источник: [imath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-410) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-412) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c824387efddb610e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:412 (imath: mp_int_unsigned_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-412) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

- [`number\bigint\pack`](../../docs/core_catalog/bindings/number.lm2#L1811)

  на основе GMP mpz_export. см. http://gmplib.org/manual/Integer-Import-and-Export.html

  **Форма вызова [`mp_pack`](../../docs/core_catalog/bindings/number.lm2#L1811):**

  ```lm2
  number\bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
  ```

  **Реализация C:** [bn_mp_pack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=ru#line-9)

  Источник: [bn_mp_pack.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=ru#line-6) · [tommath.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-388) · [Адаптер LMX: number.lm2:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1791)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c27f9d4f1a89b30f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\pack_count`](../../docs/core_catalog/bindings/number.lm2#L2462)

  упаковать двоичные данные

  **Форма вызова [`mp_pack_count`](../../docs/core_catalog/bindings/number.lm2#L2462):**

  ```lm2
  number\bigint\libtommath\pack_count(input_a input_nails input_size)
  ```

  **Реализация C:** [bn_mp_pack_count.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=ru#line-6)

  Источник: [tommath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-386) · [Адаптер LMX: number.lm2:2452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2452) · [tommath.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-387) · [Адаптер LMX: number.lm2:2452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_83901ec919793590).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_radix`](../../docs/core_catalog/bindings/number.lm2#L2477)

  прочитать string [ASCII] в заданном основании

  **Форма вызова [`mp_read_radix`](../../docs/core_catalog/bindings/number.lm2#L2477):**

  ```lm2
  number\bigint\libtommath\read_radix(input_a input_str input_radix)
  ```

  **Реализация C:** [bn_mp_read_radix.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=ru#line-9)

  Источник: [bn_mp_read_radix.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=ru#line-8) · [tommath.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-752) · [Адаптер LMX: number.lm2:2467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1d401281a99d3c40).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9c9a7811d664895)

  **Форма вызова `mp_read_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-322)

  Источник: [tommath.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-740) · [Описание LMX: base_libtommath.lmx:186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a9c9a7811d664895).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9efc5ed0670483a)

  **Форма вызова `mp_read_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-293)

  Источник: [tommath.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-735) · [Описание LMX: base_libtommath.lmx:187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a9efc5ed0670483a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set`](../../docs/core_catalog/bindings/number.lm2#L2711)

  устанавливается на одну unsigned цифру, до MP_DIGIT_MAX

  **Форма вызова [`mp_set`](../../docs/core_catalog/bindings/number.lm2#L2711):**

  ```lm2
  number\bigint\libtommath\set(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить на цифру

  </details>

  **Реализация C:** [bn_mp_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=ru#line-7)

  Источник: [bn_mp_set.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=ru#line-6) · [tommath.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-350) · [Адаптер LMX: number.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_23260085fb192654).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_double`](../../docs/core_catalog/bindings/number.lm2#L2512)

  **Форма вызова [`mp_set_double`](../../docs/core_catalog/bindings/number.lm2#L2512):**

  ```lm2
  number\bigint\libtommath\set_double(input_a input_b)
  ```

  **Реализация C:** [bn_mp_set_double.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=ru#line-7)

  Источник: [tommath.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d97b97682247eeac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i32`](../../docs/core_catalog/bindings/number.lm2#L2597)

  **Форма вызова [`mp_set_i32`](../../docs/core_catalog/bindings/number.lm2#L2597):**

  ```lm2
  number\bigint\libtommath\set_i32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:2591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2591)

  Источник: [tommath.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-306) · [Адаптер LMX: number.lm2:2591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ba41119b5e7d809f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i64`](../../docs/core_catalog/bindings/number.lm2#L2619)

  **Форма вызова [`mp_set_i64`](../../docs/core_catalog/bindings/number.lm2#L2619):**

  ```lm2
  number\bigint\libtommath\set_i64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2613)

  Источник: [tommath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2613)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_72d23b83bfefec63).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5144b5e315e767c4)

  **Форма вызова `mp_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-158)

  Источник: [tommath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-358) · [Описание LMX: base_libtommath.lmx:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5144b5e315e767c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_l`](../../docs/core_catalog/bindings/number.lm2#L2687)

  **Форма вызова [`mp_set_l`](../../docs/core_catalog/bindings/number.lm2#L2687):**

  ```lm2
  number\bigint\libtommath\set_l(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:2681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681)

  Источник: [tommath.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-332) · [Адаптер LMX: number.lm2:2681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4c4b5eaab6bdf421).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fca3e4b3bec760a3)

  **Форма вызова `mp_set_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-206) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Описание LMX: base_libtommath.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-206)

  Источник: [tommath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-342) · [Описание LMX: base_libtommath.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fca3e4b3bec760a3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fe203695bb62caa7)

  **Форма вызова `mp_set_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-165)

  Источник: [tommath.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-359) · [Описание LMX: base_libtommath.lmx:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fe203695bb62caa7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cfef607d4d87abd1)

  **Форма вызова `mp_set_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-172)

  Источник: [tommath.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-360) · [Описание LMX: base_libtommath.lmx:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cfef607d4d87abd1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u32`](../../docs/core_catalog/bindings/number.lm2#L2857)

  получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint32_t)

  **Форма вызова [`mp_set_u32`](../../docs/core_catalog/bindings/number.lm2#L2857):**

  ```lm2
  number\bigint\libtommath\set_u32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2850)

  Источник: [tommath.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-309) · [Адаптер LMX: number.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2850) · [tommath.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-311) · [Адаптер LMX: number.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29c46e11ec87e5ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u64`](../../docs/core_catalog/bindings/number.lm2#L2880)

  получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint64_t)

  **Форма вызова [`mp_set_u64`](../../docs/core_catalog/bindings/number.lm2#L2880):**

  ```lm2
  number\bigint\libtommath\set_u64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2873)

  Источник: [tommath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2873) · [tommath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-321) · [Адаптер LMX: number.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1cb43a1015d00d1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ul`](../../docs/core_catalog/bindings/number.lm2#L2903)

  получить integer, установить integer (длинное без знака)

  **Форма вызова [`mp_set_ul`](../../docs/core_catalog/bindings/number.lm2#L2903):**

  ```lm2
  number\bigint\libtommath\set_ul(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2896)

  Источник: [tommath.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-335) · [Адаптер LMX: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2896) · [tommath.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-337) · [Адаптер LMX: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a775c3d9381ff682).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_65d0c1ad7749ee64)

  получить integer, установить integer (длинное без знака)

  **Форма вызова `mp_set_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-212) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Описание LMX: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212)

  Источник: [tommath.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-345) · [Описание LMX: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212) · [tommath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-347) · [Описание LMX: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_65d0c1ad7749ee64).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_radix`](../../docs/core_catalog/bindings/number.lm2#L2031)

  хранит большое число в виде string ASCII в заданном основании (2..64)

  **Форма вызова [`mp_to_radix`](../../docs/core_catalog/bindings/number.lm2#L2031):**

  ```lm2
  number\bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хранит до символов "size - 1" и всегда byte NULL, помещает количество записанных символов, включая '\0', в "written".

  </details>

  **Реализация C:** [bn_mp_to_radix.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=ru#line-11)

  Источник: [bn_mp_to_radix.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=ru#line-6) · [tommath.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-755) · [Адаптер LMX: number.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2017)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5692dd8af0803e2d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2438)

  хранить в подписанном format [big endian]

  **Форма вызова [`mp_to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2438):**

  ```lm2
  number\bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
  ```

  **Реализация C:** [bn_mp_to_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=ru#line-7)

  Источник: [bn_mp_to_sbin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=ru#line-6) · [tommath.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-750) · [Адаптер LMX: number.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2cdda95ed214c5bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_73221b50acdfd89c)

  **Форма вызова `mp_to_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-328)

  Источник: [tommath.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-741) · [Описание LMX: base_libtommath.lmx:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_73221b50acdfd89c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_129283116da75af2)

  **Форма вызова `mp_to_signed_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-334)

  Источник: [tommath.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-742) · [Описание LMX: base_libtommath.lmx:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_129283116da75af2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2447)

  хранить в unsigned format [с прямым порядком байтов]

  **Форма вызова [`mp_to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2447):**

  ```lm2
  number\bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
  ```

  **Реализация C:** [bn_mp_to_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=ru#line-7)

  Источник: [bn_mp_to_ubin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=ru#line-6) · [tommath.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-746) · [Адаптер LMX: number.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1bfed8adc91a5f78).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dadc010eca5339ea)

  **Форма вызова `mp_to_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-299)

  Источник: [tommath.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-736) · [Описание LMX: base_libtommath.lmx:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-236)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dadc010eca5339ea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0ffb1d8448bd98fb)

  **Форма вызова `mp_to_unsigned_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-305)

  Источник: [tommath.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-737) · [Описание LMX: base_libtommath.lmx:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-237)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0ffb1d8448bd98fb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c63dea798718a2c4)

  **Форма вызова `mp_toradix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-354)

  Источник: [tommath.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-753) · [Описание LMX: base_libtommath.lmx:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c63dea798718a2c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cae0ffc1e379c7a2)

  **Форма вызова `mp_toradix_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-345)

  Источник: [tommath.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-754) · [Описание LMX: base_libtommath.lmx:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-244)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cae0ffc1e379c7a2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unpack`](../../docs/core_catalog/bindings/number.lm2#L2834)

  распаковать двоичные данные

  **Форма вызова [`mp_unpack`](../../docs/core_catalog/bindings/number.lm2#L2834):**

  ```lm2
  number\bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  на основе GMP mpz_import.
  см. http://gmplib.org/manual/Integer-Import-and-Export.html

  </details>

  **Реализация C:** [bn_mp_unpack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=ru#line-9)

  Источник: [bn_mp_unpack.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=ru#line-6) · [tommath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-382) · [Адаптер LMX: number.lm2:2816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ea42969b9745009f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Сравниваемые целые/рациональные значения; одно значение для предиката. |
| `uv`, `v`, `n`, `d` | Малое целое либо числитель/знаменатель для сравнения с рациональным числом. |
| `ret` | Место для результата проверки в формах с отдельным выходом. |

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L820)

  **Форма вызова [`MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L820):**

  ```lm2
  number\bigint\imath\MP_SIGN(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814)

  Источник: [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0241d12befccdc4d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:69 (imath: MP_SIGN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814)

- [`number\bigint\clamp`](../../docs/core_catalog/bindings/number.lm2#L3206)

  обрезать неиспользуемые цифры

  **Форма вызова [`mp_clamp`](../../docs/core_catalog/bindings/number.lm2#L3206):**

  ```lm2
  number\bigint\libtommath\clamp(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обрезать неиспользуемые цифры

  Это используется для того, чтобы гарантировать, что начальные нулевые цифры будут обрезаны, а первая цифра "used" будет ненулевой. Обычно очень быстро.  Также исправляет знак, если ведущих цифр больше нет.

  </details>

  **Реализация C:** [bn_mp_clamp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=ru#line-13)

  Источник: [bn_mp_clamp.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=ru#line-6) · [tommath.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f8d948a89afb2526).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp`](../../docs/core_catalog/bindings/number.lm2#L3161)

  сравнить а и б

  **Форма вызова [`mp_cmp`](../../docs/core_catalog/bindings/number.lm2#L3161):**

  ```lm2
  number\bigint\libtommath\cmp(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сравнить два целых числа (со знаком)

  </details>

  **Реализация C:** [bn_mp_cmp.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=ru#line-7)

  Источник: [bn_mp_cmp.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=ru#line-6) · [tommath.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-477) · [Адаптер LMX: number.lm2:3153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_704cd97626f0a092).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1949)

  сравнить с одной цифрой

  **Форма вызова [`mp_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1949):**

  ```lm2
  number\bigint\libtommath\cmp_d(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сравнить цифру

  </details>

  **Реализация C:** [bn_mp_cmp_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=ru#line-7)

  Источник: [bn_mp_cmp_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=ru#line-6) · [tommath.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-509) · [Адаптер LMX: number.lm2:1941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1941)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_534f0222676992be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3168)

  сравнить |а| до |b|

  **Форма вызова [`mp_cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3168):**

  ```lm2
  number\bigint\libtommath\cmp_mag(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сравнить величину двух целых чисел (без знака)

  </details>

  **Реализация C:** [bn_mp_cmp_mag.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=ru#line-7)

  Источник: [bn_mp_cmp_mag.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=ru#line-6) · [tommath.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-480) · [Адаптер LMX: number.lm2:3153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9c6423daf619404a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L884)

  Возвращает компаратор `a` и `b`.

  **Форма вызова [`mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L884):**

  ```lm2
  number\bigint\imath\mp_int_compare(input_a input_b)
  ```

  **Реализация C:** [imath.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-939)

  Источник: [imath.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874) · [imath.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-233) · [Адаптер LMX: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_28ef9e3874b200d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:233 (imath: mp_int_compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-233) · [Адаптер LMX: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)

- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L894)

  Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

  **Форма вызова [`mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L894):**

  ```lm2
  number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
  ```

  **Реализация C:** [imath.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-960)

  Источник: [imath.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-235) · [Адаптер LMX: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874) · [imath.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_58741ae668a8c73a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:237 (imath: mp_int_compare_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)

- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L317)

  Возвращает компаратор `z` и unsigned значения `uv`.

  **Форма вызова [`mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L317):**

  ```lm2
  number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
  ```

  **Реализация C:** [imath.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-991)

  Источник: [imath.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-245) · [Адаптер LMX: number.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-308) · [imath.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ed591dcb02fc1dd1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:246 (imath: mp_int_compare_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-308)

- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L145)

  Возвращает компаратор `z` и значения со знаком `v`.

  **Форма вызова [`mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L145):**

  ```lm2
  number\bigint\imath\mp_int_compare_value(input_z input_v)
  ```

  **Реализация C:** [imath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-978)

  Источник: [imath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-242) · [Адаптер LMX: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136) · [imath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_49f432690079a7f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:243 (imath: mp_int_compare_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136)

- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1168)

  Возвращает компаратор `z` и нуля.

  **Форма вызова [`mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1168):**

  ```lm2
  number\bigint\imath\mp_int_compare_zero(input_z)
  ```

  **Реализация C:** [imath.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-966)

  Источник: [imath.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161) · [imath.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c005a5e48cc4df6e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:240 (imath: mp_int_compare_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)

- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1222)

  Сообщает, является ли `z` четным, имея остаток 0 при делении на 2.

  **Форма вызова [`mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1222):**

  ```lm2
  number\bigint\imath\mp_int_is_even(input_z)
  ```

  **Реализация в заголовке:** [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

  Источник: [imath.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215) · [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c2a6fddac5e7cdd7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:111 (imath: mp_int_is_even)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1229)

  Сообщает, является ли `z` нечетным, имея остаток 1 при делении на 2.

  **Форма вызова [`mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1229):**

  ```lm2
  number\bigint\imath\mp_int_is_odd(input_z)
  ```

  <a id="worked-capi_dfac7ebaa3ab30bf"></a>
  **Пример на LMX · `mp_int_is_odd`**

  Сохраним ответ `mp_int_is_odd` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := number\bigint\imath\mp_int_is_odd(z)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

  Источник: [imath.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215) · [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_dfac7ebaa3ab30bf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:108 (imath: mp_int_is_odd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1175)

  Возвращает `k >= 0` так, что `z` — это `2^k`, если такой `k` существует. Если такого `k` не существует, function возвращает -1.

  **Форма вызова [`mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1175):**

  ```lm2
  number\bigint\imath\mp_int_is_pow2(input_z)
  ```

  **Реализация C:** [imath.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1300)

  Источник: [imath.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-251) · [Адаптер LMX: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161) · [imath.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-253) · [Адаптер LMX: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c6478bccac6c5fc4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:253 (imath: mp_int_is_pow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-253) · [Адаптер LMX: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)

- [`number\bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L2303)

  число квадратное?

  **Форма вызова [`mp_is_square`](../../docs/core_catalog/bindings/number.lm2#L2303):**

  ```lm2
  number\bigint\libtommath\is_square(input_arg input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраните ненулевое значение для возврата, если arg квадратное, и ноль, если нет.

  </details>

  **Реализация C:** [bn_mp_is_square.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=ru#line-29)

  Источник: [bn_mp_is_square.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=ru#line-28) · [tommath.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-578) · [Адаптер LMX: number.lm2:2295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3cb3a209ffa2e9ec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L3088)

  ---> Основные манипуляции <---

  **Форма вызова [`mp_iseven`](../../docs/core_catalog/bindings/number.lm2#L3088):**

  ```lm2
  number\bigint\libtommath\iseven(input_a)
  ```

  **Реализация C:** [bn_mp_iseven.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=ru#line-6)

  Источник: [tommath.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-291) · [Адаптер LMX: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3076) · [tommath.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-293) · [Адаптер LMX: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_61830b6d38b9039d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L3093)

  **Форма вызова [`mp_isodd`](../../docs/core_catalog/bindings/number.lm2#L3093):**

  ```lm2
  number\bigint\libtommath\isodd(input_a)
  ```

  **Реализация C:** [bn_mp_isodd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=ru#line-6)

  Источник: [tommath.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-294) · [Адаптер LMX: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d7e4ae3a77aee60e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1293)

  Возвращает компаратор `a` и `b`.

  **Форма вызова [`mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1293):**

  ```lm2
  number\bigint\imath\mp_rat_compare(input_a input_b)
  ```

  **Реализация C:** [imrat.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-400)

  Источник: [imrat.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-177) · [Адаптер LMX: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285) · [imrat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f1c6f444a15142b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:178 (imath: mp_rat_compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)

- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1301)

  Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

  **Форма вызова [`mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1301):**

  ```lm2
  number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
  ```

  **Реализация C:** [imrat.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-422)

  Источник: [imrat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-180) · [Адаптер LMX: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285) · [imrat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_24fed9fa4d24941e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:182 (imath: mp_rat_compare_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)

- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L720)

  Возвращает компаратор `r` и signed отношения `n / d`. Он возвращает `MP_UNDEF`, если `d` равен нулю.

  **Форма вызова [`mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L720):**

  ```lm2
  number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
  ```

  **Реализация C:** [imrat.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-454)

  Источник: [imrat.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-710) · [imrat.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-710)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a1086fd046ebdd7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:189 (imath: mp_rat_compare_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-710)

- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1396)

  Возвращает компаратор `r` и нуля.

  **Форма вызова [`mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1396):**

  ```lm2
  number\bigint\imath\mp_rat_compare_zero(input_r)
  ```

  **Реализация C:** [imrat.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-452)

  Источник: [imrat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1390) · [imrat.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-185) · [Адаптер LMX: number.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1390)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2cd1b46b20b44186).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:185 (imath: mp_rat_compare_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-185) · [Адаптер LMX: number.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1390)

- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1448)

  Сообщает, является ли `r` integer с каноническим знаменателем 1.

  **Форма вызова [`mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1448):**

  ```lm2
  number\bigint\imath\mp_rat_is_integer(input_r)
  ```

  **Реализация C:** [imrat.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-473)

  Источник: [imrat.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-191) · [Адаптер LMX: number.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1442) · [imrat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-192) · [Адаптер LMX: number.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_18774102c75c9d7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:192 (imath: mp_rat_is_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-192) · [Адаптер LMX: number.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1442)

- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1438)

  Сообщает знак `r`.

  **Форма вызова [`mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1438):**

  ```lm2
  number\bigint\imath\mp_rat_sign(input_r)
  ```

  **Реализация C:** [imrat.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-179)

  Источник: [imrat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1432) · [imrat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1432)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a4bd8d6caacebd86).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:118 (imath: mp_rat_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1432)

- [`number\bigint\signed_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4947d9db285bfb16)

  **Форма вызова `mp_signed_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-316)

  Источник: [tommath.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-739) · [Описание LMX: base_libtommath.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4947d9db285bfb16).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1919)

  сдвиг вправо на определенное количество bit с расширением знака

  **Форма вызова [`mp_signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1919):**

  ```lm2
  number\bigint\libtommath\signed_rsh(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_signed_rsh.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=ru#line-7)

  Источник: [bn_mp_signed_rsh.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=ru#line-6) · [tommath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-467) · [Адаптер LMX: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ef0347ba0b973f26).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Пример на LMX · `mp_int_compare_zero`

Запишем 42 в целое число произвольной точности `mp_int` и сравним его с нулём.

```lm2
PositiveInteger:
    number\bigint\imath\mp_int: integerValue
    return: int
    run:
        int: sign := number\bigint\imath\mp_int_compare_zero(integerValue)
        return: sign > 0
```

Результат 1 означает положительное число. Проверка не требует переводить число в машинный `int`.

[`mp_int_compare_zero`](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c005a5e48cc4df6e) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L60)

**Практические примеры**

- [Сумма точных дробей](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#scenario-more_science_exact_fraction_sum)

<a id="purpose-arithmetic"></a>
## Арифметика

Целочисленные операции возвращают целый результат или пару частного и остатка. Рациональные операции работают с числителем и знаменателем; их назначение имеет соответствующий рациональный тип.


<a id="family-integers-2"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z` | Входные многоточные числа; операции `set`, `read`, `zero` изменяют указанное число. |
| `c`, `q`, `r` | Обычное назначение `c`; деление отдельно записывает частное `q` и остаток `r`. |
| `value`, `p2` | Малое целое значение либо степень двойки для смешанной арифметики. |

- [`number\bigint\abs`](../../docs/core_catalog/bindings/number.lm2#L2355)

  б = |а|

  **Форма вызова [`mp_abs`](../../docs/core_catalog/bindings/number.lm2#L2355):**

  ```lm2
  number\bigint\libtommath\abs(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  б = |а|

  Простая function копирует входные данные и фиксирует положительный знак.

  </details>

  **Реализация C:** [bn_mp_abs.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=ru#line-10)

  Источник: [bn_mp_abs.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=ru#line-6) · [tommath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-474) · [Адаптер LMX: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f48f701633b0e71e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add`](../../docs/core_catalog/bindings/number.lm2#L2135)

  в = а + б

  **Форма вызова [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L2135):**

  ```lm2
  number\bigint\libtommath\add(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  дополнение высокого уровня (обрабатывает знаки)

  </details>

  **Реализация C:** [bn_mp_add.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=ru#line-7)

  Источник: [bn_mp_add.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=ru#line-6) · [tommath.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-483) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_03a2cbfe161da319).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add_d`](../../docs/core_catalog/bindings/number.lm2#L1979)

  в = а + б

  **Форма вызова [`mp_add_d`](../../docs/core_catalog/bindings/number.lm2#L1979):**

  ```lm2
  number\bigint\libtommath\add_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сложение одной цифры

  </details>

  **Реализация C:** [bn_mp_add_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=ru#line-7)

  Источник: [bn_mp_add_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=ru#line-6) · [tommath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-512) · [Адаптер LMX: number.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_6c2c62ecfa3479fe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\addmod`](../../docs/core_catalog/bindings/number.lm2#L2064)

  d = a + b (по модулю c)

  **Форма вызова [`mp_addmod`](../../docs/core_catalog/bindings/number.lm2#L2064):**

  ```lm2
  number\bigint\libtommath\addmod(input_a input_b input_c input_d)
  ```

  **Реализация C:** [bn_mp_addmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=ru#line-7)

  Источник: [bn_mp_addmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=ru#line-6) · [tommath.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-529) · [Адаптер LMX: number.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9255715cc5162f3a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\decr`](../../docs/core_catalog/bindings/number.lm2#L3179)

  Уменьшите "a" на единицу, например "a--". Меняет ввод!

  **Форма вызова [`mp_decr`](../../docs/core_catalog/bindings/number.lm2#L3179):**

  ```lm2
  number\bigint\libtommath\decr(input_a)
  ```

  <a id="worked-capi_4f3c05bc6a799252"></a>
  **Пример на LMX · `mp_decr`**

  Соберём входные данные для `decr` в одном описании метода.

  ```lm2
  ReadDecr:
      @number\bigint\libtommath\mp_int: a
      return: number\bigint\libtommath\mp_err
      run:
          return: number\bigint\libtommath\decr(a)
  ```

  При вызове `run` получим значение типа `mp_err`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [bn_mp_decr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=ru#line-7)

  Источник: [bn_mp_decr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=ru#line-6) · [tommath.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-504) · [Адаптер LMX: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4f3c05bc6a799252).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div`](../../docs/core_catalog/bindings/number.lm2#L2246)

  a/b => cb + d == а

  **Форма вызова [`mp_div`](../../docs/core_catalog/bindings/number.lm2#L2246):**

  ```lm2
  number\bigint\libtommath\div(input_a input_b input_c input_d)
  ```

  **Реализация C — варианты исходников:** [bn_mp_div.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-9) · [bn_mp_div.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-86)

  Источник: [tommath.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-495) · [Адаптер LMX: number.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2234) · [tommath.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-496) · [Адаптер LMX: number.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c19155abc8c40dd9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2`](../../docs/core_catalog/bindings/number.lm2#L2376)

  б = а/2

  **Форма вызова [`mp_div_2`](../../docs/core_catalog/bindings/number.lm2#L2376):**

  ```lm2
  number\bigint\libtommath\div_2(input_a input_b)
  ```

  **Реализация C:** [bn_mp_div_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=ru#line-7)

  Источник: [bn_mp_div_2.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=ru#line-6) · [tommath.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-402) · [Адаптер LMX: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_64a128886b35665d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2d`](../../docs/core_catalog/bindings/number.lm2#L1936)

  c = a / 2**b, реализовано как c = a >> b

  **Форма вызова [`mp_div_2d`](../../docs/core_catalog/bindings/number.lm2#L1936):**

  ```lm2
  number\bigint\libtommath\div_2d(input_a input_b input_c input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг вправо на определенное количество bit (сохраните частное в c, необязательный остаток в d)

  </details>

  **Реализация C:** [bn_mp_div_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=ru#line-7)

  Источник: [bn_mp_div_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=ru#line-6) · [tommath.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-399) · [Адаптер LMX: number.lm2:1924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1924)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d587a1e8459aa0f1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_3`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3f7d19478fbf95a1)

  а/3 => 3c + d == а

  **Форма вызова `mp_div_3`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-78)

  Источник: [tommath.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-405) · [Описание LMX: base_libtommath.lmx:84](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-84) · [tommath.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-406) · [Описание LMX: base_libtommath.lmx:84](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3f7d19478fbf95a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_d`](../../docs/core_catalog/bindings/number.lm2#L2012)

  a/b => cb + d == а

  **Форма вызова [`mp_div_d`](../../docs/core_catalog/bindings/number.lm2#L2012):**

  ```lm2
  number\bigint\libtommath\div_d(input_a input_b input_c input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  деление одной цифры (на основе процедуры из MPI)

  </details>

  **Реализация C:** [bn_mp_div_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=ru#line-7)

  Источник: [bn_mp_div_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=ru#line-6) · [tommath.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-521) · [Адаптер LMX: number.lm2:2000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_23b30b0685478908).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\incr`](../../docs/core_catalog/bindings/number.lm2#L3185)

  Увеличьте "a" на единицу, например "a++". Меняет ввод!

  **Форма вызова [`mp_incr`](../../docs/core_catalog/bindings/number.lm2#L3185):**

  ```lm2
  number\bigint\libtommath\incr(input_a)
  ```

  **Реализация C:** [bn_mp_incr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=ru#line-7)

  Источник: [bn_mp_incr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=ru#line-6) · [tommath.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-501) · [Адаптер LMX: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1f7658d910c8c9ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L1046)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L1046):**

  ```lm2
  number\bigint\imath\mp_int_abs(input_a input_c)
  ```

  **Реализация C:** [imath.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-476)

  Источник: [imath.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-159) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_31a805f6f25f2a2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:160 (imath: mp_int_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L911)

  Устанавливает `c` в сумму `a` и `b`.

  **Форма вызова [`mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L911):**

  ```lm2
  number\bigint\imath\mp_int_add(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-497)

  Источник: [imath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-165) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8c73713c543b2e41).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:166 (imath: mp_int_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L178)

  Устанавливает `c` в сумму `a` и `value`.

  **Форма вызова [`mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L178):**

  ```lm2
  number\bigint\imath\mp_int_add_value(input_a input_value input_c)
  ```

  **Реализация C:** [imath.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-554)

  Источник: [imath.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6c32e66a4cd2e18c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:169 (imath: mp_int_add_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L1032)

  Устанавливает `q` и `r` в частное и остаток от `a / b`, так что уравнение `a == b*q + r` удовлетворяется и `0 <= |r| < |b|`. Деление по степеням 2 обнаруживается и эффективно обрабатывается.

  **Форма вызова [`mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L1032):**

  ```lm2
  number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любой из `q` или `r` может быть NULL, но не оба, и `q` и `r` не могут указывать на одно и то же значение.

  </details>

  **Реализация C:** [imath.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-734)

  Источник: [imath.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1015) · [imath.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-195) · [Адаптер LMX: number.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1015)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_31417285b56fcab7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:195 (imath: mp_int_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-195) · [Адаптер LMX: number.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1015)

- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L247)

  Устанавливает `q` и `r` в частное и остаток от `a / 2^p2`. Это особый случай деления на степени двойки, который более эффективен, чем обычное деление. Обратите внимание, что `mp_int_div()` автоматически обрабатывает этот случай. Эта function предназначена для случаев, когда у вас есть только показатель степени.

  **Форма вызова [`mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L247):**

  ```lm2
  number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
  ```

  **Реализация C:** [imath.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-850)

  Источник: [imath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-202) · [Адаптер LMX: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230) · [imath.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-206) · [Адаптер LMX: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3f3907bcb31b2ee0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:206 (imath: mp_int_div_pow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-206) · [Адаптер LMX: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230)

- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L287)

  Устанавливает `q` и `*r` в частное и остаток от `a / value`. Деление по степеням 2 обнаруживается и эффективно обрабатывается. Остаток закреплен за `0 <= *r < b`. Любой из `q` или `r` может быть NULL.

  **Форма вызова [`mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L287):**

  ```lm2
  number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
  ```

  **Реализация C:** [imath.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-836)

  Источник: [imath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-272) · [imath.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-272)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_226aaceb3fbbdfe0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:200 (imath: mp_int_div_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-272)

- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1127)

  Устанавливает `c` в остаток `a / m`. Он возвращает `MP_UNDEF`, если `m == 0`, или `MP_RANGE`, если `m < 0`. В противном случае остаток закрепляется за `0 <= c < m`.

  **Форма вызова [`mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1127):**

  ```lm2
  number\bigint\imath\mp_int_mod(input_a input_m input_c)
  ```

  **Реализация C:** [imath.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-819)

  Источник: [imath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-208) · [Адаптер LMX: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101) · [imath.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f872e5d5283e216b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:211 (imath: mp_int_mod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)

- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L303)

  Устанавливает `*r` в остаток `a / value`. Остаток закреплен за `0 <= r < value`.

  **Форма вызова [`mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L303):**

  ```lm2
  number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
  ```

  **Реализация в заголовке:** [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292)

  Источник: [imath.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-225) · [Адаптер LMX: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292) · [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_17ed5bf29462926b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:228 (imath: mp_int_mod_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292)

- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L955)

  Устанавливает `c` в продукт `a` и `b`.

  **Форма вызова [`mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L955):**

  ```lm2
  number\bigint\imath\mp_int_mul(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-625)

  Источник: [imath.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-177) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d66396d4601772dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:178 (imath: mp_int_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L162)

  Устанавливает `c` в продукт `a` и `2^p2`. Требуется `p2 >= 0`.

  **Форма вызова [`mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L162):**

  ```lm2
  number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
  ```

  **Реализация C:** [imath.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-684)

  Источник: [imath.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-183) · [Адаптер LMX: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150) · [imath.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e60f0ab22992d195).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:184 (imath: mp_int_mul_pow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150)

- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L188)

  Устанавливает `c` в продукт `a` и `value`.

  **Форма вызова [`mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L188):**

  ```lm2
  number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
  ```

  **Реализация C:** [imath.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-675)

  Источник: [imath.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-180) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-181) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8d09e862e98daecd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:181 (imath: mp_int_mul_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-181) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1541)

  Устанавливает количество цифр, ниже которого при умножении будет использоваться стандартный алгоритм квадратичного умножения "schoolbook", а не алгоритм Карацубы-Офмана. Требуется `ndigits >= sizeof(mp_word)`.

  **Форма вызова [`mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1541):**

  ```lm2
  number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
  ```

  **Реализация C:** [imath.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-166)

  Источник: [imath.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527) · [imath.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b52ac918d1653fb7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:99 (imath: mp_int_multiply_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)

- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L1065)

  Устанавливает `c` в аддитивную инверсию (отрицание) `a`.

  **Форма вызова [`mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L1065):**

  ```lm2
  number\bigint\imath\mp_int_neg(input_a input_c)
  ```

  **Реализация C:** [imath.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-486)

  Источник: [imath.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ba2bc2199161c812).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:163 (imath: mp_int_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L1074)

  Устанавливает `c` в квадрат `a`.

  **Форма вызова [`mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L1074):**

  ```lm2
  number\bigint\imath\mp_int_sqr(input_a input_c)
  ```

  **Реализация C:** [imath.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-697)

  Источник: [imath.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b82de3fe9268837b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:187 (imath: mp_int_sqr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L966)

  Устанавливает `c` на разницу `a` минус `b`.

  **Форма вызова [`mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L966):**

  ```lm2
  number\bigint\imath\mp_int_sub(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-563)

  Источник: [imath.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-171) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-172) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e6f519e77770ae96).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:172 (imath: mp_int_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-172) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L198)

  Устанавливает `c` на разницу `a` минус `value`.

  **Форма вызова [`mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L198):**

  ```lm2
  number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
  ```

  **Реализация C:** [imath.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-616)

  Источник: [imath.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-174) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d3be7e16a782a2e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:175 (imath: mp_int_sub_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1254)

  Устанавливает `z` в ноль. Выделенное storage `z` не изменяется.

  **Форма вызова [`mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1254):**

  ```lm2
  number\bigint\imath\mp_int_zero(input_z)
  ```

  **Реализация C:** [imath.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-468)

  Источник: [imath.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b795f89fa70a50ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:157 (imath: mp_int_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

- [`number\bigint\mod`](../../docs/core_catalog/bindings/number.lm2#L2175)

  c = a mod b, 0 <= c < b

  **Форма вызова [`mp_mod`](../../docs/core_catalog/bindings/number.lm2#L2175):**

  ```lm2
  number\bigint\libtommath\mod(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  c = a mod b, 0 <= c < b, если b > 0, b < c <= 0, если b < 0

  </details>

  **Реализация C:** [bn_mp_mod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=ru#line-7)

  Источник: [bn_mp_mod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=ru#line-6) · [tommath.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-498) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3eefdf9ddf1279f9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1895)

  c = мод 2**b

  **Форма вызова [`mp_mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1895):**

  ```lm2
  number\bigint\libtommath\mod_2d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить значение мод. 2**b

  </details>

  **Реализация C:** [bn_mp_mod_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=ru#line-7)

  Источник: [bn_mp_mod_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=ru#line-6) · [tommath.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-414) · [Адаптер LMX: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9134862c7215b2b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_d`](../../docs/core_catalog/bindings/number.lm2#L1964)

  c = a mod b, 0 <= c < b

  **Форма вызова [`mp_mod_d`](../../docs/core_catalog/bindings/number.lm2#L1964):**

  ```lm2
  number\bigint\libtommath\mod_d(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_mod_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=ru#line-6)

  Источник: [tommath.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-524) · [Адаптер LMX: number.lm2:1954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1954) · [tommath.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-525) · [Адаптер LMX: number.lm2:1954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_244c199681f044b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul`](../../docs/core_catalog/bindings/number.lm2#L2183)

  в = а * б

  **Форма вызова [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L2183):**

  ```lm2
  number\bigint\libtommath\mul(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножение высокого уровня (обрабатывает знак)

  </details>

  **Реализация C:** [bn_mp_mul.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=ru#line-7)

  Источник: [bn_mp_mul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=ru#line-6) · [tommath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-489) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_36b2e2a232e5145c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2`](../../docs/core_catalog/bindings/number.lm2#L2383)

  б = а*2

  **Форма вызова [`mp_mul_2`](../../docs/core_catalog/bindings/number.lm2#L2383):**

  ```lm2
  number\bigint\libtommath\mul_2(input_a input_b)
  ```

  **Реализация C:** [bn_mp_mul_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=ru#line-7)

  Источник: [bn_mp_mul_2.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=ru#line-6) · [tommath.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-411) · [Адаптер LMX: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_486af8a475fa80f7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1903)

  c = a * 2**b, реализовано как c = a << b

  **Форма вызова [`mp_mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1903):**

  ```lm2
  number\bigint\libtommath\mul_2d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг влево на определенное количество bit

  </details>

  **Реализация C:** [bn_mp_mul_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=ru#line-7)

  Источник: [bn_mp_mul_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=ru#line-6) · [tommath.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-408) · [Адаптер LMX: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_20dda597d58ddc90).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_d`](../../docs/core_catalog/bindings/number.lm2#L1987)

  в = а * б

  **Форма вызова [`mp_mul_d`](../../docs/core_catalog/bindings/number.lm2#L1987):**

  ```lm2
  number\bigint\libtommath\mul_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить на цифру

  </details>

  **Реализация C:** [bn_mp_mul_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=ru#line-7)

  Источник: [bn_mp_mul_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=ru#line-6) · [tommath.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-518) · [Адаптер LMX: number.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e80714d0610555ea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mulmod`](../../docs/core_catalog/bindings/number.lm2#L2073)

  d = a * b (модуль c)

  **Форма вызова [`mp_mulmod`](../../docs/core_catalog/bindings/number.lm2#L2073):**

  ```lm2
  number\bigint\libtommath\mulmod(input_a input_b input_c input_d)
  ```

  **Реализация C:** [bn_mp_mulmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=ru#line-7)

  Источник: [bn_mp_mulmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=ru#line-6) · [tommath.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-535) · [Адаптер LMX: number.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b3cc9f9592b75f54).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\neg`](../../docs/core_catalog/bindings/number.lm2#L2390)

  б = -а

  **Форма вызова [`mp_neg`](../../docs/core_catalog/bindings/number.lm2#L2390):**

  ```lm2
  number\bigint\libtommath\neg(input_a input_b)
  ```

  **Реализация C:** [bn_mp_neg.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=ru#line-7)

  Источник: [bn_mp_neg.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=ru#line-6) · [tommath.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-471) · [Адаптер LMX: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_500cb103e5b222ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqr`](../../docs/core_catalog/bindings/number.lm2#L2397)

  б = а*а

  **Форма вызова [`mp_sqr`](../../docs/core_catalog/bindings/number.lm2#L2397):**

  ```lm2
  number\bigint\libtommath\sqr(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет b = a*a

  </details>

  **Реализация C:** [bn_mp_sqr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=ru#line-7)

  Источник: [bn_mp_sqr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=ru#line-6) · [tommath.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-492) · [Адаптер LMX: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29d19bbe125cfcf4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub`](../../docs/core_catalog/bindings/number.lm2#L2207)

  в = а - б

  **Форма вызова [`mp_sub`](../../docs/core_catalog/bindings/number.lm2#L2207):**

  ```lm2
  number\bigint\libtommath\sub(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычитание высокого уровня (обрабатывает знаки)

  </details>

  **Реализация C:** [bn_mp_sub.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=ru#line-7)

  Источник: [bn_mp_sub.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=ru#line-6) · [tommath.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-486) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_bd98e352b1f932dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub_d`](../../docs/core_catalog/bindings/number.lm2#L1995)

  в = а - б

  **Форма вызова [`mp_sub_d`](../../docs/core_catalog/bindings/number.lm2#L1995):**

  ```lm2
  number\bigint\libtommath\sub_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычитание одной цифры

  </details>

  **Реализация C:** [bn_mp_sub_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=ru#line-7)

  Источник: [bn_mp_sub_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=ru#line-6) · [tommath.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-515) · [Адаптер LMX: number.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7d7b4366cdb86145).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\submod`](../../docs/core_catalog/bindings/number.lm2#L2082)

  d = a - b (по модулю c)

  **Форма вызова [`mp_submod`](../../docs/core_catalog/bindings/number.lm2#L2082):**

  ```lm2
  number\bigint\libtommath\submod(input_a input_b input_c input_d)
  ```

  **Реализация C:** [bn_mp_submod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=ru#line-7)

  Источник: [bn_mp_submod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=ru#line-6) · [tommath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-532) · [Адаптер LMX: number.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2052)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4840fb75a07decef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_div_2d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29a3ec7f5530c3d9)

  сдвиг вправо с расширением знака

  **Форма вызова `mp_tc_div_2d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-146)

  Источник: [tommath.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-465) · [Описание LMX: base_libtommath.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-224) · [tommath.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-466) · [Описание LMX: base_libtommath.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29a3ec7f5530c3d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\zero`](../../docs/core_catalog/bindings/number.lm2#L3218)

  установить на ноль

  **Форма вызова [`mp_zero`](../../docs/core_catalog/bindings/number.lm2#L3218):**

  ```lm2
  number\bigint\libtommath\zero(input_a)
  ```

  **Реализация C:** [bn_mp_zero.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=ru#line-7)

  Источник: [bn_mp_zero.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=ru#line-6) · [tommath.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-297) · [Адаптер LMX: number.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_16fed40bb227fa14).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-2"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные рациональные числа; в формах `_int` второй операнд — целое число. |
| `c`, `r` | Результат арифметики; `reduce` сокращает `r` на месте. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1351)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1351):**

  ```lm2
  number\bigint\imath\mp_rat_abs(input_a input_c)
  ```

  **Реализация C:** [imrat.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-197)

  Источник: [imrat.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f07f86521bc86108).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:129 (imath: mp_rat_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1315)

  Устанавливает `c` в сумму `a` и `b`.

  **Форма вызова [`mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1315):**

  ```lm2
  number\bigint\imath\mp_rat_add(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-239)

  Источник: [imrat.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c4eb05351ba24690).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:139 (imath: mp_rat_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

  <a id="scenario-more_science_exact_fraction_sum"></a>
  **Сумма точных дробей**

  Сложим рациональные числа 1/6 и 1/3. Imath хранит числитель и знаменатель как целые числа произвольной точности и сокращает дробь.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_imath.lm2"

  ExactFractionSum:
      return: int
      run:
          number\bigint\imath\mp_rat: a := number\bigint\mp_rat_alloc()
          number\bigint\imath\mp_rat: b := number\bigint\mp_rat_alloc()
          number\bigint\imath\mp_rat: sum := number\bigint\mp_rat_alloc()
          Standard\assert(a != 0 && b != 0 && sum != 0)
          [32]char: text
          Standard\assert(number\bigint\mp_rat_set_value(a 1 6) = ImathNative\okay())
          Standard\assert(number\bigint\mp_rat_set_value(b 1 3) = ImathNative\okay())
          Standard\assert(number\bigint\mp_rat_add(a b sum) = ImathNative\okay())
          Standard\assert(number\bigint\mp_rat_to_string(sum 10 @text[0] 32) = ImathNative\okay())
          Standard\assert(Standard\strcmp(@text[0] "1/2") = 0)
          number\bigint\mp_rat_free(sum)
          number\bigint\mp_rat_free(b)
          number\bigint\mp_rat_free(a)
          Standard\puts("1/6 + 1/3 = 1/2")
          return: 0
  ```

  Строковое представление результата равно 1/2. Все три рациональных числа освобождаются после проверки.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.lm3&lang=ru&ref=main#line-1)

- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L480)

  Устанавливает `c` в сумму `a` и integer `b`.

  **Форма вызова [`mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L480):**

  ```lm2
  number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-291)

  Источник: [imrat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b23fb5c0f7f1da01).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:152 (imath: mp_rat_add_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1323)

  Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

  **Форма вызова [`mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1323):**

  ```lm2
  number\bigint\imath\mp_rat_div(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-263)

  Источник: [imrat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2b90c0fcb939a8b5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:149 (imath: mp_rat_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L489)

  Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

  **Форма вызова [`mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L489):**

  ```lm2
  number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-324)

  Источник: [imrat.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_7756f6525637e8ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:162 (imath: mp_rat_div_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1331)

  Устанавливает `c` в продукт `a` и `b`.

  **Форма вызова [`mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1331):**

  ```lm2
  number\bigint\imath\mp_rat_mul(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-247)

  Источник: [imrat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a803704972e074a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:145 (imath: mp_rat_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L498)

  Устанавливает `c` в произведение `a` и integer `b`.

  **Форма вызова [`mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L498):**

  ```lm2
  number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-311)

  Источник: [imrat.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9105874e25186fd0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:158 (imath: mp_rat_mul_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1366)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1366):**

  ```lm2
  number\bigint\imath\mp_rat_neg(input_a input_c)
  ```

  **Реализация C:** [imrat.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-208)

  Источник: [imrat.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_00a85e93572b2406).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:132 (imath: mp_rat_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1373)

  Устанавливает `c` в значение, обратное `a`, если обратное значение определено. Он возвращает `MP_UNDEF`, если `a` равен нулю.

  **Форма вызова [`mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1373):**

  ```lm2
  number\bigint\imath\mp_rat_recip(input_a input_c)
  ```

  **Реализация C:** [imrat.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-219)

  Источник: [imrat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_093edffecb5608ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:136 (imath: mp_rat_recip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1339)

  Устанавливает `c` на разницу `a` минус `b`.

  **Форма вызова [`mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1339):**

  ```lm2
  number\bigint\imath\mp_rat_sub(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-243)

  Источник: [imrat.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-141) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9c2acb0d119e956d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:142 (imath: mp_rat_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L507)

  Устанавливает `c` на разницу `a` минус integer `b`.

  **Форма вызова [`mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L507):**

  ```lm2
  number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-301)

  Источник: [imrat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_46f5bce4b1b8dd63).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:155 (imath: mp_rat_sub_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1470)

  Устанавливает `r` в ноль. Выделенное storage `r` не изменяется.

  **Форма вызова [`mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1470):**

  ```lm2
  number\bigint\imath\mp_rat_zero(input_r)
  ```

  <a id="worked-capi_6b770423b24a6e73"></a>
  **Пример на LMX · `mp_rat_zero`**

  Посчитаем вызовы `mp_rat_zero` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number\bigint\imath\mp_rat_zero(r)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [imrat.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-192)

  Источник: [imrat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6b770423b24a6e73).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:126 (imath: mp_rat_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Целые операнды логической операции; в shift-формах `b` задаёт число битов. |
| `c`, `z` | Место для результата; операции без отдельного назначения меняют переданное число. |

- [`number\bigint\and`](../../docs/core_catalog/bindings/number.lm2#L2143)

  два дополнения и

  **Форма вызова [`mp_and`](../../docs/core_catalog/bindings/number.lm2#L2143):**

  ```lm2
  number\bigint\libtommath\and(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_and.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=ru#line-7)

  Источник: [bn_mp_and.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=ru#line-6) · [tommath.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-460) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a961e3c61cc8ca81).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L3036)

  Подсчитывает количество младших разрядов, которые равны нулю перед первым нулевым bit.

  **Форма вызова [`mp_cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L3036):**

  ```lm2
  number\bigint\libtommath\cnt_lsb(input_a)
  ```

  **Реализация C:** [bn_mp_cnt_lsb.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=ru#line-11)

  Источник: [bn_mp_cnt_lsb.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=ru#line-10) · [tommath.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-420) · [Адаптер LMX: number.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9670897f3a7aa1e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\complement`](../../docs/core_catalog/bindings/number.lm2#L2362)

  b = ~a (побитовое нет, два дополнения)

  **Форма вызова [`mp_complement`](../../docs/core_catalog/bindings/number.lm2#L2362):**

  ```lm2
  number\bigint\libtommath\complement(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  б = ~а

  </details>

  **Реализация C:** [bn_mp_complement.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=ru#line-7)

  Источник: [bn_mp_complement.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=ru#line-6) · [tommath.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-462) · [Адаптер LMX: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_43aee53d3bdb5673).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\count_bits`](../../docs/core_catalog/bindings/number.lm2#L3042)

  ---> преобразование системы счисления <---

  **Форма вызова [`mp_count_bits`](../../docs/core_catalog/bindings/number.lm2#L3042):**

  ```lm2
  number\bigint\libtommath\count_bits(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает количество bit в int

  </details>

  **Реализация C:** [bn_mp_count_bits.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=ru#line-7)

  Источник: [bn_mp_count_bits.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=ru#line-6) · [tommath.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-730) · [Адаптер LMX: number.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4bbad46bb4a08c8e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1204)

  Возвращает количество значащих bit в `z`.

  **Форма вызова [`mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1204):**

  ```lm2
  number\bigint\imath\mp_int_count_bits(input_z)
  ```

  <a id="worked-capi_4035b2b0b90684c3"></a>
  **Пример на LMX · `mp_int_count_bits`**

  Соберём входные данные для `mp_int_count_bits` в одном описании метода.

  ```lm2
  ReadMpIntCountBits:
      number\bigint\imath\mp_int: z
      return: number\bigint\imath\mp_size
      run:
          return: number\bigint\imath\mp_int_count_bits(z)
  ```

  При вызове `run` получим значение типа `mp_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [imath.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1524)

  Источник: [imath.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-368) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_4035b2b0b90684c3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:369 (imath: mp_int_count_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

- [`number\bigint\lshd`](../../docs/core_catalog/bindings/number.lm2#L2556)

  сдвиг влево на цифры "b"

  **Форма вызова [`mp_lshd`](../../docs/core_catalog/bindings/number.lm2#L2556):**

  ```lm2
  number\bigint\libtommath\lshd(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг влево на определенное количество цифр

  </details>

  **Реализация C:** [bn_mp_lshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=ru#line-7)

  Источник: [bn_mp_lshd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=ru#line-6) · [tommath.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-396) · [Адаптер LMX: number.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b09432b6bd8cbebd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\or`](../../docs/core_catalog/bindings/number.lm2#L2191)

  два дополнения или

  **Форма вызова [`mp_or`](../../docs/core_catalog/bindings/number.lm2#L2191):**

  ```lm2
  number\bigint\libtommath\or(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_or.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=ru#line-7)

  Источник: [bn_mp_or.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=ru#line-6) · [tommath.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-456) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3681e4c001570eff).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rshd`](../../docs/core_catalog/bindings/number.lm2#L2575)

  сдвиг вправо на цифры "b"

  **Форма вызова [`mp_rshd`](../../docs/core_catalog/bindings/number.lm2#L2575):**

  ```lm2
  number\bigint\libtommath\rshd(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг вправо на определенное количество цифр

  </details>

  **Реализация C:** [bn_mp_rshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=ru#line-7)

  Источник: [bn_mp_rshd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=ru#line-6) · [tommath.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-393) · [Адаптер LMX: number.lm2:2568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2568)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ec89ea52dda71902).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_and`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2b330026a0a322c8)

  c = a AND b (двоичное дополнение)

  **Форма вызова `mp_tc_and`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-128)

  Источник: [tommath.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-458) · [Описание LMX: base_libtommath.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-223) · [tommath.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-459) · [Описание LMX: base_libtommath.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2b330026a0a322c8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_or`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9b41d7077a18fb99)

  c = a OR b (двоичное дополнение)

  **Форма вызова `mp_tc_or`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-134)

  Источник: [tommath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-454) · [Описание LMX: base_libtommath.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-225) · [tommath.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-455) · [Описание LMX: base_libtommath.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9b41d7077a18fb99).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_xor`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_daec448a93946ab0)

  c = a XOR b (двоичное дополнение)

  **Форма вызова `mp_tc_xor`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-140)

  Источник: [tommath.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-450) · [Описание LMX: base_libtommath.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-226) · [tommath.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-451) · [Описание LMX: base_libtommath.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-226)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_daec448a93946ab0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\xor`](../../docs/core_catalog/bindings/number.lm2#L2215)

  два дополнения XOR

  **Форма вызова [`mp_xor`](../../docs/core_catalog/bindings/number.lm2#L2215):**

  ```lm2
  number\bigint\libtommath\xor(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_xor.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=ru#line-7)

  Источник: [bn_mp_xor.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=ru#line-6) · [tommath.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-452) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2a44efa7e77c9700).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `ndigits` — Число машинных цифр, задающее стандартную вместимость вновь создаваемых чисел imath.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1534)

  Устанавливает количество цифр по умолчанию, выделенное для `mp_int`, созданного `mp_int_init_size()` с помощью `prec == 0`. Распределения округляются до кратных этому значению. `MP_DEFAULT_PREC` — значение по умолчанию. Требуется `ndigits > 0`.

  **Форма вызова [`mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1534):**

  ```lm2
  number\bigint\imath\mp_int_default_precision(input_ndigits)
  ```

  <a id="worked-capi_c4a5d88c5d657b33"></a>
  **Пример на LMX · `mp_int_default_precision`**

  Посчитаем вызовы `mp_int_default_precision` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number\bigint\imath\mp_int_default_precision(ndigits)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [imath.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-158)

  Источник: [imath.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527) · [imath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c4a5d88c5d657b33).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:94 (imath: mp_int_default_precision)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `base` | Основание и показатель степени либо степень извлекаемого корня. |
| `c`, `ret` | Место для результата. |
| `fast` | Выбор ускоренного алгоритма в форме, принимающей этот параметр. |

- [`number\bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L2564)

  вычисляет a = 2**b

  **Форма вызова [`mp_2expt`](../../docs/core_catalog/bindings/number.lm2#L2564):**

  ```lm2
  number\bigint\libtommath\op_2expt(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет a = 2**b

  Простой алгоритм, который обнуляет int, увеличивает его, а затем просто устанавливает один bit по мере необходимости.

  </details>

  **Реализация C:** [bn_mp_2expt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=ru#line-11)

  Источник: [bn_mp_2expt.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=ru#line-6) · [tommath.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-417) · [Адаптер LMX: number.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7bf0305c58d102b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

  <a id="scenario-more_science_hundred_bit_integer"></a>
  **Целое число шириной более 64 бит**

  Вычислим 2¹⁰⁰ в целом числе произвольной точности. Преобразуем значение в десятичную строку, выделив достаточно места для 31 цифры и завершающего нуля.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_libtommath.lm2"

  HundredBitInteger:
      return: int
      run:
          number\bigint\libtommath\mp_int: value
          [32]char: text
          Standard\assert(number\bigint\init(@value) = LibTomMathNative\okay())
          Standard\assert(number\bigint\op_2expt(@value 100) = LibTomMathNative\okay())
          Standard\assert(number\bigint\to_radix(@value @text[0] 32 0 10) = LibTomMathNative\okay())
          Standard\assert(Standard\strcmp(@text[0] "1267650600228229401496703205376") = 0)
          number\bigint\clear(@value)
          Standard\puts("2^100 = 1267650600228229401496703205376")
          return: 0
  ```

  Точный результат — 1267650600228229401496703205376. Сверим всю строку и освободим внутренние разряды большого числа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.lm3&lang=ru&ref=main#line-1)

- [`number\bigint\expt_d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e51991dbf753d87d)

  **Форма вызова `mp_expt_d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-244)

  Источник: [tommath.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-560) · [Описание LMX: base_libtommath.lmx:92](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e51991dbf753d87d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_d_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_faa180432200c00b)

  **Форма вызова `mp_expt_d_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

  Источник: [tommath.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-561) · [Описание LMX: base_libtommath.lmx:93](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-93) · [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_faa180432200c00b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L1887)

  с = а**б

  **Форма вызова [`mp_expt_n`](../../docs/core_catalog/bindings/number.lm2#L1887):**

  ```lm2
  number\bigint\libtommath\expt_n(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить c = a**b, используя алгоритм умножения на квадрат

  </details>

  **Реализация C:** [bn_mp_expt_n.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=ru#line-7)

  Источник: [bn_mp_expt_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=ru#line-6) · [tommath.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-557) · [Адаптер LMX: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a780d15b3d001aeb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e96d4cc438076720)

  **Форма вызова `mp_expt_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-253)

  Источник: [tommath.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-559) · [Описание LMX: base_libtommath.lmx:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e96d4cc438076720).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L214)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L214):**

  ```lm2
  number\bigint\imath\mp_int_expt(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-865)

  Источник: [imath.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-213) · [Адаптер LMX: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202) · [imath.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-215) · [Адаптер LMX: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f662a9524940e68c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:215 (imath: mp_int_expt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-215) · [Адаптер LMX: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L922)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`), если `b < 0`.

  **Форма вызова [`mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L922):**

  ```lm2
  number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-913)

  Источник: [imath.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-221) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-223) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c1beb035c3b8a404).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:223 (imath: mp_int_expt_full)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-223) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L789)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L789):**

  ```lm2
  number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-889)

  Источник: [imath.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-217) · [Адаптер LMX: number.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-778) · [imath.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-219) · [Адаптер LMX: number.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-778)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3797a1aa9e1d36b9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:219 (imath: mp_int_expt_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-219) · [Адаптер LMX: number.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-778)

- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L225)

  Устанавливает для `c` наибольшее integer, не меньшее `b`-го корня из `a`, используя алгоритм поиска корня Ньютона. Он возвращает `MP_UNDEF`, если `a < 0` и `b` четные.

  **Форма вызова [`mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L225):**

  ```lm2
  number\bigint\imath\mp_int_root(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализация method поиска корня Ньютона, основанная на патче, предоставленном Хэлом Финкелем <half@halssoftware.com>, модифицированном М. Дж. Фромбергером.

  </details>

  **Реализация C:** [imath.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1310)

  Источник: [imath.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1306) · [imath.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-304) · [Адаптер LMX: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d4756115fe9df6f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:307 (imath: mp_int_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-307) · [Адаптер LMX: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L1084)

  Устанавливает для `c` наибольшее integer, не меньшее квадратного корня из `a`. Это частный случай `mp_int_root()`.

  **Форма вызова [`mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L1084):**

  ```lm2
  number\bigint\imath\mp_int_sqrt(input_a input_c)
  ```

  <a id="worked-capi_329d8178587c8d73"></a>
  **Пример на LMX · `mp_int_sqrt`**

  Соберём входные данные для `mp_int_sqrt` в одном описании метода.

  ```lm2
  ReadMpIntSqrt:
      number\bigint\imath\mp_int: a
      number\bigint\imath\mp_int: c
      return: number\bigint\imath\mp_result
      run:
          return: number\bigint\imath\mp_int_sqrt(a c)
  ```

  При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

  Источник: [imath.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-309) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_329d8178587c8d73).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:312 (imath: mp_int_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

- [`number\bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L1840)

  integer логарифм по основанию integer

  **Форма вызова [`mp_log_n`](../../docs/core_catalog/bindings/number.lm2#L1840):**

  ```lm2
  number\bigint\libtommath\log_n(input_a input_base input_c)
  ```

  **Реализация C:** [bn_mp_log_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=ru#line-6)

  Источник: [tommath.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-553) · [Адаптер LMX: number.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1830) · [tommath.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-554) · [Адаптер LMX: number.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1830)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d5b4081c9fd2e24d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\log_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_77d4ecf2485fd4db)

  **Форма вызова `mp_log_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-221)

  Источник: [tommath.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-555) · [Описание LMX: base_libtommath.lmx:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_77d4ecf2485fd4db).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d91ded948cc87e45)

  **Форма вызова `mp_n_root`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-272)

  Источник: [tommath.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-569) · [Описание LMX: base_libtommath.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d91ded948cc87e45).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0e5e0c8808e062d)

  **Форма вызова `mp_n_root_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-262)

  Источник: [tommath.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-570) · [Описание LMX: base_libtommath.lmx:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-162) · [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c0e5e0c8808e062d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L690)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L690):**

  ```lm2
  number\bigint\imath\mp_rat_expt(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-340)

  Источник: [imrat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-680) · [imrat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-680)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f728d6bf0d2ed23).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:166 (imath: mp_rat_expt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-680)

- [`number\bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L1911)

  находит один из корней b-й степени a, такой что |c|**b <= |a|

  **Форма вызова [`mp_root_n`](../../docs/core_catalog/bindings/number.lm2#L1911):**

  ```lm2
  number\bigint\libtommath\root_n(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает ошибку, если a < 0 и b четное

  найти корень n-й степени из integer

  Результат найден так, что (c)**b <= a и (c+1)**b > a

  Этот алгоритм использует аппроксимацию Ньютона x[i+1] = x[i] - f(x[i])/f'(x[i]), которая находит корень за время log(N), где каждый шаг включает в себя справедливый bit.

  </details>

  **Реализация C:** [bn_mp_root_n.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=ru#line-15)

  Источник: [bn_mp_root_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=ru#line-6) · [tommath.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-563) · [Адаптер LMX: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_30716cd3a5c41069).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\root_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0b572148d32896ad)

  **Форма вызова `mp_root_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-281)

  Источник: [tommath.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-568) · [Описание LMX: base_libtommath.lmx:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0b572148d32896ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L2421)

  специальный алгоритм sqrt

  **Форма вызова [`mp_sqrt`](../../docs/core_catalog/bindings/number.lm2#L2421):**

  ```lm2
  number\bigint\libtommath\sqrt(input_arg input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function менее универсальна, чем mp_n_root, проще и быстрее.

  </details>

  **Реализация C:** [bn_mp_sqrt.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=ru#line-7)

  Источник: [bn_mp_sqrt.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=ru#line-6) · [tommath.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-572) · [Адаптер LMX: number.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3961f3d228006c26).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-number-theory"></a>
## Делимость, простые числа и комбинаторика

Здесь находятся НОД, обратные элементы и арифметика по модулю, проверка простоты и выбор параметров вероятностных проверок. Модуль и число раундов передаются явно там, где этого требует метод.


<a id="family-integers-3"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `n`, `m` | Целые операнды; `n`/`m` в modular-операциях задают модуль. |
| `c`, `d`, `result`, `x` | Места для вычисленного числа, дополнительных коэффициентов либо результата проверки простоты согласно функции. |
| `t`, `size`, `flags` | Число раундов проверки простоты, требуемая разрядность и свойства генерируемого простого числа. |
| `mu`, `rho` | Заранее подготовленные коэффициенты редукции Barrett/Montgomery. |

- [`number\bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L3082)

  возвращает 1, если a является допустимым модулем DR

  **Форма вызова [`mp_dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L3082):**

  ```lm2
  number\bigint\libtommath\dr_is_modulus(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет, является ли число действительным модулем DR

  </details>

  **Реализация C:** [bn_mp_dr_is_modulus.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=ru#line-7)

  Источник: [bn_mp_dr_is_modulus.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=ru#line-6) · [tommath.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-608) · [Адаптер LMX: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1fcb3bc6774ec982).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2782)

  уменьшает по модулю n, используя method уменьшенного основания

  **Форма вызова [`mp_dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2782):**

  ```lm2
  number\bigint\libtommath\dr_reduce(input_x input_n input_k)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уменьшите "x" по модулю "n", используя алгоритм уменьшенного основания.

  На основе алгоритма из статьи

  "Generating Efficient Primes for Discrete Log Cryptosystems" Чхэ Хун Лим, Пиль Джун Ли, POSTECH Лаборатории информационных исследований

  Модуль должен иметь специальный format [см. руководство]

  Был изменен для использования вместо него алгоритма 7.10 из книги LTM.

  Входной сигнал x должен находиться в диапазоне 0 <= x <= (n-1)**2

  </details>

  **Реализация C:** [bn_mp_dr_reduce.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=ru#line-20)

  Источник: [bn_mp_dr_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=ru#line-6) · [tommath.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-614) · [Адаптер LMX: number.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9978f7ce57f85710).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2329)

  устанавливает значение "d", необходимое для mp_dr_reduce

  **Форма вызова [`mp_dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2329):**

  ```lm2
  number\bigint\libtommath\dr_setup(input_a input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет значение настройки

  </details>

  **Реализация C:** [bn_mp_dr_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=ru#line-7)

  Источник: [bn_mp_dr_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=ru#line-6) · [tommath.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-611) · [Адаптер LMX: number.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9ad190ad064b1d0c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L2048)

  Y = G**X (мод. P)

  **Форма вызова [`mp_exptmod`](../../docs/core_catalog/bindings/number.lm2#L2048):**

  ```lm2
  number\bigint\libtommath\exptmod(input_G input_X input_P input_Y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это function оболочки, которая вызывает либо нормальную function, либо function Montgomery exptmod.  Первоначально вызов кода Монтгомери был встроен в обычную function, но это тратило много места в stack впустую (поскольку 99% времени вызова кода Монтгомери)

  </details>

  **Реализация C:** [bn_mp_exptmod.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=ru#line-11)

  Источник: [bn_mp_exptmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=ru#line-6) · [tommath.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-635) · [Адаптер LMX: number.lm2:2036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5d958ebb15a49453).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2265)

  выдает такое значение, что U1*a + U2*b = U3

  **Форма вызова [`mp_exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2265):**

  ```lm2
  number\bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расширенный евклидов алгоритм (a, b) дает a*u1 + b*u2 = u3

  </details>

  **Реализация C:** [bn_mp_exteuclid.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=ru#line-9)

  Источник: [bn_mp_exteuclid.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=ru#line-6) · [tommath.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-547) · [Адаптер LMX: number.lm2:2251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cf3d22fd7e46915b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L2151)

  в = (а, б)

  **Форма вызова [`mp_gcd`](../../docs/core_catalog/bindings/number.lm2#L2151):**

  ```lm2
  number\bigint\libtommath\gcd(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Наибольший общий делитель с использованием двоичного method.

  </details>

  **Реализация C:** [bn_mp_gcd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=ru#line-7)

  Источник: [bn_mp_gcd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=ru#line-6) · [tommath.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-544) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_957948db98088987).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L111)

  Сообщает, делится ли `a` на `v`.

  **Форма вызова [`mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L111):**

  ```lm2
  number\bigint\imath\mp_int_divisible_value(input_a input_v)
  ```

  <a id="worked-capi_931e35ff38e82c55"></a>
  **Пример на LMX · `mp_int_divisible_value`**

  Сохраним ответ `mp_int_divisible_value` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := number\bigint\imath\mp_int_divisible_value(a v)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [imath.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1291)

  Источник: [imath.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102) · [imath.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_931e35ff38e82c55).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:249 (imath: mp_int_divisible_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102)

- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L990)

  Устанавливает для `c` наибольший общий делитель `a` и `b`, а для `x` и `y` — значения, удовлетворяющие тождеству Безу `gcd(a, b) = ax + by`.

  **Форма вызова [`mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L990):**

  ```lm2
  number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

  Это снова двоичный алгоритм GCD, но на этот раз мы отслеживаем элементарные матричные операции по ходу дела, поэтому мы можем получить значения x и y, удовлетворяющие c = ax + by.

  </details>

  **Реализация C:** [imath.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1175)

  Источник: [imath.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1171) · [imath.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-291) · [Адаптер LMX: number.lm2:970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-970)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0cd46d6c9fb571c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:296 (imath: mp_int_egcd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-296) · [Адаптер LMX: number.lm2:970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-970)

- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L1011)

  Устанавливает для `c` значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L1011):**

  ```lm2
  number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
  ```

  **Реализация C:** [imath.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1001)

  Источник: [imath.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-994) · [imath.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-994)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e364ac30c62b8c42).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:257 (imath: mp_int_exptmod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-994)

- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L773)

  Устанавливает для `c` значение `value`, возведенное в степень `b` по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L773):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
  ```

  **Реализация C:** [imath.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1039)

  Источник: [imath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-263) · [Адаптер LMX: number.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-757) · [imath.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-265) · [Адаптер LMX: number.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b2ba632e27016e7a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:265 (imath: mp_int_exptmod_bvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-265) · [Адаптер LMX: number.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-757)

- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L267)

  Устанавливает для `c` значение `a`, возведенное в степень `value` по модулю `m`. Он возвращает `MP_RANGE`, если `value < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L267):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
  ```

  **Реализация C:** [imath.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1030)

  Источник: [imath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-259) · [Адаптер LMX: number.lm2:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-251) · [imath.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-261) · [Адаптер LMX: number.lm2:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-251)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1310bc4b8815a33e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:261 (imath: mp_int_exptmod_evalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-261) · [Адаптер LMX: number.lm2:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-251)

- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L870)

  Устанавливает `c` в значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`, с учетом заранее вычисленной константы приведения `mu`, определенной для алгоритма модульного приведения Барретта.

  **Форма вызова [`mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L870):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  </details>

  **Реализация C:** [imath.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1048)

  Источник: [imath.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-850) · [imath.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-850)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_fea09f096e2b1d49).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:272 (imath: mp_int_exptmod_known)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-850)

- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L933)

  Устанавливает `c` как наибольший общий делитель `a` и `b`.

  **Форма вызова [`mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L933):**

  ```lm2
  number\bigint\imath\mp_int_gcd(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

  Бинарный алгоритм GCD Йозефа Штейна, 1961

  </details>

  **Реализация C:** [imath.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1114)

  Источник: [imath.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1113) · [imath.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-285) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f23ac49ce2bca728).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:289 (imath: mp_int_gcd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1115)

  Устанавливает `c` в мультипликативное значение, обратное `a` по модулю `m`, если он существует. Вычисляется наименьший неотрицательный представитель class конгруэнтности.

  **Форма вызова [`mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1115):**

  ```lm2
  number\bigint\imath\mp_int_invmod(input_a input_m input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если инверсия не существует, или `MP_RANGE`, если `a == 0` or `m <= 0`.

  </details>

  **Реализация C:** [imath.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1082)

  Источник: [imath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101) · [imath.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_bfef9b59978f030f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Обратное по модулю число](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E_%D1%87%D0%B8%D1%81%D0%BB%D0%BE) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:283 (imath: mp_int_invmod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)

- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L944)

  Устанавливает `c` как наименьшее общее кратное `a` и `b`.

  **Форма вызова [`mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L944):**

  ```lm2
  number\bigint\imath\mp_int_lcm(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если LCM не определен, например, если `a` и `b` оба равны нулю.

  </details>

  **Реализация C:** [imath.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1272)

  Источник: [imath.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-298) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_24fc9dc031de6058).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наименьшее общее кратное](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%BC%D0%B5%D0%BD%D1%8C%D1%88%D0%B5%D0%B5_%D0%BE%D0%B1%D1%89%D0%B5%D0%B5_%D0%BA%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:302 (imath: mp_int_lcm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1142)

  Устанавливает `c` в константу уменьшения Барретта по модулю `m`. Требуется, чтобы `c` и `m` указывали на разные местоположения.

  **Форма вызова [`mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1142):**

  ```lm2
  number\bigint\imath\mp_int_redux_const(input_m input_c)
  ```

  **Реализация C:** [imath.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1076)

  Источник: [imath.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-274) · [Адаптер LMX: number.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1131) · [imath.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-276) · [Адаптер LMX: number.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9bfc475f99818b9b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:276 (imath: mp_int_redux_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-276) · [Адаптер LMX: number.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1131)

- [`number\bigint\invmod`](../../docs/core_catalog/bindings/number.lm2#L2159)

  c = 1/a (мод b)

  **Форма вызова [`mp_invmod`](../../docs/core_catalog/bindings/number.lm2#L2159):**

  ```lm2
  number\bigint\libtommath\invmod(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  hac 14.61, стр. 608

  </details>

  **Реализация C:** [bn_mp_invmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=ru#line-7)

  Источник: [bn_mp_invmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=ru#line-6) · [tommath.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-541) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2c63e5d25bbf9a8d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Обратное по модулю число](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E_%D1%87%D0%B8%D1%81%D0%BB%D0%BE) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\jacobi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07e0ef36e514c2ef)

  вычисляет Якоби c = (a | n) (или Лежандра, если b простое число)

  **Форма вызова `mp_jacobi`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-16)

  Источник: [tommath.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-581) · [Описание LMX: base_libtommath.lmx:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-143) · [tommath.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-582) · [Описание LMX: base_libtommath.lmx:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_07e0ef36e514c2ef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\kronecker`](../../docs/core_catalog/bindings/number.lm2#L2097)

  вычисляет символ Кронекера c = (a | p) (как jacobi(), но с {a,p} в Z

  **Форма вызова [`mp_kronecker`](../../docs/core_catalog/bindings/number.lm2#L2097):**

  ```lm2
  number\bigint\libtommath\kronecker(input_a input_p input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Символ Кронекера (a|p) Простая реализация алгоритма 1.4.10  в Анри Коэне: "A Course in Computational Algebraic Number Theory"

  {cohen2013course, title={Курс вычислительной алгебраической теории чисел}, автор={Коэн, Анри}, том={138}, год={2013}, издатель={Springer Science \& Business Media} }

  </details>

  **Реализация C:** [bn_mp_kronecker.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=ru#line-20)

  Источник: [bn_mp_kronecker.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=ru#line-7) · [tommath.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-584) · [Адаптер LMX: number.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2087)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fad1032de6d70a03).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\lcm`](../../docs/core_catalog/bindings/number.lm2#L2167)

  c = [a, b] или (a*b)/(a, b)

  **Форма вызова [`mp_lcm`](../../docs/core_catalog/bindings/number.lm2#L2167):**

  ```lm2
  number\bigint\libtommath\lcm(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет наименьшее общее кратное как |a*b|/(a, b)

  </details>

  **Реализация C:** [bn_mp_lcm.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=ru#line-7)

  Источник: [bn_mp_lcm.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=ru#line-6) · [tommath.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-550) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fb359c2124716241).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наименьшее общее кратное](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%BC%D0%B5%D0%BD%D1%8C%D1%88%D0%B5%D0%B5_%D0%BE%D0%B1%D1%89%D0%B5%D0%B5_%D0%BA%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2732)

  вычисляет a = B**n mod b без деления и умножения, что полезно для нормализации чисел в системе Монтгомери.

  **Форма вызова [`mp_montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2732):**

  ```lm2
  number\bigint\libtommath\montgomery_calc_normalization(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвигается с вычитанием, когда результат больше b.

  method немного модифицирован для безусловного сдвига B чуть ниже ведущего bit b.  Это экономит много прецизионного переключения передач.

  </details>

  **Реализация C:** [bn_mp_montgomery_calc_normalization.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=ru#line-12)

  Источник: [bn_mp_montgomery_calc_normalization.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=ru#line-6) · [tommath.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-600) · [Адаптер LMX: number.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_266cc35cff4714bc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2768)

  вычисляет x/R == x (mod N) с помощью сокращения Монтгомери

  **Форма вызова [`mp_montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2768):**

  ```lm2
  number\bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет xR**-1 == x (модуль N) с помощью сокращения Монтгомери

  </details>

  **Реализация C:** [bn_mp_montgomery_reduce.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=ru#line-7)

  Источник: [bn_mp_montgomery_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=ru#line-6) · [tommath.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-605) · [Адаптер LMX: number.lm2:2758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2758)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b5f6805170af69c2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2342)

  настраивает редукцию Монтгомери

  **Форма вызова [`mp_montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2342):**

  ```lm2
  number\bigint\libtommath\montgomery_setup(input_n input_rho)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  настраивает функцию сокращения Монтгомери

  </details>

  **Реализация C:** [bn_mp_montgomery_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=ru#line-7)

  Источник: [bn_mp_montgomery_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=ru#line-6) · [tommath.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-597) · [Адаптер LMX: number.lm2:2333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_049ed31fad62616e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L2112)

  выполняет один тест Ферма "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L2112):**

  ```lm2
  number\bigint\libtommath\prime_fermat(input_a input_b input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняет один тест Ферма.

  Если бы "a" было простым, то b**a == b (mod a), поскольку порядок мультипликативной подгруппы был бы phi(a) = a-1.  Это означает, что это будет то же самое, что b**(a mod (a-1)) == b**1 == b (mod a).

  Устанавливает результат в 1, если сравнение выполнено, или в ноль в противном случае.

  </details>

  **Реализация C:** [bn_mp_prime_fermat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=ru#line-14)

  Источник: [bn_mp_prime_fermat.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=ru#line-6) · [tommath.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-654) · [Адаптер LMX: number.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c0a71bb2daac7a72).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2279)

  выполняет один тест Фробениуса "a", как описано Полом Андервудом. Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2279):**

  ```lm2
  number\bigint\libtommath\prime_frobenius_underwood(input_N input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уровень положительного решения (2^16)-1 = (a+4)*(2*a+5)
  TODO: Оба значения меньше N^(1/4),  пришлось бы использовать вместо a bigint, но любые числа, превышающие примерно 120, уже настолько редки, что их можно игнорировать и все еще получают достаточно псевдопростых чисел.
  Но это по-прежнему ограничение набора доступных псевдопростых чисел, что делает эту реализацию менее безопасной при автономном использовании.

  </details>

  **Реализация C:** [bn_mp_prime_frobenius_underwood.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=ru#line-26)

  Источник: [bn_mp_prime_frobenius_underwood.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=ru#line-13) · [tommath.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-674) · [Адаптер LMX: number.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_78856e9a69c32405).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_divisible`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3643562065c28013)

  result=1, если a делится на одно из первых простых чисел PRIME_SIZE

  **Форма вызова `mp_prime_is_divisible`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-215)

  Источник: [tommath.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-651) · [Описание LMX: base_libtommath.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-169) · [tommath.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-652) · [Описание LMX: base_libtommath.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3643562065c28013).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1871)

  выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3.

  **Форма вызова [`mp_prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1871):**

  ```lm2
  number\bigint\libtommath\prime_is_prime(input_a input_t input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3. Также выполняет начальное сито пробного деления. Определяет, является ли "a" простым числом с вероятностью ошибки не более (1/4)**t). Во время компиляции доступны как сильный тест Лукаса-Селфриджа для завершения теста BPSW, так и отдельный тест Фробениуса. При t<0 выполняется детерминированный тест для простых чисел до 318665857834031151167461. С t<13 (abs(t)-13) дополнительные тесты с последовательными маленькими простыми числами выполняются, начиная с 43. Соответствует ли Fips 186.4, если вызывается с t, вычисленным mp_prime_rabin_miller_trials();

  Устанавливает результат в 1, если вероятно простое число, 0 в противном случае.

  </details>

  **Реализация C:** [bn_mp_prime_is_prime.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=ru#line-17)

  Источник: [tommath.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-679) · [Адаптер LMX: number.lm2:1859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859) · [tommath.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-693) · [Адаптер LMX: number.lm2:1859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_641289b3554a64c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2120)

  выполняет один тест Миллера-Рабина "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2120):**

  ```lm2
  number\bigint\libtommath\prime_miller_rabin(input_a input_b input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Тест Миллера-Рабина от "a" до основания "b", как описано в HAC, стр. 139 Алгоритм 4.24

  Устанавливает результат 0, если он определенно составной, или 1, если он, вероятно, простой.
  В случайном порядке вероятность ошибки не превышает 1/4 , а зачастую и намного ниже.

  </details>

  **Реализация C:** [bn_mp_prime_miller_rabin.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=ru#line-13)

  Источник: [bn_mp_prime_miller_rabin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=ru#line-6) · [tommath.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-659) · [Адаптер LMX: number.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_016e56216d0bc901).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2634)

  находит следующее простое число после числа "a", используя "t" испытания Миллера-Рабина.

  **Форма вызова [`mp_prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2634):**

  ```lm2
  number\bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bbs_style = 1  означает, что штрих должен соответствовать модулю 3 4.

  </details>

  **Реализация C:** [bn_mp_prime_next_prime.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=ru#line-11)

  Источник: [bn_mp_prime_next_prime.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=ru#line-6) · [tommath.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-695) · [Адаптер LMX: number.lm2:2624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2624)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1b4d6b38da939111).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1786)

  Это дает [для заданного размера bit] необходимое количество попыток, при котором Миллер-Рабин дает вероятность отказа ниже, чем 2^-96.

  **Пример LMX:**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(2048)
  ```

  Ожидаемый результат — `6`.

  **Форма вызова [`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1786):**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает количество попыток RM, необходимых для заданного размера bit.

  </details>

  **Реализация C:** [bn_mp_prime_rabin_miller_trials.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=ru#line-32)

  Источник: [bn_mp_prime_rabin_miller_trials.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=ru#line-31) · [tommath.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-664) · [Адаптер LMX: number.lm2:1779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b86a2b9115a978ef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2650)

  **Форма вызова [`mp_prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2650):**

  ```lm2
  number\bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
  ```

  **Реализация C:** [bn_mp_prime_rand.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=ru#line-139)

  Источник: [tommath.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-728) · [Адаптер LMX: number.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0946b56af6bba175).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_random_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0363f1f66d54e477)

  создает действительно случайное простое число заданного размера (в bit),

  **Форма вызова `mp_prime_random_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag следующие:

  MP_PRIME_BBS — сделать простое число соответствующим 3 mod 4
  MP_PRIME_SAFE     - убедиться, что (p-1)/2  также является простым числом (подразумевается, что MP_PRIME_BBS)
  MP_PRIME_2MSB_ON  -  сделать второй старший bit единицей)

  Вам необходимо предоставить callback, который заполняет buffer случайными byte.  "dat" — это parameter, который вы можете передать callback (например, состояние или что-то в этом роде).  Эта function сама не использует "dat", поэтому она может быть NULL.

  </details>

  **Реализация C:** [bn_deprecated.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-28)

  Источник: [tommath.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-713) · [Описание LMX: base_libtommath.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-176) · [tommath.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-726) · [Описание LMX: base_libtommath.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0363f1f66d54e477).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2291)

  выполняет один сильный тест Лукаса-Селфриджа "a". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2291):**

  ```lm2
  number\bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
  ```

  **Реализация C:** [bn_mp_prime_strong_lucas_selfridge.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=ru#line-57)

  Источник: [tommath.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-669) · [Адаптер LMX: number.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2283) · [tommath.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-672) · [Адаптер LMX: number.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_97f5ed29ae1080d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce`](../../docs/core_catalog/bindings/number.lm2#L2811)

  Сокращение Барретта: вычисляет a (mod b) с заранее вычисленным значением c.

  **Форма вызова [`mp_reduce`](../../docs/core_catalog/bindings/number.lm2#L2811):**

  ```lm2
  number\bigint\libtommath\reduce(input_x input_m input_mu)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагается, что 0 < x <= m*m, обратите внимание, что если 0 > x > -(m*m), то вы можете просто вычислить сокращение как -1 * mp_reduce(mp_abs(x)) [псевдокод].

  уменьшает x по модулю m, предполагает 0 < x < m**2, mu предварительно вычисляется с помощью mp_reduce_setup.
  Из HAC стр. 604 Алгоритм 14.42

  </details>

  **Реализация C:** [bn_mp_reduce.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=ru#line-10)

  Источник: [bn_mp_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=ru#line-6) · [tommath.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-590) · [Адаптер LMX: number.lm2:2801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2801)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5e685ac402914bfd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2754)

  уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

  **Форма вызова [`mp_reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2754):**

  ```lm2
  number\bigint\libtommath\reduce_2k(input_a input_n input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уменьшает по модулю n, где n имеет вид 2**p - d

  </details>

  **Реализация C:** [bn_mp_reduce_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=ru#line-6) · [tommath.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-623) · [Адаптер LMX: number.lm2:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2744)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d8f07865e7540aba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2797)

  уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

  **Форма вызова [`mp_reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2797):**

  ```lm2
  number\bigint\libtommath\reduce_2k_l(input_a input_n input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уменьшает по модулю n, где n имеет вид 2**p - d. Это отличается от reduce_2k, поскольку "d" может быть больше одной цифры.

  </details>

  **Реализация C:** [bn_mp_reduce_2k_l.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=ru#line-10)

  Источник: [bn_mp_reduce_2k_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=ru#line-6) · [tommath.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-632) · [Адаптер LMX: number.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a7c481b0834a2316).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2317)

  определяет значение k для уменьшения на 2k

  **Форма вызова [`mp_reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2317):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup(input_a input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет значение настройки

  </details>

  **Реализация C:** [bn_mp_reduce_2k_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=ru#line-6) · [tommath.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-620) · [Адаптер LMX: number.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_6feb6fffda545ecc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2409)

  определяет значение k для уменьшения на 2k

  **Форма вызова [`mp_reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2409):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup_l(input_a input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет значение настройки

  </details>

  **Реализация C:** [bn_mp_reduce_2k_setup_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k_setup_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=ru#line-6) · [tommath.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-629) · [Адаптер LMX: number.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2870094ed61a8b14).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L3099)

  возвращает true, если a можно уменьшить с помощью mp_reduce_2k

  **Форма вызова [`mp_reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L3099):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет, можно ли использовать mp_reduce_2k

  </details>

  **Реализация C:** [bn_mp_reduce_is_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_is_2k.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=ru#line-6) · [tommath.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-617) · [Адаптер LMX: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f6114f046903487d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L3105)

  возвращает true, если a можно уменьшить с помощью mp_reduce_2k_l

  **Форма вызова [`mp_reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L3105):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k_l(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет, можно ли использовать reduce_2k_l

  </details>

  **Реализация C:** [bn_mp_reduce_is_2k_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_is_2k_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=ru#line-6) · [tommath.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-626) · [Адаптер LMX: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ddf698368aa81c27).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2739)

  используется для настройки уменьшения Барретта для данного модуля b

  **Форма вызова [`mp_reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2739):**

  ```lm2
  number\bigint\libtommath\reduce_setup(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно рассчитать значение, необходимое для уменьшения Барретта. Для данного модуля "b" рассчитывается значение, необходимое в "a".

  </details>

  **Реализация C:** [bn_mp_reduce_setup.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=ru#line-9)

  Источник: [bn_mp_reduce_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=ru#line-6) · [tommath.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-587) · [Адаптер LMX: number.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cb1c0ff43043e897).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2199)

  с = а * а (мод b)

  **Форма вызова [`mp_sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2199):**

  ```lm2
  number\bigint\libtommath\sqrmod(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_sqrmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=ru#line-7)

  Источник: [bn_mp_sqrmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=ru#line-6) · [tommath.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-538) · [Адаптер LMX: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0f563d79693cd2c7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2229)

  специальный sqrt (мод прайм)

  **Форма вызова [`mp_sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2229):**

  ```lm2
  number\bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм Тонелли-Шанкса https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
  https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

  </details>

  **Реализация C:** [bn_mp_sqrtmod_prime.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=ru#line-12)

  Источник: [bn_mp_sqrtmod_prime.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=ru#line-6) · [tommath.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-575) · [Адаптер LMX: number.lm2:2219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_20dde80af74fdca1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_b86a2b9115a978ef"></a>
#### Пример на LMX · `mp_prime_rabin_miller_trials`

Планируем проверку простоты числа длиной 2048 бит. Узнаем, сколько раундов теста Миллера — Рабина рекомендует LibTomMath для такого размера.

```lm2
PrimalityRounds:
    return: int
    run:
        int: bitCount := 2048
        return: number\bigint\libtommath\prime_rabin_miller_trials(bitCount)
```

Результат 6 задаёт число раундов. Само число на простоту проверяет отдельная операция.

[`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b86a2b9115a978ef) · [Исходные данные](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L58)

**Практические примеры**

- [Целое число шириной более 64 бит](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#scenario-more_science_hundred_bit_integer)

<a id="family-rational-3"></a>
### Рациональные числа

**Аргументы:** `r` — Рациональное число, сокращаемое на месте до канонической формы.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1428)

  Сокращает `r` на месте до наименьших значений и канонической формы.

  **Форма вызова [`mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1428):**

  ```lm2
  number\bigint\imath\mp_rat_reduce(input_r)
  ```

  <a id="worked-capi_6729cd18774009a5"></a>
  **Пример на LMX · `mp_rat_reduce`**

  Соберём входные данные для `mp_rat_reduce` в одном описании метода.

  ```lm2
  ReadMpRatReduce:
      number\bigint\imath\mp_rat: r
      return: number\bigint\imath\mp_result
      run:
          return: number\bigint\imath\mp_rat_reduce(r)
  ```

  При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ноль представлен как 0/1, one как 1/1, , а знаки корректируются таким образом, чтобы знак значения переносился в числитель.

  </details>

  **Реализация C:** [imrat.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-74)

  Источник: [imrat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-65) · [Адаптер LMX: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imrat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6729cd18774009a5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:69 (imath: mp_rat_reduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `digits` | Назначение для случайного целого и число машинных цифр результата. |
| `r`, `source` | Объект/функция источника случайных данных, выбираемые конкретной формой. |

- [`number\bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L2525)

  создает псевдослучайный mp_int заданного размера

  **Форма вызова [`mp_rand`](../../docs/core_catalog/bindings/number.lm2#L2525):**

  ```lm2
  number\bigint\libtommath\rand(input_a input_digits)
  ```

  **Реализация C:** [bn_mp_rand.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-13)

  Источник: [tommath.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-425) · [Адаптер LMX: number.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2517) · [tommath.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-426) · [Адаптер LMX: number.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2517)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3214e93c519f4119).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_digit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5b82b6295ee2ce15)

  создает псевдослучайный маленький int заданного размера

  **Форма вызова `mp_rand_digit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-34)

  Источник: [tommath.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-427) · [Описание LMX: base_libtommath.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-180) · [tommath.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-428) · [Описание LMX: base_libtommath.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5b82b6295ee2ce15).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L3005)

  использовать собственный источник случайных данных вместо источника, предоставленного платформой

  **Форма вызова [`mp_rand_source`](../../docs/core_catalog/bindings/number.lm2#L3005):**

  ```lm2
  number\bigint\libtommath\rand_source(input_source)
  ```

  <a id="worked-capi_12ca1caf1f2a83a0"></a>
  **Пример на LMX · `mp_rand_source`**

  Посчитаем вызовы `rand_source` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number\bigint\libtommath\rand_source(source)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [bn_mp_rand.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-8)

  Источник: [tommath.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-429) · [Адаптер LMX: number.lm2:2999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2999) · [tommath.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-430) · [Адаптер LMX: number.lm2:2999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_12ca1caf1f2a83a0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-context"></a>
## Контексты, память и диагностика


<a id="family-integers-4"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `Z`, `mp` | Объект числа для инициализации, изменения или освобождения. |
| `old`, `b`, `c` | Источник копирования либо второе число при обмене; swap меняет оба объекта. |
| `size`, `prec` | Резервируемая вместимость в машинных цифрах, а не десятичных знаках. |
| `value`, `uvalue` | Начальное знаковое либо беззнаковое малое целое. |

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L830)

  **Форма вызова [`MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L830):**

  ```lm2
  number\bigint\imath\MP_ALLOC(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

  Источник: [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ceb94e7caef29233).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:67 (imath: MP_ALLOC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L846)

  **Форма вызова [`MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L846):**

  ```lm2
  number\bigint\imath\MP_DIGITS(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840)

  Источник: [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_cf43fab1583f7689).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:66 (imath: MP_DIGITS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840)

- [`number\bigint\MP_USED`](../../docs/core_catalog/bindings/number.lm2#L836)

  **Форма вызова [`MP_USED`](../../docs/core_catalog/bindings/number.lm2#L836):**

  ```lm2
  number\bigint\imath\MP_USED(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

  Источник: [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8259ec6d432ff155).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:68 (imath: MP_USED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

- [`number\bigint\clear`](../../docs/core_catalog/bindings/number.lm2#L3212)

  освободить бигнум

  **Форма вызова [`mp_clear`](../../docs/core_catalog/bindings/number.lm2#L3212):**

  ```lm2
  number\bigint\libtommath\clear(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  очистить один (освобождает)

  </details>

  **Реализация C:** [bn_mp_clear.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=ru#line-7)

  Источник: [bn_mp_clear.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=ru#line-6) · [tommath.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-270) · [Адаптер LMX: number.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b2d0947fc601d6d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\clear_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b740e224d8a03aea)

  очистить серию argument, оканчивающуюся нулем

  **Форма вызова `mp_clear_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bn_mp_clear_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=ru#line-8)

  Источник: [tommath.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-276) · [Описание LMX: base_libtommath.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-72) · [tommath.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-277) · [Описание LMX: base_libtommath.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b740e224d8a03aea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\copy`](../../docs/core_catalog/bindings/number.lm2#L2369)

  копия, б = а

  **Форма вызова [`mp_copy`](../../docs/core_catalog/bindings/number.lm2#L2369):**

  ```lm2
  number\bigint\libtommath\copy(input_a input_b)
  ```

  **Реализация C:** [bn_mp_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=ru#line-7)

  Источник: [bn_mp_copy.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=ru#line-6) · [tommath.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-363) · [Адаптер LMX: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f505c364daa01929).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exch`](../../docs/core_catalog/bindings/number.lm2#L3229)

  поменять два целых числа

  **Форма вызова [`mp_exch`](../../docs/core_catalog/bindings/number.lm2#L3229):**

  ```lm2
  number\bigint\libtommath\exch(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поменяйте местами элементы двух целых чисел, в тех случаях, когда вы не можете просто поменять местами pointer mp_int.

  </details>

  **Реализация C:** [bn_mp_exch.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=ru#line-9)

  Источник: [bn_mp_exch.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=ru#line-6) · [tommath.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-279) · [Адаптер LMX: number.lm2:3222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_91fa7c0c1f9a25a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\grow`](../../docs/core_catalog/bindings/number.lm2#L2537)

  вырастить int до заданного размера

  **Форма вызова [`mp_grow`](../../docs/core_catalog/bindings/number.lm2#L2537):**

  ```lm2
  number\bigint\libtommath\grow(input_a input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  расти по мере необходимости

  </details>

  **Реализация C:** [bn_mp_grow.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=ru#line-7)

  Источник: [bn_mp_grow.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=ru#line-6) · [tommath.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-285) · [Адаптер LMX: number.lm2:2529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2529)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_07adb676375e08b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init`](../../docs/core_catalog/bindings/number.lm2#L3191)

  инициализировать большое число

  **Форма вызова [`mp_init`](../../docs/core_catalog/bindings/number.lm2#L3191):**

  ```lm2
  number\bigint\libtommath\init(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать новый mp_int

  </details>

  **Реализация C:** [bn_mp_init.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=ru#line-7)

  Источник: [bn_mp_init.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=ru#line-6) · [tommath.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cb2a6d9bbfc3fddf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_copy`](../../docs/core_catalog/bindings/number.lm2#L2724)

  инициализации и копии, a = b

  **Форма вызова [`mp_init_copy`](../../docs/core_catalog/bindings/number.lm2#L2724):**

  ```lm2
  number\bigint\libtommath\init_copy(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создает "a", а затем копирует в него b

  </details>

  **Реализация C:** [bn_mp_init_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=ru#line-7)

  Источник: [bn_mp_init_copy.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=ru#line-6) · [tommath.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_53d36f2f4c60e9fb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i32`](../../docs/core_catalog/bindings/number.lm2#L2587)

  **Форма вызова [`mp_init_i32`](../../docs/core_catalog/bindings/number.lm2#L2587):**

  ```lm2
  number\bigint\libtommath\init_i32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2580)

  Источник: [tommath.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-307) · [Адаптер LMX: number.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2580)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_8a5a7cf8d76bf5f0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i64`](../../docs/core_catalog/bindings/number.lm2#L2609)

  **Форма вызова [`mp_init_i64`](../../docs/core_catalog/bindings/number.lm2#L2609):**

  ```lm2
  number\bigint\libtommath\init_i64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2602)

  Источник: [tommath.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-317) · [Адаптер LMX: number.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_91a9cbdd4e4e1854).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_l`](../../docs/core_catalog/bindings/number.lm2#L2677)

  **Форма вызова [`mp_init_l`](../../docs/core_catalog/bindings/number.lm2#L2677):**

  ```lm2
  number\bigint\libtommath\init_l(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2670)

  Источник: [tommath.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2670)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dc50ad3b4609725e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_599af3be7720a827)

  **Форма вызова `mp_init_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-203) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Описание LMX: base_libtommath.lmx:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-128)

  Источник: [tommath.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-343) · [Описание LMX: base_libtommath.lmx:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_599af3be7720a827).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d55bf0188cd67d83)

  инициализировать серию argument, завершающуюся нулем

  **Форма вызова `mp_init_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bn_mp_init_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=ru#line-8)

  Источник: [tommath.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-273) · [Описание LMX: base_libtommath.lmx:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-129) · [tommath.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-274) · [Описание LMX: base_libtommath.lmx:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d55bf0188cd67d83).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set`](../../docs/core_catalog/bindings/number.lm2#L2700)

  инициализировать и установить цифру

  **Форма вызова [`mp_init_set`](../../docs/core_catalog/bindings/number.lm2#L2700):**

  ```lm2
  number\bigint\libtommath\init_set(input_a input_b)
  ```

  **Реализация C:** [bn_mp_init_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=ru#line-7)

  Источник: [bn_mp_init_set.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=ru#line-6) · [tommath.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-352) · [Адаптер LMX: number.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3db1938bde4a60f0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_31a7332a96b2a366)

  **Форма вызова `mp_init_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-152)

  Источник: [tommath.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-361) · [Описание LMX: base_libtommath.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_31a7332a96b2a366).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_size`](../../docs/core_catalog/bindings/number.lm2#L2544)

  инициализировать заданное количество цифр

  **Форма вызова [`mp_init_size`](../../docs/core_catalog/bindings/number.lm2#L2544):**

  ```lm2
  number\bigint\libtommath\init_size(input_a input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать mp_init для заданного размера

  </details>

  **Реализация C:** [bn_mp_init_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=ru#line-7)

  Источник: [bn_mp_init_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=ru#line-6) · [tommath.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-288) · [Адаптер LMX: number.lm2:2529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2529)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e5ca473c67c58de4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u32`](../../docs/core_catalog/bindings/number.lm2#L2846)

  **Форма вызова [`mp_init_u32`](../../docs/core_catalog/bindings/number.lm2#L2846):**

  ```lm2
  number\bigint\libtommath\init_u32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2839)

  Источник: [tommath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f47b19ba33c66943).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u64`](../../docs/core_catalog/bindings/number.lm2#L2869)

  **Форма вызова [`mp_init_u64`](../../docs/core_catalog/bindings/number.lm2#L2869):**

  ```lm2
  number\bigint\libtommath\init_u64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2862)

  Источник: [tommath.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-322) · [Адаптер LMX: number.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2862)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_63dfcf291fca99f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ul`](../../docs/core_catalog/bindings/number.lm2#L2892)

  **Форма вызова [`mp_init_ul`](../../docs/core_catalog/bindings/number.lm2#L2892):**

  ```lm2
  number\bigint\libtommath\init_ul(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2885)

  Источник: [tommath.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-338) · [Адаптер LMX: number.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2885)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dfffac776edb1703).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c355d766de326d31)

  **Форма вызова `mp_init_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-209) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Описание LMX: base_libtommath.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-136)

  Источник: [tommath.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-348) · [Описание LMX: base_libtommath.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c355d766de326d31).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1572)

  Выделяет в heap новый `mpz_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

  **Форма вызова [`mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1572):**

  ```lm2
  number\bigint\imath\mp_int_alloc()
  ```

  **Реализация C:** [imath.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-338)

  Источник: [imath.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1565) · [imath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1565)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5d2ffadd6783e2b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:119 (imath: mp_int_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1565)

- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1239)

  Освобождает storage, используемое `z`.

  **Форма вызова [`mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1239):**

  ```lm2
  number\bigint\imath\mp_int_clear(input_z)
  ```

  **Реализация C:** [imath.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-419)

  Источник: [imath.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f6555e5f00705415).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:143 (imath: mp_int_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L1056)

  Заменяет значение `c` копией значения `a`. Новая memory не выделяется, если `a` не имеет более значащих цифр, чем выделено `c`.

  **Форма вызова [`mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L1056):**

  ```lm2
  number\bigint\imath\mp_int_copy(input_a input_c)
  ```

  **Реализация C:** [imath.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-436)

  Источник: [imath.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d243b2a5a275e3e0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:151 (imath: mp_int_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1247)

  Освобождает storage, используемое `z`, а также сам `z`. Это следует использовать только для `z`, выделенного `mp_int_alloc()`.

  **Форма вызова [`mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1247):**

  ```lm2
  number\bigint\imath\mp_int_free(input_z)
  ```

  **Реализация C:** [imath.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-429)

  Источник: [imath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1c6d156e5ad62687).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:147 (imath: mp_int_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1186)

  Инициализирует `z` с точностью в один разряд и устанавливает его значение в ноль. function не может завершиться ошибкой, кроме случая `z == NULL`.

  **Форма вызова [`mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1186):**

  ```lm2
  number\bigint\imath\mp_int_init(input_z)
  ```

  **Реализация C:** [imath.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-326)

  Источник: [imath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-113) · [Адаптер LMX: number.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1179) · [imath.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1179)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9cd02ab70e1ad721).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:115 (imath: mp_int_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1179)

- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1157)

  Инициализирует `z` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

  **Форма вызова [`mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1157):**

  ```lm2
  number\bigint\imath\mp_int_init_copy(input_z input_old)
  ```

  **Реализация C:** [imath.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-368)

  Источник: [imath.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1146) · [imath.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1146)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_70ec603aec211b81).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:128 (imath: mp_int_init_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1146)

- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L26)

  Инициализирует `z`, используя не менее `prec` цифр памяти, и устанавливает его в ноль. Если `prec` равен нулю, используется точность по умолчанию. В любом случае размер округляется до ближайшего кратного размера слова.

  **Форма вызова [`mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L26):**

  ```lm2
  number\bigint\imath\mp_int_init_size(input_z input_prec)
  ```

  **Реализация C:** [imath.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-346)

  Источник: [imath.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16) · [imath.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_59bd4bcdd34f3bda).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:124 (imath: mp_int_init_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16)

- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L330)

  Инициализирует `z` указанным unsigned `value` с точностью по умолчанию.

  **Форма вызова [`mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L330):**

  ```lm2
  number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
  ```

  **Реализация C:** [imath.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-395)

  Источник: [imath.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-133) · [Адаптер LMX: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321) · [imath.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5508fc498619a890).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:134 (imath: mp_int_init_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)

- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L124)

  Инициализирует `z` указанным знаком `value` с точностью по умолчанию.

  **Форма вызова [`mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L124):**

  ```lm2
  number\bigint\imath\mp_int_init_value(input_z input_value)
  ```

  **Реализация C:** [imath.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-387)

  Источник: [imath.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b56e9ea04452b660).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:131 (imath: mp_int_init_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L1097)

  Меняет местами значения и storage между `a` и `c`.

  **Форма вызова [`mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L1097):**

  ```lm2
  number\bigint\imath\mp_int_swap(input_a input_c)
  ```

  **Реализация C:** [imath.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-456)

  Источник: [imath.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-153) · [Адаптер LMX: number.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1088) · [imath.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1088)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_eb88df08dc4c6244).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:154 (imath: mp_int_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1088)

- [`number\bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L1854)

  возвращает размер представления ASCII

  **Форма вызова [`mp_radix_size`](../../docs/core_catalog/bindings/number.lm2#L1854):**

  ```lm2
  number\bigint\libtommath\radix_size(input_a input_radix input_size)
  ```

  **Реализация C:** [bn_mp_radix_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=ru#line-7)

  Источник: [bn_mp_radix_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=ru#line-6) · [tommath.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-756) · [Адаптер LMX: number.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1844)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ec510dbc03221436).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L3115)

  получить размер подписанного эквивалента

  **Форма вызова [`mp_sbin_size`](../../docs/core_catalog/bindings/number.lm2#L3115):**

  ```lm2
  number\bigint\libtommath\sbin_size(input_a)
  ```

  <a id="worked-capi_64f7b3ffed7be063"></a>
  **Пример на LMX · `mp_sbin_size`**

  Сравним результат `sbin_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := number\bigint\libtommath\sbin_size(a)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [bn_mp_sbin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=ru#line-7)

  Источник: [bn_mp_sbin_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=ru#line-6) · [tommath.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-748) · [Адаптер LMX: number.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_64f7b3ffed7be063).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L3197)

  для бигнума требуется термоусадочный плунжер

  **Форма вызова [`mp_shrink`](../../docs/core_catalog/bindings/number.lm2#L3197):**

  ```lm2
  number\bigint\libtommath\shrink(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уменьшить величину

  </details>

  **Реализация C:** [bn_mp_shrink.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=ru#line-7)

  Источник: [bn_mp_shrink.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=ru#line-6) · [tommath.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f818a2efc282cd70).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L3121)

  получить размер unsigned эквивалента

  **Форма вызова [`mp_ubin_size`](../../docs/core_catalog/bindings/number.lm2#L3121):**

  ```lm2
  number\bigint\libtommath\ubin_size(input_a)
  ```

  **Реализация C:** [bn_mp_ubin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=ru#line-7)

  Источник: [bn_mp_ubin_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=ru#line-6) · [tommath.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-744) · [Адаптер LMX: number.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_626bb659695a1e30).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_191d70292c07264e)

  **Форма вызова `mp_unsigned_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-287)

  Источник: [tommath.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-734) · [Описание LMX: base_libtommath.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_191d70292c07264e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-4"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a`, `c`, `old` | Рациональное число для управления памятью, источник копирования или два обмениваемых объекта. |
| `n_prec`, `d_prec` | Резервируемое число машинных цифр числителя и знаменателя. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1582)

  Выделяет в heap новый `mpq_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

  **Форма вызова [`mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1582):**

  ```lm2
  number\bigint\imath\mp_rat_alloc()
  ```

  **Реализация C:** [imrat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-61)

  Источник: [imrat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1575) · [imrat.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1575)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f86228b28f84d07).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:63 (imath: mp_rat_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1575)

- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1457)

  Освобождает storage, используемое `r`.

  **Форма вызова [`mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1457):**

  ```lm2
  number\bigint\imath\mp_rat_clear(input_r)
  ```

  **Реализация C:** [imrat.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-154)

  Источник: [imrat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_30bff19178cfebf1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:99 (imath: mp_rat_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1359)

  Устанавливает `c` в копию значения `a`. Новая memory не выделяется, если только терм `a` не имеет более значащих цифр, чем выделенный соответствующий терм `c`.

  **Форма вызова [`mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1359):**

  ```lm2
  number\bigint\imath\mp_rat_copy(input_a input_c)
  ```

  **Реализация C:** [imrat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-181)

  Источник: [imrat.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_7a4fc3b0b31d2e1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:123 (imath: mp_rat_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1464)

  Освобождает storage, используемое `r`, а также сам `r`. Это следует использовать только для `r`, выделенного `mp_rat_alloc()`.

  **Форма вызова [`mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1464):**

  ```lm2
  number\bigint\imath\mp_rat_free(input_r)
  ```

  **Реализация C:** [imrat.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-159)

  Источник: [imrat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3b6f7a46509d55ae).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:103 (imath: mp_rat_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1422)

  Инициализирует `r` с точностью до цифры 1 и устанавливает ее в ноль. Эта function не может завершиться ошибкой, если `r` не равен NULL.

  **Форма вызова [`mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1422):**

  ```lm2
  number\bigint\imath\mp_rat_init(input_r)
  ```

  **Реализация C:** [imrat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-49)

  Источник: [imrat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imrat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_207f48dc405c5b5b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:59 (imath: mp_rat_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1386)

  Инициализирует `r` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

  **Форма вызова [`mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1386):**

  ```lm2
  number\bigint\imath\mp_rat_init_copy(input_r input_old)
  ```

  **Реализация C:** [imrat.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-90)

  Источник: [imrat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:1377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1377) · [imrat.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-80) · [Адаптер LMX: number.lm2:1377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1377)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b8a62edcae53a666).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:80 (imath: mp_rat_init_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-80) · [Адаптер LMX: number.lm2:1377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1377)

- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L618)

  Инициализирует `r`, используя не менее `n_prec` цифр для хранения числителя и `d_prec` цифр для хранения знаменателя, а также нулевое значение.

  **Форма вызова [`mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L618):**

  ```lm2
  number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
  ```

  <a id="worked-capi_99022c396b0b89b3"></a>
  **Пример на LMX · `mp_rat_init_size`**

  Соберём входные данные для `mp_rat_init_size` в одном описании метода.

  ```lm2
  ReadMpRatInitSize:
      number\bigint\imath\mp_rat: r
      number\bigint\imath\mp_size: n_prec
      number\bigint\imath\mp_size: d_prec
      return: number\bigint\imath\mp_result
      run:
          return: number\bigint\imath\mp_rat_init_size(r n_prec d_prec)
  ```

  При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если любая точность равна нулю, используется точность по умолчанию, округленная до ближайшего размера слова.

  </details>

  **Реализация C:** [imrat.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-76)

  Источник: [imrat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-607) · [imrat.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-607)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_99022c396b0b89b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:76 (imath: mp_rat_init_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-607)

[Все группы операторов](../operators.ru.md)
