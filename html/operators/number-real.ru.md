# Вещественная арифметика

Вещественная арифметика — библиотеки libbf и LibTomFloat.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `number.real`.

Числа с управляемой точностью требуют подготовленного хранилища и параметров вычисления. Выберите точность и округление, создайте операнды, выполните операции и освободите их через соответствующее семейство методов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| libbf | [Справка](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L15789) | Двоичная арифметика с плавающей точкой произвольной точности. |
| LibTomFloat | [Справка](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L17915) | Арифметика с плавающей точкой произвольной точности на целочисленных мантиссах LibTomMath. |

## Содержание

- [Числовые константы](#purpose-constants)
- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Тригонометрические функции](#purpose-trigonometry)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-constants"></a>
## Числовые константы

Математические константы вычисляются с заданной точностью и округлением, чтобы их представление соответствовало последующим операциям.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `T` | Число, в которое записывается выбранная константа. |
| `prec`, `flags` | Точность libbf в битах и режим округления/ограничения экспоненты. |

- [`number.real\const_log2`](../../docs/core_catalog/bindings/number.lm2#L16359)

  трансцендентные function

  **Форма вызова [`bf_const_log2`](../../docs/core_catalog/bindings/number.lm2#L16359):**

  ```lm2
  number.real\libbf\const_log2(input_T input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4184)

  Источник: [libbf.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-400) · [LMX adapter: number.lm2:16349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16349) · [libbf.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-401) · [LMX adapter: number.lm2:16349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16349)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_276b1f570ec2f057).

  <a id="reading-method-capi_276b1f570ec2f057"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\const_pi`](../../docs/core_catalog/bindings/number.lm2#L16366)

  **Форма вызова [`bf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L16366):**

  ```lm2
  number.real\libbf\const_pi(input_T input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:4198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4198)

  Источник: [libbf.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-402) · [LMX adapter: number.lm2:16349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16349)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_2b78612ef40998b3).

  <a id="reading-method-capi_2b78612ef40998b3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L18030)

  константы

  **Форма вызова [`mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L18030):**

  ```lm2
  number.real\libtomfloat\mpf_const_0(input_a)
  ```

  <a id="worked-capi_f730f5dac6fc7c4d"></a>
  **Пример на LMX · `mpf_const_0`**

  Сверим ответ `mpf_const_0` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libtomfloat\mpf_const_0(a), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ноль определяется как 0 * 2^1

  </details>

  **Реализация C:** [mpf_const_0.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=ru#line-16)

  Источник: [mpf_const_0.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=ru#line-15) · [tomfloat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-42) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_f730f5dac6fc7c4d).

  <a id="reading-method-capi_f730f5dac6fc7c4d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L18036)

  1/Пи

  **Форма вызова [`mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L18036):**

  ```lm2
  number.real\libtomfloat\mpf_const_1pi(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_1pi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=ru#line-15)

  Источник: [mpf_const_1pi.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=ru#line-1) · [tomfloat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-56) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_98ca656df55090da).

  <a id="reading-method-capi_98ca656df55090da"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L18042)

  1/кв.(2)

  **Форма вызова [`mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L18042):**

  ```lm2
  number.real\libtomfloat\mpf_const_1r2(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_1r2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=ru#line-15)

  Источник: [mpf_const_1r2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=ru#line-1) · [tomfloat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-60) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_7b0ed449f1d4ffcc).

  <a id="reading-method-capi_7b0ed449f1d4ffcc"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L18048)

  2/Пи

  **Форма вызова [`mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L18048):**

  ```lm2
  number.real\libtomfloat\mpf_const_2pi(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_2pi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=ru#line-15)

  Источник: [mpf_const_2pi.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=ru#line-1) · [tomfloat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-57) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_7aa952d7cb6ac57f).

  <a id="reading-method-capi_7aa952d7cb6ac57f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L18054)

  2/кв.(Пи)

  **Форма вызова [`mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L18054):**

  ```lm2
  number.real\libtomfloat\mpf_const_2rpi(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_2rpi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=ru#line-15)

  Источник: [mpf_const_2rpi.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=ru#line-1) · [tomfloat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-58) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_c333f3df8b97b454).

  <a id="reading-method-capi_c333f3df8b97b454"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L17965)

  действительный д

  **Форма вызова [`mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L17965):**

  ```lm2
  number.real\libtomfloat\mpf_const_d(input_a input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=ru#line-15)

  Источник: [mpf_const_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=ru#line-1) · [tomfloat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-44) · [LMX adapter: number.lm2:17957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17957)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_18a254230cc03683).

  <a id="reading-method-capi_18a254230cc03683"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L18060)

  математические константы в том виде, в котором они представлены в math.h

  **Форма вызова [`mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L18060):**

  ```lm2
  number.real\libtomfloat\mpf_const_e(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=ru#line-15)

  Источник: [mpf_const_e.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=ru#line-1) · [tomfloat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-48) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_a9c26559e130ddba).

  <a id="reading-method-capi_a9c26559e130ddba"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L18066)

  log_10 е

  **Форма вызова [`mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L18066):**

  ```lm2
  number.real\libtomfloat\mpf_const_l10e(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_l10e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=ru#line-15)

  Источник: [mpf_const_l10e.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=ru#line-1) · [tomfloat.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-51) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_d4cf5f51443d88f1).

  <a id="reading-method-capi_d4cf5f51443d88f1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L18072)

  log_2 е

  **Форма вызова [`mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L18072):**

  ```lm2
  number.real\libtomfloat\mpf_const_l2e(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_l2e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=ru#line-15)

  Источник: [mpf_const_l2e.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=ru#line-1) · [tomfloat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-50) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_02d37ba18de7d7bc).

  <a id="reading-method-capi_02d37ba18de7d7bc"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L18078)

  log_e 2

  **Форма вызова [`mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L18078):**

  ```lm2
  number.real\libtomfloat\mpf_const_le2(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_le2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=ru#line-15)

  Источник: [mpf_const_le2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=ru#line-1) · [tomfloat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-52) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_007bc709b0f5f8a4).

  <a id="reading-method-capi_007bc709b0f5f8a4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L17946)

  а = ln(б)

  **Форма вызова [`mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L17946):**

  ```lm2
  number.real\libtomfloat\mpf_const_ln_d(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_ln_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=ru#line-15)

  Источник: [mpf_const_ln_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=ru#line-1) · [tomfloat.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-45) · [LMX adapter: number.lm2:17938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17938)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_3fbe6e72764f71ef).

  <a id="reading-method-capi_3fbe6e72764f71ef"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L18084)

  Пи

  **Форма вызова [`mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L18084):**

  ```lm2
  number.real\libtomfloat\mpf_const_pi(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пи = 4 Арктана(1)

  </details>

  **Реализация C:** [mpf_const_pi.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=ru#line-17)

  Источник: [mpf_const_pi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=ru#line-16) · [tomfloat.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-53) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_84bae14db7413476).

  <a id="reading-method-capi_84bae14db7413476"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L18090)

  Пи/2

  **Форма вызова [`mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L18090):**

  ```lm2
  number.real\libtomfloat\mpf_const_pi2(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_pi2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=ru#line-15)

  Источник: [mpf_const_pi2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=ru#line-1) · [tomfloat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-54) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_e8c0c280fa256be8).

  <a id="reading-method-capi_e8c0c280fa256be8"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L18096)

  Пи/4

  **Форма вызова [`mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L18096):**

  ```lm2
  number.real\libtomfloat\mpf_const_pi4(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_pi4.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=ru#line-15)

  Источник: [mpf_const_pi4.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=ru#line-1) · [tomfloat.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-55) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_375b1c9ba8112b5c).

  <a id="reading-method-capi_375b1c9ba8112b5c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L18102)

  кврт(2)

  **Форма вызова [`mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L18102):**

  ```lm2
  number.real\libtomfloat\mpf_const_r2(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_r2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=ru#line-15)

  Источник: [mpf_const_r2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=ru#line-1) · [tomfloat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-59) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_8a841622c7c8fd55).

  <a id="reading-method-capi_8a841622c7c8fd55"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L17953)

  а = sqrt(б);

  **Форма вызова [`mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L17953):**

  ```lm2
  number.real\libtomfloat\mpf_const_sqrt_d(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_const_sqrt_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=ru#line-15)

  Источник: [mpf_const_sqrt_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=ru#line-1) · [tomfloat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-46) · [LMX adapter: number.lm2:17938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17938)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_fc0c8b3f89779159).

  <a id="reading-method-capi_fc0c8b3f89779159"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-binary"></a>
### Двоичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a` | В `bf_atof`/`bf_atof2` — число для результата разбора; в `bf_set(r, a)` — назначение и источник. В `bf_get_*`/`bf_ftoa` аргумент `a` — исходное число. |
| `str`, `pnext`, `pexponent`, `radix` | Текст числа, выходной адрес конца разбора, отдельно возвращаемый показатель степени и основание записи. В `print_str` строка `str` — подпись. |
| `pres`, `plen` | `pres` получает преобразованное обычное число; `plen` — длину строки, возвращённой `bf_ftoa`. |
| `prec`, `flags`, `rnd_mode` | При разборе `prec` — точность в битах. При выводе формат задаёт значащие цифры (`FIXED`), цифры после точки (`FRAC`) либо точность обратного преобразования (`FREE`). `flags`/`rnd_mode` задают формат и округление. |
| `s`, `data`, `len`, `offset`, `new_size`, `buf`, `buf_size` | В `dbuf_*` аргумент `s` — изменяемый буфер, `data`/`len` — входные байты и их число, `offset` — позиция записи, `new_size` — ёмкость. В строковых копированиях `buf` — назначение ёмкостью `buf_size` байт. |
| `val`, `d`, `is_neg`, `c` | Обычное число или байт для записи; `is_neg` задаёт знак нуля или бесконечности. В `unicode_to_utf8` аргумент `c` — код Unicode. |
| `p`, `max_len`, `pp` | Начало UTF-8, доступное число байт и выходной адрес следующего символа в `unicode_from_utf8`. |

