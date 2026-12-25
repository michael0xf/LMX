# Целые произвольной точности

Целые произвольной точности — библиотеки imath и LibTomMath.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `number.bigint`.

Длинные целые и рациональные числа имеют собственное хранилище. Инициализируйте входы и назначение, выполните преобразование или арифметику, затем освободите каждый созданный объект. Размер текстового буфера определяется выбранным основанием записи.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| LibTomMath | [Справка](../../docs/core_catalog/bindings/base_libtommath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L1735) | Знаковые целые произвольной точности с явной инициализацией и освобождением. |
| imath | [Справка](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L12) | Целая и рациональная арифметика произвольной точности с явной нативной инициализацией и освобождением. |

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

- [`number.bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1209)

  Вернуть pointer на знаменатель.

  **Форма вызова [`MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1209):**

  ```lm2
  number.bigint\imath\MP_DENOM_P(input_Q)
  ```

  **Реализация в заголовке:** [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [LMX adapter: number.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1203)

  Источник: [imrat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-46) · [LMX adapter: number.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1203) · [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [LMX adapter: number.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1203)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6c029f92d5d97c0f).

  <a id="reading-method-capi_6c029f92d5d97c0f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1215)

  Вернуть pointer на числитель.

  **Форма вызова [`MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1215):**

  ```lm2
  number.bigint\imath\MP_NUMER_P(input_Q)
  ```

  **Реализация в заголовке:** [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [LMX adapter: number.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1203)

  Источник: [imrat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-43) · [LMX adapter: number.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1203) · [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [LMX adapter: number.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1203)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2066ad8a01c5a038).

  <a id="reading-method-capi_2066ad8a01c5a038"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L628)

  Сообщает длину в byte buffer, необходимого для преобразования `r` с помощью function `mp_rat_to_decimal()` с указанными `radix` и `prec`. Оценка размера buffer может немного превышать фактическую требуемую емкость.

  **Форма вызова [`mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L628):**

  ```lm2
  number.bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
  ```

  **Реализация C:** [imrat.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-642)

  Источник: [imrat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-240) · [LMX adapter: number.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-618) · [imrat.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-243) · [LMX adapter: number.lm2:618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-618)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_936f8596980e70a6).

  <a id="reading-method-capi_936f8596980e70a6"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L520)

  Устанавливает `ipart` в целую часть `r`, а `fpart` в разность `r - ipart`. Если `r < 0`, то знаки `ipart` и `fpart` также будут отрицательными, если только они не равны нулю.

  **Форма вызова [`mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L520):**

  ```lm2
  number.bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По крайней мере один из `ipart` и `fpart` не должен быть NULL.
  Если `ipart` равен NULL, целая часть отбрасывается.
  Если `fpart` равен NULL, дробная часть отбрасывается.

  </details>

  **Реализация C:** [imrat.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-359)

  Источник: [imrat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-168) · [LMX adapter: number.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-508) · [imrat.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-175) · [LMX adapter: number.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_895d13f9d2c85fec).

  <a id="reading-method-capi_895d13f9d2c85fec"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L436)

  Устанавливает `z` в копию знаменателя `r`.

  **Форма вызова [`mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L436):**

  ```lm2
  number.bigint\imath\mp_rat_denom(input_r input_z)
  ```

  **Реализация C:** [imrat.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-173)

  Источник: [imrat.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-111) · [LMX adapter: number.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-427) · [imrat.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-112) · [LMX adapter: number.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-427)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b8554b551bafdefc).

  <a id="reading-method-capi_b8554b551bafdefc"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1335)

  Возвращает pointer на знаменатель `r`.

  **Форма вызова [`mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1335):**

  ```lm2
  number.bigint\imath\mp_rat_denom_ref(input_r)
  ```

  **Реализация C:** [imrat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-177)

  Источник: [imrat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-114) · [LMX adapter: number.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1329) · [imrat.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-115) · [LMX adapter: number.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1329)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_da4c46ca09d72adc).

  <a id="reading-method-capi_da4c46ca09d72adc"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L444)

  Устанавливает `z` в копию числителя `r`.

  **Форма вызова [`mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L444):**

  ```lm2
  number.bigint\imath\mp_rat_numer(input_r input_z)
  ```

  **Реализация C:** [imrat.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-167)

  Источник: [imrat.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-105) · [LMX adapter: number.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-427) · [imrat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-106) · [LMX adapter: number.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-427)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e08e388871cc6a1d).

  <a id="reading-method-capi_e08e388871cc6a1d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1341)

  Возвращает pointer на числитель `r`.

  **Форма вызова [`mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1341):**

  ```lm2
  number.bigint\imath\mp_rat_numer_ref(input_r)
  ```

  <a id="worked-capi_34578fcb3935d52c"></a>
  **Пример на LMX · `mp_rat_numer_ref`**

  Соберём входные данные для `mp_rat_numer_ref` в одном описании метода.

  ```lm2
  ReadMpRatNumerRef:
      r :number.bigint\imath\mp_rat
      return: number.bigint\imath\mp_int
      run:
          return: number.bigint\imath\mp_rat_numer_ref(r)
  ```

  При вызове `run` получим значение типа `mp_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [imrat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-171)

  Источник: [imrat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-108) · [LMX adapter: number.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1329) · [imrat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-109) · [LMX adapter: number.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1329)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_34578fcb3935d52c).

  <a id="reading-method-capi_34578fcb3935d52c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L578)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  **Форма вызова [`mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L578):**

  ```lm2
  number.bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
  ```

  **Реализация C:** [imrat.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-721)

  Источник: [imrat.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-277) · [LMX adapter: number.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-564) · [imrat.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-282) · [LMX adapter: number.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-564)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6324c619a1c48b7e).

  <a id="reading-method-capi_6324c619a1c48b7e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L589)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  **Форма вызова [`mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L589):**

  ```lm2
  number.bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
  ```

  **Реализация C:** [imrat.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-659)

  Источник: [imrat.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-250) · [LMX adapter: number.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-564) · [imrat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-255) · [LMX adapter: number.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-564)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f1a0b5ecc56967b4).

  <a id="reading-method-capi_f1a0b5ecc56967b4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L550)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю.

  **Форма вызова [`mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L550):**

  ```lm2
  number.bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
  ```

  **Реализация C:** [imrat.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-717)

  Источник: [imrat.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-272) · [LMX adapter: number.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-539) · [imrat.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-275) · [LMX adapter: number.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-539)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b693b785233c4072).

  <a id="reading-method-capi_b693b785233c4072"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L559)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение.

  **Форма вызова [`mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L559):**

  ```lm2
  number.bigint\imath\mp_rat_read_string(input_r input_radix input_str)
  ```

  **Реализация C:** [imrat.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-655)

  Источник: [imrat.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-245) · [LMX adapter: number.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-539) · [imrat.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-248) · [LMX adapter: number.lm2:539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-539)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5e217f5e6e1ed70a).

  <a id="reading-method-capi_5e217f5e6e1ed70a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L599)

  Устанавливает `r` в значение, представленное string с нулевым завершением `str`, имеющей один из следующих format, каждый из которых имеет необязательный flag ведущего знака:

  **Форма вызова [`mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L599):**

  ```lm2
  number.bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n : integer format, например. "123" n/d : format соотношения, например, "-12/5" z.ffff : десятичный format, например, "1.627"

  Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

  Прочитайте string и выясните, в каком она format. Чтобы использовать поведение "default", можно указать нулевое число.

  Эта function принимает либо обозначение a/b, либо десятичное обозначение.

  </details>

  **Реализация C:** [imrat.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-702)

  Источник: [imrat.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-697) · [imrat.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-258) · [LMX adapter: number.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-564)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c21089cb931a2c21).

  <a id="reading-method-capi_c21089cb931a2c21"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L461)

  Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L461):**

  ```lm2
  number.bigint\imath\mp_rat_set(input_r input_numer input_denom)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По крайней мере один из `numer` и `denom` не должен быть NULL.
  Если `numer` равно NULL, значение `r` установлено на 1 / `denom`.
  . Если `denom` равно NULL, значение `r` установлено на `numer` / 1..

  </details>

  **Реализация C:** [imrat.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-102)

  Источник: [imrat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-82) · [LMX adapter: number.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-449) · [imrat.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-88) · [LMX adapter: number.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-449)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1c8f971181dceefa).

  <a id="reading-method-capi_1c8f971181dceefa"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L727)

  Устанавливает значение `r` как отношение unsigned `numer` к unsigned `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L727):**

  ```lm2
  number.bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
  ```

  **Реализация C:** [imrat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-139)

  Источник: [imrat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-94) · [LMX adapter: number.lm2:717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-717) · [imrat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-96) · [LMX adapter: number.lm2:717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-717)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3b166587f8914a12).

  <a id="reading-method-capi_3b166587f8914a12"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L699)

  Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

  **Форма вызова [`mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L699):**

  ```lm2
  number.bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
  ```

  **Реализация C:** [imrat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-124)

  Источник: [imrat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-90) · [LMX adapter: number.lm2:689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-689) · [imrat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-92) · [LMX adapter: number.lm2:689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-689)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_bb4bf10c19d0be68).

  <a id="reading-method-capi_bb4bf10c19d0be68"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L534)

  Сообщает минимальное количество символов, необходимое для представления `r` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L534):**

  ```lm2
  number.bigint\imath\mp_rat_string_len(input_r input_radix)
  ```

  **Реализация C:** [imrat.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-626)

  Источник: [imrat.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-235) · [LMX adapter: number.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-525) · [imrat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-238) · [LMX adapter: number.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-525)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_399cc43d1c10239e).

  <a id="reading-method-capi_399cc43d1c10239e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L650)

  Преобразует значение `r` в string в формате десятичной точки с указанным основанием, записывая не более `limit` byte данных в заданный output buffer. Он генерирует цифры точности `prec` и требует `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L650):**

  ```lm2
  number.bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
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

  Источник: [imrat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-205) · [LMX adapter: number.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-633) · [imrat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-232) · [LMX adapter: number.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d9b61b5273142beb).

  <a id="reading-method-capi_d9b61b5273142beb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L742)

  Сообщает, могут ли числитель и знаменатель `r` быть представлены в виде небольших целых чисел со знаком, и если да, то сохраняет соответствующие значения в `num` и `den`. Он возвращает `MP_RANGE`, если любой из них не может быть представлен таким образом.

  **Форма вызова [`mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L742):**

  ```lm2
  number.bigint\imath\mp_rat_to_ints(input_r input_num input_den)
  ```

  **Реализация C:** [imrat.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-477)

  Источник: [imrat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-194) · [LMX adapter: number.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-732) · [imrat.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-197) · [LMX adapter: number.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_70ad8bb14b39f78a).

  <a id="reading-method-capi_70ad8bb14b39f78a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L669)

  Преобразует `r` в string с нулевым завершением format `"n/d"` с `n` и `d` в указанном основании и записывает не более `limit` byte в заданный output buffer `str`. Выходные данные числителя включают flag знака, если `r` отрицательный. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L669):**

  ```lm2
  number.bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
  ```

  **Реализация C:** [imrat.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-488)

  Источник: [imrat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-199) · [LMX adapter: number.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-655) · [imrat.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-203) · [LMX adapter: number.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-655)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b1d2133d4906fdef).

  <a id="reading-method-capi_b1d2133d4906fdef"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="family-integers"></a>
### Целые числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `z`, `rop`, `op` | Многоточное число: чтение заполняет его, запись/получение малого целого читает. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Текстовый/двоичный буфер, его вместимость и фактически записанный размер. |
| `radix`, `order`, `endian`, `nails`, `count` | Основание текста либо порядок слов/байтов, пропускаемые старшие биты слова и число слов двоичного представления. |
| `stream` | Поток для чтения или записи текстового представления. |

