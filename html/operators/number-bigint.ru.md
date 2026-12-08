# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\bigint`.

Длинные целые и рациональные числа имеют собственное хранилище. Инициализируйте входы и назначение, выполните преобразование или арифметику, затем освободите каждый созданный объект. Размер текстового буфера определяется выбранным основанием записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibTomMath | [Справка](../../docs/core_catalog/bindings/base_libtommath.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L1647) | Знаковые целые произвольной точности с явной инициализацией и освобождением. |
| imath | [Справка](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L13) | Целая и рациональная арифметика произвольной точности с явной нативной инициализацией и освобождением. |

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

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1146)

  Вернуть pointer на знаменатель.

  **Форма вызова [`MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1146):**

  ```lm2
  number\bigint\imath\MP_DENOM_P(input_Q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47)

  Источник: [imrat.h:46](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L46) · [imrat.h:47](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6c029f92d5d97c0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_DENOM_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47)

- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1152)

  Вернуть pointer на числитель.

  **Форма вызова [`MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1152):**

  ```lm2
  number\bigint\imath\MP_NUMER_P(input_Q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44)

  Источник: [imrat.h:43](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L43) · [imrat.h:44](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2066ad8a01c5a038).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_NUMER_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44)

- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L585)

  Сообщает длину в byte buffer, необходимого для преобразования `r` с помощью function `mp_rat_to_decimal()` с указанными `radix` и `prec`. Оценка размера buffer может немного превышать фактическую требуемую емкость.

  **Форма вызова [`mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L585):**

  ```lm2
  number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-642)

  Источник: [imrat.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L240) · [imrat.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_936f8596980e70a6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_decimal_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243)

- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L475)

  Устанавливает `ipart` в целую часть `r`, а `fpart` в разность `r - ipart`. Если `r < 0`, то знаки `ipart` и `fpart` также будут отрицательными, если только они не равны нулю.

  **Форма вызова [`mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L475):**

  ```lm2
  number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-359)

  Источник: [imrat.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L168) · [imrat.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_895d13f9d2c85fec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_decompose](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175)

- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L398)

  Устанавливает `z` в копию знаменателя `r`.

  **Форма вызова [`mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L398):**

  ```lm2
  number\bigint\imath\mp_rat_denom(input_r input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-173)

  Источник: [imrat.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L111) · [imrat.h:112](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b8554b551bafdefc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_denom](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112)

- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1277)

  Возвращает pointer на знаменатель `r`.

  **Форма вызова [`mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1277):**

  ```lm2
  number\bigint\imath\mp_rat_denom_ref(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-177)

  Источник: [imrat.h:114](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L114) · [imrat.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_da4c46ca09d72adc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_denom_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115)

- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L405)

  Устанавливает `z` в копию числителя `r`.

  **Форма вызова [`mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L405):**

  ```lm2
  number\bigint\imath\mp_rat_numer(input_r input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-167)

  Источник: [imrat.h:105](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L105) · [imrat.h:106](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e08e388871cc6a1d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_numer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106)

- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1283)

  Возвращает pointer на числитель `r`.

  **Форма вызова [`mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1283):**

  ```lm2
  number\bigint\imath\mp_rat_numer_ref(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-171)

  Источник: [imrat.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L108) · [imrat.h:109](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_34578fcb3935d52c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_numer_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109)

- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L533)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  **Форма вызова [`mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L533):**

  ```lm2
  number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-721)

  Источник: [imrat.h:277](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L277) · [imrat.h:282](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6324c619a1c48b7e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_cdecimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282)

- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L544)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  **Форма вызова [`mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L544):**

  ```lm2
  number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-659)

  Источник: [imrat.h:250](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L250) · [imrat.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f1a0b5ecc56967b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255)

- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L505)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю.

  **Форма вызова [`mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L505):**

  ```lm2
  number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-717)

  Источник: [imrat.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L272) · [imrat.h:275](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b693b785233c4072).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275)

- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L514)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение.

  **Форма вызова [`mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L514):**

  ```lm2
  number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-655)

  Источник: [imrat.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L245) · [imrat.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5e217f5e6e1ed70a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248)

- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L554)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str`, имеющей один из следующих format, каждый из которых имеет необязательный flag ведущего знака:

  **Форма вызова [`mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L554):**

  ```lm2
  number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-702)

  Источник: [imrat.c:697](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.c#L697) · [imrat.h:258](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L258)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c21089cb931a2c21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_ustring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L269)

- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L421)

  Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L421):**

  ```lm2
  number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-102)

  Источник: [imrat.h:82](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L82) · [imrat.h:88](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1c8f971181dceefa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_set](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88)

- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L688)

  Устанавливает значение `r` как отношение unsigned `numer` к unsigned `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L688):**

  ```lm2
  number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-139)

  Источник: [imrat.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L94) · [imrat.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3b166587f8914a12).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96)

- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L658)

  Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L658):**

  ```lm2
  number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-124)

  Источник: [imrat.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L90) · [imrat.h:92](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_bb4bf10c19d0be68).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92)

- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L489)

  Сообщает минимальное количество символов, необходимое для представления `r` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L489):**

  ```lm2
  number\bigint\imath\mp_rat_string_len(input_r input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-626)

  Источник: [imrat.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L235) · [imrat.h:238](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_399cc43d1c10239e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238)

- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L608)

  Преобразует значение `r` в string в формате десятичной точки с указанным основанием, записывая не более `limit` byte данных в заданный output buffer. Он генерирует цифры точности `prec` и требует `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L608):**

  ```lm2
  number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-514)

  Источник: [imrat.h:205](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L205) · [imrat.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d9b61b5273142beb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_to_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232)

- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L704)

  Сообщает, могут ли числитель и знаменатель `r` быть представлены в виде небольших целых чисел со знаком, и если да, то сохраняет соответствующие значения в `num` и `den`. Он возвращает `MP_RANGE`, если любой из них не может быть представлен таким образом.

  **Форма вызова [`mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L704):**

  ```lm2
  number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-477)

  Источник: [imrat.h:194](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L194) · [imrat.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_70ad8bb14b39f78a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_to_ints](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197)

- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L627)

  Преобразует `r` в string с нулевым завершением format `"n/d"` с `n` и `d` в указанном основании и записывает не более `limit` byte в заданный output buffer `str`. Выходные данные числителя включают flag знака, если `r` отрицательный. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L627):**

  ```lm2
  number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-488)

  Источник: [imrat.h:199](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L199) · [imrat.h:203](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b1d2133d4906fdef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203)

<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `rop`, `op` | Многоточное число: чтение заполняет его, запись/получение малого целого читает. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Текстовый/двоичный буфер, его вместимость и фактически записанный размер. |
| `radix`, `order`, `endian`, `nails`, `count` | Основание текста либо порядок слов/байтов, пропускаемые старшие биты слова и число слов двоичного представления. |
| `stream` | Поток для чтения или записи текстового представления. |

- [`number\bigint\mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1363)

  Возвращает pointer на короткую, удобочитаемую string с нулевым завершением, описывающую `res`. Возвращаемая string статически выделяется и не может быть освобождена вызывающей стороной.

  **Форма вызова [`mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1363):**

  ```lm2
  number\bigint\imath\mp_error_string(input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1630)

  Источник: [imath.h:414](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L414) · [imath.h:417](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_61613ec43d1f13c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_error_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)

- [`number\bigint\error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2830)

  error code в string char*

  **Форма вызова [`mp_error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2830):**

  ```lm2
  number\bigint\libtommath\error_to_string(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_error_to_string.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=ru#line-7)

  Источник: [bn_mp_error_to_string.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_error_to_string.c#L6) · [tommath.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_55f02c9fae6fb6c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\export`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0fc6532b84edda47)

  экспортировать двоичные данные

  **Форма вызова `mp_export`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-367)

  Источник: [tommath.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L373) · [tommath.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0fc6532b84edda47).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fread`](../../docs/core_catalog/bindings/number.lm2#L2541)

  прочитать bigint из файлового stream в ASCII

  **Форма вызова [`mp_fread`](../../docs/core_catalog/bindings/number.lm2#L2541):**

  ```lm2
  number\bigint\libtommath\fread(input_a input_radix input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_fread.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=ru#line-8)

  Источник: [bn_mp_fread.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_fread.c#L7) · [tommath.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L759)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_608cf2ee02bed00d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2369)

  чтение ячейки со знаком, обратный порядок byte, первый byte 0==положительный или 1==отрицательный

  **Форма вызова [`mp_from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2369):**

  ```lm2
  number\bigint\libtommath\from_sbin(input_a input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_from_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=ru#line-7)

  Источник: [bn_mp_from_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_sbin.c#L6) · [tommath.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_426a4324c0e76b23).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2377)

  читает unsigned array char, предполагает, что старший бит сохраняется первым [с прямым порядком байтов]

  **Форма вызова [`mp_from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2377):**

  ```lm2
  number\bigint\libtommath\from_ubin(input_a input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_from_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=ru#line-7)

  Источник: [bn_mp_from_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_ubin.c#L6) · [tommath.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_09b55f04473abaa4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fwrite`](../../docs/core_catalog/bindings/number.lm2#L1706)

  **Форма вызова [`mp_fwrite`](../../docs/core_catalog/bindings/number.lm2#L1706):**

  ```lm2
  number\bigint\libtommath\fwrite(input_a input_radix input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_fwrite.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=ru#line-7)

  Источник: [tommath.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L760)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_925a00adad70bbc7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_bit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_32cab9aadde67e17)

  Проверяет bit в позиции b и возвращает MP_YES, если bit равен 1, MP_NO , если это 0, и MP_VAL в случае ошибки.

  **Форма вызова `mp_get_bit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-7)

  Источник: [tommath.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L444) · [tommath.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_32cab9aadde67e17).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_double`](../../docs/core_catalog/bindings/number.lm2#L2901)

  получить и установить дубли

  **Форма вызова [`mp_get_double`](../../docs/core_catalog/bindings/number.lm2#L2901):**

  ```lm2
  number\bigint\libtommath\get_double(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_get_double.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=ru#line-6)

  Источник: [tommath.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L300) · [tommath.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7bb8b38fbbb2da64).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i32`](../../docs/core_catalog/bindings/number.lm2#L2927)

  получить integer, установить integer и инициализировать integer (int32_t)

  **Форма вызова [`mp_get_i32`](../../docs/core_catalog/bindings/number.lm2#L2927):**

  ```lm2
  number\bigint\libtommath\get_i32(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_get_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302)

  Источник: [tommath.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L304) · [tommath.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e7123a0906c409f3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i64`](../../docs/core_catalog/bindings/number.lm2#L2937)

  получить integer, установить integer и инициализировать integer (int64_t)

  **Форма вызова [`mp_get_i64`](../../docs/core_catalog/bindings/number.lm2#L2937):**

  ```lm2
  number\bigint\libtommath\get_i64(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_get_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302)

  Источник: [tommath.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L314) · [tommath.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c9350ec5cc24ef65).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_08da9e5ced56110e)

  получить integer, установить integer и инициализировать integer (устарело)

  **Форма вызова `mp_get_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-179)

  Источник: [tommath.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L354) · [tommath.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_08da9e5ced56110e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_l`](../../docs/core_catalog/bindings/number.lm2#L2947)

  получить integer, установить integer (длинное)

  **Форма вызова [`mp_get_l`](../../docs/core_catalog/bindings/number.lm2#L2947):**

  ```lm2
  number\bigint\libtommath\get_l(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_get_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302)

  Источник: [tommath.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L330) · [tommath.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_067256a088606b31).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_98c2e1e97bce49da)

  получить integer, установить integer (длинное длинное)

  **Форма вызова `mp_get_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-197) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302)

  Источник: [tommath.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L340) · [tommath.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_98c2e1e97bce49da).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e22a4119a07b9d1e)

  **Форма вызова `mp_get_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-185)

  Источник: [tommath.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e22a4119a07b9d1e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8e24dc8034caa63)

  **Форма вызова `mp_get_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-191)

  Источник: [tommath.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d8e24dc8034caa63).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3006)

  получить величину

  **Форма вызова [`mp_get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3006):**

  ```lm2
  number\bigint\libtommath\get_mag_u32(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_get_mag_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289)

  Источник: [tommath.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L324) · [tommath.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2981800eef7812b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3015)

  **Форма вызова [`mp_get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3015):**

  ```lm2
  number\bigint\libtommath\get_mag_u64(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_get_mag_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289)

  Источник: [tommath.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7f39d6886f66be56).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3024)

  **Форма вызова [`mp_get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3024):**

  ```lm2
  number\bigint\libtommath\get_mag_ul(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_get_mag_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289)

  Источник: [tommath.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1c72f443e540b268).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_80db944468b6045c)

  **Форма вызова `mp_get_mag_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-200) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289)

  Источник: [tommath.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_80db944468b6045c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\import`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c6f34384de7490a4)

  импортировать двоичные данные

  **Форма вызова `mp_import`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-360)

  Источник: [tommath.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L377) · [tommath.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c6f34384de7490a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1075)

  Возвращает количество byte, представляющих `z` в дополнительном двоичном файле 2.

  **Форма вызова [`mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1075):**

  ```lm2
  number\bigint\imath\mp_int_binary_len(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1584)

  Источник: [imath.h:391](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L391) · [imath.h:392](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_4d775b35e5bd191f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_binary_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392)

- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L349)

  Считывает двоичное значение, дополняющее 2, из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` может быть перезаписано во время обработки, однако оно будет восстановлено при возврате function.

  **Форма вызова [`mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L349):**

  ```lm2
  number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1555)

  Источник: [imath.h:386](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L386) · [imath.h:389](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d847595ac8c9ac00).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389)

- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L74)

  Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

  **Форма вызова [`mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L74):**

  ```lm2
  number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1471)

  Источник: [imath.h:350](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L350) · [imath.h:366](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d6d75c8af1de6e1a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366)

- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L55)

  Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

  **Форма вызова [`mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L55):**

  ```lm2
  number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1467)

  Источник: [imath.c:1466](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1466) · [imath.h:335](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_84623b25606c0555).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L348)

- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L358)

  Считывает unsigned двоичное значение из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` не изменяется во время обработки.

  **Форма вызова [`mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L358):**

  ```lm2
  number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1606)

  Источник: [imath.h:405](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L405) · [imath.h:408](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0ed53a411b8f7a17).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408)

- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L305)

  Устанавливает `z` в значение указанного unsigned `value`.

  **Форма вызова [`mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L305):**

  ```lm2
  number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-411)

  Источник: [imath.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L139) · [imath.h:140](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f9108b91d68b06c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140)

- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L124)

  Устанавливает `z` в значение указанного `value` со знаком.

  **Форма вызова [`mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L124):**

  ```lm2
  number\bigint\imath\mp_int_set_value(input_z input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-403)

  Источник: [imath.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L136) · [imath.h:137](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2717fa8493ff6241).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137)

- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L38)

  Сообщает минимальное количество символов, необходимое для представления `z` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L38):**

  ```lm2
  number\bigint\imath\mp_int_string_len(input_z input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1454)

  Источник: [imath.h:330](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L330) · [imath.h:333](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b80bee1c7d2efbfd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333)

- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L374)

  Преобразует `z` в дополнительный двоичный файл 2, записывая не более byte `limit` в заданный `buf`. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое buf будет фактически мусором, поскольку function использует buffer как scratch space.

  **Форма вызова [`mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L374):**

  ```lm2
  number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1542)

  Источник: [imath.h:371](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L371) · [imath.h:384](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_286a280fb38ca646).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384)

- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L319)

  Возвращает `MP_OK`, если `z` можно представить как `mp_small`, иначе `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

  **Форма вызова [`mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L319):**

  ```lm2
  number\bigint\imath\mp_int_to_int(input_z input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1357)

  Источник: [imath.h:314](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L314) · [imath.h:316](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_473f2adc8e8f2f24).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316)

- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L92)

  Преобразует `z` в string символов с нулевым завершением в указанном `radix`, записывая не более символов `limit` в `str`, включая завершающее значение NUL. Ведущий `-` используется для обозначения отрицательного значения.

  **Форма вызова [`mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L92):**

  ```lm2
  number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1405)

  Источник: [imath.h:322](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L322) · [imath.h:328](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_68fcae8ec425509c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328)

- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L333)

  Возвращает `MP_OK`, если `z` можно представить как `mp_usmall` или `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

  **Форма вызова [`mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L333):**

  ```lm2
  number\bigint\imath\mp_int_to_uint(input_z input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1381)

  Источник: [imath.h:318](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L318) · [imath.h:320](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_369b5a6d6e82f4f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_uint](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320)

- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L385)

  Преобразует величину `z` в unsigned двоичный формат, записывая не более byte `limit` в заданный `buf`. Знак `z` игнорируется, но `z` не изменяется. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое `buf` будет фактически мусором, поскольку function использует buffer в качестве scratch space во время преобразования.

  **Форма вызова [`mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L385):**

  ```lm2
  number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1598)

  Источник: [imath.h:394](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L394) · [imath.h:403](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_46528c690621ca17).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403)

- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1087)

  Возвращает количество byte, необходимое для представления `z` как unsigned двоичного значения в базе 256.

  **Форма вызова [`mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1087):**

  ```lm2
  number\bigint\imath\mp_int_unsigned_len(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1624)

  Источник: [imath.h:410](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L410) · [imath.h:412](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c824387efddb610e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_unsigned_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412)

- [`number\bigint\pack`](../../docs/core_catalog/bindings/number.lm2#L1692)

  на основе GMP mpz_export. см. http://gmplib.org/manual/Integer-Import-and-Export.html

  **Форма вызова [`mp_pack`](../../docs/core_catalog/bindings/number.lm2#L1692):**

  ```lm2
  number\bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_pack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=ru#line-9)

  Источник: [bn_mp_pack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_pack.c#L6) · [tommath.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c27f9d4f1a89b30f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\pack_count`](../../docs/core_catalog/bindings/number.lm2#L2339)

  упаковать двоичные данные

  **Форма вызова [`mp_pack_count`](../../docs/core_catalog/bindings/number.lm2#L2339):**

  ```lm2
  number\bigint\libtommath\pack_count(input_a input_nails input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_pack_count.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=ru#line-6)

  Источник: [tommath.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L386) · [tommath.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_83901ec919793590).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_radix`](../../docs/core_catalog/bindings/number.lm2#L2354)

  прочитать string [ASCII] в заданном основании

  **Форма вызова [`mp_read_radix`](../../docs/core_catalog/bindings/number.lm2#L2354):**

  ```lm2
  number\bigint\libtommath\read_radix(input_a input_str input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_read_radix.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=ru#line-9)

  Источник: [bn_mp_read_radix.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_read_radix.c#L8) · [tommath.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1d401281a99d3c40).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9c9a7811d664895)

  **Форма вызова `mp_read_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-322)

  Источник: [tommath.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a9c9a7811d664895).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9efc5ed0670483a)

  **Форма вызова `mp_read_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-293)

  Источник: [tommath.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a9efc5ed0670483a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set`](../../docs/core_catalog/bindings/number.lm2#L2587)

  устанавливается на одну unsigned цифру, до MP_DIGIT_MAX

  **Форма вызова [`mp_set`](../../docs/core_catalog/bindings/number.lm2#L2587):**

  ```lm2
  number\bigint\libtommath\set(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=ru#line-7)

  Источник: [bn_mp_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_set.c#L6) · [tommath.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_23260085fb192654).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_double`](../../docs/core_catalog/bindings/number.lm2#L2389)

  **Форма вызова [`mp_set_double`](../../docs/core_catalog/bindings/number.lm2#L2389):**

  ```lm2
  number\bigint\libtommath\set_double(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_set_double.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=ru#line-7)

  Источник: [tommath.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d97b97682247eeac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i32`](../../docs/core_catalog/bindings/number.lm2#L2473)

  **Форма вызова [`mp_set_i32`](../../docs/core_catalog/bindings/number.lm2#L2473):**

  ```lm2
  number\bigint\libtommath\set_i32(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_set_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271)

  Источник: [tommath.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ba41119b5e7d809f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i64`](../../docs/core_catalog/bindings/number.lm2#L2495)

  **Форма вызова [`mp_set_i64`](../../docs/core_catalog/bindings/number.lm2#L2495):**

  ```lm2
  number\bigint\libtommath\set_i64(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_set_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271)

  Источник: [tommath.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_72d23b83bfefec63).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5144b5e315e767c4)

  **Форма вызова `mp_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-158)

  Источник: [tommath.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5144b5e315e767c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_l`](../../docs/core_catalog/bindings/number.lm2#L2563)

  **Форма вызова [`mp_set_l`](../../docs/core_catalog/bindings/number.lm2#L2563):**

  ```lm2
  number\bigint\libtommath\set_l(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_set_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271)

  Источник: [tommath.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4c4b5eaab6bdf421).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fca3e4b3bec760a3)

  **Форма вызова `mp_set_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-206) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271)

  Источник: [tommath.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fca3e4b3bec760a3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fe203695bb62caa7)

  **Форма вызова `mp_set_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-165)

  Источник: [tommath.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fe203695bb62caa7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cfef607d4d87abd1)

  **Форма вызова `mp_set_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-172)

  Источник: [tommath.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L360)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cfef607d4d87abd1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u32`](../../docs/core_catalog/bindings/number.lm2#L2733)

  получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint32_t)

  **Форма вызова [`mp_set_u32`](../../docs/core_catalog/bindings/number.lm2#L2733):**

  ```lm2
  number\bigint\libtommath\set_u32(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_set_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257)

  Источник: [tommath.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L309) · [tommath.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29c46e11ec87e5ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u64`](../../docs/core_catalog/bindings/number.lm2#L2756)

  получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint64_t)

  **Форма вызова [`mp_set_u64`](../../docs/core_catalog/bindings/number.lm2#L2756):**

  ```lm2
  number\bigint\libtommath\set_u64(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_set_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257)

  Источник: [tommath.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L319) · [tommath.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1cb43a1015d00d1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ul`](../../docs/core_catalog/bindings/number.lm2#L2779)

  получить integer, установить integer (длинное без знака)

  **Форма вызова [`mp_set_ul`](../../docs/core_catalog/bindings/number.lm2#L2779):**

  ```lm2
  number\bigint\libtommath\set_ul(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_set_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257)

  Источник: [tommath.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L335) · [tommath.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a775c3d9381ff682).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_65d0c1ad7749ee64)

  получить integer, установить integer (длинное без знака)

  **Форма вызова `mp_set_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-212) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257)

  Источник: [tommath.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L345) · [tommath.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_65d0c1ad7749ee64).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_radix`](../../docs/core_catalog/bindings/number.lm2#L1911)

  хранит большое число в виде string ASCII в заданном основании (2..64)

  **Форма вызова [`mp_to_radix`](../../docs/core_catalog/bindings/number.lm2#L1911):**

  ```lm2
  number\bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_to_radix.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=ru#line-11)

  Источник: [bn_mp_to_radix.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_radix.c#L6) · [tommath.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5692dd8af0803e2d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2315)

  хранить в подписанном format [big endian]

  **Форма вызова [`mp_to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2315):**

  ```lm2
  number\bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_to_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=ru#line-7)

  Источник: [bn_mp_to_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_sbin.c#L6) · [tommath.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2cdda95ed214c5bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_73221b50acdfd89c)

  **Форма вызова `mp_to_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-328)

  Источник: [tommath.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_73221b50acdfd89c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_129283116da75af2)

  **Форма вызова `mp_to_signed_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-334)

  Источник: [tommath.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_129283116da75af2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2324)

  хранить в unsigned format [с прямым порядком байтов]

  **Форма вызова [`mp_to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2324):**

  ```lm2
  number\bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_to_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=ru#line-7)

  Источник: [bn_mp_to_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_ubin.c#L6) · [tommath.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1bfed8adc91a5f78).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dadc010eca5339ea)

  **Форма вызова `mp_to_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-299)

  Источник: [tommath.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dadc010eca5339ea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0ffb1d8448bd98fb)

  **Форма вызова `mp_to_unsigned_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-305)

  Источник: [tommath.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0ffb1d8448bd98fb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c63dea798718a2c4)

  **Форма вызова `mp_toradix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-354)

  Источник: [tommath.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L753)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c63dea798718a2c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cae0ffc1e379c7a2)

  **Форма вызова `mp_toradix_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-345)

  Источник: [tommath.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cae0ffc1e379c7a2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unpack`](../../docs/core_catalog/bindings/number.lm2#L2710)

  распаковать двоичные данные

  **Форма вызова [`mp_unpack`](../../docs/core_catalog/bindings/number.lm2#L2710):**

  ```lm2
  number\bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_unpack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=ru#line-9)

  Источник: [bn_mp_unpack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_unpack.c#L6) · [tommath.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ea42969b9745009f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Сравниваемые целые/рациональные значения; одно значение для предиката. |
| `uv`, `v`, `n`, `d` | Малое целое либо числитель/знаменатель для сравнения с рациональным числом. |
| `ret` | Место для результата проверки в формах с отдельным выходом. |

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L767)

  **Форма вызова [`MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L767):**

  ```lm2
  number\bigint\imath\MP_SIGN(input_Z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69)

  Источник: [imath.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0241d12befccdc4d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_SIGN](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69)

- [`number\bigint\clamp`](../../docs/core_catalog/bindings/number.lm2#L3081)

  обрезать неиспользуемые цифры

  **Форма вызова [`mp_clamp`](../../docs/core_catalog/bindings/number.lm2#L3081):**

  ```lm2
  number\bigint\libtommath\clamp(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_clamp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=ru#line-13)

  Источник: [bn_mp_clamp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clamp.c#L6) · [tommath.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f8d948a89afb2526).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp`](../../docs/core_catalog/bindings/number.lm2#L3036)

  сравнить а и б

  **Форма вызова [`mp_cmp`](../../docs/core_catalog/bindings/number.lm2#L3036):**

  ```lm2
  number\bigint\libtommath\cmp(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_cmp.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=ru#line-7)

  Источник: [bn_mp_cmp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp.c#L6) · [tommath.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_704cd97626f0a092).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1829)

  сравнить с одной цифрой

  **Форма вызова [`mp_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1829):**

  ```lm2
  number\bigint\libtommath\cmp_d(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_cmp_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=ru#line-7)

  Источник: [bn_mp_cmp_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_d.c#L6) · [tommath.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_534f0222676992be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3043)

  сравнить |а| до |b|

  **Форма вызова [`mp_cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3043):**

  ```lm2
  number\bigint\libtommath\cmp_mag(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_cmp_mag.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=ru#line-7)

  Источник: [bn_mp_cmp_mag.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_mag.c#L6) · [tommath.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9c6423daf619404a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L821)

  Возвращает компаратор `a` и `b`.

  **Форма вызова [`mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L821):**

  ```lm2
  number\bigint\imath\mp_int_compare(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-939)

  Источник: [imath.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L232) · [imath.h:233](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_28ef9e3874b200d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233)

- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L829)

  Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

  **Форма вызова [`mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L829):**

  ```lm2
  number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-960)

  Источник: [imath.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L235) · [imath.h:237](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_58741ae668a8c73a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237)

- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L286)

  Возвращает компаратор `z` и unsigned значения `uv`.

  **Форма вызова [`mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L286):**

  ```lm2
  number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-991)

  Источник: [imath.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L245) · [imath.h:246](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ed591dcb02fc1dd1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246)

- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L136)

  Возвращает компаратор `z` и значения со знаком `v`.

  **Форма вызова [`mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L136):**

  ```lm2
  number\bigint\imath\mp_int_compare_value(input_z input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-978)

  Источник: [imath.h:242](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L242) · [imath.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_49f432690079a7f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243)

- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1049)

  Возвращает компаратор `z` и нуля.

  **Форма вызова [`mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1049):**

  ```lm2
  number\bigint\imath\mp_int_compare_zero(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-966)

  Источник: [imath.h:239](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L239) · [imath.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c005a5e48cc4df6e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240)

- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1097)

  Сообщает, является ли `z` четным, имея остаток 0 при делении на 2.

  **Форма вызова [`mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1097):**

  ```lm2
  number\bigint\imath\mp_int_is_even(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111)

  Источник: [imath.h:110](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L110) · [imath.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c2a6fddac5e7cdd7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_is_even](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111)

- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1103)

  Сообщает, является ли `z` нечетным, имея остаток 1 при делении на 2.

  **Форма вызова [`mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1103):**

  ```lm2
  number\bigint\imath\mp_int_is_odd(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108)

  Источник: [imath.h:107](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L107) · [imath.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_dfac7ebaa3ab30bf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_is_odd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108)

- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1055)

  Возвращает `k >= 0` так, что `z` — это `2^k`, если такой `k` существует. Если такого `k` не существует, function возвращает -1.

  **Форма вызова [`mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1055):**

  ```lm2
  number\bigint\imath\mp_int_is_pow2(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1300)

  Источник: [imath.h:251](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L251) · [imath.h:253](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c6478bccac6c5fc4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_is_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253)

- [`number\bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L2183)

  число квадратное?

  **Форма вызова [`mp_is_square`](../../docs/core_catalog/bindings/number.lm2#L2183):**

  ```lm2
  number\bigint\libtommath\is_square(input_arg input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_is_square.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=ru#line-29)

  Источник: [bn_mp_is_square.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_is_square.c#L28) · [tommath.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3cb3a209ffa2e9ec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L2963)

  ---> Основные манипуляции <---

  **Форма вызова [`mp_iseven`](../../docs/core_catalog/bindings/number.lm2#L2963):**

  ```lm2
  number\bigint\libtommath\iseven(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_iseven.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=ru#line-6)

  Источник: [tommath.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L291) · [tommath.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_61830b6d38b9039d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L2968)

  **Форма вызова [`mp_isodd`](../../docs/core_catalog/bindings/number.lm2#L2968):**

  ```lm2
  number\bigint\libtommath\isodd(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_isodd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=ru#line-6)

  Источник: [tommath.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d7e4ae3a77aee60e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1164)

  Возвращает компаратор `a` и `b`.

  **Форма вызова [`mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1164):**

  ```lm2
  number\bigint\imath\mp_rat_compare(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-400)

  Источник: [imrat.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L177) · [imrat.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f1c6f444a15142b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178)

- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1172)

  Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

  **Форма вызова [`mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1172):**

  ```lm2
  number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-422)

  Источник: [imrat.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L180) · [imrat.h:182](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_24fed9fa4d24941e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182)

- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L672)

  Возвращает компаратор `r` и signed отношения `n / d`. Он возвращает `MP_UNDEF`, если `d` равен нулю.

  **Форма вызова [`mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L672):**

  ```lm2
  number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-454)

  Источник: [imrat.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L187) · [imrat.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a1086fd046ebdd7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189)

- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1267)

  Возвращает компаратор `r` и нуля.

  **Форма вызова [`mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1267):**

  ```lm2
  number\bigint\imath\mp_rat_compare_zero(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-452)

  Источник: [imrat.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L184) · [imrat.h:185](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2cd1b46b20b44186).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185)

- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1319)

  Сообщает, является ли `r` integer с каноническим знаменателем 1.

  **Форма вызова [`mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1319):**

  ```lm2
  number\bigint\imath\mp_rat_is_integer(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-473)

  Источник: [imrat.h:191](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L191) · [imrat.h:192](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_18774102c75c9d7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_is_integer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192)

- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1309)

  Сообщает знак `r`.

  **Форма вызова [`mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1309):**

  ```lm2
  number\bigint\imath\mp_rat_sign(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-179)

  Источник: [imrat.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L117) · [imrat.h:118](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a4bd8d6caacebd86).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_sign](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118)

- [`number\bigint\signed_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4947d9db285bfb16)

  **Форма вызова `mp_signed_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-316)

  Источник: [tommath.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4947d9db285bfb16).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1799)

  сдвиг вправо на определенное количество bit с расширением знака

  **Форма вызова [`mp_signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1799):**

  ```lm2
  number\bigint\libtommath\signed_rsh(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_signed_rsh.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=ru#line-7)

  Источник: [bn_mp_signed_rsh.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_signed_rsh.c#L6) · [tommath.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ef0347ba0b973f26).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Шаблон вызова: `number\bigint\mp_int_compare_zero`

Сравнение инициализированного целого произвольной точности со значением 42 с нулём.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        number\bigint\imath\mp_int: z
        return: int
        run:
            return: number\bigint\mp_int_compare_zero(z)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `z` | An initialized mp_int whose numeric value is +42, for example from successful mp_int_init_value. |

Условия этого примера:

- The fixture owns the initialized mpz_t and clears it after the borrowed comparison; an mp_int is not a raw machine integer.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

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

- [`number\bigint\abs`](../../docs/core_catalog/bindings/number.lm2#L2232)

  б = |а|

  **Форма вызова [`mp_abs`](../../docs/core_catalog/bindings/number.lm2#L2232):**

  ```lm2
  number\bigint\libtommath\abs(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_abs.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=ru#line-10)

  Источник: [bn_mp_abs.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_abs.c#L6) · [tommath.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f48f701633b0e71e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add`](../../docs/core_catalog/bindings/number.lm2#L2015)

  в = а + б

  **Форма вызова [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L2015):**

  ```lm2
  number\bigint\libtommath\add(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_add.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=ru#line-7)

  Источник: [bn_mp_add.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add.c#L6) · [tommath.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_03a2cbfe161da319).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add_d`](../../docs/core_catalog/bindings/number.lm2#L1859)

  в = а + б

  **Форма вызова [`mp_add_d`](../../docs/core_catalog/bindings/number.lm2#L1859):**

  ```lm2
  number\bigint\libtommath\add_d(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_add_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=ru#line-7)

  Источник: [bn_mp_add_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add_d.c#L6) · [tommath.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_6c2c62ecfa3479fe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\addmod`](../../docs/core_catalog/bindings/number.lm2#L1944)

  d = a + b (по модулю c)

  **Форма вызова [`mp_addmod`](../../docs/core_catalog/bindings/number.lm2#L1944):**

  ```lm2
  number\bigint\libtommath\addmod(input_a input_b input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_addmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=ru#line-7)

  Источник: [bn_mp_addmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_addmod.c#L6) · [tommath.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9255715cc5162f3a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\decr`](../../docs/core_catalog/bindings/number.lm2#L3054)

  Уменьшите "a" на единицу, например "a--". Меняет ввод!

  **Форма вызова [`mp_decr`](../../docs/core_catalog/bindings/number.lm2#L3054):**

  ```lm2
  number\bigint\libtommath\decr(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_decr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=ru#line-7)

  Источник: [bn_mp_decr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_decr.c#L6) · [tommath.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4f3c05bc6a799252).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div`](../../docs/core_catalog/bindings/number.lm2#L2126)

  a/b => cb + d == а

  **Форма вызова [`mp_div`](../../docs/core_catalog/bindings/number.lm2#L2126):**

  ```lm2
  number\bigint\libtommath\div(input_a input_b input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [bn_mp_div.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-9) · [bn_mp_div.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-86)

  Источник: [tommath.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L495) · [tommath.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c19155abc8c40dd9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2`](../../docs/core_catalog/bindings/number.lm2#L2253)

  б = а/2

  **Форма вызова [`mp_div_2`](../../docs/core_catalog/bindings/number.lm2#L2253):**

  ```lm2
  number\bigint\libtommath\div_2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_div_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=ru#line-7)

  Источник: [bn_mp_div_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2.c#L6) · [tommath.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_64a128886b35665d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2d`](../../docs/core_catalog/bindings/number.lm2#L1816)

  c = a / 2**b, реализовано как c = a >> b

  **Форма вызова [`mp_div_2d`](../../docs/core_catalog/bindings/number.lm2#L1816):**

  ```lm2
  number\bigint\libtommath\div_2d(input_a input_b input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_div_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=ru#line-7)

  Источник: [bn_mp_div_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2d.c#L6) · [tommath.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d587a1e8459aa0f1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_3`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3f7d19478fbf95a1)

  а/3 => 3c + d == а

  **Форма вызова `mp_div_3`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-78)

  Источник: [tommath.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L405) · [tommath.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3f7d19478fbf95a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_d`](../../docs/core_catalog/bindings/number.lm2#L1892)

  a/b => cb + d == а

  **Форма вызова [`mp_div_d`](../../docs/core_catalog/bindings/number.lm2#L1892):**

  ```lm2
  number\bigint\libtommath\div_d(input_a input_b input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_div_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=ru#line-7)

  Источник: [bn_mp_div_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_d.c#L6) · [tommath.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_23b30b0685478908).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\incr`](../../docs/core_catalog/bindings/number.lm2#L3060)

  Увеличьте "a" на единицу, например "a++". Меняет ввод!

  **Форма вызова [`mp_incr`](../../docs/core_catalog/bindings/number.lm2#L3060):**

  ```lm2
  number\bigint\libtommath\incr(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_incr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=ru#line-7)

  Источник: [bn_mp_incr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_incr.c#L6) · [tommath.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1f7658d910c8c9ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L948)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L948):**

  ```lm2
  number\bigint\imath\mp_int_abs(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-476)

  Источник: [imath.h:159](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L159) · [imath.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_31a805f6f25f2a2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160)

- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L843)

  Устанавливает `c` в сумму `a` и `b`.

  **Форма вызова [`mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L843):**

  ```lm2
  number\bigint\imath\mp_int_add(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-497)

  Источник: [imath.h:165](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L165) · [imath.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8c73713c543b2e41).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166)

- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L165)

  Устанавливает `c` в сумму `a` и `value`.

  **Форма вызова [`mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L165):**

  ```lm2
  number\bigint\imath\mp_int_add_value(input_a input_value input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-554)

  Источник: [imath.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L168) · [imath.h:169](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6c32e66a4cd2e18c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_add_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169)

- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L936)

  Устанавливает `q` и `r` в частное и остаток от `a / b`, так что уравнение `a == b*q + r` удовлетворяется и `0 <= |r| < |b|`. Деление по степеням 2 обнаруживается и эффективно обрабатывается.

  **Форма вызова [`mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L936):**

  ```lm2
  number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-734)

  Источник: [imath.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L189) · [imath.h:195](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_31417285b56fcab7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195)

- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L223)

  Устанавливает `q` и `r` в частное и остаток от `a / 2^p2`. Это особый случай деления на степени двойки, который более эффективен, чем обычное деление. Обратите внимание, что `mp_int_div()` автоматически обрабатывает этот случай. Эта function предназначена для случаев, когда у вас есть только показатель степени.

  **Форма вызова [`mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L223):**

  ```lm2
  number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-850)

  Источник: [imath.h:202](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L202) · [imath.h:206](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3f3907bcb31b2ee0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_div_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206)

- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L258)

  Устанавливает `q` и `*r` в частное и остаток от `a / value`. Деление по степеням 2 обнаруживается и эффективно обрабатывается. Остаток закреплен за `0 <= *r < b`. Любой из `q` или `r` может быть NULL.

  **Форма вызова [`mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L258):**

  ```lm2
  number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-836)

  Источник: [imath.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L197) · [imath.h:200](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_226aaceb3fbbdfe0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_div_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200)

- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1013)

  Устанавливает `c` в остаток `a / m`. Он возвращает `MP_UNDEF`, если `m == 0`, или `MP_RANGE`, если `m < 0`. В противном случае остаток закрепляется за `0 <= c < m`.

  **Форма вызова [`mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1013):**

  ```lm2
  number\bigint\imath\mp_int_mod(input_a input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-819)

  Источник: [imath.h:208](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L208) · [imath.h:211](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f872e5d5283e216b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211)

- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L273)

  Устанавливает `*r` в остаток `a / value`. Остаток закреплен за `0 <= r < value`.

  **Форма вызова [`mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L273):**

  ```lm2
  number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228)

  Источник: [imath.h:225](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L225) · [imath.h:228](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_17ed5bf29462926b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mod_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228)

- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L875)

  Устанавливает `c` в продукт `a` и `b`.

  **Форма вызова [`mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L875):**

  ```lm2
  number\bigint\imath\mp_int_mul(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-625)

  Источник: [imath.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L177) · [imath.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d66396d4601772dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178)

- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L151)

  Устанавливает `c` в продукт `a` и `2^p2`. Требуется `p2 >= 0`.

  **Форма вызова [`mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L151):**

  ```lm2
  number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-684)

  Источник: [imath.h:183](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L183) · [imath.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e60f0ab22992d195).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mul_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184)

- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L173)

  Устанавливает `c` в продукт `a` и `value`.

  **Форма вызова [`mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L173):**

  ```lm2
  number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-675)

  Источник: [imath.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L180) · [imath.h:181](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8d09e862e98daecd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mul_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181)

- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1412)

  Устанавливает количество цифр, ниже которого при умножении будет использоваться стандартный алгоритм квадратичного умножения "schoolbook", а не алгоритм Карацубы-Офмана. Требуется `ndigits >= sizeof(mp_word)`.

  **Форма вызова [`mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1412):**

  ```lm2
  number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-166)

  Источник: [imath.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L96) · [imath.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b52ac918d1653fb7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_multiply_threshold](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)

- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L963)

  Устанавливает `c` в аддитивную инверсию (отрицание) `a`.

  **Форма вызова [`mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L963):**

  ```lm2
  number\bigint\imath\mp_int_neg(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-486)

  Источник: [imath.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L162) · [imath.h:163](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ba2bc2199161c812).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163)

- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L970)

  Устанавливает `c` в квадрат `a`.

  **Форма вызова [`mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L970):**

  ```lm2
  number\bigint\imath\mp_int_sqr(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-697)

  Источник: [imath.h:186](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L186) · [imath.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b82de3fe9268837b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sqr](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187)

- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L883)

  Устанавливает `c` на разницу `a` минус `b`.

  **Форма вызова [`mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L883):**

  ```lm2
  number\bigint\imath\mp_int_sub(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-563)

  Источник: [imath.h:171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L171) · [imath.h:172](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e6f519e77770ae96).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172)

- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L181)

  Устанавливает `c` на разницу `a` минус `value`.

  **Форма вызова [`mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L181):**

  ```lm2
  number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-616)

  Источник: [imath.h:174](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L174) · [imath.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d3be7e16a782a2e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sub_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175)

- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1125)

  Устанавливает `z` в ноль. Выделенное storage `z` не изменяется.

  **Форма вызова [`mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1125):**

  ```lm2
  number\bigint\imath\mp_int_zero(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-468)

  Источник: [imath.h:156](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L156) · [imath.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b795f89fa70a50ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157)

- [`number\bigint\mod`](../../docs/core_catalog/bindings/number.lm2#L2055)

  c = a mod b, 0 <= c < b

  **Форма вызова [`mp_mod`](../../docs/core_catalog/bindings/number.lm2#L2055):**

  ```lm2
  number\bigint\libtommath\mod(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=ru#line-7)

  Источник: [bn_mp_mod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod.c#L6) · [tommath.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3eefdf9ddf1279f9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1775)

  c = мод 2**b

  **Форма вызова [`mp_mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1775):**

  ```lm2
  number\bigint\libtommath\mod_2d(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mod_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=ru#line-7)

  Источник: [bn_mp_mod_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod_2d.c#L6) · [tommath.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9134862c7215b2b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_d`](../../docs/core_catalog/bindings/number.lm2#L1844)

  c = a mod b, 0 <= c < b

  **Форма вызова [`mp_mod_d`](../../docs/core_catalog/bindings/number.lm2#L1844):**

  ```lm2
  number\bigint\libtommath\mod_d(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mod_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=ru#line-6)

  Источник: [tommath.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L524) · [tommath.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_244c199681f044b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul`](../../docs/core_catalog/bindings/number.lm2#L2063)

  в = а * б

  **Форма вызова [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L2063):**

  ```lm2
  number\bigint\libtommath\mul(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mul.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=ru#line-7)

  Источник: [bn_mp_mul.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul.c#L6) · [tommath.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_36b2e2a232e5145c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2`](../../docs/core_catalog/bindings/number.lm2#L2260)

  б = а*2

  **Форма вызова [`mp_mul_2`](../../docs/core_catalog/bindings/number.lm2#L2260):**

  ```lm2
  number\bigint\libtommath\mul_2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mul_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=ru#line-7)

  Источник: [bn_mp_mul_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2.c#L6) · [tommath.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L411)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_486af8a475fa80f7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1783)

  c = a * 2**b, реализовано как c = a << b

  **Форма вызова [`mp_mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1783):**

  ```lm2
  number\bigint\libtommath\mul_2d(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mul_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=ru#line-7)

  Источник: [bn_mp_mul_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2d.c#L6) · [tommath.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_20dda597d58ddc90).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_d`](../../docs/core_catalog/bindings/number.lm2#L1867)

  в = а * б

  **Форма вызова [`mp_mul_d`](../../docs/core_catalog/bindings/number.lm2#L1867):**

  ```lm2
  number\bigint\libtommath\mul_d(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mul_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=ru#line-7)

  Источник: [bn_mp_mul_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_d.c#L6) · [tommath.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e80714d0610555ea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mulmod`](../../docs/core_catalog/bindings/number.lm2#L1953)

  d = a * b (модуль c)

  **Форма вызова [`mp_mulmod`](../../docs/core_catalog/bindings/number.lm2#L1953):**

  ```lm2
  number\bigint\libtommath\mulmod(input_a input_b input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_mulmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=ru#line-7)

  Источник: [bn_mp_mulmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mulmod.c#L6) · [tommath.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b3cc9f9592b75f54).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\neg`](../../docs/core_catalog/bindings/number.lm2#L2267)

  б = -а

  **Форма вызова [`mp_neg`](../../docs/core_catalog/bindings/number.lm2#L2267):**

  ```lm2
  number\bigint\libtommath\neg(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_neg.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=ru#line-7)

  Источник: [bn_mp_neg.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_neg.c#L6) · [tommath.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_500cb103e5b222ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqr`](../../docs/core_catalog/bindings/number.lm2#L2274)

  б = а*а

  **Форма вызова [`mp_sqr`](../../docs/core_catalog/bindings/number.lm2#L2274):**

  ```lm2
  number\bigint\libtommath\sqr(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_sqr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=ru#line-7)

  Источник: [bn_mp_sqr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqr.c#L6) · [tommath.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29d19bbe125cfcf4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub`](../../docs/core_catalog/bindings/number.lm2#L2087)

  в = а - б

  **Форма вызова [`mp_sub`](../../docs/core_catalog/bindings/number.lm2#L2087):**

  ```lm2
  number\bigint\libtommath\sub(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_sub.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=ru#line-7)

  Источник: [bn_mp_sub.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub.c#L6) · [tommath.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_bd98e352b1f932dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub_d`](../../docs/core_catalog/bindings/number.lm2#L1875)

  в = а - б

  **Форма вызова [`mp_sub_d`](../../docs/core_catalog/bindings/number.lm2#L1875):**

  ```lm2
  number\bigint\libtommath\sub_d(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_sub_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=ru#line-7)

  Источник: [bn_mp_sub_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub_d.c#L6) · [tommath.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7d7b4366cdb86145).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\submod`](../../docs/core_catalog/bindings/number.lm2#L1962)

  d = a - b (по модулю c)

  **Форма вызова [`mp_submod`](../../docs/core_catalog/bindings/number.lm2#L1962):**

  ```lm2
  number\bigint\libtommath\submod(input_a input_b input_c input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_submod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=ru#line-7)

  Источник: [bn_mp_submod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_submod.c#L6) · [tommath.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4840fb75a07decef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_div_2d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29a3ec7f5530c3d9)

  сдвиг вправо с расширением знака

  **Форма вызова `mp_tc_div_2d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-146)

  Источник: [tommath.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L465) · [tommath.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29a3ec7f5530c3d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\zero`](../../docs/core_catalog/bindings/number.lm2#L3093)

  установить на ноль

  **Форма вызова [`mp_zero`](../../docs/core_catalog/bindings/number.lm2#L3093):**

  ```lm2
  number\bigint\libtommath\zero(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_zero.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=ru#line-7)

  Источник: [bn_mp_zero.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_zero.c#L6) · [tommath.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_16fed40bb227fa14).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-2"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные рациональные числа; в формах `_int` второй операнд — целое число. |
| `c`, `r` | Результат арифметики; `reduce` сокращает `r` на месте. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1222)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1222):**

  ```lm2
  number\bigint\imath\mp_rat_abs(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-197)

  Источник: [imrat.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L128) · [imrat.h:129](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f07f86521bc86108).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129)

- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1186)

  Устанавливает `c` в сумму `a` и `b`.

  **Форма вызова [`mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1186):**

  ```lm2
  number\bigint\imath\mp_rat_add(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-239)

  Источник: [imrat.h:138](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L138) · [imrat.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c4eb05351ba24690).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139)

- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L436)

  Устанавливает `c` в сумму `a` и integer `b`.

  **Форма вызова [`mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L436):**

  ```lm2
  number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-291)

  Источник: [imrat.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L151) · [imrat.h:152](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b23fb5c0f7f1da01).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_add_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152)

- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1194)

  Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

  **Форма вызова [`mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1194):**

  ```lm2
  number\bigint\imath\mp_rat_div(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-263)

  Источник: [imrat.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L147) · [imrat.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2b90c0fcb939a8b5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149)

- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L444)

  Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

  **Форма вызова [`mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L444):**

  ```lm2
  number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-324)

  Источник: [imrat.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L160) · [imrat.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_7756f6525637e8ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_div_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162)

- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1202)

  Устанавливает `c` в продукт `a` и `b`.

  **Форма вызова [`mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1202):**

  ```lm2
  number\bigint\imath\mp_rat_mul(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-247)

  Источник: [imrat.h:144](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L144) · [imrat.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a803704972e074a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145)

- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L452)

  Устанавливает `c` в произведение `a` и integer `b`.

  **Форма вызова [`mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L452):**

  ```lm2
  number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-311)

  Источник: [imrat.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L157) · [imrat.h:158](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9105874e25186fd0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_mul_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158)

- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1237)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1237):**

  ```lm2
  number\bigint\imath\mp_rat_neg(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-208)

  Источник: [imrat.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L131) · [imrat.h:132](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_00a85e93572b2406).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132)

- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1244)

  Устанавливает `c` в значение, обратное `a`, если обратное значение определено. Он возвращает `MP_UNDEF`, если `a` равен нулю.

  **Форма вызова [`mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1244):**

  ```lm2
  number\bigint\imath\mp_rat_recip(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-219)

  Источник: [imrat.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L134) · [imrat.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_093edffecb5608ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_recip](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136)

- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1210)

  Устанавливает `c` на разницу `a` минус `b`.

  **Форма вызова [`mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1210):**

  ```lm2
  number\bigint\imath\mp_rat_sub(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-243)

  Источник: [imrat.h:141](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L141) · [imrat.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9c2acb0d119e956d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142)

- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L460)

  Устанавливает `c` на разницу `a` минус integer `b`.

  **Форма вызова [`mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L460):**

  ```lm2
  number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-301)

  Источник: [imrat.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L154) · [imrat.h:155](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_46f5bce4b1b8dd63).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_sub_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155)

- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1341)

  Устанавливает `r` в ноль. Выделенное storage `r` не изменяется.

  **Форма вызова [`mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1341):**

  ```lm2
  number\bigint\imath\mp_rat_zero(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-192)

  Источник: [imrat.h:125](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L125) · [imrat.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6b770423b24a6e73).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Целые операнды логической операции; в shift-формах `b` задаёт число битов. |
| `c`, `z` | Место для результата; операции без отдельного назначения меняют переданное число. |

- [`number\bigint\and`](../../docs/core_catalog/bindings/number.lm2#L2023)

  два дополнения и

  **Форма вызова [`mp_and`](../../docs/core_catalog/bindings/number.lm2#L2023):**

  ```lm2
  number\bigint\libtommath\and(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_and.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=ru#line-7)

  Источник: [bn_mp_and.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_and.c#L6) · [tommath.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a961e3c61cc8ca81).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L2911)

  Подсчитывает количество младших разрядов, которые равны нулю перед первым нулевым bit.

  **Форма вызова [`mp_cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L2911):**

  ```lm2
  number\bigint\libtommath\cnt_lsb(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_cnt_lsb.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=ru#line-11)

  Источник: [bn_mp_cnt_lsb.c:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cnt_lsb.c#L10) · [tommath.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9670897f3a7aa1e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\complement`](../../docs/core_catalog/bindings/number.lm2#L2239)

  b = ~a (побитовое нет, два дополнения)

  **Форма вызова [`mp_complement`](../../docs/core_catalog/bindings/number.lm2#L2239):**

  ```lm2
  number\bigint\libtommath\complement(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_complement.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=ru#line-7)

  Источник: [bn_mp_complement.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_complement.c#L6) · [tommath.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_43aee53d3bdb5673).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\count_bits`](../../docs/core_catalog/bindings/number.lm2#L2917)

  ---> преобразование системы счисления <---

  **Форма вызова [`mp_count_bits`](../../docs/core_catalog/bindings/number.lm2#L2917):**

  ```lm2
  number\bigint\libtommath\count_bits(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_count_bits.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=ru#line-7)

  Источник: [bn_mp_count_bits.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_count_bits.c#L6) · [tommath.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4bbad46bb4a08c8e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1081)

  Возвращает количество значащих bit в `z`.

  **Форма вызова [`mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1081):**

  ```lm2
  number\bigint\imath\mp_int_count_bits(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1524)

  Источник: [imath.h:368](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L368) · [imath.h:369](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_4035b2b0b90684c3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_count_bits](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369)

- [`number\bigint\lshd`](../../docs/core_catalog/bindings/number.lm2#L2433)

  сдвиг влево на цифры "b"

  **Форма вызова [`mp_lshd`](../../docs/core_catalog/bindings/number.lm2#L2433):**

  ```lm2
  number\bigint\libtommath\lshd(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_lshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=ru#line-7)

  Источник: [bn_mp_lshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lshd.c#L6) · [tommath.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b09432b6bd8cbebd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\or`](../../docs/core_catalog/bindings/number.lm2#L2071)

  два дополнения или

  **Форма вызова [`mp_or`](../../docs/core_catalog/bindings/number.lm2#L2071):**

  ```lm2
  number\bigint\libtommath\or(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_or.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=ru#line-7)

  Источник: [bn_mp_or.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_or.c#L6) · [tommath.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3681e4c001570eff).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rshd`](../../docs/core_catalog/bindings/number.lm2#L2451)

  сдвиг вправо на цифры "b"

  **Форма вызова [`mp_rshd`](../../docs/core_catalog/bindings/number.lm2#L2451):**

  ```lm2
  number\bigint\libtommath\rshd(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_rshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=ru#line-7)

  Источник: [bn_mp_rshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_rshd.c#L6) · [tommath.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ec89ea52dda71902).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_and`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2b330026a0a322c8)

  c = a AND b (двоичное дополнение)

  **Форма вызова `mp_tc_and`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-128)

  Источник: [tommath.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L458) · [tommath.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2b330026a0a322c8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_or`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9b41d7077a18fb99)

  c = a OR b (двоичное дополнение)

  **Форма вызова `mp_tc_or`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-134)

  Источник: [tommath.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L454) · [tommath.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9b41d7077a18fb99).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_xor`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_daec448a93946ab0)

  c = a XOR b (двоичное дополнение)

  **Форма вызова `mp_tc_xor`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-140)

  Источник: [tommath.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L450) · [tommath.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_daec448a93946ab0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\xor`](../../docs/core_catalog/bindings/number.lm2#L2095)

  два дополнения XOR

  **Форма вызова [`mp_xor`](../../docs/core_catalog/bindings/number.lm2#L2095):**

  ```lm2
  number\bigint\libtommath\xor(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_xor.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=ru#line-7)

  Источник: [bn_mp_xor.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_xor.c#L6) · [tommath.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2a44efa7e77c9700).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `ndigits` — Число машинных цифр, задающее стандартную вместимость вновь создаваемых чисел imath.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1405)

  Устанавливает количество цифр по умолчанию, выделенное для `mp_int`, созданного `mp_int_init_size()` с помощью `prec == 0`. Распределения округляются до кратных этому значению. `MP_DEFAULT_PREC` — значение по умолчанию. Требуется `ndigits > 0`.

  **Форма вызова [`mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1405):**

  ```lm2
  number\bigint\imath\mp_int_default_precision(input_ndigits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-158)

  Источник: [imath.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L90) · [imath.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c4a5d88c5d657b33).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_default_precision](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `base` | Основание и показатель степени либо степень извлекаемого корня. |
| `c`, `ret` | Место для результата. |
| `fast` | Выбор ускоренного алгоритма в форме, принимающей этот параметр. |

- [`number\bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L2440)

  вычисляет a = 2**b

  **Форма вызова [`mp_2expt`](../../docs/core_catalog/bindings/number.lm2#L2440):**

  ```lm2
  number\bigint\libtommath\op_2expt(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_2expt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=ru#line-11)

  Источник: [bn_mp_2expt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_2expt.c#L6) · [tommath.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7bf0305c58d102b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e51991dbf753d87d)

  **Форма вызова `mp_expt_d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-244)

  Источник: [tommath.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e51991dbf753d87d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_d_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_faa180432200c00b)

  **Форма вызова `mp_expt_d_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

  Источник: [tommath.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L561) · [bn_deprecated.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_faa180432200c00b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L1767)

  с = а**б

  **Форма вызова [`mp_expt_n`](../../docs/core_catalog/bindings/number.lm2#L1767):**

  ```lm2
  number\bigint\libtommath\expt_n(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_expt_n.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=ru#line-7)

  Источник: [bn_mp_expt_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_expt_n.c#L6) · [tommath.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a780d15b3d001aeb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e96d4cc438076720)

  **Форма вызова `mp_expt_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-253)

  Источник: [tommath.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e96d4cc438076720).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L195)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L195):**

  ```lm2
  number\bigint\imath\mp_int_expt(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-865)

  Источник: [imath.h:213](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L213) · [imath.h:215](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f662a9524940e68c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215)

- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L851)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`), если `b < 0`.

  **Форма вызова [`mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L851):**

  ```lm2
  number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-913)

  Источник: [imath.h:221](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L221) · [imath.h:223](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c1beb035c3b8a404).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_expt_full](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223)

- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L737)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L737):**

  ```lm2
  number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-889)

  Источник: [imath.h:217](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L217) · [imath.h:219](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3797a1aa9e1d36b9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_expt_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219)

- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L204)

  Устанавливает для `c` наибольшее integer, не меньшее `b`-го корня из `a`, используя алгоритм поиска корня Ньютона. Он возвращает `MP_UNDEF`, если `a < 0` и `b` четные.

  **Форма вызова [`mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L204):**

  ```lm2
  number\bigint\imath\mp_int_root(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1310)

  Источник: [imath.c:1306](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1306) · [imath.h:304](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d4756115fe9df6f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_root](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L307)

- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L978)

  Устанавливает для `c` наибольшее integer, не меньшее квадратного корня из `a`. Это частный случай `mp_int_root()`.

  **Форма вызова [`mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L978):**

  ```lm2
  number\bigint\imath\mp_int_sqrt(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312)

  Источник: [imath.h:309](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L309) · [imath.h:312](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_329d8178587c8d73).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sqrt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312)

- [`number\bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L1721)

  integer логарифм по основанию integer

  **Форма вызова [`mp_log_n`](../../docs/core_catalog/bindings/number.lm2#L1721):**

  ```lm2
  number\bigint\libtommath\log_n(input_a input_base input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_log_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=ru#line-6)

  Источник: [tommath.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L553) · [tommath.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d5b4081c9fd2e24d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\log_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_77d4ecf2485fd4db)

  **Форма вызова `mp_log_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-221)

  Источник: [tommath.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L555)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_77d4ecf2485fd4db).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d91ded948cc87e45)

  **Форма вызова `mp_n_root`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-272)

  Источник: [tommath.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d91ded948cc87e45).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0e5e0c8808e062d)

  **Форма вызова `mp_n_root_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-262)

  Источник: [tommath.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L570) · [bn_deprecated.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c0e5e0c8808e062d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L642)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L642):**

  ```lm2
  number\bigint\imath\mp_rat_expt(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-340)

  Источник: [imrat.h:164](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L164) · [imrat.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f728d6bf0d2ed23).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166)