- [`number.real\atof`](../../docs/core_catalog/bindings/number.lm2#L16277)

  вернуть показатель степени отдельно

  **Форма вызова [`bf_atof`](../../docs/core_catalog/bindings/number.lm2#L16277):**

  ```lm2
  number.real\libbf\atof(input_a input_str input_pnext input_radix input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3164)

  Источник: [libbf.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-315) · [LMX adapter: number.lm2:16260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16260) · [libbf.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-318) · [LMX adapter: number.lm2:16260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16260)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_9f888009c89e55f5).

  <a id="reading-method-capi_9f888009c89e55f5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\atof2`](../../docs/core_catalog/bindings/number.lm2#L16766)

  эта версия принимает prec = BF_PREC_INF и возвращает показатель системы счисления

  **Форма вызова [`bf_atof2`](../../docs/core_catalog/bindings/number.lm2#L16766):**

  ```lm2
  number.real\libbf\atof2(input_r input_pexponent input_str input_pnext input_radix input_prec input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возврат (статус, n, опыт). 'status' — статус с плавающей запятой. 'n' — это проанализированный номер.

  Если (flags & BF_ATOF_EXPONENT) и если основание системы счисления не является степенью двойки, анализируемое число равно r * (*pexComponent)^radix. В противном случае *pexComponent = 0.

  </details>

  **Реализация C:** [libbf.c:3156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3156)

  Источник: [libbf.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3148) · [libbf.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-320) · [LMX adapter: number.lm2:16747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16747)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_9b76c8a8c91e5e13).

  <a id="reading-method-capi_9b76c8a8c91e5e13"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\ftoa`](../../docs/core_catalog/bindings/number.lm2#L17255)

  верните "Infinity" вместо "Inf" и добавьте "+" для положительных показателей

  **Форма вызова [`bf_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17255):**

  ```lm2
  number.real\libbf\ftoa(input_plen input_a input_radix input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:3991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3991)

  Источник: [libbf.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-368) · [LMX adapter: number.lm2:17240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17240) · [libbf.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-372) · [LMX adapter: number.lm2:17240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17240)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_0572138ef2b679cb).

  <a id="reading-method-capi_0572138ef2b679cb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15888)

  **Форма вызова [`bf_get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15888):**

  ```lm2
  number.real\libbf\get_exp_bits(input_flags)
  ```

  **Реализация в заголовке:** [libbf.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-152) · [LMX adapter: number.lm2:15883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15883)

  Источник: [libbf.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-152) · [LMX adapter: number.lm2:15883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15883)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_c6f7119684b5d039).

  <a id="reading-method-capi_c6f7119684b5d039"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L17483)

  Возвращает e, например a=m*2^e с m нечетным integer. верните 0, если a равно нулю, бесконечно или Nan.

  **Форма вызова [`bf_get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L17483):**

  ```lm2
  number.real\libbf\get_exp_min(input_a)
  ```

  **Реализация C:** [libbf.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1639)

  Источник: [libbf.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1637) · [libbf.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-303) · [LMX adapter: number.lm2:17477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17477)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_db382467ffe60684).

  <a id="reading-method-capi_db382467ffe60684"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L17205)

  **Форма вызова [`bf_get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L17205):**

  ```lm2
  number.real\libbf\get_fft_size(input_pdpl input_pnb_mods input_len)
  ```

  <a id="worked-capi_191ddf7f12270312"></a>
  **Пример на LMX · `bf_get_fft_size`**

  Сравним результат `get_fft_size` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := number.real\libbf\get_fft_size(pdpl pnb_mods len)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C — варианты исходников:** [libbf.c:8362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-8362) · [libbf.c:8515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-8515)

  Источник: [libbf.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-385) · [LMX adapter: number.lm2:17197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17197)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_191ddf7f12270312).

  <a id="reading-method-capi_191ddf7f12270312"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\get_float64`](../../docs/core_catalog/bindings/number.lm2#L17131)

  **Форма вызова [`bf_get_float64`](../../docs/core_catalog/bindings/number.lm2#L17131):**

  ```lm2
  number.real\libbf\get_float64(input_a input_pres input_rnd_mode)
  ```

  **Реализация C:** [libbf.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2452)

  Источник: [libbf.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-261) · [LMX adapter: number.lm2:17122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17122)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_89460ca5a3853585).

  <a id="reading-method-capi_89460ca5a3853585"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\get_int32`](../../docs/core_catalog/bindings/number.lm2#L17178)

  по модулю 2^n вместо насыщения. NaN и возврат бесконечности 0

  **Форма вызова [`bf_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17178):**

  ```lm2
  number.real\libbf\get_int32(input_pres input_a input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Режим округления всегда BF_RNDZ. Верните BF_ST_INVALID_OP, если произошло переполнение, и 0 в противном случае.

  </details>

  **Реализация C:** [libbf.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2552)

  Источник: [libbf.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2550) · [libbf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-375) · [LMX adapter: number.lm2:17168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17168)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b9755024318ed55b).

  <a id="reading-method-capi_b9755024318ed55b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\get_int64`](../../docs/core_catalog/bindings/number.lm2#L17163)

  Режим округления всегда BF_RNDZ. Верните BF_ST_OVERFLOW, если произошло переполнение, и 0 в противном случае.

  **Форма вызова [`bf_get_int64`](../../docs/core_catalog/bindings/number.lm2#L17163):**

  ```lm2
  number.real\libbf\get_int64(input_pres input_a input_flags)
  ```

  **Реализация C:** [libbf.c:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2596)

  Источник: [libbf.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2594) · [libbf.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-378) · [LMX adapter: number.lm2:17153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17153)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_26de958ce1107171).

  <a id="reading-method-capi_26de958ce1107171"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\get_uint64`](../../docs/core_catalog/bindings/number.lm2#L17306)

  Режим округления всегда BF_RNDZ. Верните BF_ST_INVALID_OP, если произошло переполнение, и 0 в противном случае.

  **Форма вызова [`bf_get_uint64`](../../docs/core_catalog/bindings/number.lm2#L17306):**

  ```lm2
  number.real\libbf\get_uint64(input_pres input_a)
  ```

  **Реализация C:** [libbf.c:2657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2657)

  Источник: [libbf.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2655) · [libbf.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-379) · [LMX adapter: number.lm2:17298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17298)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b8dfab4e78b286c6).

  <a id="reading-method-capi_b8dfab4e78b286c6"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\print_str`](../../docs/core_catalog/bindings/number.lm2#L15976)

  для отладки

  **Форма вызова [`bf_print_str`](../../docs/core_catalog/bindings/number.lm2#L15976):**

  ```lm2
  number.real\libbf\print_str(input_str input_a)
  ```

  **Реализация C:** [libbf.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-730)

  Источник: [libbf.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-729) · [libbf.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-383) · [LMX adapter: number.lm2:15969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15969)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_e0f2b0069ed0f28b).

  <a id="reading-method-capi_e0f2b0069ed0f28b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\set`](../../docs/core_catalog/bindings/number.lm2#L16443)

  вернуть 0 или BF_ST_MEM_ERROR

  **Форма вызова [`bf_set`](../../docs/core_catalog/bindings/number.lm2#L16443):**

  ```lm2
  number.real\libbf\set(input_r input_a)
  ```

  **Реализация C:** [libbf.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-303)

  Источник: [libbf.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-302) · [libbf.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-259) · [LMX adapter: number.lm2:16435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16435)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_543d821aaf9341eb).

  <a id="reading-method-capi_543d821aaf9341eb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15929)

  **Форма вызова [`bf_set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15929):**

  ```lm2
  number.real\libbf\set_exp_bits(input_n)
  ```

  **Реализация в заголовке:** [libbf.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-162) · [LMX adapter: number.lm2:15924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15924)

  Источник: [libbf.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-162) · [LMX adapter: number.lm2:15924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15924)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_0ea20f78ba9de14b).

  <a id="reading-method-capi_0ea20f78ba9de14b"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\set_float64`](../../docs/core_catalog/bindings/number.lm2#L16289)

  **Форма вызова [`bf_set_float64`](../../docs/core_catalog/bindings/number.lm2#L16289):**

  ```lm2
  number.real\libbf\set_float64(input_a input_d)
  ```

  **Реализация C:** [libbf.c:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2501)

  Источник: [libbf.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-262) · [LMX adapter: number.lm2:16282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16282)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_0542aec3f2a72265).

  <a id="reading-method-capi_0542aec3f2a72265"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\set_inf`](../../docs/core_catalog/bindings/number.lm2#L16300)

  **Форма вызова [`bf_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16300):**

  ```lm2
  number.real\libbf\set_inf(input_r input_is_neg)
  ```

  **Реализация C:** [libbf.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-295)

  Источник: [libbf.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-258) · [LMX adapter: number.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16294)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_81af920de0f98e69).

  <a id="reading-method-capi_81af920de0f98e69"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\set_nan`](../../docs/core_catalog/bindings/number.lm2#L17415)

  **Форма вызова [`bf_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17415):**

  ```lm2
  number.real\libbf\set_nan(input_r)
  ```

  **Реализация C:** [libbf.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-281)

  Источник: [libbf.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-256) · [LMX adapter: number.lm2:17401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17401)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_5dc00a71ef0d0230).

  <a id="reading-method-capi_5dc00a71ef0d0230"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\set_si`](../../docs/core_catalog/bindings/number.lm2#L16331)

  вернуть 0 или BF_ST_MEM_ERROR

  **Форма вызова [`bf_set_si`](../../docs/core_catalog/bindings/number.lm2#L16331):**

  ```lm2
  number.real\libbf\set_si(input_r input_a)
  ```

  **Реализация C:** [libbf.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-268)

  Источник: [libbf.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-267) · [libbf.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-255) · [LMX adapter: number.lm2:16323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16323)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_ebccf2b4e5b03801).

  <a id="reading-method-capi_ebccf2b4e5b03801"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\set_ui`](../../docs/core_catalog/bindings/number.lm2#L16796)

  вернуть 0 или BF_ST_MEM_ERROR

  **Форма вызова [`bf_set_ui`](../../docs/core_catalog/bindings/number.lm2#L16796):**

  ```lm2
  number.real\libbf\set_ui(input_r input_a)
  ```

  **Реализация C:** [libbf.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-227)

  Источник: [libbf.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-226) · [libbf.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-254) · [LMX adapter: number.lm2:16788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16788)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_e05ec20c7410f2ac).

  <a id="reading-method-capi_e05ec20c7410f2ac"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\set_zero`](../../docs/core_catalog/bindings/number.lm2#L16306)

  **Форма вызова [`bf_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16306):**

  ```lm2
  number.real\libbf\set_zero(input_r input_is_neg)
  ```

  **Реализация C:** [libbf.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-288)

  Источник: [libbf.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-257) · [LMX adapter: number.lm2:16294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16294)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_efc90be011d59ffa).

  <a id="reading-method-capi_efc90be011d59ffa"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L17368)

  **Форма вызова [`dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L17368):**

  ```lm2
  number.real\libbf\dbuf_error(input_s)
  ```

  **Реализация в заголовке:** [cutils.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-168) · [LMX adapter: number.lm2:17363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17363)

  Источник: [cutils.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-168) · [LMX adapter: number.lm2:17363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17363)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_daeafcb0e886021c).

  <a id="reading-method-capi_daeafcb0e886021c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L17376)

  **Форма вызова [`dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L17376):**

  ```lm2
  number.real\libbf\dbuf_free(input_s)
  ```

  **Реализация C:** [cutils.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-240)

  Источник: [cutils.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-167) · [LMX adapter: number.lm2:17372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17372)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_24734d37f4d63c22).

  <a id="reading-method-capi_24734d37f4d63c22"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L17381)

  **Форма вызова [`dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L17381):**

  ```lm2
  number.real\libbf\dbuf_init(input_s)
  ```

  **Реализация C:** [cutils.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-155)

  Источник: [cutils.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-150) · [LMX adapter: number.lm2:17372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17372)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b6e8d4bacefbee34).

  <a id="reading-method-capi_b6e8d4bacefbee34"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L16056)

  **Форма вызова [`dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L16056):**

  ```lm2
  number.real\libbf\dbuf_init2(input_s input_opaque input_realloc_func)
  ```

  **Реализация C:** [cutils.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-143)

  Источник: [cutils.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-151) · [LMX adapter: number.lm2:16048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16048)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_37d4e8eb69b291fe).

  <a id="reading-method-capi_37d4e8eb69b291fe"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_printf`](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cc04122f1d3d5c9e)

  **Форма вызова `dbuf_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Результат: несбалансированное объявление C

  **Реализация C:** [cutils.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-215)

  Источник: [cutils.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-165) · [Описание LMX: numeric_extra_libbf.lmx:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libbf.lmx&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_cc04122f1d3d5c9e).

  <a id="reading-method-capi_cc04122f1d3d5c9e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L16043)

  **Форма вызова [`dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L16043):**

  ```lm2
  number.real\libbf\dbuf_put(input_s input_data input_len)
  ```

  **Реализация C:** [cutils.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-194)

  Источник: [cutils.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-154) · [LMX adapter: number.lm2:16034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16034)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_db5f88b4de481195).

  <a id="reading-method-capi_db5f88b4de481195"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L16097)

  **Форма вызова [`dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L16097):**

  ```lm2
  number.real\libbf\dbuf_put_u16(input_s input_val)
  ```

  **Реализация в заголовке:** [cutils.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-161) · [LMX adapter: number.lm2:16090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16090)

  Источник: [cutils.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-161) · [LMX adapter: number.lm2:16090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16090)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_d587c69df2190991).

  <a id="reading-method-capi_d587c69df2190991"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L16109)

  **Форма вызова [`dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L16109):**

  ```lm2
  number.real\libbf\dbuf_put_u32(input_s input_val)
  ```

  **Реализация в заголовке:** [cutils.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-157) · [LMX adapter: number.lm2:16102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16102)

  Источник: [cutils.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-157) · [LMX adapter: number.lm2:16102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16102)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_9d21cf271e0c05b3).

  <a id="reading-method-capi_9d21cf271e0c05b3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L16121)

  **Форма вызова [`dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L16121):**

  ```lm2
  number.real\libbf\dbuf_putc(input_s input_c)
  ```

  **Реализация C:** [cutils.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-205)

  Источник: [cutils.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-155) · [LMX adapter: number.lm2:16114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16114)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4db99230635cbedd).

  <a id="reading-method-capi_4db99230635cbedd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L16029)

  **Форма вызова [`dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L16029):**

  ```lm2
  number.real\libbf\dbuf_putstr(input_s input_str)
  ```

  **Реализация C:** [cutils.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-210)

  Источник: [cutils.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-156) · [LMX adapter: number.lm2:16022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16022)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_f5a681b15b72a573).

  <a id="reading-method-capi_f5a681b15b72a573"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16069)

  вернуть < 0, если ошибка

  **Форма вызова [`dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16069):**

  ```lm2
  number.real\libbf\dbuf_realloc(input_s input_new_size)
  ```

  **Реализация C:** [cutils.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-161)

  Источник: [cutils.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-160) · [cutils.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-152) · [LMX adapter: number.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16061)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_ba894702a7d1b1cf).

  <a id="reading-method-capi_ba894702a7d1b1cf"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L16085)

  **Форма вызова [`dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L16085):**

  ```lm2
  number.real\libbf\dbuf_write(input_s input_offset input_data input_len)
  ```

  **Реализация C:** [cutils.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-182)

  Источник: [cutils.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-153) · [LMX adapter: number.lm2:16074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16074)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_089d2c3ccf35cb00).

  <a id="reading-method-capi_089d2c3ccf35cb00"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\get_u16`](../../docs/core_catalog/bindings/number.lm2#L15898)

  **Форма вызова [`get_u16`](../../docs/core_catalog/bindings/number.lm2#L15898):**

  ```lm2
  number.real\libbf\get_u16(input_tab)
  ```

  **Реализация в заголовке:** [cutils.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-129) · [LMX adapter: number.lm2:15893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15893)

  Источник: [cutils.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-129) · [LMX adapter: number.lm2:15893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15893)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b2b9719a77e881b7).

  <a id="reading-method-capi_b2b9719a77e881b7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\get_u32`](../../docs/core_catalog/bindings/number.lm2#L15903)

  **Форма вызова [`get_u32`](../../docs/core_catalog/bindings/number.lm2#L15903):**

  ```lm2
  number.real\libbf\get_u32(input_tab)
  ```

  **Реализация в заголовке:** [cutils.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-119) · [LMX adapter: number.lm2:15893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15893)

  Источник: [cutils.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-119) · [LMX adapter: number.lm2:15893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15893)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a1bf1a3f0c71b441).

  <a id="reading-method-capi_a1bf1a3f0c71b441"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L16002)

  следующие function экспортируются только для тестирования.

  **Форма вызова [`mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L16002):**

  ```lm2
  number.real\libbf\mp_print_str(input_str input_tab input_n)
  ```

  **Реализация C:** [libbf.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-703)

  Источник: [libbf.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-381) · [LMX adapter: number.lm2:15993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15993) · [libbf.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-382) · [LMX adapter: number.lm2:15993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15993)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_5bbfe1a319d1ffab).

  <a id="reading-method-capi_5bbfe1a319d1ffab"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_from_string`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_5abf8394302bb334)

  **Форма вызова `mpf_from_string`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [tomfloat.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-103) · [Описание LMX: numeric_extra_libtomfloat.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_5abf8394302bb334).

  <a id="reading-method-capi_5abf8394302bb334"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_to_string`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7ddf466f5c2f9226)

  ASCII <=> mp_float конверсии

  **Форма вызова `mpf_to_string`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [tomfloat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-101) · [Описание LMX: numeric_extra_libtomfloat.lmx:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=ru#line-98) · [tomfloat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-102) · [Описание LMX: numeric_extra_libtomfloat.lmx:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=ru#line-98)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_7ddf466f5c2f9226).

  <a id="reading-method-capi_7ddf466f5c2f9226"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\pstrcat`](../../docs/core_catalog/bindings/number.lm2#L17105)

  strcat и обрезать.

  **Форма вызова [`pstrcat`](../../docs/core_catalog/bindings/number.lm2#L17105):**

  ```lm2
  number.real\libbf\pstrcat(input_buf input_buf_size input_s)
  ```

  **Реализация C:** [cutils.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-48)

  Источник: [cutils.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-47) · [cutils.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-58) · [LMX adapter: number.lm2:17095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17095)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4700be90f5073a78).

  <a id="reading-method-capi_4700be90f5073a78"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L17117)

  **Форма вызова [`pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L17117):**

  ```lm2
  number.real\libbf\pstrcpy(input_buf input_buf_size input_str)
  ```

  **Реализация C:** [cutils.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-30)

  Источник: [cutils.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-57) · [LMX adapter: number.lm2:17109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17109)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4b70cc672378faa6).

  <a id="reading-method-capi_4b70cc672378faa6"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\put_u16`](../../docs/core_catalog/bindings/number.lm2#L17330)

  **Форма вызова [`put_u16`](../../docs/core_catalog/bindings/number.lm2#L17330):**

  ```lm2
  number.real\libbf\put_u16(input_tab input_val)
  ```

  **Реализация в заголовке:** [cutils.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-134) · [LMX adapter: number.lm2:17324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17324)

  Источник: [cutils.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-134) · [LMX adapter: number.lm2:17324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17324)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_1de74354ee1a02fa).

  <a id="reading-method-capi_1de74354ee1a02fa"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\put_u32`](../../docs/core_catalog/bindings/number.lm2#L17341)

  **Форма вызова [`put_u32`](../../docs/core_catalog/bindings/number.lm2#L17341):**

  ```lm2
  number.real\libbf\put_u32(input_tab input_val)
  ```

  **Реализация в заголовке:** [cutils.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-124) · [LMX adapter: number.lm2:17335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17335)

  Источник: [cutils.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-124) · [LMX adapter: number.lm2:17335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17335)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_f06e09c4c96a910f).

  <a id="reading-method-capi_f06e09c4c96a910f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\strstart`](../../docs/core_catalog/bindings/number.lm2#L15964)

  **Форма вызова [`strstart`](../../docs/core_catalog/bindings/number.lm2#L15964):**

  ```lm2
  number.real\libbf\strstart(input_str input_val input_ptr)
  ```

  **Реализация C:** [cutils.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-57)

  Источник: [cutils.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-59) · [LMX adapter: number.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15956)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_e4216f6ad082ba4b).

  <a id="reading-method-capi_e4216f6ad082ba4b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L16017)

  верните -1 в случае ошибки. *pp в этом случае не обновляется. max_len должен быть >= 1.

  **Форма вызова [`unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L16017):**

  ```lm2
  number.real\libbf\unicode_from_utf8(input_p input_max_len input_pp)
  ```

  **Реализация C:** [cutils.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-104)

  Источник: [cutils.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-102) · [cutils.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-176) · [LMX adapter: number.lm2:16007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16007)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_d828f607eb066697).

  <a id="reading-method-capi_d828f607eb066697"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L17319)

  Примечание. Закодировано не более bit 21. Выводится не более UTF8_CHAR_LEN_MAX byte.

  **Форма вызова [`unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L17319):**

  ```lm2
  number.real\libbf\unicode_to_utf8(input_buf input_c)
  ```

  **Реализация C:** [cutils.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-75)

  Источник: [cutils.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-73) · [cutils.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-175) · [LMX adapter: number.lm2:17311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17311)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_d7e23a9e8940c7b4).

  <a id="reading-method-capi_d7e23a9e8940c7b4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="family-decimal"></a>
### Десятичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `a` | `r` — назначение, `a` — исходное число; в `set_si`/`set_ui` источник — обычное целое. |
| `str`, `pnext` | Текст числа и выходной адрес конца разбора; в `print_str` аргумент `str` — подпись. |
| `pres`, `plen` | `pres` получает целочисленный результат `get_int32`; `plen` — длину возвращённой строки `ftoa`. |
| `prec`, `flags` | Точность десятичных вычислений — в десятичных цифрах; у `bfdec_to_f` результат двоичный и точность задаётся в битах. Для вывода `flags` выбирает формат, а `prec` — число значащих или дробных цифр. |
| `is_neg` | Знак задаваемого нуля или бесконечности. |

- [`number.real\bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L16815)

  **Форма вызова [`bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L16815):**

  ```lm2
  number.real\libbf\bfdec_atof(input_r input_str input_pnext input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7208)

  Источник: [libbf.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-523) · [LMX adapter: number.lm2:16801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16801)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_0a9fc8a04ca610a5).

  <a id="reading-method-capi_0a9fc8a04ca610a5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L16935)

  преобразовать двоичное число float в десятичное float.

  **Форма вызова [`bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L16935):**

  ```lm2
  number.real\libbf\bfdec_from_f(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:7243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7243)

  Источник: [libbf.c:7242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7242) · [libbf.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-526) · [LMX adapter: number.lm2:16923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16923)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_8cde6e90baae9fd4).

  <a id="reading-method-capi_8cde6e90baae9fd4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17272)

  **Форма вызова [`bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17272):**

  ```lm2
  number.real\libbf\bfdec_ftoa(input_plen input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:7203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7203)

  Источник: [libbf.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-522) · [LMX adapter: number.lm2:17260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17260)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_5e8f3d6fcfbc7438).

  <a id="reading-method-capi_5e8f3d6fcfbc7438"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17192)

  Режим округления всегда BF_RNDZ. Верните BF_ST_OVERFLOW, если произошло переполнение, и 0 в противном случае. Ошибка memory невозможна.

  **Форма вызова [`bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17192):**

  ```lm2
  number.real\libbf\bfdec_get_int32(input_pres input_a)
  ```

  <a id="worked-capi_bbefd6dc01cb1250"></a>
  **Пример на LMX · `bfdec_get_int32`**

  Сверим ответ `bfdec_get_int32` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libbf\bfdec_get_int32(pres a), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [libbf.c:7138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7138)

  Источник: [libbf.c:7136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7136) · [libbf.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-519) · [LMX adapter: number.lm2:17183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17183)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_bbefd6dc01cb1250).

  <a id="reading-method-capi_bbefd6dc01cb1250"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L15988)

  для отладки

  **Форма вызова [`bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L15988):**

  ```lm2
  number.real\libbf\bfdec_print_str(input_str input_a)
  ```

  **Реализация C:** [libbf.c:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6252)

  Источник: [libbf.c:6251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6251) · [libbf.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-530) · [LMX adapter: number.lm2:15981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15981)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_d518c77c391450a3).

  <a id="reading-method-capi_d518c77c391450a3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L16947)

  **Форма вызова [`bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L16947):**

  ```lm2
  number.real\libbf\bfdec_set(input_r input_a)
  ```

  **Реализация в заголовке:** [libbf.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-467) · [LMX adapter: number.lm2:16940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16940)

  Источник: [libbf.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-467) · [LMX adapter: number.lm2:16940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16940)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_3e68d59ab265b450).

  <a id="reading-method-capi_3e68d59ab265b450"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16826)

  **Форма вызова [`bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16826):**

  ```lm2
  number.real\libbf\bfdec_set_inf(input_r input_is_neg)
  ```

  **Реализация в заголовке:** [libbf.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-463) · [LMX adapter: number.lm2:16820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16820)

  Источник: [libbf.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-463) · [LMX adapter: number.lm2:16820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16820)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_d223ca9914128778).

  <a id="reading-method-capi_d223ca9914128778"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17444)

  **Форма вызова [`bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17444):**

  ```lm2
  number.real\libbf\bfdec_set_nan(input_r)
  ```

  **Реализация в заголовке:** [libbf.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-455) · [LMX adapter: number.lm2:17430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17430)

  Источник: [libbf.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-455) · [LMX adapter: number.lm2:17430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17430)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_9dac58158323e931).

  <a id="reading-method-capi_9dac58158323e931"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L16856)

  **Форма вызова [`bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L16856):**

  ```lm2
  number.real\libbf\bfdec_set_si(input_r input_a)
  ```

  **Реализация C:** [libbf.c:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6570)

  Источник: [libbf.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-453) · [LMX adapter: number.lm2:16849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16849)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_7991ddc3b763cefa).

  <a id="reading-method-capi_7991ddc3b763cefa"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L17090)

  **Форма вызова [`bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L17090):**

  ```lm2
  number.real\libbf\bfdec_set_ui(input_r input_a)
  ```

  **Реализация C:** [libbf.c:6538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6538)

  Источник: [libbf.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-452) · [LMX adapter: number.lm2:17083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17083)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_cf16cf534f9875f5).

  <a id="reading-method-capi_cf16cf534f9875f5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16832)

  **Форма вызова [`bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16832):**

  ```lm2
  number.real\libbf\bfdec_set_zero(input_r input_is_neg)
  ```

  **Реализация в заголовке:** [libbf.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-459) · [LMX adapter: number.lm2:16820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16820)

  Источник: [libbf.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-459) · [LMX adapter: number.lm2:16820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16820)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_84db3940ff82e735).

  <a id="reading-method-capi_84db3940ff82e735"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L16742)

  преобразовать десятичное число float в двоичное float.

  **Форма вызова [`bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L16742):**

  ```lm2
  number.real\libbf\bfdec_to_f(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7217)

  Источник: [libbf.c:7216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7216) · [libbf.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-525) · [LMX adapter: number.lm2:16730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16730)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4fba6d3872f296b5).

  <a id="reading-method-capi_4fba6d3872f296b5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Числа для сравнения или проверки свойства. |
| `val`, `min_val`, `max_val`, `res` | Малое значение, границы интервала и отдельное место результата в соответствующих формах. |

- [`number.real\cmp`](../../docs/core_catalog/bindings/number.lm2#L17495)

  Стандартное сравнение с плавающей запятой: возвращает 2, если один из операндов имеет значение NaN (неупорядоченный) или -1, 0, 1 , в зависимости от порядка, предполагающего -0 == +0.

  **Форма вызова [`bf_cmp`](../../docs/core_catalog/bindings/number.lm2#L17495):**

  ```lm2
  number.real\libbf\cmp(input_a input_b)
  ```

  **Реализация C:** [libbf.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-806)

  Источник: [libbf.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-803) · [libbf.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-266) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_da0b7b16007e4fd2).

  <a id="reading-method-capi_da0b7b16007e4fd2"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17501)

  **Форма вызова [`bf_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17501):**

  ```lm2
  number.real\libbf\cmp_eq(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-267) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  Источник: [libbf.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-267) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_72d483ccc0f6925a).

  <a id="reading-method-capi_72d483ccc0f6925a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17508)

  Полный порядок: -0 < 0, NaN == NaN и NaN больше всех остальных чисел.

  **Форма вызова [`bf_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17508):**

  ```lm2
  number.real\libbf\cmp_full(input_a input_b)
  ```

  **Реализация C:** [libbf.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-782)

  Источник: [libbf.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-781) · [libbf.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-265) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_6e56743d98b2dc2f).

  <a id="reading-method-capi_6e56743d98b2dc2f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17514)

  **Форма вызова [`bf_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17514):**

  ```lm2
  number.real\libbf\cmp_le(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-272) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  Источник: [libbf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-272) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_e0ed8d93d89cac66).

  <a id="reading-method-capi_e0ed8d93d89cac66"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17520)

  **Форма вызова [`bf_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17520):**

  ```lm2
  number.real\libbf\cmp_lt(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-277) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  Источник: [libbf.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-277) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_18388a5dd92e3c90).

  <a id="reading-method-capi_18388a5dd92e3c90"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\cmpu`](../../docs/core_catalog/bindings/number.lm2#L17527)

  сравните абсолютное значение 'a' и 'b'. Верните < 0, если a < b, 0, если a = b, и > 0 в противном случае.

  **Форма вызова [`bf_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17527):**

  ```lm2
  number.real\libbf\cmpu(input_a input_b)
  ```

  **Реализация C:** [libbf.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-756)

  Источник: [libbf.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-754) · [libbf.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-264) · [LMX adapter: number.lm2:17487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_d932f4d8cc7c673e).

  <a id="reading-method-capi_d932f4d8cc7c673e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\is_finite`](../../docs/core_catalog/bindings/number.lm2#L17463)

  **Форма вызова [`bf_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17463):**

  ```lm2
  number.real\libbf\is_finite(input_a)
  ```

  **Реализация в заголовке:** [libbf.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-234) · [LMX adapter: number.lm2:17458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17458)

  Источник: [libbf.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-234) · [LMX adapter: number.lm2:17458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_858e9215d96658f9).

  <a id="reading-method-capi_858e9215d96658f9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\is_nan`](../../docs/core_catalog/bindings/number.lm2#L17468)

  **Форма вызова [`bf_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17468):**

  ```lm2
  number.real\libbf\is_nan(input_a)
  ```

  <a id="worked-capi_b7b6b7def5381422"></a>
  **Пример на LMX · `bf_is_nan`**

  Сверим ответ `is_nan` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libbf\is_nan(a), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [libbf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-239) · [LMX adapter: number.lm2:17458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17458)

  Источник: [libbf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-239) · [LMX adapter: number.lm2:17458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b7b6b7def5381422).

  <a id="reading-method-capi_b7b6b7def5381422"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\is_zero`](../../docs/core_catalog/bindings/number.lm2#L17473)

  **Форма вызова [`bf_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17473):**

  ```lm2
  number.real\libbf\is_zero(input_a)
  ```

  **Реализация в заголовке:** [libbf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-244) · [LMX adapter: number.lm2:17458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17458)

  Источник: [libbf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-244) · [LMX adapter: number.lm2:17458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_68347bd44ec60f0b).

  <a id="reading-method-capi_68347bd44ec60f0b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\isqrt`](../../docs/core_catalog/bindings/number.lm2#L15951)

  возвратный этаж(кв.(а))

  **Форма вызова [`bf_isqrt`](../../docs/core_catalog/bindings/number.lm2#L15951):**

  ```lm2
  number.real\libbf\isqrt(input_a)
  ```

  **Реализация C:** [libbf.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1950)

  Источник: [libbf.c:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1949) · [libbf.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-398) · [LMX adapter: number.lm2:15945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15945)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_345ed07460974413).

  <a id="reading-method-capi_345ed07460974413"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\max`](../../docs/core_catalog/bindings/number.lm2#L17598)

  **Форма вызова [`bf_max`](../../docs/core_catalog/bindings/number.lm2#L17598):**

  ```lm2
  number.real\libbf\max(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-178) · [LMX adapter: number.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17592)

  Источник: [libbf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-178) · [LMX adapter: number.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17592)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_5f942455c6375ec8).

  <a id="reading-method-capi_5f942455c6375ec8"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\min`](../../docs/core_catalog/bindings/number.lm2#L17604)

  **Форма вызова [`bf_min`](../../docs/core_catalog/bindings/number.lm2#L17604):**

  ```lm2
  number.real\libbf\min(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-186) · [LMX adapter: number.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17592)

  Источник: [libbf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-186) · [LMX adapter: number.lm2:17592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17592)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_ceea2093a7c26836).

  <a id="reading-method-capi_ceea2093a7c26836"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L17557)

  **Форма вызова [`bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L17557):**

  ```lm2
  number.real\libbf\bfdec_cmp(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-483) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  Источник: [libbf.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-483) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_68748a2e4fed1df8).

  <a id="reading-method-capi_68748a2e4fed1df8"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17563)

  **Форма вызова [`bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17563):**

  ```lm2
  number.real\libbf\bfdec_cmp_eq(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-487) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  Источник: [libbf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-487) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_daef5b9c45617055).

  <a id="reading-method-capi_daef5b9c45617055"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17569)

  **Форма вызова [`bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17569):**

  ```lm2
  number.real\libbf\bfdec_cmp_full(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-479) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  Источник: [libbf.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-479) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_c96fa220e2ed13c5).

  <a id="reading-method-capi_c96fa220e2ed13c5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17575)

  **Форма вызова [`bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17575):**

  ```lm2
  number.real\libbf\bfdec_cmp_le(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-491) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  Источник: [libbf.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-491) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_9ff606d07da55da3).

  <a id="reading-method-capi_9ff606d07da55da3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17581)

  **Форма вызова [`bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17581):**

  ```lm2
  number.real\libbf\bfdec_cmp_lt(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-495) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  Источник: [libbf.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-495) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_7c021c27ea610efb).

  <a id="reading-method-capi_7c021c27ea610efb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17587)

  **Форма вызова [`bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17587):**

  ```lm2
  number.real\libbf\bfdec_cmpu(input_a input_b)
  ```

  **Реализация в заголовке:** [libbf.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-475) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  Источник: [libbf.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-475) · [LMX adapter: number.lm2:17551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17551)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_0eee2c75869d4b56).

  <a id="reading-method-capi_0eee2c75869d4b56"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17537)

  **Форма вызова [`bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17537):**

  ```lm2
  number.real\libbf\bfdec_is_finite(input_a)
  ```

  **Реализация в заголовке:** [libbf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-432) · [LMX adapter: number.lm2:17532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17532)

  Источник: [libbf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-432) · [LMX adapter: number.lm2:17532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17532)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_1c24b4caa6fbd56d).

  <a id="reading-method-capi_1c24b4caa6fbd56d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17542)

  **Форма вызова [`bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17542):**

  ```lm2
  number.real\libbf\bfdec_is_nan(input_a)
  ```

  **Реализация в заголовке:** [libbf.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-437) · [LMX adapter: number.lm2:17532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17532)

  Источник: [libbf.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-437) · [LMX adapter: number.lm2:17532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17532)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_99e98c85bda73cb1).

  <a id="reading-method-capi_99e98c85bda73cb1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17547)

  **Форма вызова [`bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17547):**

  ```lm2
  number.real\libbf\bfdec_is_zero(input_a)
  ```

  **Реализация в заголовке:** [libbf.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-442) · [LMX adapter: number.lm2:17532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17532)

  Источник: [libbf.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-442) · [LMX adapter: number.lm2:17532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17532)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_63cae543134b0467).

  <a id="reading-method-capi_63cae543134b0467"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\clamp_int`](../../docs/core_catalog/bindings/number.lm2#L15940)

  **Форма вызова [`clamp_int`](../../docs/core_catalog/bindings/number.lm2#L15940):**

  ```lm2
  number.real\libbf\clamp_int(input_val input_min_val input_max_val)
  ```

  **Реализация в заголовке:** [cutils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-77) · [LMX adapter: number.lm2:15933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15933)

  Источник: [cutils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-77) · [LMX adapter: number.lm2:15933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15933)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_50ad8168b6ceb3ba).

  <a id="reading-method-capi_50ad8168b6ceb3ba"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\max_int`](../../docs/core_catalog/bindings/number.lm2#L15914)

  **Форма вызова [`max_int`](../../docs/core_catalog/bindings/number.lm2#L15914):**

  ```lm2
  number.real\libbf\max_int(input_a input_b)
  ```

  **Реализация в заголовке:** [cutils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-61) · [LMX adapter: number.lm2:15908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15908)

  Источник: [cutils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-61) · [LMX adapter: number.lm2:15908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15908)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_e2197016912d4fff).

  <a id="reading-method-capi_e2197016912d4fff"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\min_int`](../../docs/core_catalog/bindings/number.lm2#L15920)

  **Форма вызова [`min_int`](../../docs/core_catalog/bindings/number.lm2#L15920):**

  ```lm2
  number.real\libbf\min_int(input_a input_b)
  ```

  **Реализация в заголовке:** [cutils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-69) · [LMX adapter: number.lm2:15908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15908)

  Источник: [cutils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-69) · [LMX adapter: number.lm2:15908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15908)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_5b4d32ac5267f622).

  <a id="reading-method-capi_5b4d32ac5267f622"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L18162)

  сравнивает

  **Форма вызова [`mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L18162):**

  ```lm2
  number.real\libtomfloat\mpf_cmp(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_cmp.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=ru#line-15)

  Источник: [mpf_cmp.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=ru#line-1) · [tomfloat.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-80) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_48095c3c0ba9665c).

  <a id="reading-method-capi_48095c3c0ba9665c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L17980)

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  **Форма вызова [`mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L17980):**

  ```lm2
  number.real\libtomfloat\mpf_cmp_d(input_a input_b input_res)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_cmp_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=ru#line-15)

  Источник: [mpf_cmp_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=ru#line-1) · [tomfloat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-82) · [LMX adapter: number.lm2:17970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17970)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_2f9408b56a46ad38).

  <a id="reading-method-capi_2f9408b56a46ad38"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="example-capi_da0b7b16007e4fd2"></a>
### Пример на LMX · `bf_cmp`

В одном контексте LibBF создадим два числа и присвоим им 2 и 3. Проверим, расположены ли они по возрастанию.

```lm2
AscendingPair:
    const: first :@number.real\libbf\bf_t
    const: second :@number.real\libbf\bf_t
    return: int
    run:
        order :int number.real\libbf\cmp(first second)
        return: order < 0