- [`number.bigint\mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1411)

  Возвращает pointer на короткую, удобочитаемую string с нулевым завершением, описывающую `res`. Возвращаемая string статически выделяется и не может быть освобождена вызывающей стороной.

  **Форма вызова [`mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1411):**

  ```lm2
  number.bigint\imath\mp_error_string(input_res)
  ```

  **Реализация C:** [imath.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1630)

  Источник: [imath.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-414) · [LMX adapter: number.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1404) · [imath.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-417) · [LMX adapter: number.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_61613ec43d1f13c1).

  <a id="reading-method-capi_61613ec43d1f13c1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2854)

  error code в string char*

  **Форма вызова [`mp_error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2854):**

  ```lm2
  number.bigint\libtommath\error_to_string(input_code)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть string char * для заданного кода

  </details>

  **Реализация C:** [bn_mp_error_to_string.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=ru#line-7)

  Источник: [bn_mp_error_to_string.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=ru#line-6) · [tommath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-263) · [LMX adapter: number.lm2:2848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_55f02c9fae6fb6c6).

  <a id="reading-method-capi_55f02c9fae6fb6c6"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\export`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0fc6532b84edda47)

  экспортировать двоичные данные

  **Форма вызова `mp_export`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-367)

  Источник: [tommath.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-373) · [Описание LMX: base_libtommath.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-91) · [tommath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-374) · [Описание LMX: base_libtommath.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0fc6532b84edda47).

  <a id="reading-method-capi_0fc6532b84edda47"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\fread`](../../docs/core_catalog/bindings/number.lm2#L2607)

  прочитать bigint из файлового stream в ASCII

  **Форма вызова [`mp_fread`](../../docs/core_catalog/bindings/number.lm2#L2607):**

  ```lm2
  number.bigint\libtommath\fread(input_a input_radix input_stream)
  ```

  **Реализация C:** [bn_mp_fread.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=ru#line-8)

  Источник: [bn_mp_fread.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=ru#line-7) · [tommath.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-759) · [LMX adapter: number.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_608cf2ee02bed00d).

  <a id="reading-method-capi_608cf2ee02bed00d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2437)

  чтение ячейки со знаком, обратный порядок byte, первый byte 0==положительный или 1==отрицательный

  **Форма вызова [`mp_from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2437):**

  ```lm2
  number.bigint\libtommath\from_sbin(input_a input_buf input_size)
  ```

  **Реализация C:** [bn_mp_from_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=ru#line-7)

  Источник: [bn_mp_from_sbin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=ru#line-6) · [tommath.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-749) · [LMX adapter: number.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_426a4324c0e76b23).

  <a id="reading-method-capi_426a4324c0e76b23"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2445)

  читает unsigned array char, предполагает, что старший бит сохраняется первым [с прямым порядком байтов]

  **Форма вызова [`mp_from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2445):**

  ```lm2
  number.bigint\libtommath\from_ubin(input_a input_buf input_size)
  ```

  **Реализация C:** [bn_mp_from_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=ru#line-7)

  Источник: [bn_mp_from_ubin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=ru#line-6) · [tommath.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-745) · [LMX adapter: number.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_09b55f04473abaa4).

  <a id="reading-method-capi_09b55f04473abaa4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\fwrite`](../../docs/core_catalog/bindings/number.lm2#L1785)

  **Форма вызова [`mp_fwrite`](../../docs/core_catalog/bindings/number.lm2#L1785):**

  ```lm2
  number.bigint\libtommath\fwrite(input_a input_radix input_stream)
  ```

  **Реализация C:** [bn_mp_fwrite.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=ru#line-7)

  Источник: [tommath.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-760) · [LMX adapter: number.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1776)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_925a00adad70bbc7).

  <a id="reading-method-capi_925a00adad70bbc7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_bit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_32cab9aadde67e17)

  Проверяет bit в позиции b и возвращает MP_YES, если bit равен 1, MP_NO , если это 0, и MP_VAL в случае ошибки.

  **Форма вызова `mp_get_bit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-7)

  Источник: [tommath.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-444) · [Описание LMX: base_libtommath.lmx:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-103) · [tommath.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-448) · [Описание LMX: base_libtommath.lmx:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_32cab9aadde67e17).

  <a id="reading-method-capi_32cab9aadde67e17"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_double`](../../docs/core_catalog/bindings/number.lm2#L2876)

  получить и установить дубли

  **Форма вызова [`mp_get_double`](../../docs/core_catalog/bindings/number.lm2#L2876):**

  ```lm2
  number.bigint\libtommath\get_double(input_a)
  ```

  **Реализация C:** [bn_mp_get_double.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=ru#line-6)

  Источник: [tommath.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-300) · [LMX adapter: number.lm2:2870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2870) · [tommath.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-301) · [LMX adapter: number.lm2:2870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7bb8b38fbbb2da64).

  <a id="reading-method-capi_7bb8b38fbbb2da64"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_i32`](../../docs/core_catalog/bindings/number.lm2#L2902)

  получить integer, установить integer и инициализировать integer (int32_t)

  **Форма вызова [`mp_get_i32`](../../docs/core_catalog/bindings/number.lm2#L2902):**

  ```lm2
  number.bigint\libtommath\get_i32(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [LMX adapter: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2896)

  Источник: [tommath.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-304) · [LMX adapter: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2896) · [tommath.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-305) · [LMX adapter: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e7123a0906c409f3).

  <a id="reading-method-capi_e7123a0906c409f3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_i64`](../../docs/core_catalog/bindings/number.lm2#L2912)

  получить integer, установить integer и инициализировать integer (int64_t)

  **Форма вызова [`mp_get_i64`](../../docs/core_catalog/bindings/number.lm2#L2912):**

  ```lm2
  number.bigint\libtommath\get_i64(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [LMX adapter: number.lm2:2906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2906)

  Источник: [tommath.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-314) · [LMX adapter: number.lm2:2906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2906) · [tommath.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-315) · [LMX adapter: number.lm2:2906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2906)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c9350ec5cc24ef65).

  <a id="reading-method-capi_c9350ec5cc24ef65"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_08da9e5ced56110e)

  получить integer, установить integer и инициализировать integer (устарело)

  **Форма вызова `mp_get_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-179)

  Источник: [tommath.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-354) · [Описание LMX: base_libtommath.lmx:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-107) · [tommath.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-355) · [Описание LMX: base_libtommath.lmx:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_08da9e5ced56110e).

  <a id="reading-method-capi_08da9e5ced56110e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_l`](../../docs/core_catalog/bindings/number.lm2#L2922)

  получить integer, установить integer (длинное)

  **Форма вызова [`mp_get_l`](../../docs/core_catalog/bindings/number.lm2#L2922):**

  ```lm2
  number.bigint\libtommath\get_l(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [LMX adapter: number.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2916)

  Источник: [tommath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-330) · [LMX adapter: number.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2916) · [tommath.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-331) · [LMX adapter: number.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2916)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_067256a088606b31).

  <a id="reading-method-capi_067256a088606b31"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_98c2e1e97bce49da)

  получить integer, установить integer (длинное длинное)

  **Форма вызова `mp_get_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-197) · [тело макроса: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Описание LMX: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109)

  Источник: [tommath.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-340) · [Описание LMX: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109) · [tommath.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-341) · [Описание LMX: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_98c2e1e97bce49da).

  <a id="reading-method-capi_98c2e1e97bce49da"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e22a4119a07b9d1e)

  **Форма вызова `mp_get_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-185)

  Источник: [tommath.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-356) · [Описание LMX: base_libtommath.lmx:110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e22a4119a07b9d1e).

  <a id="reading-method-capi_e22a4119a07b9d1e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8e24dc8034caa63)

  **Форма вызова `mp_get_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-191)

  Источник: [tommath.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-357) · [Описание LMX: base_libtommath.lmx:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d8e24dc8034caa63).

  <a id="reading-method-capi_d8e24dc8034caa63"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L2981)

  получить величину

  **Форма вызова [`mp_get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L2981):**

  ```lm2
  number.bigint\libtommath\get_mag_u32(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_mag_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [LMX adapter: number.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2975)

  Источник: [tommath.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-324) · [LMX adapter: number.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2975) · [tommath.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-325) · [LMX adapter: number.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2981800eef7812b1).

  <a id="reading-method-capi_2981800eef7812b1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L2990)

  **Форма вызова [`mp_get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L2990):**

  ```lm2
  number.bigint\libtommath\get_mag_u64(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_mag_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [LMX adapter: number.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2985)

  Источник: [tommath.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-326) · [LMX adapter: number.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2985)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7f39d6886f66be56).

  <a id="reading-method-capi_7f39d6886f66be56"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L2999)

  **Форма вызова [`mp_get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L2999):**

  ```lm2
  number.bigint\libtommath\get_mag_ul(input_a)
  ```

  **Реализация через макрос:** [bn_mp_get_mag_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [LMX adapter: number.lm2:2994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2994)

  Источник: [tommath.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-327) · [LMX adapter: number.lm2:2994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2994)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1c72f443e540b268).

  <a id="reading-method-capi_1c72f443e540b268"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\get_mag_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_80db944468b6045c)

  **Форма вызова `mp_get_mag_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-200) · [тело макроса: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Описание LMX: base_libtommath.lmx:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-115)

  Источник: [tommath.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-328) · [Описание LMX: base_libtommath.lmx:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_80db944468b6045c).

  <a id="reading-method-capi_80db944468b6045c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\import`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c6f34384de7490a4)

  импортировать двоичные данные

  **Форма вызова `mp_import`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-360)

  Источник: [tommath.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-377) · [Описание LMX: base_libtommath.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-121) · [tommath.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-378) · [Описание LMX: base_libtommath.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c6f34384de7490a4).

  <a id="reading-method-capi_c6f34384de7490a4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1141)

  Возвращает количество byte, представляющих `z` в дополнительном двоичном файле 2.

  **Форма вызова [`mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1141):**

  ```lm2
  number.bigint\imath\mp_int_binary_len(input_z)
  ```

  <a id="worked-capi_4d775b35e5bd191f"></a>
  **Пример на LMX · `mp_int_binary_len`**

  Соберём входные данные для `mp_int_binary_len` в одном описании метода.

  ```lm2
  ReadMpIntBinaryLen:
      z :number.bigint\imath\mp_int
      return: number.bigint\imath\mp_size
      run:
          return: number.bigint\imath\mp_int_binary_len(z)
  ```

  При вызове `run` получим значение типа `mp_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [imath.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1584)

  Источник: [imath.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-391) · [LMX adapter: number.lm2:1134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1134) · [imath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-392) · [LMX adapter: number.lm2:1134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1134)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_4d775b35e5bd191f).

  <a id="reading-method-capi_4d775b35e5bd191f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L383)

  Считывает двоичное значение, дополняющее 2, из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` может быть перезаписано во время обработки, однако оно будет восстановлено при возврате function.

  **Форма вызова [`mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L383):**

  ```lm2
  number.bigint\imath\mp_int_read_binary(input_z input_buf input_len)
  ```

  **Реализация C:** [imath.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1555)

  Источник: [imath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-386) · [LMX adapter: number.lm2:371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-371) · [imath.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-389) · [LMX adapter: number.lm2:371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d847595ac8c9ac00).

  <a id="reading-method-capi_d847595ac8c9ac00"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L78)

  Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

  **Форма вызова [`mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L78):**

  ```lm2
  number.bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

  Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается. Если `end` не равен NULL, `*end` , он указывает на первый неиспользуемый byte входной string (byte NUL, если была использована вся string). Это эмулирует поведение стандартной function C `strtol()`.

  Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  </details>

  **Реализация C:** [imath.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1471)

  Источник: [imath.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-350) · [LMX adapter: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63) · [imath.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-366) · [LMX adapter: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d6d75c8af1de6e1a).

  <a id="reading-method-capi_d6d75c8af1de6e1a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L58)

  Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

  **Форма вызова [`mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L58):**

  ```lm2
  number.bigint\imath\mp_int_read_string(input_z input_radix input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

  Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается.

  Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  Считать string с нулевым завершением в z

  </details>

  **Реализация C:** [imath.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1467)

  Источник: [imath.c:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1466) · [imath.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-335) · [LMX adapter: number.lm2:45](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_84623b25606c0555).

  <a id="reading-method-capi_84623b25606c0555"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L393)

  Считывает unsigned двоичное значение из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` не изменяется во время обработки.

  **Форма вызова [`mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L393):**

  ```lm2
  number.bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
  ```

  **Реализация C:** [imath.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1606)

  Источник: [imath.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-405) · [LMX adapter: number.lm2:371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-371) · [imath.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-408) · [LMX adapter: number.lm2:371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0ed53a411b8f7a17).

  <a id="reading-method-capi_0ed53a411b8f7a17"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L336)

  Устанавливает `z` в значение указанного unsigned `value`.

  **Форма вызова [`mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L336):**

  ```lm2
  number.bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
  ```

  **Реализация C:** [imath.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-411)

  Источник: [imath.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-139) · [LMX adapter: number.lm2:319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-319) · [imath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-140) · [LMX adapter: number.lm2:319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f9108b91d68b06c1).

  <a id="reading-method-capi_f9108b91d68b06c1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L132)

  Устанавливает `z` в значение указанного `value` со знаком.

  **Форма вызова [`mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L132):**

  ```lm2
  number.bigint\imath\mp_int_set_value(input_z input_value)
  ```

  **Реализация C:** [imath.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-403)

  Источник: [imath.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-136) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-137) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2717fa8493ff6241).

  <a id="reading-method-capi_2717fa8493ff6241"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L40)

  Сообщает минимальное количество символов, необходимое для представления `z` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Форма вызова [`mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L40):**

  ```lm2
  number.bigint\imath\mp_int_string_len(input_z input_radix)
  ```

  **Реализация C:** [imath.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1454)

  Источник: [imath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-330) · [LMX adapter: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30) · [imath.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-333) · [LMX adapter: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b80bee1c7d2efbfd).

  <a id="reading-method-capi_b80bee1c7d2efbfd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L410)

  Преобразует `z` в дополнительный двоичный файл 2, записывая не более byte `limit` в заданный `buf`. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое buf будет фактически мусором, поскольку function использует buffer как scratch space.

  **Форма вызова [`mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L410):**

  ```lm2
  number.bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).  Старший bit первого byte устанавливается для отрицательных значений и очищается для неотрицательных значений.

  В результате неотрицательные значения будут дополнены начальным нулевым byte, если установлен старший byte базовой величины 256.  Этот дополнительный byte учитывается function `mp_int_binary_len()`.

  </details>

  **Реализация C:** [imath.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1542)

  Источник: [imath.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-371) · [LMX adapter: number.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-397) · [imath.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-384) · [LMX adapter: number.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-397)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_286a280fb38ca646).

  <a id="reading-method-capi_286a280fb38ca646"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L351)

  Возвращает `MP_OK`, если `z` можно представить как `mp_small`, иначе `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

  **Форма вызова [`mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L351):**

  ```lm2
  number.bigint\imath\mp_int_to_int(input_z input_out)
  ```

  **Реализация C:** [imath.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1357)

  Источник: [imath.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-314) · [LMX adapter: number.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-341) · [imath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-316) · [LMX adapter: number.lm2:341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-341)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_473f2adc8e8f2f24).

  <a id="reading-method-capi_473f2adc8e8f2f24"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L97)

  Преобразует `z` в string символов с нулевым завершением в указанном `radix`, записывая не более символов `limit` в `str`, включая завершающее значение NUL. Ведущий `-` используется для обозначения отрицательного значения.

  **Форма вызова [`mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L97):**

  ```lm2
  number.bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает `MP_TRUNC`, если `limit` слишком мал для записи всего `z`.
  Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  </details>

  **Реализация C:** [imath.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1405)

  Источник: [imath.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-322) · [LMX adapter: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83) · [imath.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-328) · [LMX adapter: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_68fcae8ec425509c).

  <a id="reading-method-capi_68fcae8ec425509c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L366)

  Возвращает `MP_OK`, если `z` можно представить как `mp_usmall` или `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

  **Форма вызова [`mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L366):**

  ```lm2
  number.bigint\imath\mp_int_to_uint(input_z input_out)
  ```

  **Реализация C:** [imath.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1381)

  Источник: [imath.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-318) · [LMX adapter: number.lm2:356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-356) · [imath.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-320) · [LMX adapter: number.lm2:356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_369b5a6d6e82f4f4).

  <a id="reading-method-capi_369b5a6d6e82f4f4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L422)

  Преобразует величину `z` в unsigned двоичный формат, записывая не более byte `limit` в заданный `buf`. Знак `z` игнорируется, но `z` не изменяется. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое `buf` будет фактически мусором, поскольку function использует buffer в качестве scratch space во время преобразования.

  **Форма вызова [`mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L422):**

  ```lm2
  number.bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).

  </details>

  **Реализация C:** [imath.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1598)

  Источник: [imath.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-394) · [LMX adapter: number.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-397) · [imath.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-403) · [LMX adapter: number.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-397)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_46528c690621ca17).

  <a id="reading-method-capi_46528c690621ca17"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1155)

  Возвращает количество byte, необходимое для представления `z` как unsigned двоичного значения в базе 256.

  **Форма вызова [`mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1155):**

  ```lm2
  number.bigint\imath\mp_int_unsigned_len(input_z)
  ```

  **Реализация C:** [imath.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1624)

  Источник: [imath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-410) · [LMX adapter: number.lm2:1134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1134) · [imath.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-412) · [LMX adapter: number.lm2:1134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1134)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c824387efddb610e).

  <a id="reading-method-capi_c824387efddb610e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\pack`](../../docs/core_catalog/bindings/number.lm2#L1771)

  на основе GMP mpz_export. см. http://gmplib.org/manual/Integer-Import-and-Export.html

  **Форма вызова [`mp_pack`](../../docs/core_catalog/bindings/number.lm2#L1771):**

  ```lm2
  number.bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
  ```

  **Реализация C:** [bn_mp_pack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=ru#line-9)

  Источник: [bn_mp_pack.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=ru#line-6) · [tommath.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-388) · [LMX adapter: number.lm2:1751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c27f9d4f1a89b30f).

  <a id="reading-method-capi_c27f9d4f1a89b30f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\pack_count`](../../docs/core_catalog/bindings/number.lm2#L2407)

  упаковать двоичные данные

  **Форма вызова [`mp_pack_count`](../../docs/core_catalog/bindings/number.lm2#L2407):**

  ```lm2
  number.bigint\libtommath\pack_count(input_a input_nails input_size)
  ```

  **Реализация C:** [bn_mp_pack_count.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=ru#line-6)

  Источник: [tommath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-386) · [LMX adapter: number.lm2:2398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2398) · [tommath.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-387) · [LMX adapter: number.lm2:2398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_83901ec919793590).

  <a id="reading-method-capi_83901ec919793590"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\read_radix`](../../docs/core_catalog/bindings/number.lm2#L2422)

  прочитать string [ASCII] в заданном основании

  **Форма вызова [`mp_read_radix`](../../docs/core_catalog/bindings/number.lm2#L2422):**

  ```lm2
  number.bigint\libtommath\read_radix(input_a input_str input_radix)
  ```

  **Реализация C:** [bn_mp_read_radix.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=ru#line-9)

  Источник: [bn_mp_read_radix.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=ru#line-8) · [tommath.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-752) · [LMX adapter: number.lm2:2412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1d401281a99d3c40).

  <a id="reading-method-capi_1d401281a99d3c40"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\read_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9c9a7811d664895)

  **Форма вызова `mp_read_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-322)

  Источник: [tommath.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-740) · [Описание LMX: base_libtommath.lmx:186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a9c9a7811d664895).

  <a id="reading-method-capi_a9c9a7811d664895"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\read_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9efc5ed0670483a)

  **Форма вызова `mp_read_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-293)

  Источник: [tommath.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-735) · [Описание LMX: base_libtommath.lmx:187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a9efc5ed0670483a).

  <a id="reading-method-capi_a9efc5ed0670483a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set`](../../docs/core_catalog/bindings/number.lm2#L2653)

  устанавливается на одну unsigned цифру, до MP_DIGIT_MAX

  **Форма вызова [`mp_set`](../../docs/core_catalog/bindings/number.lm2#L2653):**

  ```lm2
  number.bigint\libtommath\set(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить на цифру

  </details>

  **Реализация C:** [bn_mp_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=ru#line-7)

  Источник: [bn_mp_set.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=ru#line-6) · [tommath.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-350) · [LMX adapter: number.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2646)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_23260085fb192654).

  <a id="reading-method-capi_23260085fb192654"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_double`](../../docs/core_catalog/bindings/number.lm2#L2457)

  **Форма вызова [`mp_set_double`](../../docs/core_catalog/bindings/number.lm2#L2457):**

  ```lm2
  number.bigint\libtommath\set_double(input_a input_b)
  ```

  **Реализация C:** [bn_mp_set_double.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=ru#line-7)

  Источник: [tommath.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-302) · [LMX adapter: number.lm2:2450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d97b97682247eeac).

  <a id="reading-method-capi_d97b97682247eeac"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_i32`](../../docs/core_catalog/bindings/number.lm2#L2542)

  **Форма вызова [`mp_set_i32`](../../docs/core_catalog/bindings/number.lm2#L2542):**

  ```lm2
  number.bigint\libtommath\set_i32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [LMX adapter: number.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2536)

  Источник: [tommath.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-306) · [LMX adapter: number.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ba41119b5e7d809f).

  <a id="reading-method-capi_ba41119b5e7d809f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_i64`](../../docs/core_catalog/bindings/number.lm2#L2564)

  **Форма вызова [`mp_set_i64`](../../docs/core_catalog/bindings/number.lm2#L2564):**

  ```lm2
  number.bigint\libtommath\set_i64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [LMX adapter: number.lm2:2558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2558)

  Источник: [tommath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-316) · [LMX adapter: number.lm2:2558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2558)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_72d23b83bfefec63).

  <a id="reading-method-capi_72d23b83bfefec63"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5144b5e315e767c4)

  **Форма вызова `mp_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-158)

  Источник: [tommath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-358) · [Описание LMX: base_libtommath.lmx:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5144b5e315e767c4).

  <a id="reading-method-capi_5144b5e315e767c4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_l`](../../docs/core_catalog/bindings/number.lm2#L2629)

  **Форма вызова [`mp_set_l`](../../docs/core_catalog/bindings/number.lm2#L2629):**

  ```lm2
  number.bigint\libtommath\set_l(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [LMX adapter: number.lm2:2623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2623)

  Источник: [tommath.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-332) · [LMX adapter: number.lm2:2623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4c4b5eaab6bdf421).

  <a id="reading-method-capi_4c4b5eaab6bdf421"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fca3e4b3bec760a3)

  **Форма вызова `mp_set_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-206) · [тело макроса: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Описание LMX: base_libtommath.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-206)

  Источник: [tommath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-342) · [Описание LMX: base_libtommath.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fca3e4b3bec760a3).

  <a id="reading-method-capi_fca3e4b3bec760a3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fe203695bb62caa7)

  **Форма вызова `mp_set_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-165)

  Источник: [tommath.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-359) · [Описание LMX: base_libtommath.lmx:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fe203695bb62caa7).

  <a id="reading-method-capi_fe203695bb62caa7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cfef607d4d87abd1)

  **Форма вызова `mp_set_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-172)

  Источник: [tommath.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-360) · [Описание LMX: base_libtommath.lmx:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cfef607d4d87abd1).

  <a id="reading-method-capi_cfef607d4d87abd1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_u32`](../../docs/core_catalog/bindings/number.lm2#L2797)

  получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint32_t)

  **Форма вызова [`mp_set_u32`](../../docs/core_catalog/bindings/number.lm2#L2797):**

  ```lm2
  number.bigint\libtommath\set_u32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [LMX adapter: number.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2790)

  Источник: [tommath.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-309) · [LMX adapter: number.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2790) · [tommath.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-311) · [LMX adapter: number.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29c46e11ec87e5ad).

  <a id="reading-method-capi_29c46e11ec87e5ad"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_u64`](../../docs/core_catalog/bindings/number.lm2#L2820)

  получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint64_t)

  **Форма вызова [`mp_set_u64`](../../docs/core_catalog/bindings/number.lm2#L2820):**

  ```lm2
  number.bigint\libtommath\set_u64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [LMX adapter: number.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2813)

  Источник: [tommath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-319) · [LMX adapter: number.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2813) · [tommath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-321) · [LMX adapter: number.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2813)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1cb43a1015d00d1c).

  <a id="reading-method-capi_1cb43a1015d00d1c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_ul`](../../docs/core_catalog/bindings/number.lm2#L2843)

  получить integer, установить integer (длинное без знака)

  **Форма вызова [`mp_set_ul`](../../docs/core_catalog/bindings/number.lm2#L2843):**

  ```lm2
  number.bigint\libtommath\set_ul(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_set_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [LMX adapter: number.lm2:2836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2836)

  Источник: [tommath.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-335) · [LMX adapter: number.lm2:2836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2836) · [tommath.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-337) · [LMX adapter: number.lm2:2836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a775c3d9381ff682).

  <a id="reading-method-capi_a775c3d9381ff682"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\set_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_65d0c1ad7749ee64)

  получить integer, установить integer (длинное без знака)

  **Форма вызова `mp_set_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-212) · [тело макроса: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Описание LMX: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212)

  Источник: [tommath.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-345) · [Описание LMX: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212) · [tommath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-347) · [Описание LMX: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_65d0c1ad7749ee64).

  <a id="reading-method-capi_65d0c1ad7749ee64"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\to_radix`](../../docs/core_catalog/bindings/number.lm2#L1990)

  хранит большое число в виде string ASCII в заданном основании (2..64)

  **Форма вызова [`mp_to_radix`](../../docs/core_catalog/bindings/number.lm2#L1990):**

  ```lm2
  number.bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хранит до символов "size - 1" и всегда byte NULL, помещает количество записанных символов, включая '\0', в "written".

  </details>

  **Реализация C:** [bn_mp_to_radix.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=ru#line-11)

  Источник: [bn_mp_to_radix.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=ru#line-6) · [tommath.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-755) · [LMX adapter: number.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1976)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5692dd8af0803e2d).

  <a id="reading-method-capi_5692dd8af0803e2d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2384)

  хранить в подписанном format [big endian]

  **Форма вызова [`mp_to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2384):**

  ```lm2
  number.bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
  ```

  **Реализация C:** [bn_mp_to_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=ru#line-7)

  Источник: [bn_mp_to_sbin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=ru#line-6) · [tommath.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-750) · [LMX adapter: number.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2cdda95ed214c5bb).

  <a id="reading-method-capi_2cdda95ed214c5bb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\to_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_73221b50acdfd89c)

  **Форма вызова `mp_to_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-328)

  Источник: [tommath.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-741) · [Описание LMX: base_libtommath.lmx:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_73221b50acdfd89c).

  <a id="reading-method-capi_73221b50acdfd89c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\to_signed_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_129283116da75af2)

  **Форма вызова `mp_to_signed_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-334)

  Источник: [tommath.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-742) · [Описание LMX: base_libtommath.lmx:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_129283116da75af2).

  <a id="reading-method-capi_129283116da75af2"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2393)

  хранить в unsigned format [с прямым порядком байтов]

  **Форма вызова [`mp_to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2393):**

  ```lm2
  number.bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
  ```

  **Реализация C:** [bn_mp_to_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=ru#line-7)

  Источник: [bn_mp_to_ubin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=ru#line-6) · [tommath.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-746) · [LMX adapter: number.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1bfed8adc91a5f78).

  <a id="reading-method-capi_1bfed8adc91a5f78"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\to_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dadc010eca5339ea)

  **Форма вызова `mp_to_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-299)

  Источник: [tommath.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-736) · [Описание LMX: base_libtommath.lmx:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-236)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dadc010eca5339ea).

  <a id="reading-method-capi_dadc010eca5339ea"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\to_unsigned_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0ffb1d8448bd98fb)

  **Форма вызова `mp_to_unsigned_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-305)

  Источник: [tommath.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-737) · [Описание LMX: base_libtommath.lmx:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-237)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0ffb1d8448bd98fb).

  <a id="reading-method-capi_0ffb1d8448bd98fb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\toradix`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c63dea798718a2c4)

  **Форма вызова `mp_toradix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-354)

  Источник: [tommath.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-753) · [Описание LMX: base_libtommath.lmx:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c63dea798718a2c4).

  <a id="reading-method-capi_c63dea798718a2c4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\toradix_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cae0ffc1e379c7a2)

  **Форма вызова `mp_toradix_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-345)

  Источник: [tommath.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-754) · [Описание LMX: base_libtommath.lmx:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-244)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cae0ffc1e379c7a2).

  <a id="reading-method-capi_cae0ffc1e379c7a2"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\unpack`](../../docs/core_catalog/bindings/number.lm2#L2774)

  распаковать двоичные данные

  **Форма вызова [`mp_unpack`](../../docs/core_catalog/bindings/number.lm2#L2774):**

  ```lm2
  number.bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  на основе GMP mpz_import.
  см. http://gmplib.org/manual/Integer-Import-and-Export.html

  </details>

  **Реализация C:** [bn_mp_unpack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=ru#line-9)

  Источник: [bn_mp_unpack.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=ru#line-6) · [tommath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-382) · [LMX adapter: number.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ea42969b9745009f).

  <a id="reading-method-capi_ea42969b9745009f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Сравниваемые целые/рациональные значения; одно значение для предиката. |
| `uv`, `v`, `n`, `d` | Малое целое либо числитель/знаменатель для сравнения с рациональным числом. |
| `ret` | Место для результата проверки в формах с отдельным выходом. |

- [`number.bigint\MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L787)

  **Форма вызова [`MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L787):**

  ```lm2
  number.bigint\imath\MP_SIGN(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [LMX adapter: number.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-781)

  Источник: [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [LMX adapter: number.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-781) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [LMX adapter: number.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-781)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0241d12befccdc4d).

  <a id="reading-method-capi_0241d12befccdc4d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\clamp`](../../docs/core_catalog/bindings/number.lm2#L3055)

  обрезать неиспользуемые цифры

  **Форма вызова [`mp_clamp`](../../docs/core_catalog/bindings/number.lm2#L3055):**

  ```lm2
  number.bigint\libtommath\clamp(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  обрезать неиспользуемые цифры

  Это используется для того, чтобы гарантировать, что начальные нулевые цифры будут обрезаны, а первая цифра "used" будет ненулевой. Обычно очень быстро.  Также исправляет знак, если ведущих цифр больше нет.

  </details>

  **Реализация C:** [bn_mp_clamp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=ru#line-13)

  Источник: [bn_mp_clamp.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=ru#line-6) · [tommath.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-369) · [LMX adapter: number.lm2:3050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f8d948a89afb2526).

  <a id="reading-method-capi_f8d948a89afb2526"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\cmp`](../../docs/core_catalog/bindings/number.lm2#L3010)

  сравнить а и б

  **Форма вызова [`mp_cmp`](../../docs/core_catalog/bindings/number.lm2#L3010):**

  ```lm2
  number.bigint\libtommath\cmp(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сравнить два целых числа (со знаком)

  </details>

  **Реализация C:** [bn_mp_cmp.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=ru#line-7)

  Источник: [bn_mp_cmp.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=ru#line-6) · [tommath.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-477) · [LMX adapter: number.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_704cd97626f0a092).

  <a id="reading-method-capi_704cd97626f0a092"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1908)

  сравнить с одной цифрой

  **Форма вызова [`mp_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1908):**

  ```lm2
  number.bigint\libtommath\cmp_d(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сравнить цифру

  </details>

  **Реализация C:** [bn_mp_cmp_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=ru#line-7)

  Источник: [bn_mp_cmp_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=ru#line-6) · [tommath.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-509) · [LMX adapter: number.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_534f0222676992be).

  <a id="reading-method-capi_534f0222676992be"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3017)

  сравнить |а| до |b|

  **Форма вызова [`mp_cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3017):**

  ```lm2
  number.bigint\libtommath\cmp_mag(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сравнить величину двух целых чисел (без знака)

  </details>

  **Реализация C:** [bn_mp_cmp_mag.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=ru#line-7)

  Источник: [bn_mp_cmp_mag.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=ru#line-6) · [tommath.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-480) · [LMX adapter: number.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9c6423daf619404a).

  <a id="reading-method-capi_9c6423daf619404a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L846)

  Возвращает компаратор `a` и `b`.

  **Форма вызова [`mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L846):**

  ```lm2
  number.bigint\imath\mp_int_compare(input_a input_b)
  ```

  **Реализация C:** [imath.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-939)

  Источник: [imath.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-232) · [LMX adapter: number.lm2:837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-837) · [imath.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-233) · [LMX adapter: number.lm2:837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-837)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_28ef9e3874b200d0).

  <a id="reading-method-capi_28ef9e3874b200d0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L856)

  Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

  **Форма вызова [`mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L856):**

  ```lm2
  number.bigint\imath\mp_int_compare_unsigned(input_a input_b)
  ```

  **Реализация C:** [imath.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-960)

  Источник: [imath.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-235) · [LMX adapter: number.lm2:837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-837) · [imath.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-237) · [LMX adapter: number.lm2:837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-837)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_58741ae668a8c73a).

  <a id="reading-method-capi_58741ae668a8c73a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L315)

  Возвращает компаратор `z` и unsigned значения `uv`.

  **Форма вызова [`mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L315):**

  ```lm2
  number.bigint\imath\mp_int_compare_uvalue(input_z input_uv)
  ```

  **Реализация C:** [imath.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-991)

  Источник: [imath.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-245) · [LMX adapter: number.lm2:306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-306) · [imath.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-246) · [LMX adapter: number.lm2:306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-306)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ed591dcb02fc1dd1).

  <a id="reading-method-capi_ed591dcb02fc1dd1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L145)

  Возвращает компаратор `z` и значения со знаком `v`.

  **Форма вызова [`mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L145):**

  ```lm2
  number.bigint\imath\mp_int_compare_value(input_z input_v)
  ```

  **Реализация C:** [imath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-978)

  Источник: [imath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-242) · [LMX adapter: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136) · [imath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-243) · [LMX adapter: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_49f432690079a7f5).

  <a id="reading-method-capi_49f432690079a7f5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1112)

  Возвращает компаратор `z` и нуля.

  **Форма вызова [`mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1112):**

  ```lm2
  number.bigint\imath\mp_int_compare_zero(input_z)
  ```

  **Реализация C:** [imath.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-966)

  Источник: [imath.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-239) · [LMX adapter: number.lm2:1105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1105) · [imath.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-240) · [LMX adapter: number.lm2:1105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1105)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c005a5e48cc4df6e).

  <a id="reading-method-capi_c005a5e48cc4df6e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1166)

  Сообщает, является ли `z` четным, имея остаток 0 при делении на 2.

  **Форма вызова [`mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1166):**

  ```lm2
  number.bigint\imath\mp_int_is_even(input_z)
  ```

  **Реализация в заголовке:** [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [LMX adapter: number.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1159)

  Источник: [imath.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-110) · [LMX adapter: number.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1159) · [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [LMX adapter: number.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1159)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c2a6fddac5e7cdd7).

  <a id="reading-method-capi_c2a6fddac5e7cdd7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1173)

  Сообщает, является ли `z` нечетным, имея остаток 1 при делении на 2.

  **Форма вызова [`mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1173):**

  ```lm2
  number.bigint\imath\mp_int_is_odd(input_z)
  ```

  <a id="worked-capi_dfac7ebaa3ab30bf"></a>
  **Пример на LMX · `mp_int_is_odd`**

  Сохраним ответ `mp_int_is_odd` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool number.bigint\imath\mp_int_is_odd(z)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [LMX adapter: number.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1159)

  Источник: [imath.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-107) · [LMX adapter: number.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1159) · [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [LMX adapter: number.lm2:1159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1159)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_dfac7ebaa3ab30bf).

  <a id="reading-method-capi_dfac7ebaa3ab30bf"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1119)

  Возвращает `k >= 0` так, что `z` — это `2^k`, если такой `k` существует. Если такого `k` не существует, function возвращает -1.

  **Форма вызова [`mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1119):**

  ```lm2
  number.bigint\imath\mp_int_is_pow2(input_z)
  ```

  **Реализация C:** [imath.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1300)

  Источник: [imath.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-251) · [LMX adapter: number.lm2:1105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1105) · [imath.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-253) · [LMX adapter: number.lm2:1105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1105)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c6478bccac6c5fc4).

  <a id="reading-method-capi_c6478bccac6c5fc4"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L2249)

  число квадратное?

  **Форма вызова [`mp_is_square`](../../docs/core_catalog/bindings/number.lm2#L2249):**

  ```lm2
  number.bigint\libtommath\is_square(input_arg input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраните ненулевое значение для возврата, если arg квадратное, и ноль, если нет.

  </details>

  **Реализация C:** [bn_mp_is_square.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=ru#line-29)

  Источник: [bn_mp_is_square.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=ru#line-28) · [tommath.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-578) · [LMX adapter: number.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3cb3a209ffa2e9ec).

  <a id="reading-method-capi_3cb3a209ffa2e9ec"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L2938)

  ---> Основные манипуляции <---

  **Форма вызова [`mp_iseven`](../../docs/core_catalog/bindings/number.lm2#L2938):**

  ```lm2
  number.bigint\libtommath\iseven(input_a)
  ```

  **Реализация C:** [bn_mp_iseven.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=ru#line-6)

  Источник: [tommath.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-291) · [LMX adapter: number.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2926) · [tommath.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-293) · [LMX adapter: number.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2926)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_61830b6d38b9039d).

  <a id="reading-method-capi_61830b6d38b9039d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L2943)

  **Форма вызова [`mp_isodd`](../../docs/core_catalog/bindings/number.lm2#L2943):**

  ```lm2
  number.bigint\libtommath\isodd(input_a)
  ```

  **Реализация C:** [bn_mp_isodd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=ru#line-6)

  Источник: [tommath.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-294) · [LMX adapter: number.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2926)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d7e4ae3a77aee60e).

  <a id="reading-method-capi_d7e4ae3a77aee60e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1226)

  Возвращает компаратор `a` и `b`.

  **Форма вызова [`mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1226):**

  ```lm2
  number.bigint\imath\mp_rat_compare(input_a input_b)
  ```

  **Реализация C:** [imrat.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-400)

  Источник: [imrat.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-177) · [LMX adapter: number.lm2:1219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1219) · [imrat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-178) · [LMX adapter: number.lm2:1219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1219)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f1c6f444a15142b).

  <a id="reading-method-capi_6f1c6f444a15142b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1234)

  Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

  **Форма вызова [`mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1234):**

  ```lm2
  number.bigint\imath\mp_rat_compare_unsigned(input_a input_b)
  ```

  **Реализация C:** [imrat.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-422)

  Источник: [imrat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-180) · [LMX adapter: number.lm2:1219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1219) · [imrat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-182) · [LMX adapter: number.lm2:1219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1219)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_24fed9fa4d24941e).

  <a id="reading-method-capi_24fed9fa4d24941e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L712)

  Возвращает компаратор `r` и signed отношения `n / d`. Он возвращает `MP_UNDEF`, если `d` равен нулю.

  **Форма вызова [`mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L712):**

  ```lm2
  number.bigint\imath\mp_rat_compare_value(input_r input_n input_d)
  ```

  **Реализация C:** [imrat.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-454)

  Источник: [imrat.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-187) · [LMX adapter: number.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-703) · [imrat.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-189) · [LMX adapter: number.lm2:703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-703)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a1086fd046ebdd7c).

  <a id="reading-method-capi_a1086fd046ebdd7c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1325)

  Возвращает компаратор `r` и нуля.

  **Форма вызова [`mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1325):**

  ```lm2
  number.bigint\imath\mp_rat_compare_zero(input_r)
  ```

  **Реализация C:** [imrat.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-452)

  Источник: [imrat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-184) · [LMX adapter: number.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1319) · [imrat.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-185) · [LMX adapter: number.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2cd1b46b20b44186).

  <a id="reading-method-capi_2cd1b46b20b44186"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1377)

  Сообщает, является ли `r` integer с каноническим знаменателем 1.

  **Форма вызова [`mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1377):**

  ```lm2
  number.bigint\imath\mp_rat_is_integer(input_r)
  ```

  **Реализация C:** [imrat.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-473)

  Источник: [imrat.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-191) · [LMX adapter: number.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1371) · [imrat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-192) · [LMX adapter: number.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1371)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_18774102c75c9d7c).

  <a id="reading-method-capi_18774102c75c9d7c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1367)

  Сообщает знак `r`.

  **Форма вызова [`mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1367):**

  ```lm2
  number.bigint\imath\mp_rat_sign(input_r)
  ```

  **Реализация C:** [imrat.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-179)

  Источник: [imrat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-117) · [LMX adapter: number.lm2:1361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1361) · [imrat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-118) · [LMX adapter: number.lm2:1361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1361)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a4bd8d6caacebd86).

  <a id="reading-method-capi_a4bd8d6caacebd86"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\signed_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4947d9db285bfb16)

  **Форма вызова `mp_signed_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-316)

  Источник: [tommath.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-739) · [Описание LMX: base_libtommath.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4947d9db285bfb16).

  <a id="reading-method-capi_4947d9db285bfb16"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1879)

  сдвиг вправо на определенное количество bit с расширением знака

  **Форма вызова [`mp_signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1879):**

  ```lm2
  number.bigint\libtommath\signed_rsh(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_signed_rsh.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=ru#line-7)

  Источник: [bn_mp_signed_rsh.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=ru#line-6) · [tommath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-467) · [LMX adapter: number.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ef0347ba0b973f26).

  <a id="reading-method-capi_ef0347ba0b973f26"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Пример на LMX · `mp_int_compare_zero`

Запишем 42 в целое число произвольной точности `mp_int` и сравним его с нулём.

```lm2
PositiveInteger:
    integerValue :number.bigint\imath\mp_int
    return: int
    run:
        sign :int number.bigint\imath\mp_int_compare_zero(integerValue)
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

- [`number.bigint\abs`](../../docs/core_catalog/bindings/number.lm2#L2301)

  б = |а|

  **Форма вызова [`mp_abs`](../../docs/core_catalog/bindings/number.lm2#L2301):**

  ```lm2
  number.bigint\libtommath\abs(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  б = |а|

  Простая function копирует входные данные и фиксирует положительный знак.

  </details>

  **Реализация C:** [bn_mp_abs.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=ru#line-10)

  Источник: [bn_mp_abs.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=ru#line-6) · [tommath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-474) · [LMX adapter: number.lm2:2293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f48f701633b0e71e).

  <a id="reading-method-capi_f48f701633b0e71e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\add`](../../docs/core_catalog/bindings/number.lm2#L2087)

  в = а + б

  **Форма вызова [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L2087):**

  ```lm2
  number.bigint\libtommath\add(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  дополнение высокого уровня (обрабатывает знаки)

  </details>

  **Реализация C:** [bn_mp_add.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=ru#line-7)

  Источник: [bn_mp_add.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=ru#line-6) · [tommath.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-483) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_03a2cbfe161da319).

  <a id="reading-method-capi_03a2cbfe161da319"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\add_d`](../../docs/core_catalog/bindings/number.lm2#L1938)

  в = а + б

  **Форма вызова [`mp_add_d`](../../docs/core_catalog/bindings/number.lm2#L1938):**

  ```lm2
  number.bigint\libtommath\add_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сложение одной цифры

  </details>

  **Реализация C:** [bn_mp_add_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=ru#line-7)

  Источник: [bn_mp_add_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=ru#line-6) · [tommath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-512) · [LMX adapter: number.lm2:1928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1928)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_6c2c62ecfa3479fe).

  <a id="reading-method-capi_6c2c62ecfa3479fe"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\addmod`](../../docs/core_catalog/bindings/number.lm2#L2019)

  d = a + b (по модулю c)

  **Форма вызова [`mp_addmod`](../../docs/core_catalog/bindings/number.lm2#L2019):**

  ```lm2
  number.bigint\libtommath\addmod(input_a input_b input_c input_d)
  ```

  **Реализация C:** [bn_mp_addmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=ru#line-7)

  Источник: [bn_mp_addmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=ru#line-6) · [tommath.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-529) · [LMX adapter: number.lm2:2009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9255715cc5162f3a).

  <a id="reading-method-capi_9255715cc5162f3a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\decr`](../../docs/core_catalog/bindings/number.lm2#L3028)

  Уменьшите "a" на единицу, например "a--". Меняет ввод!

  **Форма вызова [`mp_decr`](../../docs/core_catalog/bindings/number.lm2#L3028):**

  ```lm2
  number.bigint\libtommath\decr(input_a)
  ```

  <a id="worked-capi_4f3c05bc6a799252"></a>
  **Пример на LMX · `mp_decr`**

  Соберём входные данные для `decr` в одном описании метода.

  ```lm2
  ReadDecr:
      a :@number.bigint\libtommath\mp_int
      return: number.bigint\libtommath\mp_err
      run:
          return: number.bigint\libtommath\decr(a)
  ```

  При вызове `run` получим значение типа `mp_err`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [bn_mp_decr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=ru#line-7)

  Источник: [bn_mp_decr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=ru#line-6) · [tommath.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-504) · [LMX adapter: number.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4f3c05bc6a799252).

  <a id="reading-method-capi_4f3c05bc6a799252"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\div`](../../docs/core_catalog/bindings/number.lm2#L2195)

  a/b => cb + d == а

  **Форма вызова [`mp_div`](../../docs/core_catalog/bindings/number.lm2#L2195):**

  ```lm2
  number.bigint\libtommath\div(input_a input_b input_c input_d)
  ```

  **Реализация C — варианты исходников:** [bn_mp_div.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-9) · [bn_mp_div.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-86)

  Источник: [tommath.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-495) · [LMX adapter: number.lm2:2185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2185) · [tommath.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-496) · [LMX adapter: number.lm2:2185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c19155abc8c40dd9).

  <a id="reading-method-capi_c19155abc8c40dd9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\div_2`](../../docs/core_catalog/bindings/number.lm2#L2322)

  б = а/2

  **Форма вызова [`mp_div_2`](../../docs/core_catalog/bindings/number.lm2#L2322):**

  ```lm2
  number.bigint\libtommath\div_2(input_a input_b)
  ```

  **Реализация C:** [bn_mp_div_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=ru#line-7)

  Источник: [bn_mp_div_2.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=ru#line-6) · [tommath.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-402) · [LMX adapter: number.lm2:2293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_64a128886b35665d).

  <a id="reading-method-capi_64a128886b35665d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\div_2d`](../../docs/core_catalog/bindings/number.lm2#L1895)

  c = a / 2**b, реализовано как c = a >> b

  **Форма вызова [`mp_div_2d`](../../docs/core_catalog/bindings/number.lm2#L1895):**

  ```lm2
  number.bigint\libtommath\div_2d(input_a input_b input_c input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг вправо на определенное количество bit (сохраните частное в c, необязательный остаток в d)

  </details>

  **Реализация C:** [bn_mp_div_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=ru#line-7)

  Источник: [bn_mp_div_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=ru#line-6) · [tommath.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-399) · [LMX adapter: number.lm2:1884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1884)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d587a1e8459aa0f1).

  <a id="reading-method-capi_d587a1e8459aa0f1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\div_3`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3f7d19478fbf95a1)

  а/3 => 3c + d == а

  **Форма вызова `mp_div_3`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-78)

  Источник: [tommath.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-405) · [Описание LMX: base_libtommath.lmx:84](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-84) · [tommath.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-406) · [Описание LMX: base_libtommath.lmx:84](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3f7d19478fbf95a1).

  <a id="reading-method-capi_3f7d19478fbf95a1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\div_d`](../../docs/core_catalog/bindings/number.lm2#L1971)

  a/b => cb + d == а

  **Форма вызова [`mp_div_d`](../../docs/core_catalog/bindings/number.lm2#L1971):**

  ```lm2
  number.bigint\libtommath\div_d(input_a input_b input_c input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  деление одной цифры (на основе процедуры из MPI)

  </details>

  **Реализация C:** [bn_mp_div_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=ru#line-7)

  Источник: [bn_mp_div_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=ru#line-6) · [tommath.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-521) · [LMX adapter: number.lm2:1959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_23b30b0685478908).

  <a id="reading-method-capi_23b30b0685478908"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\incr`](../../docs/core_catalog/bindings/number.lm2#L3034)

  Увеличьте "a" на единицу, например "a++". Меняет ввод!

  **Форма вызова [`mp_incr`](../../docs/core_catalog/bindings/number.lm2#L3034):**

  ```lm2
  number.bigint\libtommath\incr(input_a)
  ```

  **Реализация C:** [bn_mp_incr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=ru#line-7)

  Источник: [bn_mp_incr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=ru#line-6) · [tommath.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-501) · [LMX adapter: number.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1f7658d910c8c9ee).

  <a id="reading-method-capi_1f7658d910c8c9ee"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L995)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L995):**

  ```lm2
  number.bigint\imath\mp_int_abs(input_a input_c)
  ```

  **Реализация C:** [imath.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-476)

  Источник: [imath.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-159) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986) · [imath.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-160) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_31a805f6f25f2a2e).

  <a id="reading-method-capi_31a805f6f25f2a2e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L871)

  Устанавливает `c` в сумму `a` и `b`.

  **Форма вызова [`mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L871):**

  ```lm2
  number.bigint\imath\mp_int_add(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-497)

  Источник: [imath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-165) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860) · [imath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-166) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8c73713c543b2e41).

  <a id="reading-method-capi_8c73713c543b2e41"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L178)

  Устанавливает `c` в сумму `a` и `value`.

  **Форма вызова [`mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L178):**

  ```lm2
  number.bigint\imath\mp_int_add_value(input_a input_value input_c)
  ```

  **Реализация C:** [imath.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-554)

  Источник: [imath.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-168) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-169) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6c32e66a4cd2e18c).

  <a id="reading-method-capi_6c32e66a4cd2e18c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L982)

  Устанавливает `q` и `r` в частное и остаток от `a / b`, так что уравнение `a == b*q + r` удовлетворяется и `0 <= |r| < |b|`. Деление по степеням 2 обнаруживается и эффективно обрабатывается.

  **Форма вызова [`mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L982):**

  ```lm2
  number.bigint\imath\mp_int_div(input_a input_b input_q input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любой из `q` или `r` может быть NULL, но не оба, и `q` и `r` не могут указывать на одно и то же значение.

  </details>

  **Реализация C:** [imath.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-734)

  Источник: [imath.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-189) · [LMX adapter: number.lm2:968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-968) · [imath.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-195) · [LMX adapter: number.lm2:968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-968)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_31417285b56fcab7).

  <a id="reading-method-capi_31417285b56fcab7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L246)

  Устанавливает `q` и `r` в частное и остаток от `a / 2^p2`. Это особый случай деления на степени двойки, который более эффективен, чем обычное деление. Обратите внимание, что `mp_int_div()` автоматически обрабатывает этот случай. Эта function предназначена для случаев, когда у вас есть только показатель степени.

  **Форма вызова [`mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L246):**

  ```lm2
  number.bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
  ```

  **Реализация C:** [imath.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-850)

  Источник: [imath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-202) · [LMX adapter: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230) · [imath.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-206) · [LMX adapter: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3f3907bcb31b2ee0).

  <a id="reading-method-capi_3f3907bcb31b2ee0"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L285)

  Устанавливает `q` и `*r` в частное и остаток от `a / value`. Деление по степеням 2 обнаруживается и эффективно обрабатывается. Остаток закреплен за `0 <= *r < b`. Любой из `q` или `r` может быть NULL.

  **Форма вызова [`mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L285):**

  ```lm2
  number.bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
  ```

  **Реализация C:** [imath.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-836)

  Источник: [imath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-197) · [LMX adapter: number.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-270) · [imath.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-200) · [LMX adapter: number.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-270)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_226aaceb3fbbdfe0).

  <a id="reading-method-capi_226aaceb3fbbdfe0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1073)

  Устанавливает `c` в остаток `a / m`. Он возвращает `MP_UNDEF`, если `m == 0`, или `MP_RANGE`, если `m < 0`. В противном случае остаток закрепляется за `0 <= c < m`.

  **Форма вызова [`mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1073):**

  ```lm2
  number.bigint\imath\mp_int_mod(input_a input_m input_c)
  ```

  **Реализация C:** [imath.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-819)

  Источник: [imath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-208) · [LMX adapter: number.lm2:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1049) · [imath.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-211) · [LMX adapter: number.lm2:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1049)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f872e5d5283e216b).

  <a id="reading-method-capi_f872e5d5283e216b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L301)

  Устанавливает `*r` в остаток `a / value`. Остаток закреплен за `0 <= r < value`.

  **Форма вызова [`mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L301):**

  ```lm2
  number.bigint\imath\mp_int_mod_value(input_a input_value input_r)
  ```

  **Реализация в заголовке:** [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [LMX adapter: number.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-290)

  Источник: [imath.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-225) · [LMX adapter: number.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-290) · [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [LMX adapter: number.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_17ed5bf29462926b).

  <a id="reading-method-capi_17ed5bf29462926b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L915)

  Устанавливает `c` в продукт `a` и `b`.

  **Форма вызова [`mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L915):**

  ```lm2
  number.bigint\imath\mp_int_mul(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-625)

  Источник: [imath.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-177) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860) · [imath.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-178) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d66396d4601772dd).

  <a id="reading-method-capi_d66396d4601772dd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L162)

  Устанавливает `c` в продукт `a` и `2^p2`. Требуется `p2 >= 0`.

  **Форма вызова [`mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L162):**

  ```lm2
  number.bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
  ```

  **Реализация C:** [imath.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-684)

  Источник: [imath.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-183) · [LMX adapter: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150) · [imath.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-184) · [LMX adapter: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e60f0ab22992d195).

  <a id="reading-method-capi_e60f0ab22992d195"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L188)

  Устанавливает `c` в продукт `a` и `value`.

  **Форма вызова [`mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L188):**

  ```lm2
  number.bigint\imath\mp_int_mul_value(input_a input_value input_c)
  ```

  **Реализация C:** [imath.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-675)

  Источник: [imath.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-180) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-181) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8d09e862e98daecd).

  <a id="reading-method-capi_8d09e862e98daecd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1430)

  Устанавливает количество цифр, ниже которого при умножении будет использоваться стандартный алгоритм квадратичного умножения "schoolbook", а не алгоритм Карацубы-Офмана. Требуется `ndigits >= sizeof(mp_word)`.

  **Форма вызова [`mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1430):**

  ```lm2
  number.bigint\imath\mp_int_multiply_threshold(input_ndigits)
  ```

  **Реализация C:** [imath.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-166)

  Источник: [imath.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-96) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imath.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-99) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b52ac918d1653fb7).

  <a id="reading-method-capi_b52ac918d1653fb7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L1014)

  Устанавливает `c` в аддитивную инверсию (отрицание) `a`.

  **Форма вызова [`mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L1014):**

  ```lm2
  number.bigint\imath\mp_int_neg(input_a input_c)
  ```

  **Реализация C:** [imath.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-486)

  Источник: [imath.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-162) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986) · [imath.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-163) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ba2bc2199161c812).

  <a id="reading-method-capi_ba2bc2199161c812"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L1023)

  Устанавливает `c` в квадрат `a`.

  **Форма вызова [`mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L1023):**

  ```lm2
  number.bigint\imath\mp_int_sqr(input_a input_c)
  ```

  **Реализация C:** [imath.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-697)

  Источник: [imath.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-186) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986) · [imath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-187) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b82de3fe9268837b).

  <a id="reading-method-capi_b82de3fe9268837b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L926)

  Устанавливает `c` на разницу `a` минус `b`.

  **Форма вызова [`mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L926):**

  ```lm2
  number.bigint\imath\mp_int_sub(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-563)

  Источник: [imath.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-171) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860) · [imath.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-172) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e6f519e77770ae96).

  <a id="reading-method-capi_e6f519e77770ae96"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L198)

  Устанавливает `c` на разницу `a` минус `value`.

  **Форма вызова [`mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L198):**

  ```lm2
  number.bigint\imath\mp_int_sub_value(input_a input_value input_c)
  ```

  **Реализация C:** [imath.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-616)

  Источник: [imath.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-174) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-175) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d3be7e16a782a2e5).

  <a id="reading-method-capi_d3be7e16a782a2e5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1198)

  Устанавливает `z` в ноль. Выделенное storage `z` не изменяется.

  **Форма вызова [`mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1198):**

  ```lm2
  number.bigint\imath\mp_int_zero(input_z)
  ```

  **Реализация C:** [imath.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-468)

  Источник: [imath.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-156) · [LMX adapter: number.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1177) · [imath.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-157) · [LMX adapter: number.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b795f89fa70a50ac).

  <a id="reading-method-capi_b795f89fa70a50ac"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mod`](../../docs/core_catalog/bindings/number.lm2#L2127)

  c = a mod b, 0 <= c < b

  **Форма вызова [`mp_mod`](../../docs/core_catalog/bindings/number.lm2#L2127):**

  ```lm2
  number.bigint\libtommath\mod(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  c = a mod b, 0 <= c < b, если b > 0, b < c <= 0, если b < 0

  </details>

  **Реализация C:** [bn_mp_mod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=ru#line-7)

  Источник: [bn_mp_mod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=ru#line-6) · [tommath.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-498) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3eefdf9ddf1279f9).

  <a id="reading-method-capi_3eefdf9ddf1279f9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1855)

  c = мод 2**b

  **Форма вызова [`mp_mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1855):**

  ```lm2
  number.bigint\libtommath\mod_2d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить значение мод. 2**b

  </details>

  **Реализация C:** [bn_mp_mod_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=ru#line-7)

  Источник: [bn_mp_mod_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=ru#line-6) · [tommath.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-414) · [LMX adapter: number.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9134862c7215b2b2).

  <a id="reading-method-capi_9134862c7215b2b2"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mod_d`](../../docs/core_catalog/bindings/number.lm2#L1923)

  c = a mod b, 0 <= c < b

  **Форма вызова [`mp_mod_d`](../../docs/core_catalog/bindings/number.lm2#L1923):**

  ```lm2
  number.bigint\libtommath\mod_d(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_mod_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=ru#line-6)

  Источник: [tommath.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-524) · [LMX adapter: number.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1913) · [tommath.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-525) · [LMX adapter: number.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_244c199681f044b3).

  <a id="reading-method-capi_244c199681f044b3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mul`](../../docs/core_catalog/bindings/number.lm2#L2135)

  в = а * б

  **Форма вызова [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L2135):**

  ```lm2
  number.bigint\libtommath\mul(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножение высокого уровня (обрабатывает знак)

  </details>

  **Реализация C:** [bn_mp_mul.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=ru#line-7)

  Источник: [bn_mp_mul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=ru#line-6) · [tommath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-489) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_36b2e2a232e5145c).

  <a id="reading-method-capi_36b2e2a232e5145c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mul_2`](../../docs/core_catalog/bindings/number.lm2#L2329)

  б = а*2

  **Форма вызова [`mp_mul_2`](../../docs/core_catalog/bindings/number.lm2#L2329):**

  ```lm2
  number.bigint\libtommath\mul_2(input_a input_b)
  ```

  **Реализация C:** [bn_mp_mul_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=ru#line-7)

  Источник: [bn_mp_mul_2.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=ru#line-6) · [tommath.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-411) · [LMX adapter: number.lm2:2293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_486af8a475fa80f7).

  <a id="reading-method-capi_486af8a475fa80f7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1863)

  c = a * 2**b, реализовано как c = a << b

  **Форма вызова [`mp_mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1863):**

  ```lm2
  number.bigint\libtommath\mul_2d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг влево на определенное количество bit

  </details>

  **Реализация C:** [bn_mp_mul_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=ru#line-7)

  Источник: [bn_mp_mul_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=ru#line-6) · [tommath.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-408) · [LMX adapter: number.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_20dda597d58ddc90).

  <a id="reading-method-capi_20dda597d58ddc90"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mul_d`](../../docs/core_catalog/bindings/number.lm2#L1946)

  в = а * б

  **Форма вызова [`mp_mul_d`](../../docs/core_catalog/bindings/number.lm2#L1946):**

  ```lm2
  number.bigint\libtommath\mul_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить на цифру

  </details>

  **Реализация C:** [bn_mp_mul_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=ru#line-7)

  Источник: [bn_mp_mul_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=ru#line-6) · [tommath.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-518) · [LMX adapter: number.lm2:1928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1928)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e80714d0610555ea).

  <a id="reading-method-capi_e80714d0610555ea"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mulmod`](../../docs/core_catalog/bindings/number.lm2#L2028)

  d = a * b (модуль c)

  **Форма вызова [`mp_mulmod`](../../docs/core_catalog/bindings/number.lm2#L2028):**

  ```lm2
  number.bigint\libtommath\mulmod(input_a input_b input_c input_d)
  ```

  **Реализация C:** [bn_mp_mulmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=ru#line-7)

  Источник: [bn_mp_mulmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=ru#line-6) · [tommath.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-535) · [LMX adapter: number.lm2:2009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b3cc9f9592b75f54).

  <a id="reading-method-capi_b3cc9f9592b75f54"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\neg`](../../docs/core_catalog/bindings/number.lm2#L2336)

  б = -а

  **Форма вызова [`mp_neg`](../../docs/core_catalog/bindings/number.lm2#L2336):**

  ```lm2
  number.bigint\libtommath\neg(input_a input_b)
  ```

  **Реализация C:** [bn_mp_neg.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=ru#line-7)

  Источник: [bn_mp_neg.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=ru#line-6) · [tommath.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-471) · [LMX adapter: number.lm2:2293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_500cb103e5b222ac).

  <a id="reading-method-capi_500cb103e5b222ac"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\sqr`](../../docs/core_catalog/bindings/number.lm2#L2343)

  б = а*а

  **Форма вызова [`mp_sqr`](../../docs/core_catalog/bindings/number.lm2#L2343):**

  ```lm2
  number.bigint\libtommath\sqr(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет b = a*a

  </details>

  **Реализация C:** [bn_mp_sqr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=ru#line-7)

  Источник: [bn_mp_sqr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=ru#line-6) · [tommath.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-492) · [LMX adapter: number.lm2:2293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29d19bbe125cfcf4).

  <a id="reading-method-capi_29d19bbe125cfcf4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\sub`](../../docs/core_catalog/bindings/number.lm2#L2159)

  в = а - б

  **Форма вызова [`mp_sub`](../../docs/core_catalog/bindings/number.lm2#L2159):**

  ```lm2
  number.bigint\libtommath\sub(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычитание высокого уровня (обрабатывает знаки)

  </details>

  **Реализация C:** [bn_mp_sub.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=ru#line-7)

  Источник: [bn_mp_sub.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=ru#line-6) · [tommath.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-486) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_bd98e352b1f932dd).

  <a id="reading-method-capi_bd98e352b1f932dd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\sub_d`](../../docs/core_catalog/bindings/number.lm2#L1954)

  в = а - б

  **Форма вызова [`mp_sub_d`](../../docs/core_catalog/bindings/number.lm2#L1954):**

  ```lm2
  number.bigint\libtommath\sub_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычитание одной цифры

  </details>

  **Реализация C:** [bn_mp_sub_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=ru#line-7)

  Источник: [bn_mp_sub_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=ru#line-6) · [tommath.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-515) · [LMX adapter: number.lm2:1928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1928)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7d7b4366cdb86145).

  <a id="reading-method-capi_7d7b4366cdb86145"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\submod`](../../docs/core_catalog/bindings/number.lm2#L2037)

  d = a - b (по модулю c)

  **Форма вызова [`mp_submod`](../../docs/core_catalog/bindings/number.lm2#L2037):**

  ```lm2
  number.bigint\libtommath\submod(input_a input_b input_c input_d)
  ```

  **Реализация C:** [bn_mp_submod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=ru#line-7)

  Источник: [bn_mp_submod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=ru#line-6) · [tommath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-532) · [LMX adapter: number.lm2:2009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4840fb75a07decef).

  <a id="reading-method-capi_4840fb75a07decef"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\tc_div_2d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29a3ec7f5530c3d9)

  сдвиг вправо с расширением знака

  **Форма вызова `mp_tc_div_2d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-146)

  Источник: [tommath.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-465) · [Описание LMX: base_libtommath.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-224) · [tommath.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-466) · [Описание LMX: base_libtommath.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_29a3ec7f5530c3d9).

  <a id="reading-method-capi_29a3ec7f5530c3d9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\zero`](../../docs/core_catalog/bindings/number.lm2#L3067)

  установить на ноль

  **Форма вызова [`mp_zero`](../../docs/core_catalog/bindings/number.lm2#L3067):**

  ```lm2
  number.bigint\libtommath\zero(input_a)
  ```

  **Реализация C:** [bn_mp_zero.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=ru#line-7)

  Источник: [bn_mp_zero.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=ru#line-6) · [tommath.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-297) · [LMX adapter: number.lm2:3050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_16fed40bb227fa14).

  <a id="reading-method-capi_16fed40bb227fa14"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="family-rational-2"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные рациональные числа; в формах `_int` второй операнд — целое число. |
| `c`, `r` | Результат арифметики; `reduce` сокращает `r` на месте. |

- [`number.bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1281)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1281):**

  ```lm2
  number.bigint\imath\mp_rat_abs(input_a input_c)
  ```

  **Реализация C:** [imrat.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-197)

  Источник: [imrat.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-128) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274) · [imrat.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-129) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f07f86521bc86108).

  <a id="reading-method-capi_f07f86521bc86108"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1246)

  Устанавливает `c` в сумму `a` и `b`.

  **Форма вызова [`mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1246):**

  ```lm2
  number.bigint\imath\mp_rat_add(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-239)

  Источник: [imrat.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-138) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238) · [imrat.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-139) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c4eb05351ba24690).

  <a id="reading-method-capi_c4eb05351ba24690"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

  <a id="scenario-more_science_exact_fraction_sum"></a>
  **Сумма точных дробей**

  Сложим рациональные числа 1/6 и 1/3. Imath хранит числитель и знаменатель как целые числа произвольной точности и сокращает дробь.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_imath.lm2"

  ExactFractionSum:
      return: int
      run:
          number.bigint\imath\mp_rat:
              a := number.bigint\mp_rat_alloc()
              b := number.bigint\mp_rat_alloc()
              sum := number.bigint\mp_rat_alloc()
          standard.assert(a != 0 && b != 0 && sum != 0)
          text :[32]char
          standard.assert(number.bigint\mp_rat_set_value(a 1 6) = numeric_extra_imath.okay())
          standard.assert(number.bigint\mp_rat_set_value(b 1 3) = numeric_extra_imath.okay())
          standard.assert(number.bigint\mp_rat_add(a b sum) = numeric_extra_imath.okay())
          standard.assert(number.bigint\mp_rat_to_string(sum 10 @text[0] 32) = numeric_extra_imath.okay())
          standard.assert(standard.strcmp(@text[0] "1/2") = 0)
          number.bigint\mp_rat_free(sum)
          number.bigint\mp_rat_free(b)
          number.bigint\mp_rat_free(a)
          standard.puts("1/6 + 1/3 = 1/2")
          return: 0
  ```

  Строковое представление результата равно 1/2. Все три рациональных числа освобождаются после проверки.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.lm3&lang=ru&ref=main#line-1)

- [`number.bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L477)

  Устанавливает `c` в сумму `a` и integer `b`.

  **Форма вызова [`mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L477):**

  ```lm2
  number.bigint\imath\mp_rat_add_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-291)

  Источник: [imrat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-151) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466) · [imrat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-152) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b23fb5c0f7f1da01).

  <a id="reading-method-capi_b23fb5c0f7f1da01"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1254)

  Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

  **Форма вызова [`mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1254):**

  ```lm2
  number.bigint\imath\mp_rat_div(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-263)

  Источник: [imrat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-147) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238) · [imrat.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-149) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_2b90c0fcb939a8b5).

  <a id="reading-method-capi_2b90c0fcb939a8b5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L486)

  Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

  **Форма вызова [`mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L486):**

  ```lm2
  number.bigint\imath\mp_rat_div_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-324)

  Источник: [imrat.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-160) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466) · [imrat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-162) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_7756f6525637e8ac).

  <a id="reading-method-capi_7756f6525637e8ac"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1262)

  Устанавливает `c` в продукт `a` и `b`.

  **Форма вызова [`mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1262):**

  ```lm2
  number.bigint\imath\mp_rat_mul(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-247)

  Источник: [imrat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-144) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238) · [imrat.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-145) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_a803704972e074a1).

  <a id="reading-method-capi_a803704972e074a1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L495)

  Устанавливает `c` в произведение `a` и integer `b`.

  **Форма вызова [`mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L495):**

  ```lm2
  number.bigint\imath\mp_rat_mul_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-311)

  Источник: [imrat.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-157) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466) · [imrat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-158) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9105874e25186fd0).

  <a id="reading-method-capi_9105874e25186fd0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1296)

  Устанавливает `c` в абсолютное значение `a`.

  **Форма вызова [`mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1296):**

  ```lm2
  number.bigint\imath\mp_rat_neg(input_a input_c)
  ```

  **Реализация C:** [imrat.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-208)

  Источник: [imrat.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-131) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274) · [imrat.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-132) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_00a85e93572b2406).

  <a id="reading-method-capi_00a85e93572b2406"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1303)

  Устанавливает `c` в значение, обратное `a`, если обратное значение определено. Он возвращает `MP_UNDEF`, если `a` равен нулю.

  **Форма вызова [`mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1303):**

  ```lm2
  number.bigint\imath\mp_rat_recip(input_a input_c)
  ```

  **Реализация C:** [imrat.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-219)

  Источник: [imrat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-134) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274) · [imrat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-136) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_093edffecb5608ac).

  <a id="reading-method-capi_093edffecb5608ac"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1270)

  Устанавливает `c` на разницу `a` минус `b`.

  **Форма вызова [`mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1270):**

  ```lm2
  number.bigint\imath\mp_rat_sub(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-243)

  Источник: [imrat.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-141) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238) · [imrat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-142) · [LMX adapter: number.lm2:1238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1238)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9c2acb0d119e956d).

  <a id="reading-method-capi_9c2acb0d119e956d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L504)

  Устанавливает `c` на разницу `a` минус integer `b`.

  **Форма вызова [`mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L504):**

  ```lm2
  number.bigint\imath\mp_rat_sub_int(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-301)

  Источник: [imrat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-154) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466) · [imrat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-155) · [LMX adapter: number.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_46f5bce4b1b8dd63).

  <a id="reading-method-capi_46f5bce4b1b8dd63"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1399)

  Устанавливает `r` в ноль. Выделенное storage `r` не изменяется.

  **Форма вызова [`mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1399):**

  ```lm2
  number.bigint\imath\mp_rat_zero(input_r)
  ```

  <a id="worked-capi_6b770423b24a6e73"></a>
  **Пример на LMX · `mp_rat_zero`**

  Посчитаем вызовы `mp_rat_zero` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number.bigint\imath\mp_rat_zero(r)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [imrat.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-192)

  Источник: [imrat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-125) · [LMX adapter: number.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1381) · [imrat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-126) · [LMX adapter: number.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1381)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6b770423b24a6e73).

  <a id="reading-method-capi_6b770423b24a6e73"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Целые операнды логической операции; в shift-формах `b` задаёт число битов. |
| `c`, `z` | Место для результата; операции без отдельного назначения меняют переданное число. |

- [`number.bigint\and`](../../docs/core_catalog/bindings/number.lm2#L2095)

  два дополнения и

  **Форма вызова [`mp_and`](../../docs/core_catalog/bindings/number.lm2#L2095):**

  ```lm2
  number.bigint\libtommath\and(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_and.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=ru#line-7)

  Источник: [bn_mp_and.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=ru#line-6) · [tommath.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-460) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a961e3c61cc8ca81).

  <a id="reading-method-capi_a961e3c61cc8ca81"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L2886)

  Подсчитывает количество младших разрядов, которые равны нулю перед первым нулевым bit.

  **Форма вызова [`mp_cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L2886):**

  ```lm2
  number.bigint\libtommath\cnt_lsb(input_a)
  ```

  **Реализация C:** [bn_mp_cnt_lsb.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=ru#line-11)

  Источник: [bn_mp_cnt_lsb.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=ru#line-10) · [tommath.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-420) · [LMX adapter: number.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9670897f3a7aa1e7).

  <a id="reading-method-capi_9670897f3a7aa1e7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\complement`](../../docs/core_catalog/bindings/number.lm2#L2308)

  b = ~a (побитовое нет, два дополнения)

  **Форма вызова [`mp_complement`](../../docs/core_catalog/bindings/number.lm2#L2308):**

  ```lm2
  number.bigint\libtommath\complement(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  б = ~а

  </details>

  **Реализация C:** [bn_mp_complement.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=ru#line-7)

  Источник: [bn_mp_complement.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=ru#line-6) · [tommath.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-462) · [LMX adapter: number.lm2:2293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_43aee53d3bdb5673).

  <a id="reading-method-capi_43aee53d3bdb5673"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\count_bits`](../../docs/core_catalog/bindings/number.lm2#L2892)

  ---> преобразование системы счисления <---

  **Форма вызова [`mp_count_bits`](../../docs/core_catalog/bindings/number.lm2#L2892):**

  ```lm2
  number.bigint\libtommath\count_bits(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает количество bit в int

  </details>

  **Реализация C:** [bn_mp_count_bits.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=ru#line-7)

  Источник: [bn_mp_count_bits.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=ru#line-6) · [tommath.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-730) · [LMX adapter: number.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_4bbad46bb4a08c8e).

  <a id="reading-method-capi_4bbad46bb4a08c8e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1148)

  Возвращает количество значащих bit в `z`.

  **Форма вызова [`mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1148):**

  ```lm2
  number.bigint\imath\mp_int_count_bits(input_z)
  ```

  <a id="worked-capi_4035b2b0b90684c3"></a>
  **Пример на LMX · `mp_int_count_bits`**

  Соберём входные данные для `mp_int_count_bits` в одном описании метода.

  ```lm2
  ReadMpIntCountBits:
      z :number.bigint\imath\mp_int
      return: number.bigint\imath\mp_size
      run:
          return: number.bigint\imath\mp_int_count_bits(z)
  ```

  При вызове `run` получим значение типа `mp_size`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [imath.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1524)

  Источник: [imath.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-368) · [LMX adapter: number.lm2:1134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1134) · [imath.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-369) · [LMX adapter: number.lm2:1134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1134)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_4035b2b0b90684c3).

  <a id="reading-method-capi_4035b2b0b90684c3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\lshd`](../../docs/core_catalog/bindings/number.lm2#L2501)

  сдвиг влево на цифры "b"

  **Форма вызова [`mp_lshd`](../../docs/core_catalog/bindings/number.lm2#L2501):**

  ```lm2
  number.bigint\libtommath\lshd(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг влево на определенное количество цифр

  </details>

  **Реализация C:** [bn_mp_lshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=ru#line-7)

  Источник: [bn_mp_lshd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=ru#line-6) · [tommath.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-396) · [LMX adapter: number.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b09432b6bd8cbebd).

  <a id="reading-method-capi_b09432b6bd8cbebd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\or`](../../docs/core_catalog/bindings/number.lm2#L2143)

  два дополнения или

  **Форма вызова [`mp_or`](../../docs/core_catalog/bindings/number.lm2#L2143):**

  ```lm2
  number.bigint\libtommath\or(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_or.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=ru#line-7)

  Источник: [bn_mp_or.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=ru#line-6) · [tommath.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-456) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3681e4c001570eff).

  <a id="reading-method-capi_3681e4c001570eff"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\rshd`](../../docs/core_catalog/bindings/number.lm2#L2520)

  сдвиг вправо на цифры "b"

  **Форма вызова [`mp_rshd`](../../docs/core_catalog/bindings/number.lm2#L2520):**

  ```lm2
  number.bigint\libtommath\rshd(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг вправо на определенное количество цифр

  </details>

  **Реализация C:** [bn_mp_rshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=ru#line-7)

  Источник: [bn_mp_rshd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=ru#line-6) · [tommath.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-393) · [LMX adapter: number.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2513)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ec89ea52dda71902).

  <a id="reading-method-capi_ec89ea52dda71902"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\tc_and`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2b330026a0a322c8)

  c = a AND b (двоичное дополнение)

  **Форма вызова `mp_tc_and`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-128)

  Источник: [tommath.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-458) · [Описание LMX: base_libtommath.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-223) · [tommath.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-459) · [Описание LMX: base_libtommath.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2b330026a0a322c8).

  <a id="reading-method-capi_2b330026a0a322c8"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\tc_or`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9b41d7077a18fb99)

  c = a OR b (двоичное дополнение)

  **Форма вызова `mp_tc_or`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-134)

  Источник: [tommath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-454) · [Описание LMX: base_libtommath.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-225) · [tommath.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-455) · [Описание LMX: base_libtommath.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9b41d7077a18fb99).

  <a id="reading-method-capi_9b41d7077a18fb99"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\tc_xor`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_daec448a93946ab0)

  c = a XOR b (двоичное дополнение)

  **Форма вызова `mp_tc_xor`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-140)

  Источник: [tommath.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-450) · [Описание LMX: base_libtommath.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-226) · [tommath.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-451) · [Описание LMX: base_libtommath.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-226)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_daec448a93946ab0).

  <a id="reading-method-capi_daec448a93946ab0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\xor`](../../docs/core_catalog/bindings/number.lm2#L2167)

  два дополнения XOR

  **Форма вызова [`mp_xor`](../../docs/core_catalog/bindings/number.lm2#L2167):**

  ```lm2
  number.bigint\libtommath\xor(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_xor.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=ru#line-7)

  Источник: [bn_mp_xor.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=ru#line-6) · [tommath.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-452) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2a44efa7e77c9700).

  <a id="reading-method-capi_2a44efa7e77c9700"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `ndigits` — Число машинных цифр, задающее стандартную вместимость вновь создаваемых чисел imath.

- [`number.bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1423)

  Устанавливает количество цифр по умолчанию, выделенное для `mp_int`, созданного `mp_int_init_size()` с помощью `prec == 0`. Распределения округляются до кратных этому значению. `MP_DEFAULT_PREC` — значение по умолчанию. Требуется `ndigits > 0`.

  **Форма вызова [`mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1423):**

  ```lm2
  number.bigint\imath\mp_int_default_precision(input_ndigits)
  ```

  <a id="worked-capi_c4a5d88c5d657b33"></a>
  **Пример на LMX · `mp_int_default_precision`**

  Посчитаем вызовы `mp_int_default_precision` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number.bigint\imath\mp_int_default_precision(ndigits)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [imath.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-158)

  Источник: [imath.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-90) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-94) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c4a5d88c5d657b33).

  <a id="reading-method-capi_c4a5d88c5d657b33"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `base` | Основание и показатель степени либо степень извлекаемого корня. |
| `c`, `ret` | Место для результата. |
| `fast` | Выбор ускоренного алгоритма в форме, принимающей этот параметр. |

- [`number.bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L2509)

  вычисляет a = 2**b

  **Форма вызова [`mp_2expt`](../../docs/core_catalog/bindings/number.lm2#L2509):**

  ```lm2
  number.bigint\libtommath\op_2expt(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет a = 2**b

  Простой алгоритм, который обнуляет int, увеличивает его, а затем просто устанавливает один bit по мере необходимости.

  </details>

  **Реализация C:** [bn_mp_2expt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=ru#line-11)

  Источник: [bn_mp_2expt.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=ru#line-6) · [tommath.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-417) · [LMX adapter: number.lm2:2493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_7bf0305c58d102b4).

  <a id="reading-method-capi_7bf0305c58d102b4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

  <a id="scenario-more_science_hundred_bit_integer"></a>
  **Целое число шириной более 64 бит**

  Вычислим 2¹⁰⁰ в целом числе произвольной точности. Преобразуем значение в десятичную строку, выделив достаточно места для 31 цифры и завершающего нуля.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_libtommath.lm2"

  HundredBitInteger:
      return: int
      run:
          value :number.bigint\libtommath\mp_int
          text :[32]char
          standard.assert(number.bigint\init(@value) = base_libtommath.okay())
          standard.assert(number.bigint\op_2expt(@value 100) = base_libtommath.okay())
          standard.assert(number.bigint\to_radix(@value @text[0] 32 0 10) = base_libtommath.okay())
          standard.assert(standard.strcmp(@text[0] "1267650600228229401496703205376") = 0)
          number.bigint\clear(@value)
          standard.puts("2^100 = 1267650600228229401496703205376")
          return: 0
  ```

  Точный результат — 1267650600228229401496703205376. Сверим всю строку и освободим внутренние разряды большого числа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.lm3&lang=ru&ref=main#line-1)

- [`number.bigint\expt_d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e51991dbf753d87d)

  **Форма вызова `mp_expt_d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-244)

  Источник: [tommath.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-560) · [Описание LMX: base_libtommath.lmx:92](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e51991dbf753d87d).

  <a id="reading-method-capi_e51991dbf753d87d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\expt_d_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_faa180432200c00b)

  **Форма вызова `mp_expt_d_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

  Источник: [tommath.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-561) · [Описание LMX: base_libtommath.lmx:93](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-93) · [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_faa180432200c00b).

  <a id="reading-method-capi_faa180432200c00b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L1847)

  с = а**б

  **Форма вызова [`mp_expt_n`](../../docs/core_catalog/bindings/number.lm2#L1847):**

  ```lm2
  number.bigint\libtommath\expt_n(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить c = a**b, используя алгоритм умножения на квадрат

  </details>

  **Реализация C:** [bn_mp_expt_n.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=ru#line-7)

  Источник: [bn_mp_expt_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=ru#line-6) · [tommath.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-557) · [LMX adapter: number.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a780d15b3d001aeb).

  <a id="reading-method-capi_a780d15b3d001aeb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\expt_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e96d4cc438076720)

  **Форма вызова `mp_expt_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-253)

  Источник: [tommath.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-559) · [Описание LMX: base_libtommath.lmx:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e96d4cc438076720).

  <a id="reading-method-capi_e96d4cc438076720"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L214)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L214):**

  ```lm2
  number.bigint\imath\mp_int_expt(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-865)

  Источник: [imath.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-213) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202) · [imath.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-215) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f662a9524940e68c).

  <a id="reading-method-capi_f662a9524940e68c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L882)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`), если `b < 0`.

  **Форма вызова [`mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L882):**

  ```lm2
  number.bigint\imath\mp_int_expt_full(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-913)

  Источник: [imath.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-221) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860) · [imath.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-223) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_c1beb035c3b8a404).

  <a id="reading-method-capi_c1beb035c3b8a404"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L776)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L776):**

  ```lm2
  number.bigint\imath\mp_int_expt_value(input_a input_b input_c)
  ```

  **Реализация C:** [imath.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-889)

  Источник: [imath.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-217) · [LMX adapter: number.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-766) · [imath.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-219) · [LMX adapter: number.lm2:766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-766)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3797a1aa9e1d36b9).

  <a id="reading-method-capi_3797a1aa9e1d36b9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L225)

  Устанавливает для `c` наибольшее integer, не меньшее `b`-го корня из `a`, используя алгоритм поиска корня Ньютона. Он возвращает `MP_UNDEF`, если `a < 0` и `b` четные.

  **Форма вызова [`mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L225):**

  ```lm2
  number.bigint\imath\mp_int_root(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализация method поиска корня Ньютона, основанная на патче, предоставленном Хэлом Финкелем <half@halssoftware.com>, модифицированном М. Дж. Фромбергером.

  </details>

  **Реализация C:** [imath.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1310)

  Источник: [imath.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1306) · [imath.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-304) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d4756115fe9df6f5).

  <a id="reading-method-capi_d4756115fe9df6f5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L1033)

  Устанавливает для `c` наибольшее integer, не меньшее квадратного корня из `a`. Это частный случай `mp_int_root()`.

  **Форма вызова [`mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L1033):**

  ```lm2
  number.bigint\imath\mp_int_sqrt(input_a input_c)
  ```

  <a id="worked-capi_329d8178587c8d73"></a>
  **Пример на LMX · `mp_int_sqrt`**

  Соберём входные данные для `mp_int_sqrt` в одном описании метода.

  ```lm2
  ReadMpIntSqrt:
      a :number.bigint\imath\mp_int
      c :number.bigint\imath\mp_int
      return: number.bigint\imath\mp_result
      run:
          return: number.bigint\imath\mp_int_sqrt(a c)
  ```

  При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986)

  Источник: [imath.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-309) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986) · [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_329d8178587c8d73).

  <a id="reading-method-capi_329d8178587c8d73"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L1800)

  integer логарифм по основанию integer

  **Форма вызова [`mp_log_n`](../../docs/core_catalog/bindings/number.lm2#L1800):**

  ```lm2
  number.bigint\libtommath\log_n(input_a input_base input_c)
  ```

  **Реализация C:** [bn_mp_log_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=ru#line-6)

  Источник: [tommath.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-553) · [LMX adapter: number.lm2:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1790) · [tommath.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-554) · [LMX adapter: number.lm2:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d5b4081c9fd2e24d).

  <a id="reading-method-capi_d5b4081c9fd2e24d"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.bigint\log_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_77d4ecf2485fd4db)

  **Форма вызова `mp_log_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-221)

  Источник: [tommath.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-555) · [Описание LMX: base_libtommath.lmx:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_77d4ecf2485fd4db).

  <a id="reading-method-capi_77d4ecf2485fd4db"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.bigint\n_root`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d91ded948cc87e45)

  **Форма вызова `mp_n_root`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-272)

  Источник: [tommath.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-569) · [Описание LMX: base_libtommath.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d91ded948cc87e45).

  <a id="reading-method-capi_d91ded948cc87e45"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\n_root_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0e5e0c8808e062d)

  **Форма вызова `mp_n_root_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-262)

  Источник: [tommath.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-570) · [Описание LMX: base_libtommath.lmx:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-162) · [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c0e5e0c8808e062d).

  <a id="reading-method-capi_c0e5e0c8808e062d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L684)

  Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

  **Форма вызова [`mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L684):**

  ```lm2
  number.bigint\imath\mp_rat_expt(input_a input_b input_c)
  ```

  **Реализация C:** [imrat.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-340)

  Источник: [imrat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-164) · [LMX adapter: number.lm2:674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-674) · [imrat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-166) · [LMX adapter: number.lm2:674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-674)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f728d6bf0d2ed23).

  <a id="reading-method-capi_6f728d6bf0d2ed23"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L1871)

  находит один из корней b-й степени a, такой что |c|**b <= |a|

  **Форма вызова [`mp_root_n`](../../docs/core_catalog/bindings/number.lm2#L1871):**

  ```lm2
  number.bigint\libtommath\root_n(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает ошибку, если a < 0 и b четное

  найти корень n-й степени из integer

  Результат найден так, что (c)**b <= a и (c+1)**b > a

  Этот алгоритм использует аппроксимацию Ньютона x[i+1] = x[i] - f(x[i])/f'(x[i]), которая находит корень за время log(N), где каждый шаг включает в себя справедливый bit.

  </details>

  **Реализация C:** [bn_mp_root_n.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=ru#line-15)

  Источник: [bn_mp_root_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=ru#line-6) · [tommath.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-563) · [LMX adapter: number.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_30716cd3a5c41069).

  <a id="reading-method-capi_30716cd3a5c41069"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\root_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0b572148d32896ad)

  **Форма вызова `mp_root_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-281)

  Источник: [tommath.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-568) · [Описание LMX: base_libtommath.lmx:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0b572148d32896ad).

  <a id="reading-method-capi_0b572148d32896ad"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L2367)

  специальный алгоритм sqrt

  **Форма вызова [`mp_sqrt`](../../docs/core_catalog/bindings/number.lm2#L2367):**

  ```lm2
  number.bigint\libtommath\sqrt(input_arg input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function менее универсальна, чем mp_n_root, проще и быстрее.

  </details>

  **Реализация C:** [bn_mp_sqrt.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=ru#line-7)

  Источник: [bn_mp_sqrt.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=ru#line-6) · [tommath.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-572) · [LMX adapter: number.lm2:2359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3961f3d228006c26).

  <a id="reading-method-capi_3961f3d228006c26"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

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

- [`number.bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L2932)

  возвращает 1, если a является допустимым модулем DR

  **Форма вызова [`mp_dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L2932):**

  ```lm2
  number.bigint\libtommath\dr_is_modulus(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет, является ли число действительным модулем DR

  </details>

  **Реализация C:** [bn_mp_dr_is_modulus.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=ru#line-7)

  Источник: [bn_mp_dr_is_modulus.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=ru#line-6) · [tommath.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-608) · [LMX adapter: number.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2926)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1fcb3bc6774ec982).

  <a id="reading-method-capi_1fcb3bc6774ec982"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2724)

  уменьшает по модулю n, используя method уменьшенного основания

  **Форма вызова [`mp_dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2724):**

  ```lm2
  number.bigint\libtommath\dr_reduce(input_x input_n input_k)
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

  Источник: [bn_mp_dr_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=ru#line-6) · [tommath.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-614) · [LMX adapter: number.lm2:2714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2714)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9978f7ce57f85710).

  <a id="reading-method-capi_9978f7ce57f85710"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2275)

  устанавливает значение "d", необходимое для mp_dr_reduce

  **Форма вызова [`mp_dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2275):**

  ```lm2
  number.bigint\libtommath\dr_setup(input_a input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет значение настройки

  </details>

  **Реализация C:** [bn_mp_dr_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=ru#line-7)

  Источник: [bn_mp_dr_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=ru#line-6) · [tommath.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-611) · [LMX adapter: number.lm2:2267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_9ad190ad064b1d0c).

  <a id="reading-method-capi_9ad190ad064b1d0c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L2005)

  Y = G**X (мод. P)

  **Форма вызова [`mp_exptmod`](../../docs/core_catalog/bindings/number.lm2#L2005):**

  ```lm2
  number.bigint\libtommath\exptmod(input_G input_X input_P input_Y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это function оболочки, которая вызывает либо нормальную function, либо function Montgomery exptmod.  Первоначально вызов кода Монтгомери был встроен в обычную function, но это тратило много места в stack впустую (поскольку 99% времени вызова кода Монтгомери)

  </details>

  **Реализация C:** [bn_mp_exptmod.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=ru#line-11)

  Источник: [bn_mp_exptmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=ru#line-6) · [tommath.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-635) · [LMX adapter: number.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5d958ebb15a49453).

  <a id="reading-method-capi_5d958ebb15a49453"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2211)

  выдает такое значение, что U1*a + U2*b = U3

  **Форма вызова [`mp_exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2211):**

  ```lm2
  number.bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расширенный евклидов алгоритм (a, b) дает a*u1 + b*u2 = u3

  </details>

  **Реализация C:** [bn_mp_exteuclid.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=ru#line-9)

  Источник: [bn_mp_exteuclid.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=ru#line-6) · [tommath.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-547) · [LMX adapter: number.lm2:2200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cf3d22fd7e46915b).

  <a id="reading-method-capi_cf3d22fd7e46915b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L2103)

  в = (а, б)

  **Форма вызова [`mp_gcd`](../../docs/core_catalog/bindings/number.lm2#L2103):**

  ```lm2
  number.bigint\libtommath\gcd(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Наибольший общий делитель с использованием двоичного method.

  </details>

  **Реализация C:** [bn_mp_gcd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=ru#line-7)

  Источник: [bn_mp_gcd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=ru#line-6) · [tommath.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-544) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_957948db98088987).

  <a id="reading-method-capi_957948db98088987"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L111)

  Сообщает, делится ли `a` на `v`.

  **Форма вызова [`mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L111):**

  ```lm2
  number.bigint\imath\mp_int_divisible_value(input_a input_v)
  ```

  <a id="worked-capi_931e35ff38e82c55"></a>
  **Пример на LMX · `mp_int_divisible_value`**

  Сохраним ответ `mp_int_divisible_value` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool number.bigint\imath\mp_int_divisible_value(a v)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [imath.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1291)

  Источник: [imath.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-248) · [LMX adapter: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102) · [imath.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-249) · [LMX adapter: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_931e35ff38e82c55).

  <a id="reading-method-capi_931e35ff38e82c55"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L946)

  Устанавливает для `c` наибольший общий делитель `a` и `b`, а для `x` и `y` — значения, удовлетворяющие тождеству Безу `gcd(a, b) = ax + by`.

  **Форма вызова [`mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L946):**

  ```lm2
  number.bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

  Это снова двоичный алгоритм GCD, но на этот раз мы отслеживаем элементарные матричные операции по ходу дела, поэтому мы можем получить значения x и y, удовлетворяющие c = ax + by.

  </details>

  **Реализация C:** [imath.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1175)

  Источник: [imath.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1171) · [imath.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-291) · [LMX adapter: number.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-930)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_0cd46d6c9fb571c6).

  <a id="reading-method-capi_0cd46d6c9fb571c6"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L964)

  Устанавливает для `c` значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L964):**

  ```lm2
  number.bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
  ```

  **Реализация C:** [imath.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1001)

  Источник: [imath.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-255) · [LMX adapter: number.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-950) · [imath.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-257) · [LMX adapter: number.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-950)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_e364ac30c62b8c42).

  <a id="reading-method-capi_e364ac30c62b8c42"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L761)

  Устанавливает для `c` значение `value`, возведенное в степень `b` по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L761):**

  ```lm2
  number.bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
  ```

  **Реализация C:** [imath.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1039)

  Источник: [imath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-263) · [LMX adapter: number.lm2:747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-747) · [imath.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-265) · [LMX adapter: number.lm2:747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-747)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b2ba632e27016e7a).

  <a id="reading-method-capi_b2ba632e27016e7a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L265)

  Устанавливает для `c` значение `a`, возведенное в степень `value` по модулю `m`. Он возвращает `MP_RANGE`, если `value < 0`, или `MP_UNDEF`, если `m == 0`.

  **Форма вызова [`mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L265):**

  ```lm2
  number.bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
  ```

  **Реализация C:** [imath.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1030)

  Источник: [imath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-259) · [LMX adapter: number.lm2:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-250) · [imath.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-261) · [LMX adapter: number.lm2:250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-250)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1310bc4b8815a33e).

  <a id="reading-method-capi_1310bc4b8815a33e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L833)

  Устанавливает `c` в значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`, с учетом заранее вычисленной константы приведения `mu`, определенной для алгоритма модульного приведения Барретта.

  **Форма вызова [`mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L833):**

  ```lm2
  number.bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

  </details>

  **Реализация C:** [imath.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1048)

  Источник: [imath.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-267) · [LMX adapter: number.lm2:817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-817) · [imath.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-272) · [LMX adapter: number.lm2:817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-817)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_fea09f096e2b1d49).

  <a id="reading-method-capi_fea09f096e2b1d49"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L893)

  Устанавливает `c` как наибольший общий делитель `a` и `b`.

  **Форма вызова [`mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L893):**

  ```lm2
  number.bigint\imath\mp_int_gcd(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

  Бинарный алгоритм GCD Йозефа Штейна, 1961

  </details>

  **Реализация C:** [imath.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1114)

  Источник: [imath.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1113) · [imath.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-285) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f23ac49ce2bca728).

  <a id="reading-method-capi_f23ac49ce2bca728"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1061)

  Устанавливает `c` в мультипликативное значение, обратное `a` по модулю `m`, если он существует. Вычисляется наименьший неотрицательный представитель class конгруэнтности.

  **Форма вызова [`mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1061):**

  ```lm2
  number.bigint\imath\mp_int_invmod(input_a input_m input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если инверсия не существует, или `MP_RANGE`, если `a == 0` or `m <= 0`.

  </details>

  **Реализация C:** [imath.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1082)

  Источник: [imath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-278) · [LMX adapter: number.lm2:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1049) · [imath.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-283) · [LMX adapter: number.lm2:1049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1049)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_bfef9b59978f030f).

  <a id="reading-method-capi_bfef9b59978f030f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L904)

  Устанавливает `c` как наименьшее общее кратное `a` и `b`.

  **Форма вызова [`mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L904):**

  ```lm2
  number.bigint\imath\mp_int_lcm(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он возвращает `MP_UNDEF`, если LCM не определен, например, если `a` и `b` оба равны нулю.

  </details>

  **Реализация C:** [imath.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1272)

  Источник: [imath.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-298) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860) · [imath.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-302) · [LMX adapter: number.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-860)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_24fc9dc031de6058).

  <a id="reading-method-capi_24fc9dc031de6058"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1087)

  Устанавливает `c` в константу уменьшения Барретта по модулю `m`. Требуется, чтобы `c` и `m` указывали на разные местоположения.

  **Форма вызова [`mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1087):**

  ```lm2
  number.bigint\imath\mp_int_redux_const(input_m input_c)
  ```

  **Реализация C:** [imath.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1076)

  Источник: [imath.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-274) · [LMX adapter: number.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1077) · [imath.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-276) · [LMX adapter: number.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1077)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9bfc475f99818b9b).

  <a id="reading-method-capi_9bfc475f99818b9b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\invmod`](../../docs/core_catalog/bindings/number.lm2#L2111)

  c = 1/a (мод b)

  **Форма вызова [`mp_invmod`](../../docs/core_catalog/bindings/number.lm2#L2111):**

  ```lm2
  number.bigint\libtommath\invmod(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  hac 14.61, стр. 608

  </details>

  **Реализация C:** [bn_mp_invmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=ru#line-7)

  Источник: [bn_mp_invmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=ru#line-6) · [tommath.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-541) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2c63e5d25bbf9a8d).

  <a id="reading-method-capi_2c63e5d25bbf9a8d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\jacobi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07e0ef36e514c2ef)

  вычисляет Якоби c = (a | n) (или Лежандра, если b простое число)

  **Форма вызова `mp_jacobi`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-16)

  Источник: [tommath.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-581) · [Описание LMX: base_libtommath.lmx:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-143) · [tommath.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-582) · [Описание LMX: base_libtommath.lmx:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_07e0ef36e514c2ef).

  <a id="reading-method-capi_07e0ef36e514c2ef"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\kronecker`](../../docs/core_catalog/bindings/number.lm2#L2051)

  вычисляет символ Кронекера c = (a | p) (как jacobi(), но с {a,p} в Z

  **Форма вызова [`mp_kronecker`](../../docs/core_catalog/bindings/number.lm2#L2051):**

  ```lm2
  number.bigint\libtommath\kronecker(input_a input_p input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Символ Кронекера (a|p) Простая реализация алгоритма 1.4.10  в Анри Коэне: "A Course in Computational Algebraic Number Theory"

  {cohen2013course, title={Курс вычислительной алгебраической теории чисел}, автор={Коэн, Анри}, том={138}, год={2013}, издатель={Springer Science \& Business Media} }

  </details>

  **Реализация C:** [bn_mp_kronecker.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=ru#line-20)

  Источник: [bn_mp_kronecker.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=ru#line-7) · [tommath.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-584) · [LMX adapter: number.lm2:2042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fad1032de6d70a03).

  <a id="reading-method-capi_fad1032de6d70a03"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\lcm`](../../docs/core_catalog/bindings/number.lm2#L2119)

  c = [a, b] или (a*b)/(a, b)

  **Форма вызова [`mp_lcm`](../../docs/core_catalog/bindings/number.lm2#L2119):**

  ```lm2
  number.bigint\libtommath\lcm(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет наименьшее общее кратное как |a*b|/(a, b)

  </details>

  **Реализация C:** [bn_mp_lcm.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=ru#line-7)

  Источник: [bn_mp_lcm.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=ru#line-6) · [tommath.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-550) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_fb359c2124716241).

  <a id="reading-method-capi_fb359c2124716241"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2674)

  вычисляет a = B**n mod b без деления и умножения, что полезно для нормализации чисел в системе Монтгомери.

  **Форма вызова [`mp_montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2674):**

  ```lm2
  number.bigint\libtommath\montgomery_calc_normalization(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвигается с вычитанием, когда результат больше b.

  method немного модифицирован для безусловного сдвига B чуть ниже ведущего bit b.  Это экономит много прецизионного переключения передач.

  </details>

  **Реализация C:** [bn_mp_montgomery_calc_normalization.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=ru#line-12)

  Источник: [bn_mp_montgomery_calc_normalization.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=ru#line-6) · [tommath.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-600) · [LMX adapter: number.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_266cc35cff4714bc).

  <a id="reading-method-capi_266cc35cff4714bc"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2710)

  вычисляет x/R == x (mod N) с помощью сокращения Монтгомери

  **Форма вызова [`mp_montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2710):**

  ```lm2
  number.bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет xR**-1 == x (модуль N) с помощью сокращения Монтгомери

  </details>

  **Реализация C:** [bn_mp_montgomery_reduce.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=ru#line-7)

  Источник: [bn_mp_montgomery_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=ru#line-6) · [tommath.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-605) · [LMX adapter: number.lm2:2700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b5f6805170af69c2).

  <a id="reading-method-capi_b5f6805170af69c2"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2288)

  настраивает редукцию Монтгомери

  **Форма вызова [`mp_montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2288):**

  ```lm2
  number.bigint\libtommath\montgomery_setup(input_n input_rho)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  настраивает функцию сокращения Монтгомери

  </details>

  **Реализация C:** [bn_mp_montgomery_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=ru#line-7)

  Источник: [bn_mp_montgomery_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=ru#line-6) · [tommath.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-597) · [LMX adapter: number.lm2:2279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_049ed31fad62616e).

  <a id="reading-method-capi_049ed31fad62616e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L2065)

  выполняет один тест Ферма "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L2065):**

  ```lm2
  number.bigint\libtommath\prime_fermat(input_a input_b input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняет один тест Ферма.

  Если бы "a" было простым, то b**a == b (mod a), поскольку порядок мультипликативной подгруппы был бы phi(a) = a-1.  Это означает, что это будет то же самое, что b**(a mod (a-1)) == b**1 == b (mod a).

  Устанавливает результат в 1, если сравнение выполнено, или в ноль в противном случае.

  </details>

  **Реализация C:** [bn_mp_prime_fermat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=ru#line-14)

  Источник: [bn_mp_prime_fermat.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=ru#line-6) · [tommath.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-654) · [LMX adapter: number.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2056)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c0a71bb2daac7a72).

  <a id="reading-method-capi_c0a71bb2daac7a72"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2225)

  выполняет один тест Фробениуса "a", как описано Полом Андервудом. Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2225):**

  ```lm2
  number.bigint\libtommath\prime_frobenius_underwood(input_N input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уровень положительного решения (2^16)-1 = (a+4)*(2*a+5)
  TODO: Оба значения меньше N^(1/4),  пришлось бы использовать вместо a bigint, но любые числа, превышающие примерно 120, уже настолько редки, что их можно игнорировать и все еще получают достаточно псевдопростых чисел.
  Но это по-прежнему ограничение набора доступных псевдопростых чисел, что делает эту реализацию менее безопасной при автономном использовании.

  </details>

  **Реализация C:** [bn_mp_prime_frobenius_underwood.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=ru#line-26)

  Источник: [bn_mp_prime_frobenius_underwood.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=ru#line-13) · [tommath.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-674) · [LMX adapter: number.lm2:2216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_78856e9a69c32405).

  <a id="reading-method-capi_78856e9a69c32405"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_is_divisible`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3643562065c28013)

  result=1, если a делится на одно из первых простых чисел PRIME_SIZE

  **Форма вызова `mp_prime_is_divisible`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-215)

  Источник: [tommath.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-651) · [Описание LMX: base_libtommath.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-169) · [tommath.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-652) · [Описание LMX: base_libtommath.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3643562065c28013).

  <a id="reading-method-capi_3643562065c28013"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1831)

  выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3.

  **Форма вызова [`mp_prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1831):**

  ```lm2
  number.bigint\libtommath\prime_is_prime(input_a input_t input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3. Также выполняет начальное сито пробного деления. Определяет, является ли "a" простым числом с вероятностью ошибки не более (1/4)**t). Во время компиляции доступны как сильный тест Лукаса-Селфриджа для завершения теста BPSW, так и отдельный тест Фробениуса. При t<0 выполняется детерминированный тест для простых чисел до 318665857834031151167461. С t<13 (abs(t)-13) дополнительные тесты с последовательными маленькими простыми числами выполняются, начиная с 43. Соответствует ли Fips 186.4, если вызывается с t, вычисленным mp_prime_rabin_miller_trials();

  Устанавливает результат в 1, если вероятно простое число, 0 в противном случае.

  </details>

  **Реализация C:** [bn_mp_prime_is_prime.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=ru#line-17)

  Источник: [tommath.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-679) · [LMX adapter: number.lm2:1819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1819) · [tommath.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-693) · [LMX adapter: number.lm2:1819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_641289b3554a64c4).

  <a id="reading-method-capi_641289b3554a64c4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2073)

  выполняет один тест Миллера-Рабина "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2073):**

  ```lm2
  number.bigint\libtommath\prime_miller_rabin(input_a input_b input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Тест Миллера-Рабина от "a" до основания "b", как описано в HAC, стр. 139 Алгоритм 4.24

  Устанавливает результат 0, если он определенно составной, или 1, если он, вероятно, простой.
  В случайном порядке вероятность ошибки не превышает 1/4 , а зачастую и намного ниже.

  </details>

  **Реализация C:** [bn_mp_prime_miller_rabin.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=ru#line-13)

  Источник: [bn_mp_prime_miller_rabin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=ru#line-6) · [tommath.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-659) · [LMX adapter: number.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2056)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_016e56216d0bc901).

  <a id="reading-method-capi_016e56216d0bc901"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2578)

  находит следующее простое число после числа "a", используя "t" испытания Миллера-Рабина.

  **Форма вызова [`mp_prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2578):**

  ```lm2
  number.bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bbs_style = 1  означает, что штрих должен соответствовать модулю 3 4.

  </details>

  **Реализация C:** [bn_mp_prime_next_prime.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=ru#line-11)

  Источник: [bn_mp_prime_next_prime.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=ru#line-6) · [tommath.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-695) · [LMX adapter: number.lm2:2569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_1b4d6b38da939111).

  <a id="reading-method-capi_1b4d6b38da939111"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1746)

  Это дает [для заданного размера bit] необходимое количество попыток, при котором Миллер-Рабин дает вероятность отказа ниже, чем 2^-96.

  **Пример LMX:**

  ```lm2
  number.bigint\libtommath\prime_rabin_miller_trials(2048)
  ```

  Ожидаемый результат — `6`.

  **Форма вызова [`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1746):**

  ```lm2
  number.bigint\libtommath\prime_rabin_miller_trials(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  возвращает количество попыток RM, необходимых для заданного размера bit.

  </details>

  **Реализация C:** [bn_mp_prime_rabin_miller_trials.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=ru#line-32)

  Источник: [bn_mp_prime_rabin_miller_trials.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=ru#line-31) · [tommath.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-664) · [LMX adapter: number.lm2:1739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b86a2b9115a978ef).

  <a id="reading-method-capi_b86a2b9115a978ef"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2592)

  **Форма вызова [`mp_prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2592):**

  ```lm2
  number.bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
  ```

  **Реализация C:** [bn_mp_prime_rand.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=ru#line-139)

  Источник: [tommath.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-728) · [LMX adapter: number.lm2:2583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0946b56af6bba175).

  <a id="reading-method-capi_0946b56af6bba175"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_random_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0363f1f66d54e477)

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

  <a id="reading-method-capi_0363f1f66d54e477"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2237)

  выполняет один сильный тест Лукаса-Селфриджа "a". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

  **Форма вызова [`mp_prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2237):**

  ```lm2
  number.bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
  ```

  **Реализация C:** [bn_mp_prime_strong_lucas_selfridge.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=ru#line-57)

  Источник: [tommath.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-669) · [LMX adapter: number.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2229) · [tommath.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-672) · [LMX adapter: number.lm2:2229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_97f5ed29ae1080d9).

  <a id="reading-method-capi_97f5ed29ae1080d9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce`](../../docs/core_catalog/bindings/number.lm2#L2751)

  Сокращение Барретта: вычисляет a (mod b) с заранее вычисленным значением c.

  **Форма вызова [`mp_reduce`](../../docs/core_catalog/bindings/number.lm2#L2751):**

  ```lm2
  number.bigint\libtommath\reduce(input_x input_m input_mu)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагается, что 0 < x <= m*m, обратите внимание, что если 0 > x > -(m*m), то вы можете просто вычислить сокращение как -1 * mp_reduce(mp_abs(x)) [псевдокод].

  уменьшает x по модулю m, предполагает 0 < x < m**2, mu предварительно вычисляется с помощью mp_reduce_setup.
  Из HAC стр. 604 Алгоритм 14.42

  </details>

  **Реализация C:** [bn_mp_reduce.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=ru#line-10)

  Источник: [bn_mp_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=ru#line-6) · [tommath.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-590) · [LMX adapter: number.lm2:2742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5e685ac402914bfd).

  <a id="reading-method-capi_5e685ac402914bfd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2696)

  уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

  **Форма вызова [`mp_reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2696):**

  ```lm2
  number.bigint\libtommath\reduce_2k(input_a input_n input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уменьшает по модулю n, где n имеет вид 2**p - d

  </details>

  **Реализация C:** [bn_mp_reduce_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=ru#line-6) · [tommath.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-623) · [LMX adapter: number.lm2:2686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2686)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d8f07865e7540aba).

  <a id="reading-method-capi_d8f07865e7540aba"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2738)

  уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

  **Форма вызова [`mp_reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2738):**

  ```lm2
  number.bigint\libtommath\reduce_2k_l(input_a input_n input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уменьшает по модулю n, где n имеет вид 2**p - d. Это отличается от reduce_2k, поскольку "d" может быть больше одной цифры.

  </details>

  **Реализация C:** [bn_mp_reduce_2k_l.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=ru#line-10)

  Источник: [bn_mp_reduce_2k_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=ru#line-6) · [tommath.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-632) · [LMX adapter: number.lm2:2729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_a7c481b0834a2316).

  <a id="reading-method-capi_a7c481b0834a2316"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2263)

  определяет значение k для уменьшения на 2k

  **Форма вызова [`mp_reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2263):**

  ```lm2
  number.bigint\libtommath\reduce_2k_setup(input_a input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет значение настройки

  </details>

  **Реализация C:** [bn_mp_reduce_2k_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=ru#line-6) · [tommath.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-620) · [LMX adapter: number.lm2:2254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_6feb6fffda545ecc).

  <a id="reading-method-capi_6feb6fffda545ecc"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2355)

  определяет значение k для уменьшения на 2k

  **Форма вызова [`mp_reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2355):**

  ```lm2
  number.bigint\libtommath\reduce_2k_setup_l(input_a input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет значение настройки

  </details>

  **Реализация C:** [bn_mp_reduce_2k_setup_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_2k_setup_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=ru#line-6) · [tommath.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-629) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_2870094ed61a8b14).

  <a id="reading-method-capi_2870094ed61a8b14"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L2949)

  возвращает true, если a можно уменьшить с помощью mp_reduce_2k

  **Форма вызова [`mp_reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L2949):**

  ```lm2
  number.bigint\libtommath\reduce_is_2k(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет, можно ли использовать mp_reduce_2k

  </details>

  **Реализация C:** [bn_mp_reduce_is_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_is_2k.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=ru#line-6) · [tommath.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-617) · [LMX adapter: number.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2926)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f6114f046903487d).

  <a id="reading-method-capi_f6114f046903487d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2955)

  возвращает true, если a можно уменьшить с помощью mp_reduce_2k_l

  **Форма вызова [`mp_reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2955):**

  ```lm2
  number.bigint\libtommath\reduce_is_2k_l(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определяет, можно ли использовать reduce_2k_l

  </details>

  **Реализация C:** [bn_mp_reduce_is_2k_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=ru#line-7)

  Источник: [bn_mp_reduce_is_2k_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=ru#line-6) · [tommath.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-626) · [LMX adapter: number.lm2:2926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2926)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ddf698368aa81c27).

  <a id="reading-method-capi_ddf698368aa81c27"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2681)

  используется для настройки уменьшения Барретта для данного модуля b

  **Форма вызова [`mp_reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2681):**

  ```lm2
  number.bigint\libtommath\reduce_setup(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предварительно рассчитать значение, необходимое для уменьшения Барретта. Для данного модуля "b" рассчитывается значение, необходимое в "a".

  </details>

  **Реализация C:** [bn_mp_reduce_setup.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=ru#line-9)

  Источник: [bn_mp_reduce_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=ru#line-6) · [tommath.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-587) · [LMX adapter: number.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cb1c0ff43043e897).

  <a id="reading-method-capi_cb1c0ff43043e897"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2151)

  с = а * а (мод b)

  **Форма вызова [`mp_sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2151):**

  ```lm2
  number.bigint\libtommath\sqrmod(input_a input_b input_c)
  ```

  **Реализация C:** [bn_mp_sqrmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=ru#line-7)

  Источник: [bn_mp_sqrmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=ru#line-6) · [tommath.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-538) · [LMX adapter: number.lm2:2078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_0f563d79693cd2c7).

  <a id="reading-method-capi_0f563d79693cd2c7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2180)

  специальный sqrt (мод прайм)

  **Форма вызова [`mp_sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2180):**

  ```lm2
  number.bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм Тонелли-Шанкса https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
  https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

  </details>

  **Реализация C:** [bn_mp_sqrtmod_prime.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=ru#line-12)

  Источник: [bn_mp_sqrtmod_prime.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=ru#line-6) · [tommath.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-575) · [LMX adapter: number.lm2:2171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_20dde80af74fdca1).

  <a id="reading-method-capi_20dde80af74fdca1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="example-capi_b86a2b9115a978ef"></a>
#### Пример на LMX · `mp_prime_rabin_miller_trials`

Планируем проверку простоты числа длиной 2048 бит. Узнаем, сколько раундов теста Миллера — Рабина рекомендует LibTomMath для такого размера.

```lm2
PrimalityRounds:
    return: int
    run:
        bitCount :int 2048
        return: number.bigint\libtommath\prime_rabin_miller_trials(bitCount)
```

Результат 6 задаёт число раундов. Само число на простоту проверяет отдельная операция.

[`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b86a2b9115a978ef) · [Исходные данные](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L58)

**Практические примеры**

- [Целое число шириной более 64 бит](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#scenario-more_science_hundred_bit_integer)

<a id="family-rational-3"></a>
### Рациональные числа

**Аргументы:** `r` — Рациональное число, сокращаемое на месте до канонической формы.

- [`number.bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1357)

  Сокращает `r` на месте до наименьших значений и канонической формы.

  **Форма вызова [`mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1357):**

  ```lm2
  number.bigint\imath\mp_rat_reduce(input_r)
  ```

  <a id="worked-capi_6729cd18774009a5"></a>
  **Пример на LMX · `mp_rat_reduce`**

  Соберём входные данные для `mp_rat_reduce` в одном описании метода.

  ```lm2
  ReadMpRatReduce:
      r :number.bigint\imath\mp_rat
      return: number.bigint\imath\mp_result
      run:
          return: number.bigint\imath\mp_rat_reduce(r)
  ```

  При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ноль представлен как 0/1, one как 1/1, , а знаки корректируются таким образом, чтобы знак значения переносился в числитель.

  </details>

  **Реализация C:** [imrat.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-74)

  Источник: [imrat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-65) · [LMX adapter: number.lm2:1345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1345) · [imrat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-69) · [LMX adapter: number.lm2:1345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1345)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6729cd18774009a5).

  <a id="reading-method-capi_6729cd18774009a5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-random"></a>
## Случайные числа и распределения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `digits` | Назначение для случайного целого и число машинных цифр результата. |
| `r`, `source` | Объект/функция источника случайных данных, выбираемые конкретной формой. |

- [`number.bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L2470)

  создает псевдослучайный mp_int заданного размера

  **Форма вызова [`mp_rand`](../../docs/core_catalog/bindings/number.lm2#L2470):**

  ```lm2
  number.bigint\libtommath\rand(input_a input_digits)
  ```

  **Реализация C:** [bn_mp_rand.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-13)

  Источник: [tommath.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-425) · [LMX adapter: number.lm2:2462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2462) · [tommath.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-426) · [LMX adapter: number.lm2:2462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3214e93c519f4119).

  <a id="reading-method-capi_3214e93c519f4119"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\rand_digit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5b82b6295ee2ce15)

  создает псевдослучайный маленький int заданного размера

  **Форма вызова `mp_rand_digit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-34)

  Источник: [tommath.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-427) · [Описание LMX: base_libtommath.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-180) · [tommath.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-428) · [Описание LMX: base_libtommath.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_5b82b6295ee2ce15).

  <a id="reading-method-capi_5b82b6295ee2ce15"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L2865)

  использовать собственный источник случайных данных вместо источника, предоставленного платформой

  **Форма вызова [`mp_rand_source`](../../docs/core_catalog/bindings/number.lm2#L2865):**

  ```lm2
  number.bigint\libtommath\rand_source(input_source)
  ```

  <a id="worked-capi_12ca1caf1f2a83a0"></a>
  **Пример на LMX · `mp_rand_source`**

  Посчитаем вызовы `rand_source` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number.bigint\libtommath\rand_source(source)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [bn_mp_rand.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-8)

  Источник: [tommath.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-429) · [LMX adapter: number.lm2:2859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2859) · [tommath.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-430) · [LMX adapter: number.lm2:2859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_12ca1caf1f2a83a0).

  <a id="reading-method-capi_12ca1caf1f2a83a0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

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

- [`number.bigint\MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L797)

  **Форма вызова [`MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L797):**

  ```lm2
  number.bigint\imath\MP_ALLOC(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [LMX adapter: number.lm2:791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-791)

  Источник: [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [LMX adapter: number.lm2:791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-791) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [LMX adapter: number.lm2:791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-791)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_ceb94e7caef29233).

  <a id="reading-method-capi_ceb94e7caef29233"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L813)

  **Форма вызова [`MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L813):**

  ```lm2
  number.bigint\imath\MP_DIGITS(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [LMX adapter: number.lm2:807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-807)

  Источник: [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [LMX adapter: number.lm2:807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-807) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [LMX adapter: number.lm2:807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-807)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_cf43fab1583f7689).

  <a id="reading-method-capi_cf43fab1583f7689"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\MP_USED`](../../docs/core_catalog/bindings/number.lm2#L803)

  **Форма вызова [`MP_USED`](../../docs/core_catalog/bindings/number.lm2#L803):**

  ```lm2
  number.bigint\imath\MP_USED(input_Z)
  ```

  **Реализация в заголовке:** [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [LMX adapter: number.lm2:791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-791)

  Источник: [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [LMX adapter: number.lm2:791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-791) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [LMX adapter: number.lm2:791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-791)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_8259ec6d432ff155).

  <a id="reading-method-capi_8259ec6d432ff155"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\clear`](../../docs/core_catalog/bindings/number.lm2#L3061)

  освободить бигнум

  **Форма вызова [`mp_clear`](../../docs/core_catalog/bindings/number.lm2#L3061):**

  ```lm2
  number.bigint\libtommath\clear(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  очистить один (освобождает)

  </details>

  **Реализация C:** [bn_mp_clear.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=ru#line-7)

  Источник: [bn_mp_clear.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=ru#line-6) · [tommath.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-270) · [LMX adapter: number.lm2:3050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b2d0947fc601d6d9).

  <a id="reading-method-capi_b2d0947fc601d6d9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\clear_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b740e224d8a03aea)

  очистить серию argument, оканчивающуюся нулем

  **Форма вызова `mp_clear_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bn_mp_clear_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=ru#line-8)

  Источник: [tommath.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-276) · [Описание LMX: base_libtommath.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-72) · [tommath.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-277) · [Описание LMX: base_libtommath.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_b740e224d8a03aea).

  <a id="reading-method-capi_b740e224d8a03aea"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\copy`](../../docs/core_catalog/bindings/number.lm2#L2315)

  копия, б = а

  **Форма вызова [`mp_copy`](../../docs/core_catalog/bindings/number.lm2#L2315):**

  ```lm2
  number.bigint\libtommath\copy(input_a input_b)
  ```

  **Реализация C:** [bn_mp_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=ru#line-7)

  Источник: [bn_mp_copy.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=ru#line-6) · [tommath.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-363) · [LMX adapter: number.lm2:2293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f505c364daa01929).

  <a id="reading-method-capi_f505c364daa01929"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\exch`](../../docs/core_catalog/bindings/number.lm2#L3077)

  поменять два целых числа

  **Форма вызова [`mp_exch`](../../docs/core_catalog/bindings/number.lm2#L3077):**

  ```lm2
  number.bigint\libtommath\exch(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поменяйте местами элементы двух целых чисел, в тех случаях, когда вы не можете просто поменять местами pointer mp_int.

  </details>

  **Реализация C:** [bn_mp_exch.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=ru#line-9)

  Источник: [bn_mp_exch.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=ru#line-6) · [tommath.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-279) · [LMX adapter: number.lm2:3071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3071)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_91fa7c0c1f9a25a4).

  <a id="reading-method-capi_91fa7c0c1f9a25a4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\grow`](../../docs/core_catalog/bindings/number.lm2#L2482)

  вырастить int до заданного размера

  **Форма вызова [`mp_grow`](../../docs/core_catalog/bindings/number.lm2#L2482):**

  ```lm2
  number.bigint\libtommath\grow(input_a input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  расти по мере необходимости

  </details>

  **Реализация C:** [bn_mp_grow.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=ru#line-7)

  Источник: [bn_mp_grow.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=ru#line-6) · [tommath.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-285) · [LMX adapter: number.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_07adb676375e08b3).

  <a id="reading-method-capi_07adb676375e08b3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init`](../../docs/core_catalog/bindings/number.lm2#L3040)

  инициализировать большое число

  **Форма вызова [`mp_init`](../../docs/core_catalog/bindings/number.lm2#L3040):**

  ```lm2
  number.bigint\libtommath\init(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать новый mp_int

  </details>

  **Реализация C:** [bn_mp_init.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=ru#line-7)

  Источник: [bn_mp_init.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=ru#line-6) · [tommath.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-267) · [LMX adapter: number.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_cb2a6d9bbfc3fddf).

  <a id="reading-method-capi_cb2a6d9bbfc3fddf"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_copy`](../../docs/core_catalog/bindings/number.lm2#L2666)

  инициализации и копии, a = b

  **Форма вызова [`mp_init_copy`](../../docs/core_catalog/bindings/number.lm2#L2666):**

  ```lm2
  number.bigint\libtommath\init_copy(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создает "a", а затем копирует в него b

  </details>

  **Реализация C:** [bn_mp_init_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=ru#line-7)

  Источник: [bn_mp_init_copy.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=ru#line-6) · [tommath.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-366) · [LMX adapter: number.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_53d36f2f4c60e9fb).

  <a id="reading-method-capi_53d36f2f4c60e9fb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_i32`](../../docs/core_catalog/bindings/number.lm2#L2532)

  **Форма вызова [`mp_init_i32`](../../docs/core_catalog/bindings/number.lm2#L2532):**

  ```lm2
  number.bigint\libtommath\init_i32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [LMX adapter: number.lm2:2525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2525)

  Источник: [tommath.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-307) · [LMX adapter: number.lm2:2525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_8a5a7cf8d76bf5f0).

  <a id="reading-method-capi_8a5a7cf8d76bf5f0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_i64`](../../docs/core_catalog/bindings/number.lm2#L2554)

  **Форма вызова [`mp_init_i64`](../../docs/core_catalog/bindings/number.lm2#L2554):**

  ```lm2
  number.bigint\libtommath\init_i64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [LMX adapter: number.lm2:2547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2547)

  Источник: [tommath.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-317) · [LMX adapter: number.lm2:2547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_91a9cbdd4e4e1854).

  <a id="reading-method-capi_91a9cbdd4e4e1854"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_l`](../../docs/core_catalog/bindings/number.lm2#L2619)

  **Форма вызова [`mp_init_l`](../../docs/core_catalog/bindings/number.lm2#L2619):**

  ```lm2
  number.bigint\libtommath\init_l(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [LMX adapter: number.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2612)

  Источник: [tommath.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-333) · [LMX adapter: number.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dc50ad3b4609725e).

  <a id="reading-method-capi_dc50ad3b4609725e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_599af3be7720a827)

  **Форма вызова `mp_init_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-203) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Описание LMX: base_libtommath.lmx:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-128)

  Источник: [tommath.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-343) · [Описание LMX: base_libtommath.lmx:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_599af3be7720a827).

  <a id="reading-method-capi_599af3be7720a827"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d55bf0188cd67d83)

  инициализировать серию argument, завершающуюся нулем

  **Форма вызова `mp_init_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bn_mp_init_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=ru#line-8)

  Источник: [tommath.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-273) · [Описание LMX: base_libtommath.lmx:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-129) · [tommath.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-274) · [Описание LMX: base_libtommath.lmx:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_d55bf0188cd67d83).

  <a id="reading-method-capi_d55bf0188cd67d83"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_set`](../../docs/core_catalog/bindings/number.lm2#L2642)

  инициализировать и установить цифру

  **Форма вызова [`mp_init_set`](../../docs/core_catalog/bindings/number.lm2#L2642):**

  ```lm2
  number.bigint\libtommath\init_set(input_a input_b)
  ```

  **Реализация C:** [bn_mp_init_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=ru#line-7)

  Источник: [bn_mp_init_set.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=ru#line-6) · [tommath.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-352) · [LMX adapter: number.lm2:2634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2634)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_3db1938bde4a60f0).

  <a id="reading-method-capi_3db1938bde4a60f0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_31a7332a96b2a366)

  **Форма вызова `mp_init_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-152)

  Источник: [tommath.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-361) · [Описание LMX: base_libtommath.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_31a7332a96b2a366).

  <a id="reading-method-capi_31a7332a96b2a366"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_size`](../../docs/core_catalog/bindings/number.lm2#L2489)

  инициализировать заданное количество цифр

  **Форма вызова [`mp_init_size`](../../docs/core_catalog/bindings/number.lm2#L2489):**

  ```lm2
  number.bigint\libtommath\init_size(input_a input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализировать mp_init для заданного размера

  </details>

  **Реализация C:** [bn_mp_init_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=ru#line-7)

  Источник: [bn_mp_init_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=ru#line-6) · [tommath.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-288) · [LMX adapter: number.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_e5ca473c67c58de4).

  <a id="reading-method-capi_e5ca473c67c58de4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_u32`](../../docs/core_catalog/bindings/number.lm2#L2786)

  **Форма вызова [`mp_init_u32`](../../docs/core_catalog/bindings/number.lm2#L2786):**

  ```lm2
  number.bigint\libtommath\init_u32(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [LMX adapter: number.lm2:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2779)

  Источник: [tommath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-312) · [LMX adapter: number.lm2:2779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f47b19ba33c66943).

  <a id="reading-method-capi_f47b19ba33c66943"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_u64`](../../docs/core_catalog/bindings/number.lm2#L2809)

  **Форма вызова [`mp_init_u64`](../../docs/core_catalog/bindings/number.lm2#L2809):**

  ```lm2
  number.bigint\libtommath\init_u64(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [LMX adapter: number.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2802)

  Источник: [tommath.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-322) · [LMX adapter: number.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2802)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_63dfcf291fca99f5).

  <a id="reading-method-capi_63dfcf291fca99f5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_ul`](../../docs/core_catalog/bindings/number.lm2#L2832)

  **Форма вызова [`mp_init_ul`](../../docs/core_catalog/bindings/number.lm2#L2832):**

  ```lm2
  number.bigint\libtommath\init_ul(input_a input_b)
  ```

  **Реализация через макрос:** [bn_mp_init_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [LMX adapter: number.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2825)

  Источник: [tommath.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-338) · [LMX adapter: number.lm2:2825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_dfffac776edb1703).

  <a id="reading-method-capi_dfffac776edb1703"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\init_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c355d766de326d31)

  **Форма вызова `mp_init_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация через макрос:** [bn_deprecated.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-209) · [тело макроса: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Описание LMX: base_libtommath.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-136)

  Источник: [tommath.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-348) · [Описание LMX: base_libtommath.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_c355d766de326d31).

  <a id="reading-method-capi_c355d766de326d31"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1441)

  Выделяет в heap новый `mpz_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

  **Форма вызова [`mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1441):**

  ```lm2
  number.bigint\imath\mp_int_alloc()
  ```

  **Реализация C:** [imath.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-338)

  Источник: [imath.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-117) · [LMX adapter: number.lm2:1434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1434) · [imath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-119) · [LMX adapter: number.lm2:1434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1434)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5d2ffadd6783e2b3).

  <a id="reading-method-capi_5d2ffadd6783e2b3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1183)

  Освобождает storage, используемое `z`.

  **Форма вызова [`mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1183):**

  ```lm2
  number.bigint\imath\mp_int_clear(input_z)
  ```

  **Реализация C:** [imath.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-419)

  Источник: [imath.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-142) · [LMX adapter: number.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1177) · [imath.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-143) · [LMX adapter: number.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_f6555e5f00705415).

  <a id="reading-method-capi_f6555e5f00705415"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L1005)

  Заменяет значение `c` копией значения `a`. Новая memory не выделяется, если `a` не имеет более значащих цифр, чем выделено `c`.

  **Форма вызова [`mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L1005):**

  ```lm2
  number.bigint\imath\mp_int_copy(input_a input_c)
  ```

  **Реализация C:** [imath.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-436)

  Источник: [imath.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-149) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986) · [imath.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-151) · [LMX adapter: number.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_d243b2a5a275e3e0).

  <a id="reading-method-capi_d243b2a5a275e3e0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1191)

  Освобождает storage, используемое `z`, а также сам `z`. Это следует использовать только для `z`, выделенного `mp_int_alloc()`.

  **Форма вызова [`mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1191):**

  ```lm2
  number.bigint\imath\mp_int_free(input_z)
  ```

  **Реализация C:** [imath.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-429)

  Источник: [imath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-145) · [LMX adapter: number.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1177) · [imath.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-147) · [LMX adapter: number.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_1c6d156e5ad62687).

  <a id="reading-method-capi_1c6d156e5ad62687"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1130)

  Инициализирует `z` с точностью в один разряд и устанавливает его значение в ноль. function не может завершиться ошибкой, кроме случая `z == NULL`.

  **Форма вызова [`mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1130):**

  ```lm2
  number.bigint\imath\mp_int_init(input_z)
  ```

  **Реализация C:** [imath.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-326)

  Источник: [imath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-113) · [LMX adapter: number.lm2:1123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1123) · [imath.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-115) · [LMX adapter: number.lm2:1123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1123)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_9cd02ab70e1ad721).

  <a id="reading-method-capi_9cd02ab70e1ad721"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1101)

  Инициализирует `z` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

  **Форма вызова [`mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1101):**

  ```lm2
  number.bigint\imath\mp_int_init_copy(input_z input_old)
  ```

  **Реализация C:** [imath.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-368)

  Источник: [imath.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-126) · [LMX adapter: number.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1091) · [imath.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-128) · [LMX adapter: number.lm2:1091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1091)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_70ec603aec211b81).

  <a id="reading-method-capi_70ec603aec211b81"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L26)

  Инициализирует `z`, используя не менее `prec` цифр памяти, и устанавливает его в ноль. Если `prec` равен нулю, используется точность по умолчанию. В любом случае размер округляется до ближайшего кратного размера слова.

  **Форма вызова [`mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L26):**

  ```lm2
  number.bigint\imath\mp_int_init_size(input_z input_prec)
  ```

  **Реализация C:** [imath.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-346)

  Источник: [imath.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-121) · [LMX adapter: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16) · [imath.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-124) · [LMX adapter: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_59bd4bcdd34f3bda).

  <a id="reading-method-capi_59bd4bcdd34f3bda"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L328)

  Инициализирует `z` указанным unsigned `value` с точностью по умолчанию.

  **Форма вызова [`mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L328):**

  ```lm2
  number.bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
  ```

  **Реализация C:** [imath.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-395)

  Источник: [imath.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-133) · [LMX adapter: number.lm2:319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-319) · [imath.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-134) · [LMX adapter: number.lm2:319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-319)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_5508fc498619a890).

  <a id="reading-method-capi_5508fc498619a890"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L124)

  Инициализирует `z` указанным знаком `value` с точностью по умолчанию.

  **Форма вызова [`mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L124):**

  ```lm2
  number.bigint\imath\mp_int_init_value(input_z input_value)
  ```

  **Реализация C:** [imath.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-387)

  Источник: [imath.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-130) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-131) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b56e9ea04452b660).

  <a id="reading-method-capi_b56e9ea04452b660"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L1045)

  Меняет местами значения и storage между `a` и `c`.

  **Форма вызова [`mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L1045):**

  ```lm2
  number.bigint\imath\mp_int_swap(input_a input_c)
  ```

  **Реализация C:** [imath.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-456)

  Источник: [imath.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-153) · [LMX adapter: number.lm2:1037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1037) · [imath.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-154) · [LMX adapter: number.lm2:1037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1037)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_eb88df08dc4c6244).

  <a id="reading-method-capi_eb88df08dc4c6244"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L1814)

  возвращает размер представления ASCII

  **Форма вызова [`mp_radix_size`](../../docs/core_catalog/bindings/number.lm2#L1814):**

  ```lm2
  number.bigint\libtommath\radix_size(input_a input_radix input_size)
  ```

  **Реализация C:** [bn_mp_radix_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=ru#line-7)

  Источник: [bn_mp_radix_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=ru#line-6) · [tommath.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-756) · [LMX adapter: number.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_ec510dbc03221436).

  <a id="reading-method-capi_ec510dbc03221436"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L2965)

  получить размер подписанного эквивалента

  **Форма вызова [`mp_sbin_size`](../../docs/core_catalog/bindings/number.lm2#L2965):**

  ```lm2
  number.bigint\libtommath\sbin_size(input_a)
  ```

  <a id="worked-capi_64f7b3ffed7be063"></a>
  **Пример на LMX · `mp_sbin_size`**

  Сравним результат `sbin_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t number.bigint\libtommath\sbin_size(a)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [bn_mp_sbin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=ru#line-7)

  Источник: [bn_mp_sbin_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=ru#line-6) · [tommath.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-748) · [LMX adapter: number.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_64f7b3ffed7be063).

  <a id="reading-method-capi_64f7b3ffed7be063"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L3046)

  для бигнума требуется термоусадочный плунжер

  **Форма вызова [`mp_shrink`](../../docs/core_catalog/bindings/number.lm2#L3046):**

  ```lm2
  number.bigint\libtommath\shrink(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уменьшить величину

  </details>

  **Реализация C:** [bn_mp_shrink.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=ru#line-7)

  Источник: [bn_mp_shrink.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=ru#line-6) · [tommath.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-282) · [LMX adapter: number.lm2:3022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_f818a2efc282cd70).

  <a id="reading-method-capi_f818a2efc282cd70"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L2971)

  получить размер unsigned эквивалента

  **Форма вызова [`mp_ubin_size`](../../docs/core_catalog/bindings/number.lm2#L2971):**

  ```lm2
  number.bigint\libtommath\ubin_size(input_a)
  ```

  **Реализация C:** [bn_mp_ubin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=ru#line-7)

  Источник: [bn_mp_ubin_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=ru#line-6) · [tommath.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-744) · [LMX adapter: number.lm2:2959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_626bb659695a1e30).

  <a id="reading-method-capi_626bb659695a1e30"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_191d70292c07264e)

  **Форма вызова `mp_unsigned_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bn_deprecated.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-287)

  Источник: [tommath.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-734) · [Описание LMX: base_libtommath.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libtommath.ru.md#method-capi_191d70292c07264e).

  <a id="reading-method-capi_191d70292c07264e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="family-rational-4"></a>
### Рациональные числа

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a`, `c`, `old` | Рациональное число для управления памятью, источник копирования или два обмениваемых объекта. |
| `n_prec`, `d_prec` | Резервируемое число машинных цифр числителя и знаменателя. |

- [`number.bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1451)

  Выделяет в heap новый `mpq_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

  **Форма вызова [`mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1451):**

  ```lm2
  number.bigint\imath\mp_rat_alloc()
  ```

  **Реализация C:** [imrat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-61)

  Источник: [imrat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-61) · [LMX adapter: number.lm2:1444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1444) · [imrat.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-63) · [LMX adapter: number.lm2:1444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1444)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_6f86228b28f84d07).

  <a id="reading-method-capi_6f86228b28f84d07"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1386)

  Освобождает storage, используемое `r`.

  **Форма вызова [`mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1386):**

  ```lm2
  number.bigint\imath\mp_rat_clear(input_r)
  ```

  **Реализация C:** [imrat.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-154)

  Источник: [imrat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-98) · [LMX adapter: number.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1381) · [imrat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-99) · [LMX adapter: number.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1381)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_30bff19178cfebf1).

  <a id="reading-method-capi_30bff19178cfebf1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1289)

  Устанавливает `c` в копию значения `a`. Новая memory не выделяется, если только терм `a` не имеет более значащих цифр, чем выделенный соответствующий терм `c`.

  **Форма вызова [`mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1289):**

  ```lm2
  number.bigint\imath\mp_rat_copy(input_a input_c)
  ```

  **Реализация C:** [imrat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-181)

  Источник: [imrat.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-120) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274) · [imrat.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-123) · [LMX adapter: number.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1274)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_7a4fc3b0b31d2e1c).

  <a id="reading-method-capi_7a4fc3b0b31d2e1c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1393)

  Освобождает storage, используемое `r`, а также сам `r`. Это следует использовать только для `r`, выделенного `mp_rat_alloc()`.

  **Форма вызова [`mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1393):**

  ```lm2
  number.bigint\imath\mp_rat_free(input_r)
  ```

  **Реализация C:** [imrat.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-159)

  Источник: [imrat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-101) · [LMX adapter: number.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1381) · [imrat.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-103) · [LMX adapter: number.lm2:1381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1381)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_3b6f7a46509d55ae).

  <a id="reading-method-capi_3b6f7a46509d55ae"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1351)

  Инициализирует `r` с точностью до цифры 1 и устанавливает ее в ноль. Эта function не может завершиться ошибкой, если `r` не равен NULL.

  **Форма вызова [`mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1351):**

  ```lm2
  number.bigint\imath\mp_rat_init(input_r)
  ```

  **Реализация C:** [imrat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-49)

  Источник: [imrat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-57) · [LMX adapter: number.lm2:1345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1345) · [imrat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-59) · [LMX adapter: number.lm2:1345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1345)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_207f48dc405c5b5b).

  <a id="reading-method-capi_207f48dc405c5b5b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1315)

  Инициализирует `r` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

  **Форма вызова [`mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1315):**

  ```lm2
  number.bigint\imath\mp_rat_init_copy(input_r input_old)
  ```

  **Реализация C:** [imrat.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-90)

  Источник: [imrat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-78) · [LMX adapter: number.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1307) · [imrat.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-80) · [LMX adapter: number.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1307)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_b8a62edcae53a666).

  <a id="reading-method-capi_b8a62edcae53a666"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L614)

  Инициализирует `r`, используя не менее `n_prec` цифр для хранения числителя и `d_prec` цифр для хранения знаменателя, а также нулевое значение.

  **Форма вызова [`mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L614):**

  ```lm2
  number.bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
  ```

  <a id="worked-capi_99022c396b0b89b3"></a>
  **Пример на LMX · `mp_rat_init_size`**

  Соберём входные данные для `mp_rat_init_size` в одном описании метода.

  ```lm2
  ReadMpRatInitSize:
      r :number.bigint\imath\mp_rat
      n_prec :number.bigint\imath\mp_size
      d_prec :number.bigint\imath\mp_size
      return: number.bigint\imath\mp_result
      run:
          return: number.bigint\imath\mp_rat_init_size(r n_prec d_prec)
  ```

  При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если любая точность равна нулю, используется точность по умолчанию, округленная до ближайшего размера слова.

  </details>

  **Реализация C:** [imrat.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-76)

  Источник: [imrat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-71) · [LMX adapter: number.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-604) · [imrat.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-76) · [LMX adapter: number.lm2:604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-604)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#method-capi_99022c396b0b89b3).

  <a id="reading-method-capi_99022c396b0b89b3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