- [`number\bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L1791)

  находит один из корней b-й степени a, такой что |c|**b <= |a|

  **Форма вызова [`mp_root_n`](../../docs/core_catalog/bindings/number.lm2#L1791):**

  ```lm2
  number\bigint\libtommath\root_n(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_root_n.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=ru#line-15)

  Источник: [bn_mp_root_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_root_n.c#L6) · [tommath.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_30716cd3a5c41069).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\root_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0b572148d32896ad)

  **Форма вызова `mp_root_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-281)

  Источник: [tommath.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L568)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0b572148d32896ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L2298)

  специальный алгоритм sqrt

  **Форма вызова [`mp_sqrt`](../../docs/core_catalog/bindings/number.lm2#L2298):**

  ```lm2
  number\bigint\libtommath\sqrt(input_arg input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_sqrt.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=ru#line-7)

  Источник: [bn_mp_sqrt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrt.c#L6) · [tommath.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L572)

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

- [`number\bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L2957)

  возвращает 1, если a является допустимым модулем DR

  **Форма вызова [`mp_dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L2957):**

  ```lm2
  number\bigint\libtommath\dr_is_modulus(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_dr_is_modulus.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=ru#line-7)

  Источник: [bn_mp_dr_is_modulus.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_is_modulus.c#L6) · [tommath.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1fcb3bc6774ec982).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2658)

  уменьшает по модулю n, используя method уменьшенного основания

  **Форма вызова [`mp_dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2658):**

  ```lm2
  number\bigint\libtommath\dr_reduce(input_x input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_dr_reduce.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=ru#line-20)

  Источник: [bn_mp_dr_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_reduce.c#L6) · [tommath.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9978f7ce57f85710).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2207)

  устанавливает значение "d", необходимое для mp_dr_reduce

  **Форма вызова [`mp_dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2207):**

  ```lm2
  number\bigint\libtommath\dr_setup(input_a input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_dr_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=ru#line-7)

  Источник: [bn_mp_dr_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_setup.c#L6) · [tommath.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9ad190ad064b1d0c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L1928)

  Y = G**X (мод. P)

  **Форма вызова [`mp_exptmod`](../../docs/core_catalog/bindings/number.lm2#L1928):**

  ```lm2
  number\bigint\libtommath\exptmod(input_G input_X input_P input_Y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_exptmod.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=ru#line-11)

  Источник: [bn_mp_exptmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exptmod.c#L6) · [tommath.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5d958ebb15a49453).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2145)

  выдает такое значение, что U1*a + U2*b = U3

  **Форма вызова [`mp_exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2145):**

  ```lm2
  number\bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_exteuclid.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=ru#line-9)

  Источник: [bn_mp_exteuclid.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exteuclid.c#L6) · [tommath.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cf3d22fd7e46915b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L2031)

  в = (а, б)

  **Форма вызова [`mp_gcd`](../../docs/core_catalog/bindings/number.lm2#L2031):**

  ```lm2
  number\bigint\libtommath\gcd(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_gcd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=ru#line-7)

  Источник: [bn_mp_gcd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_gcd.c#L6) · [tommath.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L544)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_957948db98088987).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L105)

  Сообщает, делится ли `a` на `v`.

  **Форма вызова [`mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L105):**

  ```lm2
  number\bigint\imath\mp_int_divisible_value(input_a input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1291)

  Источник: [imath.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L248) · [imath.h:249](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_931e35ff38e82c55).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_divisible_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249)

- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L902)

  Устанавливает для `c` наибольший общий делитель `a` и `b`, а для `x` и `y` — значения, удовлетворяющие тождеству Безу `gcd(a, b) = ax + by`.

  **Форма вызова [`mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L902):**

  ```lm2
  number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1175)

  Источник: [imath.c:1171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1171) · [imath.h:291](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0cd46d6c9fb571c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_egcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L296)

- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L919)

  Устанавливает для `c` значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L919):**

  ```lm2
  number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1001)

  Источник: [imath.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L255) · [imath.h:257](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e364ac30c62b8c42).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257)

- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L722)

  Устанавливает для `c` значение `value`, возведенное в степень `b` по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L722):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1039)

  Источник: [imath.h:263](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L263) · [imath.h:265](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b2ba632e27016e7a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod_bvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265)

- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L240)

  Устанавливает для `c` значение `a`, возведенное в степень `value` по модулю `m`. Он возвращает `MP_RANGE`, если `value < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L240):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1030)

  Источник: [imath.h:259](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L259) · [imath.h:261](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1310bc4b8815a33e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod_evalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261)

- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L809)

  Устанавливает `c` в значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`, с учетом заранее вычисленной константы приведения `mu`, определенной для алгоритма модульного приведения Барретта.

  **Форма вызова [`mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L809):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1048)

  Источник: [imath.h:267](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L267) · [imath.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_fea09f096e2b1d49).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod_known](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272)

- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L859)

  Устанавливает `c` как наибольший общий делитель `a` и `b`.

  **Форма вызова [`mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L859):**

  ```lm2
  number\bigint\imath\mp_int_gcd(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1114)

  Источник: [imath.c:1113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1113) · [imath.h:285](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f23ac49ce2bca728).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_gcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L289)

- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1004)

  Устанавливает `c` в мультипликативное значение, обратное `a` по модулю `m`, если он существует. Вычисляется наименьший неотрицательный представитель class конгруэнтности.

  **Форма вызова [`mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1004):**

  ```lm2
  number\bigint\imath\mp_int_invmod(input_a input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1082)

  Источник: [imath.h:278](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L278) · [imath.h:283](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_bfef9b59978f030f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Обратное по модулю число](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E_%D1%87%D0%B8%D1%81%D0%BB%D0%BE) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_invmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283)

- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L867)

  Устанавливает `c` как наименьшее общее кратное `a` и `b`.

  **Форма вызова [`mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L867):**

  ```lm2
  number\bigint\imath\mp_int_lcm(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1272)

  Источник: [imath.h:298](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L298) · [imath.h:302](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_24fc9dc031de6058).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наименьшее общее кратное](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%BC%D0%B5%D0%BD%D1%8C%D1%88%D0%B5%D0%B5_%D0%BE%D0%B1%D1%89%D0%B5%D0%B5_%D0%BA%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_lcm](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302)

- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1026)

  Устанавливает `c` в константу уменьшения Барретта по модулю `m`. Требуется, чтобы `c` и `m` указывали на разные местоположения.

  **Форма вызова [`mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1026):**

  ```lm2
  number\bigint\imath\mp_int_redux_const(input_m input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1076)

  Источник: [imath.h:274](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L274) · [imath.h:276](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9bfc475f99818b9b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_redux_const](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276)

- [`number\bigint\invmod`](../../docs/core_catalog/bindings/number.lm2#L2039)

  c = 1/a (мод b)

  **Форма вызова [`mp_invmod`](../../docs/core_catalog/bindings/number.lm2#L2039):**

  ```lm2
  number\bigint\libtommath\invmod(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_invmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=ru#line-7)

  Источник: [bn_mp_invmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_invmod.c#L6) · [tommath.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2c63e5d25bbf9a8d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Обратное по модулю число](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E_%D1%87%D0%B8%D1%81%D0%BB%D0%BE) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\jacobi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07e0ef36e514c2ef)

  вычисляет Якоби c = (a | n) (или Лежандра, если b простое число)

  **Форма вызова `mp_jacobi`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-16)

  Источник: [tommath.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L581) · [tommath.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_07e0ef36e514c2ef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\kronecker`](../../docs/core_catalog/bindings/number.lm2#L1977)

  вычисляет символ Кронекера c = (a | p) (как jacobi(), но с {a,p} в Z

  **Форма вызова [`mp_kronecker`](../../docs/core_catalog/bindings/number.lm2#L1977):**

  ```lm2
  number\bigint\libtommath\kronecker(input_a input_p input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_kronecker.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=ru#line-20)

  Источник: [bn_mp_kronecker.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_kronecker.c#L7) · [tommath.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L584)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fad1032de6d70a03).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\lcm`](../../docs/core_catalog/bindings/number.lm2#L2047)

  c = [a, b] или (a*b)/(a, b)

  **Форма вызова [`mp_lcm`](../../docs/core_catalog/bindings/number.lm2#L2047):**

  ```lm2
  number\bigint\libtommath\lcm(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_lcm.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=ru#line-7)

  Источник: [bn_mp_lcm.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lcm.c#L6) · [tommath.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fb359c2124716241).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наименьшее общее кратное](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%BC%D0%B5%D0%BD%D1%8C%D1%88%D0%B5%D0%B5_%D0%BE%D0%B1%D1%89%D0%B5%D0%B5_%D0%BA%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2608)

  вычисляет a = B**n mod b без деления и умножения, что полезно для нормализации чисел в системе Монтгомери.

  **Форма вызова [`mp_montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2608):**

  ```lm2
  number\bigint\libtommath\montgomery_calc_normalization(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_montgomery_calc_normalization.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=ru#line-12)

  Источник: [bn_mp_montgomery_calc_normalization.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_calc_normalization.c#L6) · [tommath.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_266cc35cff4714bc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2644)

  вычисляет x/R == x (mod N) с помощью сокращения Монтгомери

  **Форма вызова [`mp_montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2644):**

  ```lm2
  number\bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_montgomery_reduce.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=ru#line-7)

  Источник: [bn_mp_montgomery_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_reduce.c#L6) · [tommath.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b5f6805170af69c2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2219)

  настраивает редукцию Монтгомери

  **Форма вызова [`mp_montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2219):**

  ```lm2
  number\bigint\libtommath\montgomery_setup(input_n input_rho)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_montgomery_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=ru#line-7)

  Источник: [bn_mp_montgomery_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_setup.c#L6) · [tommath.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_049ed31fad62616e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L1992)

  выполняет один тест Ферма "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L1992):**

  ```lm2
  number\bigint\libtommath\prime_fermat(input_a input_b input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_fermat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=ru#line-14)

  Источник: [bn_mp_prime_fermat.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_fermat.c#L6) · [tommath.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L654)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c0a71bb2daac7a72).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2159)

  выполняет один тест Фробениуса "a", как описано Полом Андервудом. Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2159):**

  ```lm2
  number\bigint\libtommath\prime_frobenius_underwood(input_N input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_frobenius_underwood.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=ru#line-26)

  Источник: [bn_mp_prime_frobenius_underwood.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_frobenius_underwood.c#L13) · [tommath.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L674)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_78856e9a69c32405).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_divisible`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3643562065c28013)

  result=1, если a делится на одно из первых простых чисел PRIME_SIZE

  **Форма вызова `mp_prime_is_divisible`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-215)

  Источник: [tommath.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L651) · [tommath.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3643562065c28013).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1752)

  выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3. Также выполняет начальное сито пробного деления. Определяет, является ли "a" простым числом с вероятностью ошибки не более (1/4)**t). Во время компиляции доступны как сильный тест Лукаса-Селфриджа для завершения теста BPSW, так и отдельный тест Фробениуса. При t<0 выполняется детерминированный тест для простых чисел до 318665857834031151167461. С t<13 (abs(t)-13) дополнительные тесты с последовательными маленькими простыми числами выполняются, начиная с 43. Соответствует ли Fips 186.4, если вызывается с t, вычисленным mp_prime_rabin_miller_trials();

  **Форма вызова [`mp_prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1752):**

  ```lm2
  number\bigint\libtommath\prime_is_prime(input_a input_t input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_is_prime.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=ru#line-17)

  Источник: [tommath.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L679) · [tommath.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_641289b3554a64c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2000)

  выполняет один тест Миллера-Рабина "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2000):**

  ```lm2
  number\bigint\libtommath\prime_miller_rabin(input_a input_b input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_miller_rabin.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=ru#line-13)

  Источник: [bn_mp_prime_miller_rabin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_miller_rabin.c#L6) · [tommath.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L659)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_016e56216d0bc901).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2510)

  находит следующее простое число после числа "a", используя "t" испытания Миллера-Рабина.

  **Форма вызова [`mp_prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2510):**

  ```lm2
  number\bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_next_prime.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=ru#line-11)

  Источник: [bn_mp_prime_next_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_next_prime.c#L6) · [tommath.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1b4d6b38da939111).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1667)

  Это дает [для заданного размера bit] необходимое количество попыток, при котором Миллер-Рабин дает вероятность отказа ниже, чем 2^-96.

  **Пример LMX:**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(2048)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 6. Пример не запускался (NOT_RUN).

  **Форма вызова [`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1667):**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_rabin_miller_trials.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=ru#line-32)

  Источник: [bn_mp_prime_rabin_miller_trials.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_rabin_miller_trials.c#L31) · [tommath.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L664)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b86a2b9115a978ef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2526)

  **Форма вызова [`mp_prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2526):**

  ```lm2
  number\bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_rand.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=ru#line-139)

  Источник: [tommath.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0946b56af6bba175).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_random_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0363f1f66d54e477)

  создает действительно случайное простое число заданного размера (в bit),

  **Форма вызова `mp_prime_random_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-28)

  Источник: [tommath.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L713) · [tommath.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L726)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0363f1f66d54e477).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2171)

  выполняет один сильный тест Лукаса-Селфриджа "a". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2171):**

  ```lm2
  number\bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_prime_strong_lucas_selfridge.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=ru#line-57)

  Источник: [tommath.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L669) · [tommath.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_97f5ed29ae1080d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce`](../../docs/core_catalog/bindings/number.lm2#L2687)

  Сокращение Барретта: вычисляет a (mod b) с заранее вычисленным значением c.

  **Форма вызова [`mp_reduce`](../../docs/core_catalog/bindings/number.lm2#L2687):**

  ```lm2
  number\bigint\libtommath\reduce(input_x input_m input_mu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=ru#line-10)

  Источник: [bn_mp_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce.c#L6) · [tommath.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5e685ac402914bfd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2630)

  уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

  **Форма вызова [`mp_reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2630):**

  ```lm2
  number\bigint\libtommath\reduce_2k(input_a input_n input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k.c#L6) · [tommath.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d8f07865e7540aba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2673)

  уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

  **Форма вызова [`mp_reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2673):**

  ```lm2
  number\bigint\libtommath\reduce_2k_l(input_a input_n input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce_2k_l.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=ru#line-10)

  Источник: [bn_mp_reduce_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_l.c#L6) · [tommath.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a7c481b0834a2316).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2196)

  определяет значение k для уменьшения на 2k

  **Форма вызова [`mp_reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2196):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup(input_a input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce_2k_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup.c#L6) · [tommath.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_6feb6fffda545ecc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2286)

  определяет значение k для уменьшения на 2k

  **Форма вызова [`mp_reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2286):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup_l(input_a input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce_2k_setup_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k_setup_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup_l.c#L6) · [tommath.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2870094ed61a8b14).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L2974)

  возвращает true, если a можно уменьшить с помощью mp_reduce_2k

  **Форма вызова [`mp_reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L2974):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce_is_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_is_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k.c#L6) · [tommath.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f6114f046903487d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2980)

  возвращает true, если a можно уменьшить с помощью mp_reduce_2k_l

  **Форма вызова [`mp_reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2980):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k_l(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce_is_2k_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_is_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k_l.c#L6) · [tommath.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ddf698368aa81c27).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2615)

  используется для настройки уменьшения Барретта для данного модуля b

  **Форма вызова [`mp_reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2615):**

  ```lm2
  number\bigint\libtommath\reduce_setup(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_reduce_setup.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=ru#line-9)

  Источник: [bn_mp_reduce_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_setup.c#L6) · [tommath.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cb1c0ff43043e897).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2079)

  с = а * а (мод b)

  **Форма вызова [`mp_sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2079):**

  ```lm2
  number\bigint\libtommath\sqrmod(input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_sqrmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=ru#line-7)

  Источник: [bn_mp_sqrmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrmod.c#L6) · [tommath.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0f563d79693cd2c7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2109)

  специальный sqrt (мод прайм)

  **Форма вызова [`mp_sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2109):**

  ```lm2
  number\bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_sqrtmod_prime.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=ru#line-12)

  Источник: [bn_mp_sqrtmod_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrtmod_prime.c#L6) · [tommath.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_20dde80af74fdca1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_b86a2b9115a978ef"></a>
#### Пример: `number\bigint\prime_rabin_miller_trials`

Чтение рекомендуемого числа проверок Миллера — Рабина для 2048-битного числа.

```lm2
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: number\bigint\prime_rabin_miller_trials(size)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_libtommath\Examples\usage\run()
```

Проверка ожидает нативный результат: `6`.

[Пример LMX](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L58)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-rational-3"></a>
### Рациональные числа

**Аргументы:** `r` — Рациональное число, сокращаемое на месте до канонической формы.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1299)

  Сокращает `r` на месте до наименьших значений и канонической формы.

  **Форма вызова [`mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1299):**

  ```lm2
  number\bigint\imath\mp_rat_reduce(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-74)

  Источник: [imrat.h:65](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L65) · [imrat.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6729cd18774009a5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_reduce](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69)

<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `digits` | Назначение для случайного целого и число машинных цифр результата. |
| `r`, `source` | Объект/функция источника случайных данных, выбираемые конкретной формой. |

- [`number\bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L2402)

  создает псевдослучайный mp_int заданного размера

  **Форма вызова [`mp_rand`](../../docs/core_catalog/bindings/number.lm2#L2402):**

  ```lm2
  number\bigint\libtommath\rand(input_a input_digits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_rand.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-13)

  Источник: [tommath.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L425) · [tommath.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3214e93c519f4119).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_digit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5b82b6295ee2ce15)

  создает псевдослучайный маленький int заданного размера

  **Форма вызова `mp_rand_digit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-34)

  Источник: [tommath.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L427) · [tommath.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5b82b6295ee2ce15).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L2880)

  использовать собственный источник случайных данных вместо источника, предоставленного платформой

  **Форма вызова [`mp_rand_source`](../../docs/core_catalog/bindings/number.lm2#L2880):**

  ```lm2
  number\bigint\libtommath\rand_source(input_source)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_rand.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-8)

  Источник: [tommath.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L429) · [tommath.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L430)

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

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L776)

  **Форма вызова [`MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L776):**

  ```lm2
  number\bigint\imath\MP_ALLOC(input_Z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67)

  Источник: [imath.h:67](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ceb94e7caef29233).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_ALLOC](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67)

- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L790)

  **Форма вызова [`MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L790):**

  ```lm2
  number\bigint\imath\MP_DIGITS(input_Z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66)

  Источник: [imath.h:66](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_cf43fab1583f7689).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_DIGITS](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66)

- [`number\bigint\MP_USED`](../../docs/core_catalog/bindings/number.lm2#L781)

  **Форма вызова [`MP_USED`](../../docs/core_catalog/bindings/number.lm2#L781):**

  ```lm2
  number\bigint\imath\MP_USED(input_Z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68)

  Источник: [imath.h:68](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8259ec6d432ff155).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_USED](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68)

- [`number\bigint\clear`](../../docs/core_catalog/bindings/number.lm2#L3087)

  освободить бигнум

  **Форма вызова [`mp_clear`](../../docs/core_catalog/bindings/number.lm2#L3087):**

  ```lm2
  number\bigint\libtommath\clear(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_clear.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=ru#line-7)

  Источник: [bn_mp_clear.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clear.c#L6) · [tommath.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b2d0947fc601d6d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\clear_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b740e224d8a03aea)

  очистить серию argument, оканчивающуюся нулем

  **Форма вызова `mp_clear_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bn_mp_clear_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=ru#line-8)

  Источник: [tommath.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L276) · [tommath.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b740e224d8a03aea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\copy`](../../docs/core_catalog/bindings/number.lm2#L2246)

  копия, б = а

  **Форма вызова [`mp_copy`](../../docs/core_catalog/bindings/number.lm2#L2246):**

  ```lm2
  number\bigint\libtommath\copy(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=ru#line-7)

  Источник: [bn_mp_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_copy.c#L6) · [tommath.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f505c364daa01929).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exch`](../../docs/core_catalog/bindings/number.lm2#L3104)

  поменять два целых числа

  **Форма вызова [`mp_exch`](../../docs/core_catalog/bindings/number.lm2#L3104):**

  ```lm2
  number\bigint\libtommath\exch(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_exch.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=ru#line-9)

  Источник: [bn_mp_exch.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exch.c#L6) · [tommath.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_91fa7c0c1f9a25a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\grow`](../../docs/core_catalog/bindings/number.lm2#L2414)

  вырастить int до заданного размера

  **Форма вызова [`mp_grow`](../../docs/core_catalog/bindings/number.lm2#L2414):**

  ```lm2
  number\bigint\libtommath\grow(input_a input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_grow.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=ru#line-7)

  Источник: [bn_mp_grow.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_grow.c#L6) · [tommath.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_07adb676375e08b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init`](../../docs/core_catalog/bindings/number.lm2#L3066)

  инициализировать большое число

  **Форма вызова [`mp_init`](../../docs/core_catalog/bindings/number.lm2#L3066):**

  ```lm2
  number\bigint\libtommath\init(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_init.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=ru#line-7)

  Источник: [bn_mp_init.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init.c#L6) · [tommath.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cb2a6d9bbfc3fddf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_copy`](../../docs/core_catalog/bindings/number.lm2#L2600)

  инициализации и копии, a = b

  **Форма вызова [`mp_init_copy`](../../docs/core_catalog/bindings/number.lm2#L2600):**

  ```lm2
  number\bigint\libtommath\init_copy(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_init_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=ru#line-7)

  Источник: [bn_mp_init_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_copy.c#L6) · [tommath.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_53d36f2f4c60e9fb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i32`](../../docs/core_catalog/bindings/number.lm2#L2463)

  **Форма вызова [`mp_init_i32`](../../docs/core_catalog/bindings/number.lm2#L2463):**

  ```lm2
  number\bigint\libtommath\init_i32(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_init_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_8a5a7cf8d76bf5f0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i64`](../../docs/core_catalog/bindings/number.lm2#L2485)

  **Форма вызова [`mp_init_i64`](../../docs/core_catalog/bindings/number.lm2#L2485):**

  ```lm2
  number\bigint\libtommath\init_i64(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_init_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_91a9cbdd4e4e1854).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_l`](../../docs/core_catalog/bindings/number.lm2#L2553)

  **Форма вызова [`mp_init_l`](../../docs/core_catalog/bindings/number.lm2#L2553):**

  ```lm2
  number\bigint\libtommath\init_l(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_init_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dc50ad3b4609725e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_599af3be7720a827)

  **Форма вызова `mp_init_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-203) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_599af3be7720a827).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d55bf0188cd67d83)

  инициализировать серию argument, завершающуюся нулем

  **Форма вызова `mp_init_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bn_mp_init_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=ru#line-8)

  Источник: [tommath.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L273) · [tommath.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d55bf0188cd67d83).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set`](../../docs/core_catalog/bindings/number.lm2#L2576)

  инициализировать и установить цифру

  **Форма вызова [`mp_init_set`](../../docs/core_catalog/bindings/number.lm2#L2576):**

  ```lm2
  number\bigint\libtommath\init_set(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_init_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=ru#line-7)

  Источник: [bn_mp_init_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_set.c#L6) · [tommath.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3db1938bde4a60f0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_31a7332a96b2a366)

  **Форма вызова `mp_init_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-152)

  Источник: [tommath.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_31a7332a96b2a366).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_size`](../../docs/core_catalog/bindings/number.lm2#L2421)

  инициализировать заданное количество цифр

  **Форма вызова [`mp_init_size`](../../docs/core_catalog/bindings/number.lm2#L2421):**

  ```lm2
  number\bigint\libtommath\init_size(input_a input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_init_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=ru#line-7)

  Источник: [bn_mp_init_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_size.c#L6) · [tommath.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e5ca473c67c58de4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u32`](../../docs/core_catalog/bindings/number.lm2#L2722)

  **Форма вызова [`mp_init_u32`](../../docs/core_catalog/bindings/number.lm2#L2722):**

  ```lm2
  number\bigint\libtommath\init_u32(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_init_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f47b19ba33c66943).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u64`](../../docs/core_catalog/bindings/number.lm2#L2745)

  **Форма вызова [`mp_init_u64`](../../docs/core_catalog/bindings/number.lm2#L2745):**

  ```lm2
  number\bigint\libtommath\init_u64(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_init_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_63dfcf291fca99f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ul`](../../docs/core_catalog/bindings/number.lm2#L2768)

  **Форма вызова [`mp_init_ul`](../../docs/core_catalog/bindings/number.lm2#L2768):**

  ```lm2
  number\bigint\libtommath\init_ul(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [bn_mp_init_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dfffac776edb1703).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c355d766de326d31)

  **Форма вызова `mp_init_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-209) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278)

  Источник: [tommath.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c355d766de326d31).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1443)

  Выделяет в heap новый `mpz_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

  **Форма вызова [`mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1443):**

  ```lm2
  number\bigint\imath\mp_int_alloc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [imath.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-338)

  Источник: [imath.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L117) · [imath.h:119](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5d2ffadd6783e2b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)

- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1112)

  Освобождает storage, используемое `z`.

  **Форма вызова [`mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1112):**

  ```lm2
  number\bigint\imath\mp_int_clear(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-419)

  Источник: [imath.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L142) · [imath.h:143](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f6555e5f00705415).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143)

- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L956)

  Заменяет значение `c` копией значения `a`. Новая memory не выделяется, если `a` не имеет более значащих цифр, чем выделено `c`.

  **Форма вызова [`mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L956):**

  ```lm2
  number\bigint\imath\mp_int_copy(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-436)

  Источник: [imath.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L149) · [imath.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d243b2a5a275e3e0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151)

- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1119)

  Освобождает storage, используемое `z`, а также сам `z`. Это следует использовать только для `z`, выделенного `mp_int_alloc()`.

  **Форма вызова [`mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1119):**

  ```lm2
  number\bigint\imath\mp_int_free(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-429)

  Источник: [imath.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L145) · [imath.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1c6d156e5ad62687).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147)

- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1065)

  Инициализирует `z` с точностью в один разряд и устанавливает его значение в ноль. function не может завершиться ошибкой, кроме случая `z == NULL`.

  **Форма вызова [`mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1065):**

  ```lm2
  number\bigint\imath\mp_int_init(input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-326)

  Источник: [imath.h:113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L113) · [imath.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9cd02ab70e1ad721).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115)

- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1039)

  Инициализирует `z` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

  **Форма вызова [`mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1039):**

  ```lm2
  number\bigint\imath\mp_int_init_copy(input_z input_old)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-368)

  Источник: [imath.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L126) · [imath.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_70ec603aec211b81).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128)

- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L25)

  Инициализирует `z`, используя не менее `prec` цифр памяти, и устанавливает его в ноль. Если `prec` равен нулю, используется точность по умолчанию. В любом случае размер округляется до ближайшего кратного размера слова.

  **Форма вызова [`mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L25):**

  ```lm2
  number\bigint\imath\mp_int_init_size(input_z input_prec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-346)

  Источник: [imath.h:121](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L121) · [imath.h:124](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_59bd4bcdd34f3bda).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124)

- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L298)

  Инициализирует `z` указанным unsigned `value` с точностью по умолчанию.

  **Форма вызова [`mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L298):**

  ```lm2
  number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-395)

  Источник: [imath.h:133](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L133) · [imath.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5508fc498619a890).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134)

- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L117)

  Инициализирует `z` указанным знаком `value` с точностью по умолчанию.

  **Форма вызова [`mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L117):**

  ```lm2
  number\bigint\imath\mp_int_init_value(input_z input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-387)

  Источник: [imath.h:130](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L130) · [imath.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b56e9ea04452b660).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131)

- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L989)

  Меняет местами значения и storage между `a` и `c`.

  **Форма вызова [`mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L989):**

  ```lm2
  number\bigint\imath\mp_int_swap(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imath.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-456)

  Источник: [imath.h:153](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L153) · [imath.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_eb88df08dc4c6244).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_swap](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154)

- [`number\bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L1735)

  возвращает размер представления ASCII

  **Форма вызова [`mp_radix_size`](../../docs/core_catalog/bindings/number.lm2#L1735):**

  ```lm2
  number\bigint\libtommath\radix_size(input_a input_radix input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_radix_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=ru#line-7)

  Источник: [bn_mp_radix_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_radix_size.c#L6) · [tommath.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ec510dbc03221436).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L2990)

  получить размер подписанного эквивалента

  **Форма вызова [`mp_sbin_size`](../../docs/core_catalog/bindings/number.lm2#L2990):**

  ```lm2
  number\bigint\libtommath\sbin_size(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_sbin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=ru#line-7)

  Источник: [bn_mp_sbin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sbin_size.c#L6) · [tommath.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_64f7b3ffed7be063).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L3072)

  для бигнума требуется термоусадочный плунжер

  **Форма вызова [`mp_shrink`](../../docs/core_catalog/bindings/number.lm2#L3072):**

  ```lm2
  number\bigint\libtommath\shrink(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_shrink.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=ru#line-7)

  Источник: [bn_mp_shrink.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_shrink.c#L6) · [tommath.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f818a2efc282cd70).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L2996)

  получить размер unsigned эквивалента

  **Форма вызова [`mp_ubin_size`](../../docs/core_catalog/bindings/number.lm2#L2996):**

  ```lm2
  number\bigint\libtommath\ubin_size(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [bn_mp_ubin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=ru#line-7)

  Источник: [bn_mp_ubin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_ubin_size.c#L6) · [tommath.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_626bb659695a1e30).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_191d70292c07264e)

  **Форма вызова `mp_unsigned_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-287)

  Источник: [tommath.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_191d70292c07264e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-4"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a`, `c`, `old` | Рациональное число для управления памятью, источник копирования или два обмениваемых объекта. |
| `n_prec`, `d_prec` | Резервируемое число машинных цифр числителя и знаменателя. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1453)

  Выделяет в heap новый `mpq_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

  **Форма вызова [`mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1453):**

  ```lm2
  number\bigint\imath\mp_rat_alloc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [imrat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-61)

  Источник: [imrat.h:61](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L61) · [imrat.h:63](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f86228b28f84d07).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)

- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1328)

  Освобождает storage, используемое `r`.

  **Форма вызова [`mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1328):**

  ```lm2
  number\bigint\imath\mp_rat_clear(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-154)

  Источник: [imrat.h:98](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L98) · [imrat.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_30bff19178cfebf1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99)

- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1230)

  Устанавливает `c` в копию значения `a`. Новая memory не выделяется, если только терм `a` не имеет более значащих цифр, чем выделенный соответствующий терм `c`.

  **Форма вызова [`mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1230):**

  ```lm2
  number\bigint\imath\mp_rat_copy(input_a input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-181)

  Источник: [imrat.h:120](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L120) · [imrat.h:123](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_7a4fc3b0b31d2e1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123)

- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1335)

  Освобождает storage, используемое `r`, а также сам `r`. Это следует использовать только для `r`, выделенного `mp_rat_alloc()`.

  **Форма вызова [`mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1335):**

  ```lm2
  number\bigint\imath\mp_rat_free(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-159)

  Источник: [imrat.h:101](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L101) · [imrat.h:103](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3b6f7a46509d55ae).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103)

- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1293)

  Инициализирует `r` с точностью до цифры 1 и устанавливает ее в ноль. Эта function не может завершиться ошибкой, если `r` не равен NULL.

  **Форма вызова [`mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1293):**

  ```lm2
  number\bigint\imath\mp_rat_init(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-49)

  Источник: [imrat.h:57](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L57) · [imrat.h:59](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_207f48dc405c5b5b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59)

- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1257)

  Инициализирует `r` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

  **Форма вызова [`mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1257):**

  ```lm2
  number\bigint\imath\mp_rat_init_copy(input_r input_old)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-90)

  Источник: [imrat.h:78](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L78) · [imrat.h:80](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b8a62edcae53a666).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80)

- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L570)

  Инициализирует `r`, используя не менее `n_prec` цифр для хранения числителя и `d_prec` цифр для хранения знаменателя, а также нулевое значение.

  **Форма вызова [`mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L570):**

  ```lm2
  number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [imrat.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-76)

  Источник: [imrat.h:71](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L71) · [imrat.h:76](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_99022c396b0b89b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76)

[Все группы операторов](../operators.ru.md)