```

Сравнение даёт −1, поэтому первое число меньше второго.

[`bf_cmp`](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_da0b7b16007e4fd2) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2#L64)

**Практические примеры**

- [Сохранение малого приращения](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#scenario-more_science_retain_tiny_increment)

<a id="example-capi_48095c3c0ba9665c"></a>
### Пример на LMX · `mpf_cmp`

Создадим два числа `mp_float` одинаковой точности со значениями 1 и 2. Сравним их средствами самой библиотеки.

```lm2
ComparePrecise:
    first :@number.real\libtomfloat\mp_float
    second :@number.real\libtomfloat\mp_float
    return: int
    run:
        return: number.real\libtomfloat\mpf_cmp(first second)
```

Отрицательный результат −1 ставит первое число перед вторым при сортировке по возрастанию.

[`mpf_cmp`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_48095c3c0ba9665c) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2#L64)

**Практические примеры**

- [Приращение в расширенной точности](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#scenario-more_science_extended_precision_increment)

<a id="purpose-arithmetic"></a>
## Арифметика


<a id="family-binary-2"></a>
### Двоичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `b1` | Входные операнды. В унарных `mpf_abs`/`mpf_neg`/`mpf_inv`/`mpf_sqr`, а также `mpf_mul_2`/`mpf_div_2`, аргумент `b` получает результат. |
| `r`, `c`, `q`, `pq` | `r` — результат libbf, `c` — результат бинарных операций LibTomFloat; в `divrem` аргументы `q`/`r` получают частное/остаток. `pq` получает младшие биты частного в `remquo`. `bf_neg` и `bf_mul_2exp` меняют `r` на месте. |
| `prec`, `flags`, `rnd_mode` | Точность в битах, флаги формата результата и режим округления; `rnd_mode` в делении определяет округление частного. |
| `T`, `radix`, `expn`, `e`, `a1`, `is_inv`, `is_ceil1` | В `mul_pow_radix` вычисляется `T × radix^expn`; в `mul_2exp` — `r × 2^e`. `mul_log2_radix` масштабирует `a1` через `log2(radix)` или обратный коэффициент (`is_inv`), с округлением вверх при `is_ceil1`. |
| `op1`, `op2`, `op1_size`, `op2_size`, `n`, `carry` | Для целых по машинным разрядам: входные массивы и длины в `limb_t`; `mp_add` читает по `n` разрядов и входной перенос `carry`. |
| `res`, `result`, `tab`, `tabr`, `taba` | `res`/`result` получают сумму/произведение; `mp_add_ui` изменяет `tab`. `mp_recip` читает `n` разрядов `taba` и пишет `n+1` разрядов в `tabr`. |

- [`number.real\add`](../../docs/core_catalog/bindings/number.lm2#L16628)

  **Форма вызова [`bf_add`](../../docs/core_catalog/bindings/number.lm2#L16628):**

  ```lm2
  number.real\libbf\add(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2225)

  Источник: [libbf.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-282) · [LMX adapter: number.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16616)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_40fbf3b4bdad0bea).

  <a id="reading-method-capi_40fbf3b4bdad0bea"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

  <a id="scenario-more_science_retain_tiny_increment"></a>
  **Сохранение малого приращения**

  При точности 256 бит вычислим (1+2⁻¹⁰⁰)−1. Приращение слишком мало, чтобы сохраняться при сложении с 1 в обычном binary64.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_libbf.lm2"

  RetainTinyIncrement:
      return: int
      run:
          context :number.real\libbf\bf_context_t
          number.real\libbf\bf_t: one epsilon sum difference
          number.real\context_init(@context numeric_extra_libbf.reallocator() 0)
          number.real\init(@context @one)
          number.real\init(@context @epsilon)
          number.real\init(@context @sum)
          number.real\init(@context @difference)
          standard.assert(number.real\set_ui(@one 1) = 0 && number.real\set_ui(@epsilon 1) = 0)
          standard.assert(number.real\mul_2exp(@epsilon, -100, 256, numeric_extra_libbf.roundToNearest()) = 0)
          standard.assert(number.real\add(@sum @one @epsilon 256 numeric_extra_libbf.roundToNearest()) = 0)
          standard.assert(number.real\sub(@difference @sum @one 256 numeric_extra_libbf.roundToNearest()) = 0)
          standard.assert(!number.real\is_zero(@difference) && number.real\cmp_eq(@difference @epsilon))
          number.real\delete(@difference)
          number.real\delete(@sum)
          number.real\delete(@epsilon)
          number.real\delete(@one)
          number.real\context_end(@context)
          standard.puts("256-bit real: (1 + 2^-100) - 1 = 2^-100")
          return: 0
  ```

  LibBF возвращает ненулевое значение, точно равное 2⁻¹⁰⁰. Проверим статусы операций, затем удалим числа и контекст выделения памяти.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.lm3&lang=ru&ref=main#line-1)

- [`number.real\add_si`](../../docs/core_catalog/bindings/number.lm2#L16471)

  **Форма вызова [`bf_add_si`](../../docs/core_catalog/bindings/number.lm2#L16471):**

  ```lm2
  number.real\libbf\add_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2267)

  Источник: [libbf.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-284) · [LMX adapter: number.lm2:16458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_11151dd089183532).

  <a id="reading-method-capi_11151dd089183532"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\div`](../../docs/core_catalog/bindings/number.lm2#L16637)

  **Форма вызова [`bf_div`](../../docs/core_catalog/bindings/number.lm2#L16637):**

  ```lm2
  number.real\libbf\div(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2237)

  Источник: [libbf.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-290) · [LMX adapter: number.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16616)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b8f10be2d77b158a).

  <a id="reading-method-capi_b8f10be2d77b158a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\divrem`](../../docs/core_catalog/bindings/number.lm2#L16430)

  деление и остаток.

  **Форма вызова [`bf_divrem`](../../docs/core_catalog/bindings/number.lm2#L16430):**

  ```lm2
  number.real\libbf\divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  rnd_mode — режим округления частного. Поддерживается дополнительный режим округления BF_RND_EUCLIDIAN.

  'q' — integer. 'r' округляется с помощью prec и flag (prec может быть BF_PREC_INF).

  </details>

  **Реализация C:** [libbf.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1751)

  Источник: [libbf.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1743) · [libbf.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-292) · [LMX adapter: number.lm2:16414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16414)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_1035c68376448cbb).

  <a id="reading-method-capi_1035c68376448cbb"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mul`](../../docs/core_catalog/bindings/number.lm2#L16646)

  **Форма вызова [`bf_mul`](../../docs/core_catalog/bindings/number.lm2#L16646):**

  ```lm2
  number.real\libbf\mul(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1541)

  Источник: [libbf.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-285) · [LMX adapter: number.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16616)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b8b79c72bfa05c6e).

  <a id="reading-method-capi_b8b79c72bfa05c6e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L16783)

  умножьте 'r' на 2^e

  **Форма вызова [`bf_mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L16783):**

  ```lm2
  number.real\libbf\mul_2exp(input_r input_e input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1625)

  Источник: [libbf.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1624) · [libbf.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-289) · [LMX adapter: number.lm2:16771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16771)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_30083e3c852a611f).

  <a id="reading-method-capi_30083e3c852a611f"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L17358)

  вычислить пол(a*b) или потолок(a*b) с b = log2(основание) или b=1/log2(основание). Для is_inv = 0, строгая точность не гарантируется, если основание системы счисления не является степенью двойки.

  **Форма вызова [`bf_mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L17358):**

  ```lm2
  number.real\libbf\mul_log2_radix(input_a1 input_radix input_is_inv input_is_ceil1)
  ```

  **Реализация C:** [libbf.c:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3334)

  Источник: [libbf.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3331) · [libbf.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-388) · [LMX adapter: number.lm2:17346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17346)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_20ae7197e6d55e04).

  <a id="reading-method-capi_20ae7197e6d55e04"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L16581)

  вычислить и округлить T * radix^expn.

  **Форма вызова [`bf_mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L16581):**

  ```lm2
  number.real\libbf\mul_pow_radix(input_r input_T input_radix input_expn input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2775)

  Источник: [libbf.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2774) · [libbf.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-325) · [LMX adapter: number.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16565)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_f8d9dbe3a5deb830).

  <a id="reading-method-capi_f8d9dbe3a5deb830"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mul_si`](../../docs/core_catalog/bindings/number.lm2#L16480)

  **Форма вызова [`bf_mul_si`](../../docs/core_catalog/bindings/number.lm2#L16480):**

  ```lm2
  number.real\libbf\mul_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2255)

  Источник: [libbf.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-287) · [LMX adapter: number.lm2:16458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16458)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_1c0a505e70244aa1).

  <a id="reading-method-capi_1c0a505e70244aa1"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mul_ui`](../../docs/core_catalog/bindings/number.lm2#L16725)

  **Форма вызова [`bf_mul_ui`](../../docs/core_catalog/bindings/number.lm2#L16725):**

  ```lm2
  number.real\libbf\mul_ui(input_r input_a input_b1 input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2243)

  Источник: [libbf.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-286) · [LMX adapter: number.lm2:16712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16712)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_692e7d836ebc10c9).

  <a id="reading-method-capi_692e7d836ebc10c9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\neg`](../../docs/core_catalog/bindings/number.lm2#L17410)

  **Форма вызова [`bf_neg`](../../docs/core_catalog/bindings/number.lm2#L17410):**

  ```lm2
  number.real\libbf\neg(input_r)
  ```

  **Реализация в заголовке:** [libbf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-229) · [LMX adapter: number.lm2:17401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17401)

  Источник: [libbf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-229) · [LMX adapter: number.lm2:17401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17401)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_3757aac35f030522).

  <a id="reading-method-capi_3757aac35f030522"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\rem`](../../docs/core_catalog/bindings/number.lm2#L16707)

  **Форма вызова [`bf_rem`](../../docs/core_catalog/bindings/number.lm2#L16707):**

  ```lm2
  number.real\libbf\rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  **Реализация C:** [libbf.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1845)

  Источник: [libbf.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-294) · [LMX adapter: number.lm2:16693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16693)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_2f8afe2a7c6198aa).

  <a id="reading-method-capi_2f8afe2a7c6198aa"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\remquo`](../../docs/core_catalog/bindings/number.lm2#L17293)

  **Форма вызова [`bf_remquo`](../../docs/core_catalog/bindings/number.lm2#L17293):**

  ```lm2
  number.real\libbf\remquo(input_pq input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  **Реализация C:** [libbf.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1866)

  Источник: [libbf.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-296) · [LMX adapter: number.lm2:17277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17277)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_8a660ec350654cc7).

  <a id="reading-method-capi_8a660ec350654cc7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\sub`](../../docs/core_catalog/bindings/number.lm2#L16655)

  **Форма вызова [`bf_sub`](../../docs/core_catalog/bindings/number.lm2#L16655):**

  ```lm2
  number.real\libbf\sub(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2231)

  Источник: [libbf.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-283) · [LMX adapter: number.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16616)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a57b85c5788a183e).

  <a id="reading-method-capi_a57b85c5788a183e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mp_add`](../../docs/core_catalog/bindings/number.lm2#L17235)

  **Форма вызова [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L17235):**

  ```lm2
  number.real\libbf\mp_add(input_res input_op1 input_op2 input_n input_carry)
  ```

  **Реализация C:** [libbf.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1042)

  Источник: [libbf.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-393) · [LMX adapter: number.lm2:17224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17224)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_8312182933c41b88).

  <a id="reading-method-capi_8312182933c41b88"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L17219)

  **Форма вызова [`mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L17219):**

  ```lm2
  number.real\libbf\mp_add_ui(input_tab input_b input_n)
  ```

  **Реализация C:** [libbf.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1060)

  Источник: [libbf.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-395) · [LMX adapter: number.lm2:17210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17210)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_f6eec8629a9d1111).

  <a id="reading-method-capi_f6eec8629a9d1111"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mp_mul`](../../docs/core_catalog/bindings/number.lm2#L16225)

  XXX: измените API, чтобы можно было распределить результат.

  **Форма вызова [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L16225):**

  ```lm2
  number.real\libbf\mp_mul(input_s input_result input_op1 input_op1_size input_op2 input_op2_size)
  ```

  **Реализация C:** [libbf.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1194)

  Источник: [libbf.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1193) · [libbf.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-390) · [LMX adapter: number.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16207)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_cdfa10d0667a4a68).

  <a id="reading-method-capi_cdfa10d0667a4a68"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mp_recip`](../../docs/core_catalog/bindings/number.lm2#L16202)

  вычислите r=B^(2*n)/a, например a*r < B^(2*n) < a*r + 2 с n >= 1. 'a' has n конечностей с a[n-1] >= B/2 и 'r' имеет n+1 ветвей с r[n] = 1.

  **Форма вызова [`mp_recip`](../../docs/core_catalog/bindings/number.lm2#L16202):**

  ```lm2
  number.real\libbf\mp_recip(input_s input_tabr input_taba input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. «Современная компьютерная арифметика» Ричарда П. Брента и Пола Циммермана, алгоритм 3.5.

  </details>

  **Реализация C:** [libbf.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1367)

  Источник: [libbf.c:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1362) · [libbf.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-397) · [LMX adapter: number.lm2:16188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16188)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_e648f88c0ca0576a).

  <a id="reading-method-capi_e648f88c0ca0576a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L18134)

  operator знаков

  **Форма вызова [`mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L18134):**

  ```lm2
  number.real\libtomfloat\mpf_abs(input_a input_b)
  ```

  <a id="worked-capi_87cafad4034d4a0a"></a>
  **Пример на LMX · `mpf_abs`**

  Сверим ответ `mpf_abs` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libtomfloat\mpf_abs(a b), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_abs.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=ru#line-15)

  Источник: [mpf_abs.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=ru#line-1) · [tomfloat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-62) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_87cafad4034d4a0a).

  <a id="reading-method-capi_87cafad4034d4a0a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_add`](../../docs/core_catalog/bindings/number.lm2#L18275)

  в = а + б

  **Форма вызова [`mpf_add`](../../docs/core_catalog/bindings/number.lm2#L18275):**

  ```lm2
  number.real\libtomfloat\mpf_add(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_add.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=ru#line-15)

  Источник: [mpf_add.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=ru#line-1) · [tomfloat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-69) · [LMX adapter: number.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_ffcea5ccf6129986).

  <a id="reading-method-capi_ffcea5ccf6129986"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

  <a id="scenario-more_science_extended_precision_increment"></a>
  **Приращение в расширенной точности**

  В LibTomFloat зададим 256 бит мантиссы и представим 2⁻¹⁰⁰ уменьшением двоичного показателя единицы. Прибавим это число к 1, затем вычтем 1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_libtomfloat.lm2"

  ExtendedPrecisionIncrement:
      return: int
      run:
          number.real\libtomfloat\mp_float: one epsilon sum difference
          standard.assert(number.real\mpf_init(@one 256) = numeric_extra_libtomfloat.okay() && number.real\mpf_init(@epsilon 256) = numeric_extra_libtomfloat.okay())
          standard.assert(number.real\mpf_init(@sum 256) = numeric_extra_libtomfloat.okay() && number.real\mpf_init(@difference 256) = numeric_extra_libtomfloat.okay())
          standard.assert(number.real\mpf_const_d(@one 1) = numeric_extra_libtomfloat.okay() && number.real\mpf_const_d(@epsilon 1) = numeric_extra_libtomfloat.okay())
          epsilon\exp := epsilon\exp - 100
          standard.assert(number.real\mpf_add(@one @epsilon @sum) = numeric_extra_libtomfloat.okay())
          standard.assert(number.real\mpf_sub(@sum @one @difference) = numeric_extra_libtomfloat.okay())
          standard.assert(number.real\mpf_cmp(@difference @epsilon) = numeric_extra_libtomfloat.equal())
          standard.assert(numeric_extra_libtomfloat.isZero(@difference) = numeric_extra_libtomfloat.no())
          number.real\mpf_clear(@difference)
          number.real\mpf_clear(@sum)
          number.real\mpf_clear(@epsilon)
          number.real\mpf_clear(@one)
          standard.puts("LibTomFloat: 2^-100 survives addition to and subtraction from 1")
          return: 0
  ```

  Восстановленное приращение точно совпадает с исходным ненулевым числом. Такой опыт проверяет сохранение разрядов, которые потерялись бы при binary64; все четыре числа освобождаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.lm3&lang=ru&ref=main#line-1)

- [`number.real\mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L17995)

  в = а + б

  **Форма вызова [`mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L17995):**

  ```lm2
  number.real\libtomfloat\mpf_add_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_add_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=ru#line-15)

  Источник: [mpf_add_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=ru#line-1) · [tomfloat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-75) · [LMX adapter: number.lm2:17985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17985)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_f44fa6912feb2c9e).

  <a id="reading-method-capi_f44fa6912feb2c9e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_div`](../../docs/core_catalog/bindings/number.lm2#L18283)

  с = а/б

  **Форма вызова [`mpf_div`](../../docs/core_catalog/bindings/number.lm2#L18283):**

  ```lm2
  number.real\libtomfloat\mpf_div(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_div.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=ru#line-15)

  Источник: [mpf_div.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=ru#line-1) · [tomfloat.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-72) · [LMX adapter: number.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_03ccb17d61954630).

  <a id="reading-method-capi_03ccb17d61954630"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L18176)

  б = а/2

  **Форма вызова [`mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L18176):**

  ```lm2
  number.real\libtomfloat\mpf_div_2(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_div_2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=ru#line-15)

  Источник: [mpf_div_2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=ru#line-1) · [tomfloat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-68) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_0aa63fe908b6a181).

  <a id="reading-method-capi_0aa63fe908b6a181"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L18003)

  с = а/б

  **Форма вызова [`mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L18003):**

  ```lm2
  number.real\libtomfloat\mpf_div_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_div_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=ru#line-15)

  Источник: [mpf_div_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=ru#line-1) · [tomfloat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-78) · [LMX adapter: number.lm2:17985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17985)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_2744afd3163b7aa4).

  <a id="reading-method-capi_2744afd3163b7aa4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L18197)

  б = 1/а

  **Форма вызова [`mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L18197):**

  ```lm2
  number.real\libtomfloat\mpf_inv(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить 1/x по (1/sqrt(x))^2

  </details>

  **Реализация C:** [mpf_inv.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=ru#line-16)

  Источник: [mpf_inv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=ru#line-15) · [tomfloat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-90) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_19dc811c7ef17da6).

  <a id="reading-method-capi_19dc811c7ef17da6"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L18291)

  в = а * б

  **Форма вызова [`mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L18291):**

  ```lm2
  number.real\libtomfloat\mpf_mul(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_mul.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=ru#line-15)

  Источник: [mpf_mul.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=ru#line-1) · [tomfloat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-71) · [LMX adapter: number.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_2186c8ebda070eb5).

  <a id="reading-method-capi_2186c8ebda070eb5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L18218)

  базовая математика

  **Форма вызова [`mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L18218):**

  ```lm2
  number.real\libtomfloat\mpf_mul_2(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_mul_2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=ru#line-15)

  Источник: [mpf_mul_2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=ru#line-1) · [tomfloat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-66) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_e6f12c286aebde9a).

  <a id="reading-method-capi_e6f12c286aebde9a"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L18011)

  в = а * б

  **Форма вызова [`mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L18011):**

  ```lm2
  number.real\libtomfloat\mpf_mul_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_mul_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=ru#line-15)

  Источник: [mpf_mul_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=ru#line-1) · [tomfloat.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-77) · [LMX adapter: number.lm2:17985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17985)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_e6c67d24cd0d5706).

  <a id="reading-method-capi_e6c67d24cd0d5706"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L18225)

  отрицание

  **Форма вызова [`mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L18225):**

  ```lm2
  number.real\libtomfloat\mpf_neg(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_neg.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=ru#line-15)

  Источник: [mpf_neg.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=ru#line-1) · [tomfloat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-64) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_9df98605170586f7).

  <a id="reading-method-capi_9df98605170586f7"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L18239)

  б = а^2

  **Форма вызова [`mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L18239):**

  ```lm2
  number.real\libtomfloat\mpf_sqr(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_sqr.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=ru#line-15)

  Источник: [mpf_sqr.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=ru#line-1) · [tomfloat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-73) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_f6f51896f924bded).

  <a id="reading-method-capi_f6f51896f924bded"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L18307)

  в = а - б

  **Форма вызова [`mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L18307):**

  ```lm2
  number.real\libtomfloat\mpf_sub(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_sub.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=ru#line-15)

  Источник: [mpf_sub.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=ru#line-1) · [tomfloat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-70) · [LMX adapter: number.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_12cbe832d8704371).

  <a id="reading-method-capi_12cbe832d8704371"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L18019)

  в = а - б

  **Форма вызова [`mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L18019):**

  ```lm2
  number.real\libtomfloat\mpf_sub_d(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_sub_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=ru#line-15)

  Источник: [mpf_sub_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=ru#line-1) · [tomfloat.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-76) · [LMX adapter: number.lm2:17985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17985)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_82f606dc7085092e).

  <a id="reading-method-capi_82f606dc7085092e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="family-decimal-2"></a>
### Десятичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `b1` | Входные десятичные числа; `b1` — обычное целое для смешанных операций. |
| `r`, `q` | Результат; `divrem` записывает частное в `q`, остаток в `r`. `bfdec_neg` меняет знак `r` на месте. |
| `prec` | Точность результата в десятичных цифрах. |
| `flags`, `rnd_mode` | Режим округления и ограничения представления результата. |

- [`number.real\bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L17032)

  **Форма вызова [`bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L17032):**

  ```lm2
  number.real\libbf\bfdec_add(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:6709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6709)

  Источник: [libbf.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-500) · [LMX adapter: number.lm2:17020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17020)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_b935cc3e8bb22c57).

  <a id="reading-method-capi_b935cc3e8bb22c57"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L16975)

  **Форма вызова [`bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L16975):**

  ```lm2
  number.real\libbf\bfdec_add_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:6795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6795)

  Источник: [libbf.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-504) · [LMX adapter: number.lm2:16962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16962)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4f2f6e001edf7d6d).

  <a id="reading-method-capi_4f2f6e001edf7d6d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L17041)

  **Форма вызова [`bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L17041):**

  ```lm2
  number.real\libbf\bfdec_div(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:6901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6901)

  Источник: [libbf.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-510) · [LMX adapter: number.lm2:17020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17020)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_6dd19e96cf628012).

  <a id="reading-method-capi_6dd19e96cf628012"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L16918)

  деление и остаток.

  **Форма вызова [`bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L16918):**

  ```lm2
  number.real\libbf\bfdec_divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  rnd_mode — режим округления частного. Поддерживается дополнительный режим округления BF_RND_EUCLIDIAN.

  'q' — integer. 'r' округляется с помощью prec и flag (prec может быть BF_PREC_INF).

  </details>

  **Реализация C:** [libbf.c:6931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6931)

  Источник: [libbf.c:6923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6923) · [libbf.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-512) · [LMX adapter: number.lm2:16902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16902)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_edd2de0aa5e8c2c8).

  <a id="reading-method-capi_edd2de0aa5e8c2c8"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L17050)

  **Форма вызова [`bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L17050):**

  ```lm2
  number.real\libbf\bfdec_mul(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6723)

  Источник: [libbf.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-506) · [LMX adapter: number.lm2:17020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17020)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_f0bdfa54c8acb96c).

  <a id="reading-method-capi_f0bdfa54c8acb96c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L16984)

  **Форма вызова [`bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L16984):**

  ```lm2
  number.real\libbf\bfdec_mul_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:6783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6783)

  Источник: [libbf.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-508) · [LMX adapter: number.lm2:16962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16962)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_8d9f06075530acf5).

  <a id="reading-method-capi_8d9f06075530acf5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L17439)

  **Форма вызова [`bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L17439):**

  ```lm2
  number.real\libbf\bfdec_neg(input_r)
  ```

  <a id="worked-capi_ec0d3338f87c168e"></a>
  **Пример на LMX · `bfdec_neg`**

  Посчитаем вызовы `bfdec_neg` при обработке очередного элемента.

  ```lm2
  if: hasItem
      number.real\libbf\bfdec_neg(r)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [libbf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-427) · [LMX adapter: number.lm2:17430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17430)

  Источник: [libbf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-427) · [LMX adapter: number.lm2:17430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17430)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_ec0d3338f87c168e).

  <a id="reading-method-capi_ec0d3338f87c168e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L17078)

  **Форма вызова [`bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L17078):**

  ```lm2
  number.real\libbf\bfdec_rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  **Реализация C:** [libbf.c:7036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7036)

  Источник: [libbf.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-514) · [LMX adapter: number.lm2:17064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17064)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_5db9bb540f23fe41).

  <a id="reading-method-capi_5db9bb540f23fe41"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L17059)

  **Форма вызова [`bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L17059):**

  ```lm2
  number.real\libbf\bfdec_sub(input_r input_a input_b input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:6716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6716)

  Источник: [libbf.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-502) · [LMX adapter: number.lm2:17020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17020)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4d2a7af96201d181).

  <a id="reading-method-capi_4d2a7af96201d181"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные целочисленные значения. `clz32`/`clz64` и `ctz32`/`ctz64` принимают машинное слово `a`. |
| `r` | Результат побитовой операции над `a` и `b`. |

- [`number.real\logic_or`](../../docs/core_catalog/bindings/number.lm2#L16603)

  'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

  **Форма вызова [`bf_logic_or`](../../docs/core_catalog/bindings/number.lm2#L16603):**

  ```lm2
  number.real\libbf\logic_or(input_r input_a input_b)
  ```

  **Реализация C:** [libbf.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2428)

  Источник: [libbf.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2427) · [libbf.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-304) · [LMX adapter: number.lm2:16586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16586)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_bb593c1ff96d9cfd).

  <a id="reading-method-capi_bb593c1ff96d9cfd"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\logic_and`](../../docs/core_catalog/bindings/number.lm2#L16595)

  'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

  **Форма вызова [`bf_logic_and`](../../docs/core_catalog/bindings/number.lm2#L16595):**

  ```lm2
  number.real\libbf\logic_and(input_r input_a input_b)
  ```

  **Реализация C:** [libbf.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2440)

  Источник: [libbf.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2439) · [libbf.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-306) · [LMX adapter: number.lm2:16586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16586)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_6cba8d131c3a6d77).

  <a id="reading-method-capi_6cba8d131c3a6d77"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\logic_xor`](../../docs/core_catalog/bindings/number.lm2#L16611)

  'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

  **Форма вызова [`bf_logic_xor`](../../docs/core_catalog/bindings/number.lm2#L16611):**

  ```lm2
  number.real\libbf\logic_xor(input_r input_a input_b)
  ```

  **Реализация C:** [libbf.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2434)

  Источник: [libbf.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2433) · [libbf.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-305) · [LMX adapter: number.lm2:16586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16586)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a4d27fb2ccb12955).

  <a id="reading-method-capi_a4d27fb2ccb12955"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\clz32`](../../docs/core_catalog/bindings/number.lm2#L17615)

  предупреждение: не определено, если a = 0

  **Форма вызова [`clz32`](../../docs/core_catalog/bindings/number.lm2#L17615):**

  ```lm2
  number.real\libbf\clz32(input_a)
  ```

  <a id="worked-capi_a78e57fb2a55e230"></a>
  **Пример на LMX · `clz32`**

  Сколько двоичных цифр требуется для числа 37? Из длины 32-битного слова вычтем число начальных нулей.

  ```lm2
  value :uint 37
  digits :int (32 - number.real\libbf\clz32(value))
  ```

  Запись 100101 занимает шесть разрядов.

  **Реализация в заголовке:** [cutils.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-88) · [LMX adapter: number.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17609)

  Источник: [cutils.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-87) · [LMX adapter: number.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17609) · [cutils.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-88) · [LMX adapter: number.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17609)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a78e57fb2a55e230).

  <a id="reading-method-capi_a78e57fb2a55e230"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\clz64`](../../docs/core_catalog/bindings/number.lm2#L17632)

  предупреждение: не определено, если a = 0

  **Форма вызова [`clz64`](../../docs/core_catalog/bindings/number.lm2#L17632):**

  ```lm2
  number.real\libbf\clz64(input_a)
  ```

  **Реализация в заголовке:** [cutils.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-94) · [LMX adapter: number.lm2:17626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17626)

  Источник: [cutils.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-93) · [LMX adapter: number.lm2:17626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17626) · [cutils.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-94) · [LMX adapter: number.lm2:17626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17626)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_94c0b73bb37c7b47).

  <a id="reading-method-capi_94c0b73bb37c7b47"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\ctz32`](../../docs/core_catalog/bindings/number.lm2#L17621)

  предупреждение: не определено, если a = 0

  **Форма вызова [`ctz32`](../../docs/core_catalog/bindings/number.lm2#L17621):**

  ```lm2
  number.real\libbf\ctz32(input_a)
  ```

  **Реализация в заголовке:** [cutils.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-100) · [LMX adapter: number.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17609)

  Источник: [cutils.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-99) · [LMX adapter: number.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17609) · [cutils.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-100) · [LMX adapter: number.lm2:17609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17609)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_aa932435fa2a5e51).

  <a id="reading-method-capi_aa932435fa2a5e51"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\ctz64`](../../docs/core_catalog/bindings/number.lm2#L17638)

  предупреждение: не определено, если a = 0

  **Форма вызова [`ctz64`](../../docs/core_catalog/bindings/number.lm2#L17638):**

  ```lm2
  number.real\libbf\ctz64(input_a)
  ```

  **Реализация в заголовке:** [cutils.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-106) · [LMX adapter: number.lm2:17626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17626)

  Источник: [cutils.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-105) · [LMX adapter: number.lm2:17626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17626) · [cutils.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-106) · [LMX adapter: number.lm2:17626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17626)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_94c5bffbfa030b78).

  <a id="reading-method-capi_94c5bffbfa030b78"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-rounding"></a>
## Округление и точность

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `r` | Число для нормализации или округления на месте; `bf_can_round` только проверяет `a`. |
| `prec`, `prec1`, `radix` | Точность: биты для двоичных libbf/LibTomFloat, десятичные цифры для `bfdec_*`. |
| `flags`, `rnd_mode` | Режим округления и границы представления результата. |
| `k` | В `bf_can_round` задаёт известную границу ошибки приближения: `\|точное − a\| ≤ 2^(EXP(a)−k)`. |

- [`number.real\can_round`](../../docs/core_catalog/bindings/number.lm2#L17148)

  XXX: проверьте случай, когда показатель степени будет увеличиваться за счет округления.

  **Форма вызова [`bf_can_round`](../../docs/core_catalog/bindings/number.lm2#L17148):**

  ```lm2
  number.real\libbf\can_round(input_a input_prec input_rnd_mode input_k)
  ```

  **Реализация C:** [libbf.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-649)

  Источник: [libbf.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-647) · [libbf.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-387) · [LMX adapter: number.lm2:17136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17136)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_1f94194f44ff425d).

  <a id="reading-method-capi_1f94194f44ff425d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.real\normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16380)

  'r' должно быть конечным числом.

  **Форма вызова [`bf_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16380):**

  ```lm2
  number.real\libbf\normalize_and_round(input_r input_prec1 input_flags)
  ```

  **Реализация C:** [libbf.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-610)

  Источник: [libbf.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-609) · [libbf.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-386) · [LMX adapter: number.lm2:16370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16370)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_af2ec6c129d47d06).

  <a id="reading-method-capi_af2ec6c129d47d06"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.real\rint`](../../docs/core_catalog/bindings/number.lm2#L16318)

  округление до integer с бесконечной точностью

  **Форма вызова [`bf_rint`](../../docs/core_catalog/bindings/number.lm2#L16318):**

  ```lm2
  number.real\libbf\rint(input_r input_rnd_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать в integer (бесконечная точность)

  </details>

  **Реализация C:** [libbf.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2318)

  Источник: [libbf.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2317) · [libbf.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-298) · [LMX adapter: number.lm2:16310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16310)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_75fbac45f1fa7937).

  <a id="reading-method-capi_75fbac45f1fa7937"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\round`](../../docs/core_catalog/bindings/number.lm2#L16394)

  Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

  **Форма вызова [`bf_round`](../../docs/core_catalog/bindings/number.lm2#L16394):**

  ```lm2
  number.real\libbf\round(input_r input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-685)

  Источник: [libbf.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-684) · [libbf.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-300) · [LMX adapter: number.lm2:16384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16384)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_91408160fff3fef6).

  <a id="reading-method-capi_91408160fff3fef6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16883)

  'r' должно быть конечным числом. Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

  **Форма вызова [`bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16883):**

  ```lm2
  number.real\libbf\bfdec_normalize_and_round(input_r input_prec1 input_flags)
  ```

  **Реализация C:** [libbf.c:6509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6509)

  Источник: [libbf.c:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6508) · [libbf.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-535) · [LMX adapter: number.lm2:16873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16873)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_2b573dc88d5868fd).

  <a id="reading-method-capi_2b573dc88d5868fd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.real\bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L16844)

  преобразовать в integer (бесконечная точность)

  **Форма вызова [`bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L16844):**

  ```lm2
  number.real\libbf\bfdec_rint(input_r input_rnd_mode)
  ```

  **Реализация C:** [libbf.c:7049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7049)

  Источник: [libbf.c:7048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7048) · [libbf.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-516) · [LMX adapter: number.lm2:16836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16836)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a50ce035e8b8625f).

  <a id="reading-method-capi_a50ce035e8b8625f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L16897)

  Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

  **Форма вызова [`bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L16897):**

  ```lm2
  number.real\libbf\bfdec_round(input_r input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:6501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6501)

  Источник: [libbf.c:6500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6500) · [libbf.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-518) · [LMX adapter: number.lm2:16887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16887)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4e67051435674471).

  <a id="reading-method-capi_4e67051435674471"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.real\mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L18114)

  сопровождающие/разное

  **Форма вызова [`mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L18114):**

  ```lm2
  number.real\libtomfloat\mpf_normalize(input_a)
  ```

  <a id="worked-capi_84d532432567cdf5"></a>
  **Пример на LMX · `mpf_normalize`**

  Сверим ответ `mpf_normalize` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libtomfloat\mpf_normalize(a), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_normalize.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=ru#line-15)

  Источник: [mpf_normalize.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=ru#line-1) · [tomfloat.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-37) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_84d532432567cdf5).

  <a id="reading-method-capi_84d532432567cdf5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L17934)

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  **Форма вызова [`mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L17934):**

  ```lm2
  number.real\libtomfloat\mpf_normalize_to(input_a input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_normalize_to.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=ru#line-15)

  Источник: [mpf_normalize_to.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=ru#line-1) · [tomfloat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-39) · [LMX adapter: number.lm2:17919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17919)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_936f2bedaf895c87).

  <a id="reading-method-capi_936f2bedaf895c87"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `x`, `y` | Исходное число; прямые тригонометрические функции принимают радианы, обратные возвращают радианы. `atan2` принимает координаты `y, x`. |
| `r`, `b` | Результат: `r` в libbf, `b` в LibTomFloat. |
| `prec`, `flags` | Точность libbf в битах, режим округления и ограничения представления. |

- [`number.real\acos`](../../docs/core_catalog/bindings/number.lm2#L16496)

  **Форма вызова [`bf_acos`](../../docs/core_catalog/bindings/number.lm2#L16496):**

  ```lm2
  number.real\libbf\acos(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:5298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5298)

  Источник: [libbf.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-414) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_d2d973366e726240).

  <a id="reading-method-capi_d2d973366e726240"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\asin`](../../docs/core_catalog/bindings/number.lm2#L16504)

  **Форма вызова [`bf_asin`](../../docs/core_catalog/bindings/number.lm2#L16504):**

  ```lm2
  number.real\libbf\asin(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5257)

  Источник: [libbf.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-413) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4f5d4530d6164277).

  <a id="reading-method-capi_4f5d4530d6164277"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\atan`](../../docs/core_catalog/bindings/number.lm2#L16512)

  **Форма вызова [`bf_atan`](../../docs/core_catalog/bindings/number.lm2#L16512):**

  ```lm2
  number.real\libbf\atan(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5136)

  Источник: [libbf.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-410) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_222a546fd2c86a66).

  <a id="reading-method-capi_222a546fd2c86a66"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\atan2`](../../docs/core_catalog/bindings/number.lm2#L16688)

  **Форма вызова [`bf_atan2`](../../docs/core_catalog/bindings/number.lm2#L16688):**

  ```lm2
  number.real\libbf\atan2(input_r input_y input_x input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:5220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5220)

  Источник: [libbf.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-411) · [LMX adapter: number.lm2:16676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16676)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_c922f0bed533db98).

  <a id="reading-method-capi_c922f0bed533db98"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\cos`](../../docs/core_catalog/bindings/number.lm2#L16520)

  **Форма вызова [`bf_cos`](../../docs/core_catalog/bindings/number.lm2#L16520):**

  ```lm2
  number.real\libbf\cos(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:4940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4940)

  Источник: [libbf.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-407) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_2c50a2d45866896e).

  <a id="reading-method-capi_2c50a2d45866896e"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\sin`](../../docs/core_catalog/bindings/number.lm2#L16544)

  **Форма вызова [`bf_sin`](../../docs/core_catalog/bindings/number.lm2#L16544):**

  ```lm2
  number.real\libbf\sin(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4974)

  Источник: [libbf.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-408) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_9bb0678881715dc8).

  <a id="reading-method-capi_9bb0678881715dc8"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\tan`](../../docs/core_catalog/bindings/number.lm2#L16560)

  **Форма вызова [`bf_tan`](../../docs/core_catalog/bindings/number.lm2#L16560):**

  ```lm2
  number.real\libbf\tan(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:5018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5018)

  Источник: [libbf.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-409) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_09b1affb58faf55d).

  <a id="reading-method-capi_09b1affb58faf55d"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L18141)

  б = акос(а)

  **Форма вызова [`mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L18141):**

  ```lm2
  number.real\libtomfloat\mpf_acos(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_acos.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=ru#line-15)

  Источник: [mpf_acos.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=ru#line-1) · [tomfloat.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-97) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_688b08b1817f98c5).

  <a id="reading-method-capi_688b08b1817f98c5"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L18148)

  б = асин(а)

  **Форма вызова [`mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L18148):**

  ```lm2
  number.real\libtomfloat\mpf_asin(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_asin.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=ru#line-15)

  Источник: [mpf_asin.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=ru#line-1) · [tomfloat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-98) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_e70f465842658115).

  <a id="reading-method-capi_e70f465842658115"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L18155)

  б = атан(а)

  **Форма вызова [`mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L18155):**

  ```lm2
  number.real\libtomfloat\mpf_atan(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  y = y - (tan(y) - x)/(tan(y+0.1)-tan(x))

  </details>

  **Реализация C:** [mpf_atan.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=ru#line-17)

  Источник: [mpf_atan.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=ru#line-15) · [tomfloat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-99) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_fc987d7507330bc2).

  <a id="reading-method-capi_fc987d7507330bc2"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L18169)

  Триг

  **Форма вызова [`mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L18169):**

  ```lm2
  number.real\libtomfloat\mpf_cos(input_a input_b)
  ```

  <a id="worked-capi_d5aa6643b3cc0f87"></a>
  **Пример на LMX · `mpf_cos`**

  Сверим ответ `mpf_cos` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libtomfloat\mpf_cos(a b), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  используя cos x == \sum_{n=0}^{\infty} ((-1)^n/(2n)) * x^2n

  </details>

  **Реализация C:** [mpf_cos.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=ru#line-16)

  Источник: [mpf_cos.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=ru#line-15) · [tomfloat.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-93) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_d5aa6643b3cc0f87).

  <a id="reading-method-capi_d5aa6643b3cc0f87"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L18232)

  б = грех(а)

  **Форма вызова [`mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L18232):**

  ```lm2
  number.real\libtomfloat\mpf_sin(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  используя sin x == \sum_{n=0}^{\infty} ((-1)^n/(2n+1)) * x^(2n+1)

  </details>

  **Реализация C:** [mpf_sin.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=ru#line-16)

  Источник: [mpf_sin.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=ru#line-15) · [tomfloat.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-95) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_466d7935555a7392).

  <a id="reading-method-capi_466d7935555a7392"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L18253)

  б = загар(а)

  **Форма вызова [`mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L18253):**

  ```lm2
  number.real\libtomfloat\mpf_tan(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  tan = sin/cos, возможно, исправим это позже

  </details>

  **Реализация C:** [mpf_tan.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=ru#line-16)

  Источник: [mpf_tan.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=ru#line-15) · [tomfloat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-96) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_d08816e66a905e52).

  <a id="reading-method-capi_d08816e66a905e52"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `x`, `y`, `b` | Исходное число или основание и показатель степени. В унарных LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt` аргумент `b` — назначение. |
| `r`, `c`, `rem1` | Результат libbf `r` или `mpf_pow` `c`; `bf_sqrtrem` отдельно пишет остаток в `rem1`. |
| `prec`, `flags` | Точность результата: биты для `bf_*`, десятичные цифры для `bfdec_*`; `flags` задаёт округление и границы представления. |
| `tabs`, `taba`, `n` | В `mp_sqrtrem` массив `taba` содержит 2n машинных разрядов входа; `tabs` получает n разрядов корня, а младшие разряды `taba` — остаток. |

- [`number.real\exp`](../../docs/core_catalog/bindings/number.lm2#L16528)

  **Форма вызова [`bf_exp`](../../docs/core_catalog/bindings/number.lm2#L16528):**

  ```lm2
  number.real\libbf\exp(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4397)

  Источник: [libbf.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-403) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_9bf952830b155e9c).

  <a id="reading-method-capi_9bf952830b155e9c"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\log`](../../docs/core_catalog/bindings/number.lm2#L16536)

  **Форма вызова [`bf_log`](../../docs/core_catalog/bindings/number.lm2#L16536):**

  ```lm2
  number.real\libbf\log(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:4527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4527)

  Источник: [libbf.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-404) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4d061f477eb79022).

  <a id="reading-method-capi_4d061f477eb79022"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\pow`](../../docs/core_catalog/bindings/number.lm2#L16672)

  prec = BF_PREC_INF принимается для целых чисел x и y и y >= 0

  **Форма вызова [`bf_pow`](../../docs/core_catalog/bindings/number.lm2#L16672):**

  ```lm2
  number.real\libbf\pow(input_r input_x input_y input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4653)

  Источник: [libbf.c:4652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4652) · [libbf.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-406) · [LMX adapter: number.lm2:16659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16659)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_0182f6ab12e9f336).

  <a id="reading-method-capi_0182f6ab12e9f336"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\sqrt`](../../docs/core_catalog/bindings/number.lm2#L16552)

  **Форма вызова [`bf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16552):**

  ```lm2
  number.real\libbf\sqrt(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2145)

  Источник: [libbf.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-302) · [LMX adapter: number.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_44c211ab62339d27).

  <a id="reading-method-capi_44c211ab62339d27"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16409)

  Целый квадратный корень с остатком. 'a' должно быть integer. r = Floor(sqrt(a)) и rem = a - r^2. BF_ST_INEXACT  устанавливается, если результат неточный. 'rem' может быть NULL, если остаток не нужен.

  **Форма вызова [`bf_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16409):**

  ```lm2
  number.real\libbf\sqrtrem(input_r input_rem1 input_a)
  ```

  **Реализация C:** [libbf.c:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2092)

  Источник: [libbf.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2089) · [libbf.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-301) · [LMX adapter: number.lm2:16399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16399)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_959def0550091688).

  <a id="reading-method-capi_959def0550091688"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L16999)

  степень до integer с бесконечной точностью

  **Форма вызова [`bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L16999):**

  ```lm2
  number.real\libbf\bfdec_pow_ui(input_r input_a input_b)
  ```

  **Реализация C:** [libbf.c:7186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7186)

  Источник: [libbf.c:7185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7185) · [libbf.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-520) · [LMX adapter: number.lm2:16989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16989)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_e451b242b811ff66).

  <a id="reading-method-capi_e451b242b811ff66"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L17015)

  **Форма вызова [`bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L17015):**

  ```lm2
  number.real\libbf\bfdec_sqrt(input_r input_a input_prec input_flags)
  ```

  **Реализация C:** [libbf.c:7054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7054)

  Источник: [libbf.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-517) · [LMX adapter: number.lm2:17004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17004)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a9964ff9e4118428).

  <a id="reading-method-capi_a9964ff9e4118428"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16242)

  Алгоритм из статьи "Karatsuba Square Root" Пола Циммермана, вдохновленный его реализацией GMP.

  **Форма вызова [`mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16242):**

  ```lm2
  number.real\libbf\mp_sqrtrem(input_s input_tabs input_taba input_n)
  ```

  **Реализация C:** [libbf.c:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2069)

  Источник: [libbf.c:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2067) · [libbf.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-396) · [LMX adapter: number.lm2:16230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16230)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_f9f1ec93d6bc034e).

  <a id="reading-method-capi_f9f1ec93d6bc034e"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L18183)

  Алгебра

  **Форма вызова [`mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L18183):**

  ```lm2
  number.real\libtomfloat\mpf_exp(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислите b = e^a, используя e^x == \sum_{n=0}^{\infty} {1 \over n!}x^n

  </details>

  **Реализация C:** [mpf_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=ru#line-17)

  Источник: [mpf_exp.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=ru#line-16) · [tomfloat.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-85) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_8cd3d17e7e95bc52).

  <a id="reading-method-capi_8cd3d17e7e95bc52"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L18204)

  б = 1/кв.(а)

  **Форма вызова [`mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L18204):**

  ```lm2
  number.real\libtomfloat\mpf_invsqrt(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  используя method Ньютонов, мы имеем 1/sqrt(x) = Y_{n+1} = y_n * ((3 - xy^2_n)/2)

  </details>

  **Реализация C:** [mpf_invsqrt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=ru#line-16)

  Источник: [mpf_invsqrt.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=ru#line-15) · [tomfloat.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-89) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_afce5d2174c7764a).

  <a id="reading-method-capi_afce5d2174c7764a"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L18211)

  б = ln а

  **Форма вызова [`mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L18211):**

  ```lm2
  number.real\libtomfloat\mpf_ln(input_a input_b)
  ```

  <a id="worked-capi_69c7250e3bd01b34"></a>
  **Пример на LMX · `mpf_ln`**

  Сверим ответ `mpf_ln` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libtomfloat\mpf_ln(a b), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используя приближение Ньютона y1 = y - (e^y - x)/e^y

  Который быстро сходится, и мы можем повторно использовать e^y, поэтому вычисляем его только один раз за цикл.

  </details>

  **Реализация C:** [mpf_ln.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=ru#line-22)

  Источник: [mpf_ln.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=ru#line-15) · [tomfloat.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-88) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_69c7250e3bd01b34).

  <a id="reading-method-capi_69c7250e3bd01b34"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L18299)

  с = а^б

  **Форма вызова [`mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L18299):**

  ```lm2
  number.real\libtomfloat\mpf_pow(input_a input_b input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  у нас есть e^x, так почему бы не написать a^b как e^(lna * b);-) w00t w00t

  </details>

  **Реализация C:** [mpf_pow.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=ru#line-16)

  Источник: [mpf_pow.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=ru#line-15) · [tomfloat.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-87) · [LMX adapter: number.lm2:18267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18267)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_b586c0bbce1f11e6).

  <a id="reading-method-capi_b586c0bbce1f11e6"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.real\mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L18246)

  б = кврт(а)

  **Форма вызова [`mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L18246):**

  ```lm2
  number.real\libtomfloat\mpf_sqrt(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить, используя sqrt(x) = y_{n+1} = 0.5 * (y_{n} + x/y_{n})

  </details>

  **Реализация C:** [mpf_sqrt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=ru#line-16)

  Источник: [mpf_sqrt.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=ru#line-15) · [tomfloat.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-91) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_82518e7ce3f7f104).

  <a id="reading-method-capi_82518e7ce3f7f104"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

<a id="purpose-context"></a>
## Контексты, память и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `s` | Контекст libbf, владеющий настройками выделения памяти и кэшем констант. |
| `a`, `r`, `src`, `dest` | Числа для инициализации, копирования или освобождения. |
| `radix`, `len`, `size`, `ptr` | В LibTomFloat `radix` — число битов мантиссы; `len`/`size` и `ptr` относятся к управлению памятью. |
| `realloc_func`, `realloc_opaque` | Функция перераспределения памяти контекста и её пользовательские данные. |

- [`number.real\clear_cache`](../../docs/core_catalog/bindings/number.lm2#L17391)

  свободная memory, выделенная для данных cache bf

  **Форма вызова [`bf_clear_cache`](../../docs/core_catalog/bindings/number.lm2#L17391):**

  ```lm2
  number.real\libbf\clear_cache(input_s)
  ```

  **Реализация C:** [libbf.c:4203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4203)

  Источник: [libbf.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-197) · [LMX adapter: number.lm2:17386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17386) · [libbf.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-198) · [LMX adapter: number.lm2:17386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17386)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_47bbd9dc90a56774).

  <a id="reading-method-capi_47bbd9dc90a56774"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\context_end`](../../docs/core_catalog/bindings/number.lm2#L17396)

  **Форма вызова [`bf_context_end`](../../docs/core_catalog/bindings/number.lm2#L17396):**

  ```lm2
  number.real\libbf\context_end(input_s)
  ```

  **Реализация C:** [libbf.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-197)

  Источник: [libbf.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-196) · [LMX adapter: number.lm2:17386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17386)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_4ed51b1f7bfdc6a8).

  <a id="reading-method-capi_4ed51b1f7bfdc6a8"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\context_init`](../../docs/core_catalog/bindings/number.lm2#L16160)

  **Форма вызова [`bf_context_init`](../../docs/core_catalog/bindings/number.lm2#L16160):**

  ```lm2
  number.real\libbf\context_init(input_s input_realloc_func input_realloc_opaque)
  ```

  **Реализация C:** [libbf.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-189)

  Источник: [libbf.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-194) · [LMX adapter: number.lm2:16151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16151)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_6ff60e60e0353b1c).

  <a id="reading-method-capi_6ff60e60e0353b1c"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\delete`](../../docs/core_catalog/bindings/number.lm2#L17405)

  **Форма вызова [`bf_delete`](../../docs/core_catalog/bindings/number.lm2#L17405):**

  ```lm2
  number.real\libbf\delete(input_r)
  ```

  **Реализация в заголовке:** [libbf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-220) · [LMX adapter: number.lm2:17401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17401)

  Источник: [libbf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-220) · [LMX adapter: number.lm2:17401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17401)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_487d280ed8a51e14).

  <a id="reading-method-capi_487d280ed8a51e14"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\free`](../../docs/core_catalog/bindings/number.lm2#L16132)

  **Форма вызова [`bf_free`](../../docs/core_catalog/bindings/number.lm2#L16132):**

  ```lm2
  number.real\libbf\free(input_s input_ptr)
  ```

  **Реализация в заголовке:** [libbf.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-211) · [LMX adapter: number.lm2:16126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16126)

  Источник: [libbf.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-211) · [LMX adapter: number.lm2:16126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16126)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a915f313b72729a0).

  <a id="reading-method-capi_a915f313b72729a0"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\init`](../../docs/core_catalog/bindings/number.lm2#L16171)

  **Форма вызова [`bf_init`](../../docs/core_catalog/bindings/number.lm2#L16171):**

  ```lm2
  number.real\libbf\init(input_s input_r)
  ```

  **Реализация C:** [libbf.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-202)

  Источник: [libbf.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-218) · [LMX adapter: number.lm2:16165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16165)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_7f930b09ea096b4e).

  <a id="reading-method-capi_7f930b09ea096b4e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\malloc`](../../docs/core_catalog/bindings/number.lm2#L16255)

  'size' должно быть != 0

  **Форма вызова [`bf_malloc`](../../docs/core_catalog/bindings/number.lm2#L16255):**

  ```lm2
  number.real\libbf\malloc(input_s input_size)
  ```

  **Реализация в заголовке:** [libbf.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-206) · [LMX adapter: number.lm2:16247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16247)

  Источник: [libbf.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-205) · [LMX adapter: number.lm2:16247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16247) · [libbf.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-206) · [LMX adapter: number.lm2:16247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16247)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_a9cb5a4804cd5372).

  <a id="reading-method-capi_a9cb5a4804cd5372"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\memcpy`](../../docs/core_catalog/bindings/number.lm2#L16453)

  **Форма вызова [`bf_memcpy`](../../docs/core_catalog/bindings/number.lm2#L16453):**

  ```lm2
  number.real\libbf\memcpy(input_r input_a)
  ```

  **Реализация в заголовке:** [libbf.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-249) · [LMX adapter: number.lm2:16447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16447)

  Источник: [libbf.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-249) · [LMX adapter: number.lm2:16447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16447)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_016aac46c700d1ac).

  <a id="reading-method-capi_016aac46c700d1ac"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\move`](../../docs/core_catalog/bindings/number.lm2#L17425)

  эквивалент bf_set(r, a); bf_delete(а)

  **Форма вызова [`bf_move`](../../docs/core_catalog/bindings/number.lm2#L17425):**

  ```lm2
  number.real\libbf\move(input_r input_a)
  ```

  **Реализация C:** [libbf.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-318)

  Источник: [libbf.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-317) · [libbf.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-260) · [LMX adapter: number.lm2:17419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17419)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_adc5f17dcd68908d).

  <a id="reading-method-capi_adc5f17dcd68908d"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\realloc`](../../docs/core_catalog/bindings/number.lm2#L16146)

  **Форма вызова [`bf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16146):**

  ```lm2
  number.real\libbf\realloc(input_s input_ptr input_size)
  ```

  **Реализация в заголовке:** [libbf.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-200) · [LMX adapter: number.lm2:16137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16137)

  Источник: [libbf.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-200) · [LMX adapter: number.lm2:16137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16137)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_de97c4bb9a40f8dc).

  <a id="reading-method-capi_de97c4bb9a40f8dc"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\resize`](../../docs/core_catalog/bindings/number.lm2#L16344)

  верните 0, если OK, -1 если ошибка распределения

  **Форма вызова [`bf_resize`](../../docs/core_catalog/bindings/number.lm2#L16344):**

  ```lm2
  number.real\libbf\resize(input_r input_len)
  ```

  <a id="worked-capi_0817dbcfc406c738"></a>
  **Пример на LMX · `bf_resize`**

  Сверим ответ `resize` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.real\libbf\resize(r len), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [libbf.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-212)

  Источник: [libbf.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-211) · [libbf.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-384) · [LMX adapter: number.lm2:16336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16336)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_0817dbcfc406c738).

  <a id="reading-method-capi_0817dbcfc406c738"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L17434)

  **Форма вызова [`bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L17434):**

  ```lm2
  number.real\libbf\bfdec_delete(input_r)
  ```

  **Реализация в заголовке:** [libbf.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-422) · [LMX adapter: number.lm2:17430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17430)

  Источник: [libbf.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-422) · [LMX adapter: number.lm2:17430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17430)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_cf1e4849947b38bf).

  <a id="reading-method-capi_cf1e4849947b38bf"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L16183)

  десятичная с плавающей запятой

  **Форма вызова [`bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L16183):**

  ```lm2
  number.real\libbf\bfdec_init(input_s input_r)
  ```

  **Реализация в заголовке:** [libbf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-418) · [LMX adapter: number.lm2:16176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16176)

  Источник: [libbf.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-416) · [LMX adapter: number.lm2:16176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16176) · [libbf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-418) · [LMX adapter: number.lm2:16176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16176)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_260405adae2be8c3).

  <a id="reading-method-capi_260405adae2be8c3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L16957)

  **Форма вызова [`bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L16957):**

  ```lm2
  number.real\libbf\bfdec_memcpy(input_r input_a)
  ```

  **Реализация в заголовке:** [libbf.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-447) · [LMX adapter: number.lm2:16951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16951)

  Источник: [libbf.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-447) · [LMX adapter: number.lm2:16951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16951)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_cc9862ef86beeb78).

  <a id="reading-method-capi_cc9862ef86beeb78"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L17453)

  **Форма вызова [`bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L17453):**

  ```lm2
  number.real\libbf\bfdec_move(input_r input_a)
  ```

  **Реализация в заголовке:** [libbf.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-471) · [LMX adapter: number.lm2:17448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17448)

  Источник: [libbf.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-471) · [LMX adapter: number.lm2:17448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17448)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_479c50cc8742a857).

  <a id="reading-method-capi_479c50cc8742a857"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L16868)

  **Форма вызова [`bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L16868):**

  ```lm2
  number.real\libbf\bfdec_resize(input_r input_len)
  ```

  **Реализация в заголовке:** [libbf.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-531) · [LMX adapter: number.lm2:16861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16861)

  Источник: [libbf.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-531) · [LMX adapter: number.lm2:16861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16861)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#method-capi_420dd0ba183f77a4).

  <a id="reading-method-capi_420dd0ba183f77a4"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L18123)

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  **Форма вызова [`mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L18123):**

  ```lm2
  number.real\libtomfloat\mpf_clear(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_clear.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=ru#line-15)

  Источник: [mpf_clear.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=ru#line-1) · [tomfloat.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-27) · [LMX adapter: number.lm2:18118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18118)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_20240fc501ba4d4f).

  <a id="reading-method-capi_20240fc501ba4d4f"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_clear_multi`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f1b4a09677d8ef8)

  **Форма вызова `mpf_clear_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mpf_clear_multi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear_multi.c&lang=ru#line-16)

  Источник: [tomfloat.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-30) · [Описание LMX: numeric_extra_libtomfloat.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=ru#line-50)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_2f1b4a09677d8ef8).

  <a id="reading-method-capi_2f1b4a09677d8ef8"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L18318)

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  **Форма вызова [`mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L18318):**

  ```lm2
  number.real\libtomfloat\mpf_copy(input_src input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_copy.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=ru#line-15)

  Источник: [mpf_copy.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=ru#line-1) · [tomfloat.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-34) · [LMX adapter: number.lm2:18311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18311)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_2f421e9a36dd92d9).

  <a id="reading-method-capi_2f421e9a36dd92d9"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L18263)

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  **Форма вызова [`mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L18263):**

  ```lm2
  number.real\libtomfloat\mpf_exch(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_exch.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=ru#line-15)

  Источник: [mpf_exch.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=ru#line-1) · [tomfloat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-35) · [LMX adapter: number.lm2:18257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18257)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_8c46b35b56ad2f9b).

  <a id="reading-method-capi_8c46b35b56ad2f9b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_init`](../../docs/core_catalog/bindings/number.lm2#L17927)

  инициализаторы

  **Форма вызова [`mpf_init`](../../docs/core_catalog/bindings/number.lm2#L17927):**

  ```lm2
  number.real\libtomfloat\mpf_init(input_a input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_init.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=ru#line-15)

  Источник: [mpf_init.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=ru#line-1) · [tomfloat.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-25) · [LMX adapter: number.lm2:17919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17919)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_8e03711a1c8704c5).

  <a id="reading-method-capi_8e03711a1c8704c5"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L18190)

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  **Форма вызова [`mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L18190):**

  ```lm2
  number.real\libtomfloat\mpf_init_copy(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_init_copy.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=ru#line-15)

  Источник: [mpf_init_copy.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=ru#line-1) · [tomfloat.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-32) · [LMX adapter: number.lm2:18127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18127)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_7311b870ffdbb78e).

  <a id="reading-method-capi_7311b870ffdbb78e"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_init_multi`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_b27014a0c9682c7b)

  **Форма вызова `mpf_init_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mpf_init_multi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_multi.c&lang=ru#line-16)

  Источник: [tomfloat.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-29) · [Описание LMX: numeric_extra_libtomfloat.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_b27014a0c9682c7b).

  <a id="reading-method-capi_b27014a0c9682c7b"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

- [`number.real\mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L18108)

  LibTomFloat, библиотека операций с плавающей запятой многократной точности

  **Форма вызова [`mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L18108):**

  ```lm2
  number.real\libtomfloat\mpf_iterations(input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

  Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

  Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

  Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **Реализация C:** [mpf_iterations.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=ru#line-15)

  Источник: [mpf_iterations.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=ru#line-1) · [tomfloat.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=ru#line-40) · [LMX adapter: number.lm2:18024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-18024)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#method-capi_582d2cacdc5ad7c3).

  <a id="reading-method-capi_582d2cacdc5ad7c3"></a>

  [По теме: Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
