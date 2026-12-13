# Арифметика

Арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Арифметика использует выбранную точность и режим округления. Обычное деление, целочисленное деление и остаток имеют разные результаты; FMA объединяет умножение и сложение с одним итоговым округлением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L3674) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L6937) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-arithmetic"></a>
## Арифметика


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4787)

  Вычислительный (результат — decDouble)

  **Форма вызова [`decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4787):**

  ```lm2
  number\decimal\decnumber\decDoubleAbs(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1069 (decFloatAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1069)

  Источник: [decDouble.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-82) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decDouble.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-83) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_884790423f84e797).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4608)

  **Форма вызова [`decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4608):**

  ```lm2
  number\decimal\decnumber\decDoubleAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1102 (decFloatAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102)

  Источник: [decDouble.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-84) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_36a4f31cea9c97bd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

  <a id="scenario-more_science_decimal_invoice"></a>
  **Точная сумма десятичных цен**

  Сложим цены 0,10 и 0,20 в десятичном формате decDouble. Контекст задаёт точность и правила округления.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_decnumber.lm2"

  DecimalInvoice:
      return: int
      run:
          number\decimal\decnumber\decContext: ctx
          number\decimal\decnumber\decDouble: a
          number\decimal\decnumber\decDouble: b
          number\decimal\decnumber\decDouble: total
          [25]char: text
          number\decimal\decContextDefault(@ctx DecNumberNative\decimal64Context())
          number\decimal\decDoubleFromString(@a "0.10" @ctx)
          number\decimal\decDoubleFromString(@b "0.20" @ctx)
          number\decimal\decDoubleAdd(@total @a @b @ctx)
          number\decimal\decDoubleToString(@total @text[0])
          Standard\assert(Standard\strcmp(@text[0] "0.30") = 0)
          Standard\assert(ctx\status = 0)
          Standard\puts("decimal total = 0.30")
          return: 0
  ```

  Получаем строку 0.30 без ошибки двоичного представления десятых; флаги контекста подтверждают точное вычисление.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.lm3&lang=ru&ref=main#line-1)

- [`number\decimal\decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4641)

  **Форма вызова [`decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4641):**

  ```lm2
  number\decimal\decnumber\decDoubleDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1963 (decFloatDivide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1963)

  Источник: [decDouble.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-86) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1955)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0f4ddd7d78ce7947).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4649)

  **Форма вызова [`decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4649):**

  ```lm2
  number\decimal\decnumber\decDoubleDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1979 (decFloatDivideInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1979)

  Источник: [decDouble.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-87) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5db588c0dbc6f3d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4591)

  **Форма вызова [`decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4591):**

  ```lm2
  number\decimal\decnumber\decDoubleFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [decBasic.c:1996 (decFloatFMA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1996)

  Источник: [decDouble.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:4578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4578) · [decBasic.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_12b474623e05e9f9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4794)

  **Форма вызова [`decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4794):**

  ```lm2
  number\decimal\decnumber\decDoubleInvert(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2339 (decFloatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2339)

  Источник: [decDouble.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-89) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_89b6ac35ada267f0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4689)

  **Форма вызова [`decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4689):**

  ```lm2
  number\decimal\decnumber\decDoubleMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2659 (decFloatMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2659)

  Источник: [decDouble.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6a4ee95e031186d8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4829)

  **Форма вызова [`decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4829):**

  ```lm2
  number\decimal\decnumber\decDoublePlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2879 (decFloatPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2879)

  Источник: [decDouble.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_738b98cc0c1c4be7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4721)

  **Форма вызова [`decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4721):**

  ```lm2
  number\decimal\decnumber\decDoubleRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3226 (decFloatRemainder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3226)

  Источник: [decDouble.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_378253727df59869).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4729)

  **Форма вызова [`decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4729):**

  ```lm2
  number\decimal\decnumber\decDoubleRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3243 (decFloatRemainderNear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3243)

  Источник: [decDouble.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e086ad74fbd2ba29).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4764)

  **Форма вызова [`decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4764):**

  ```lm2
  number\decimal\decnumber\decDoubleSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3457 (decFloatSubtract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3457)

  Источник: [decDouble.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f2a555bf957fcad1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L6480)

  **Форма вызова [`decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L6480):**

  ```lm2
  number\decimal\decnumber\decDoubleZero(input_arg1)
  ```

  <a id="worked-capi_c75196c69b78055a"></a>
  **Пример на LMX · `decDoubleZero`**

  Сохраним адрес, возвращённый `decDoubleZero`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleZero(inputDecDouble1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1760)

  Источник: [decDouble.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-80) · [Адаптер LMX: number.lm2:6475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6475) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1755)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c75196c69b78055a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `c`, `result`, `q`, `r` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L5264)

  operator и элементарные function

  **Форма вызова [`decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L5264):**

  ```lm2
  number\decimal\decnumber\decNumberAbs(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-727)

  Источник: [decNumber.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e79e3cdf0f5aa609).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L5026)

  Это просто вызывает процедуру, общую с Subtract.

  **Форма вызова [`decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L5026):**

  ```lm2
  number\decimal\decnumber\decNumberAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-759)

  Источник: [decNumber.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-758) · [decNumber.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2e1fc3233e6498ba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5076)

  **Форма вызова [`decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5076):**

  ```lm2
  number\decimal\decnumber\decNumberDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-980)

  Источник: [decNumber.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-973)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0f48797d23663d75).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5085)

  **Форма вызова [`decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5085):**

  ```lm2
  number\decimal\decnumber\decNumberDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1003)

  Источник: [decNumber.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_52429a8c0d43bf1f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L5009)

  **Форма вызова [`decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L5009):**

  ```lm2
  number\decimal\decnumber\decNumberFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [decNumber.c:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1092)

  Источник: [decNumber.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:4995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4995) · [decNumber.c:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1081)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a640bd3db377046c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L5278)

  **Форма вызова [`decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L5278):**

  ```lm2
  number\decimal\decnumber\decNumberInvert(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1183)

  Источник: [decNumber.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6326a713faa602d5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5129)

  **Форма вызова [`decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5129):**

  ```lm2
  number\decimal\decnumber\decNumberMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1900)

  Источник: [decNumber.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1893)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3a8588dcde5585a0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L5340)

  **Форма вызова [`decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L5340):**

  ```lm2
  number\decimal\decnumber\decNumberPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1870)

  Источник: [decNumber.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-133) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9f7849a6b5e5aafa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5179)

  **Форма вызова [`decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5179):**

  ```lm2
  number\decimal\decnumber\decNumberRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2391)

  Источник: [decNumber.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3a84f88b7919600b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5188)

  **Форма вызова [`decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5188):**

  ```lm2
  number\decimal\decnumber\decNumberRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2414)

  Источник: [decNumber.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e94fca15ee372726).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5241)

  **Форма вызова [`decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5241):**

  ```lm2
  number\decimal\decnumber\decNumberSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:3143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3143)

  Источник: [decNumber.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_174a33509817b343).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L6496)

  Memset не используется, поскольку в некоторых средах он работает намного медленнее.

  **Форма вызова [`decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L6496):**

  ```lm2
  number\decimal\decnumber\decNumberZero(input_arg1)
  ```

  <a id="worked-capi_77e9bdf974669374"></a>
  **Пример на LMX · `decNumberZero`**

  Сохраним адрес, возвращённый `decNumberZero`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberZero(inputDecNumber1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decNumber.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3586)

  Источник: [decNumber.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3585) · [decNumber.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_77e9bdf974669374).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\abs`](../../docs/core_catalog/bindings/number.lm2#L9740)

  **Форма вызова [`mpd_abs`](../../docs/core_catalog/bindings/number.lm2#L9740):**

  ```lm2
  number\decimal\mpdecimal\abs(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-457)

  Источник: [mpdecimal.h.in:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-597) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_54c0703bc5f4dc8d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\abs_uint`](../../docs/core_catalog/bindings/number.lm2#L7220)

  **Форма вызова [`mpd_abs_uint`](../../docs/core_catalog/bindings/number.lm2#L7220):**

  ```lm2
  number\decimal\mpdecimal\abs_uint(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-289)

  Источник: [mpdecimal.h.in:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-574) · [Адаптер LMX: number.lm2:7210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7210) · [mpsignal.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d83777c31763d2b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add`](../../docs/core_catalog/bindings/number.lm2#L9508)

  **Форма вызова [`mpd_add`](../../docs/core_catalog/bindings/number.lm2#L9508):**

  ```lm2
  number\decimal\mpdecimal\add(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-495)

  Источник: [mpdecimal.h.in:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-601) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d87a24f4dd762bd7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_i32`](../../docs/core_catalog/bindings/number.lm2#L8124)

  **Форма вызова [`mpd_add_i32`](../../docs/core_catalog/bindings/number.lm2#L8124):**

  ```lm2
  number\decimal\mpdecimal\add_i32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-519)

  Источник: [mpdecimal.h.in:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-603) · [Адаптер LMX: number.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_68ad8e1a4e9c673c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_i64`](../../docs/core_catalog/bindings/number.lm2#L8239)

  **Форма вызова [`mpd_add_i64`](../../docs/core_catalog/bindings/number.lm2#L8239):**

  ```lm2
  number\decimal\mpdecimal\add_i64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-528)

  Источник: [mpdecimal.h.in:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-651) · [Адаптер LMX: number.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-528)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff35a1f3c059c417).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8413)

  **Форма вызова [`mpd_add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8413):**

  ```lm2
  number\decimal\mpdecimal\add_ssize(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-511)

  Источник: [mpdecimal.h.in:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-602) · [Адаптер LMX: number.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5ab9787ad4aaa6f6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_u32`](../../docs/core_catalog/bindings/number.lm2#L10051)

  **Форма вызова [`mpd_add_u32`](../../docs/core_catalog/bindings/number.lm2#L10051):**

  ```lm2
  number\decimal\mpdecimal\add_u32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-545)

  Источник: [mpdecimal.h.in:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-605) · [Адаптер LMX: number.lm2:10038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_934ac655faad512b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_u64`](../../docs/core_catalog/bindings/number.lm2#L10166)

  **Форма вызова [`mpd_add_u64`](../../docs/core_catalog/bindings/number.lm2#L10166):**

  ```lm2
  number\decimal\mpdecimal\add_u64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-554)

  Источник: [mpdecimal.h.in:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-652) · [Адаптер LMX: number.lm2:10153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d6030886b3dd0a2d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\add_uint`](../../docs/core_catalog/bindings/number.lm2#L8633)

  **Форма вызова [`mpd_add_uint`](../../docs/core_catalog/bindings/number.lm2#L8633):**

  ```lm2
  number\decimal\mpdecimal\add_uint(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-537)

  Источник: [mpdecimal.h.in:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-604) · [Адаптер LMX: number.lm2:8620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_47dc88f2ac17b13d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7486)

  **Форма вызова [`mpd_addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7486):**

  ```lm2
  number\decimal\mpdecimal\addstatus_raise(input_ctx input_flags)
  ```

  **Реализация C:** [context.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-278)

  Источник: [mpdecimal.h.in:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-293) · [Адаптер LMX: number.lm2:7478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7478) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_05f50e34b898f9de).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\arith_sign`](../../docs/core_catalog/bindings/number.lm2#L10939)

  1, если десятичное число положительное, -1, если десятичное число отрицательное.

  **Форма вызова [`mpd_arith_sign`](../../docs/core_catalog/bindings/number.lm2#L10939):**

  ```lm2
  number\decimal\mpdecimal\arith_sign(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-391)

  Источник: [mpdecimal.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-389) · [mpdecimal.h.in:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-717) · [Адаптер LMX: number.lm2:10932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2be2cd5f09d47060).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div`](../../docs/core_catalog/bindings/number.lm2#L9411)

  **Форма вызова [`mpd_div`](../../docs/core_catalog/bindings/number.lm2#L9411):**

  ```lm2
  number\decimal\mpdecimal\div(input_q input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-615)

  Источник: [mpdecimal.h.in:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-611) · [Адаптер LMX: number.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9396) · [mpsignal.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_60e1bbab199aaa2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_i32`](../../docs/core_catalog/bindings/number.lm2#L8135)

  **Форма вызова [`mpd_div_i32`](../../docs/core_catalog/bindings/number.lm2#L8135):**

  ```lm2
  number\decimal\mpdecimal\div_i32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-631)

  Источник: [mpdecimal.h.in:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-613) · [Адаптер LMX: number.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4087326395df3b88).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_i64`](../../docs/core_catalog/bindings/number.lm2#L8250)

  **Форма вызова [`mpd_div_i64`](../../docs/core_catalog/bindings/number.lm2#L8250):**

  ```lm2
  number\decimal\mpdecimal\div_i64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-640)

  Источник: [mpdecimal.h.in:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-655) · [Адаптер LMX: number.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_450753ba58feee93).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8424)

  **Форма вызова [`mpd_div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8424):**

  ```lm2
  number\decimal\mpdecimal\div_ssize(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-623)

  Источник: [mpdecimal.h.in:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-612) · [Адаптер LMX: number.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_34bd045475ff1594).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_u32`](../../docs/core_catalog/bindings/number.lm2#L10062)

  **Форма вызова [`mpd_div_u32`](../../docs/core_catalog/bindings/number.lm2#L10062):**

  ```lm2
  number\decimal\mpdecimal\div_u32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-657)

  Источник: [mpdecimal.h.in:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-615) · [Адаптер LMX: number.lm2:10038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b7f6baae61fd6c0d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_u64`](../../docs/core_catalog/bindings/number.lm2#L10177)

  **Форма вызова [`mpd_div_u64`](../../docs/core_catalog/bindings/number.lm2#L10177):**

  ```lm2
  number\decimal\mpdecimal\div_u64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-666)

  Источник: [mpdecimal.h.in:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-656) · [Адаптер LMX: number.lm2:10153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-666)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b42ee3d1a7292eef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\div_uint`](../../docs/core_catalog/bindings/number.lm2#L8644)

  **Форма вызова [`mpd_div_uint`](../../docs/core_catalog/bindings/number.lm2#L8644):**

  ```lm2
  number\decimal\mpdecimal\div_uint(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-649)

  Источник: [mpdecimal.h.in:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-614) · [Адаптер LMX: number.lm2:8620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-649)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1ef91d7a09b0ec73).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\divint`](../../docs/core_catalog/bindings/number.lm2#L9421)

  **Форма вызова [`mpd_divint`](../../docs/core_catalog/bindings/number.lm2#L9421):**

  ```lm2
  number\decimal\mpdecimal\divint(input_q input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-683)

  Источник: [mpdecimal.h.in:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-617) · [Адаптер LMX: number.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9396) · [mpsignal.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bb54c979b38dde56).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\divmod`](../../docs/core_catalog/bindings/number.lm2#L10277)

  **Форма вызова [`mpd_divmod`](../../docs/core_catalog/bindings/number.lm2#L10277):**

  ```lm2
  number\decimal\mpdecimal\divmod(input_q input_r input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-675)

  Источник: [mpdecimal.h.in:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-616) · [Адаптер LMX: number.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10264) · [mpsignal.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-675)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d7be5b6faaabec8e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\fma`](../../docs/core_catalog/bindings/number.lm2#L9372)

  **Форма вызова [`mpd_fma`](../../docs/core_catalog/bindings/number.lm2#L9372):**

  ```lm2
  number\decimal\mpdecimal\fma(input_result input_a input_b input_c input_ctx)
  ```

  **Реализация C:** [mpsignal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-699)

  Источник: [mpdecimal.h.in:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-619) · [Адаптер LMX: number.lm2:9358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9358) · [mpsignal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_01bc734b808fcb23).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\invert`](../../docs/core_catalog/bindings/number.lm2#L9814)

  **Форма вызова [`mpd_invert`](../../docs/core_catalog/bindings/number.lm2#L9814):**

  ```lm2
  number\decimal\mpdecimal\invert(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-374)

  Источник: [mpdecimal.h.in:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-587) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ac06d3393d94ae30).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul`](../../docs/core_catalog/bindings/number.lm2#L9582)

  **Форма вызова [`mpd_mul`](../../docs/core_catalog/bindings/number.lm2#L9582):**

  ```lm2
  number\decimal\mpdecimal\mul(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-764)

  Источник: [mpdecimal.h.in:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-627) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-763)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_658171793694bd94).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_i32`](../../docs/core_catalog/bindings/number.lm2#L8146)

  **Форма вызова [`mpd_mul_i32`](../../docs/core_catalog/bindings/number.lm2#L8146):**

  ```lm2
  number\decimal\mpdecimal\mul_i32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-780)

  Источник: [mpdecimal.h.in:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-629) · [Адаптер LMX: number.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7d4fbb46411386b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_i64`](../../docs/core_catalog/bindings/number.lm2#L8261)

  **Форма вызова [`mpd_mul_i64`](../../docs/core_catalog/bindings/number.lm2#L8261):**

  ```lm2
  number\decimal\mpdecimal\mul_i64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-789)

  Источник: [mpdecimal.h.in:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-657) · [Адаптер LMX: number.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6dfc76af2e264aa9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8435)

  **Форма вызова [`mpd_mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8435):**

  ```lm2
  number\decimal\mpdecimal\mul_ssize(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-772)

  Источник: [mpdecimal.h.in:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-628) · [Адаптер LMX: number.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7163c5353185566f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_u32`](../../docs/core_catalog/bindings/number.lm2#L10073)

  **Форма вызова [`mpd_mul_u32`](../../docs/core_catalog/bindings/number.lm2#L10073):**

  ```lm2
  number\decimal\mpdecimal\mul_u32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-806)

  Источник: [mpdecimal.h.in:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-631) · [Адаптер LMX: number.lm2:10038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-806)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1b7c6b1492f30dbf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_u64`](../../docs/core_catalog/bindings/number.lm2#L10188)

  **Форма вызова [`mpd_mul_u64`](../../docs/core_catalog/bindings/number.lm2#L10188):**

  ```lm2
  number\decimal\mpdecimal\mul_u64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-815)

  Источник: [mpdecimal.h.in:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-658) · [Адаптер LMX: number.lm2:10153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_93dce99ed77f0eba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8655)

  **Форма вызова [`mpd_mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8655):**

  ```lm2
  number\decimal\mpdecimal\mul_uint(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-798)

  Источник: [mpdecimal.h.in:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-630) · [Адаптер LMX: number.lm2:8620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-798)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8fddc64a4c26fa30).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\plus`](../../docs/core_catalog/bindings/number.lm2#L9886)

  **Форма вызова [`mpd_plus`](../../docs/core_catalog/bindings/number.lm2#L9886):**

  ```lm2
  number\decimal\mpdecimal\plus(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-848)

  Источник: [mpdecimal.h.in:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-635) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3cf0f91b99ff1b71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qabs`](../../docs/core_catalog/bindings/number.lm2#L8706)

  Абсолютное значение А. Если a отрицательно, результат такой же, как и результат операции минус. В противном случае результат является результатом операции плюс.

  **Форма вызова [`mpd_qabs`](../../docs/core_catalog/bindings/number.lm2#L8706):**

  ```lm2
  number\decimal\mpdecimal\qabs(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3291)

  Источник: [mpdecimal.c:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3285) · [mpdecimal.h.in:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-474) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b99290af41e6056e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7311)

  То же, что и выше, но получает абсолютное значение, т. е. знак игнорируется.

  **Форма вызова [`mpd_qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7311):**

  ```lm2
  number\decimal\mpdecimal\qabs_uint(input_dec input_status)
  ```

  **Реализация C:** [mpdecimal.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1405)

  Источник: [mpdecimal.c:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1403) · [mpdecimal.h.in:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-422) · [Адаптер LMX: number.lm2:7301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_71229a12ce10b866).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd`](../../docs/core_catalog/bindings/number.lm2#L9088)

  Добавьте а и б.

  **Форма вызова [`mpd_qadd`](../../docs/core_catalog/bindings/number.lm2#L9088):**

  ```lm2
  number\decimal\mpdecimal\qadd(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3493)

  Источник: [mpdecimal.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3491) · [mpdecimal.h.in:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-488) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b79dfc9443157755).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L8065)

  Добавьте десятичную дробь и int32_t.

  **Форма вызова [`mpd_qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L8065):**

  ```lm2
  number\decimal\mpdecimal\qadd_i32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3611)

  Источник: [mpdecimal.c:3609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3609) · [mpdecimal.h.in:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-490) · [Адаптер LMX: number.lm2:8048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_606e3e1110cf4caa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L8179)

  Добавьте десятичную дробь и int64_t.

  **Форма вызова [`mpd_qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L8179):**

  ```lm2
  number\decimal\mpdecimal\qadd_i64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3628) · [mpdecimal.c:3644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3644)

  Источник: [mpdecimal.c:3626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3626) · [mpdecimal.h.in:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-522) · [Адаптер LMX: number.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_883b11bcdea005c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8294)

  Добавьте десятичную дробь и mpd_ssize_t.

  **Форма вызова [`mpd_qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8294):**

  ```lm2
  number\decimal\mpdecimal\qadd_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3555)

  Источник: [mpdecimal.c:3553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3553) · [mpdecimal.h.in:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-489) · [Адаптер LMX: number.lm2:8277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e0f96347066959b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L9992)

  Добавьте десятичную дробь и uint32_t.

  **Форма вызова [`mpd_qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L9992):**

  ```lm2
  number\decimal\mpdecimal\qadd_u32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3619)

  Источник: [mpdecimal.c:3617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3617) · [mpdecimal.h.in:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-492) · [Адаптер LMX: number.lm2:9975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ddd8e28f7c76f34b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L10106)

  Добавьте десятичную дробь и uint64_t.

  **Форма вызова [`mpd_qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L10106):**

  ```lm2
  number\decimal\mpdecimal\qadd_u64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3636) · [mpdecimal.c:3658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3658)

  Источник: [mpdecimal.c:3634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3634) · [mpdecimal.h.in:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-523) · [Адаптер LMX: number.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3ca6baf373ac8d93).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8573)

  Добавьте десятичную дробь и mpd_uint_t.

  **Форма вызова [`mpd_qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8573):**

  ```lm2
  number\decimal\mpdecimal\qadd_uint(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3569)

  Источник: [mpdecimal.c:3567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3567) · [mpdecimal.h.in:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-491) · [Адаптер LMX: number.lm2:8556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b0dfb4fa5a0cb834).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv`](../../docs/core_catalog/bindings/number.lm2#L8984)

  Разделить а на б.

  **Форма вызова [`mpd_qdiv`](../../docs/core_catalog/bindings/number.lm2#L8984):**

  ```lm2
  number\decimal\mpdecimal\qdiv(input_q input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3877)

  Источник: [mpdecimal.c:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3875) · [mpdecimal.h.in:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-504) · [Адаптер LMX: number.lm2:8965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_675e1a28f6926ab4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L8079)

  Разделите десятичную дробь на int32_t.

  **Форма вызова [`mpd_qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L8079):**

  ```lm2
  number\decimal\mpdecimal\qdiv_i32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4219)

  Источник: [mpdecimal.c:4217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4217) · [mpdecimal.h.in:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-506) · [Адаптер LMX: number.lm2:8048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff9f4e346eb8a039).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L8193)

  Разделите десятичную дробь на int64_t.

  **Форма вызова [`mpd_qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L8193):**

  ```lm2
  number\decimal\mpdecimal\qdiv_i64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:4236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4236) · [mpdecimal.c:4252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4252)

  Источник: [mpdecimal.c:4234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4234) · [mpdecimal.h.in:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-528) · [Адаптер LMX: number.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ca1392721b2366b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8308)

  Разделите десятичную дробь на mpd_ssize_t.

  **Форма вызова [`mpd_qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8308):**

  ```lm2
  number\decimal\mpdecimal\qdiv_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4191)

  Источник: [mpdecimal.c:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4189) · [mpdecimal.h.in:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-505) · [Адаптер LMX: number.lm2:8277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_016297d8bbf3779c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L10006)

  Разделите десятичную дробь на uint32_t.

  **Форма вызова [`mpd_qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L10006):**

  ```lm2
  number\decimal\mpdecimal\qdiv_u32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4227)

  Источник: [mpdecimal.c:4225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4225) · [mpdecimal.h.in:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-508) · [Адаптер LMX: number.lm2:9975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_db968b725c18c373).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L10120)

  Разделите десятичную дробь на uint64_t.

  **Форма вызова [`mpd_qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L10120):**

  ```lm2
  number\decimal\mpdecimal\qdiv_u64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:4244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4244) · [mpdecimal.c:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4266)

  Источник: [mpdecimal.c:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4242) · [mpdecimal.h.in:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-529) · [Адаптер LMX: number.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_efb3d7b071d5a085).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8587)

  Разделите десятичную дробь на mpd_uint_t.

  **Форма вызова [`mpd_qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8587):**

  ```lm2
  number\decimal\mpdecimal\qdiv_uint(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4205)

  Источник: [mpdecimal.c:4203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4203) · [mpdecimal.h.in:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-507) · [Адаптер LMX: number.lm2:8556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e3cb76cb8e47cd87).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdivint`](../../docs/core_catalog/bindings/number.lm2#L8996)

  **Форма вызова [`mpd_qdivint`](../../docs/core_catalog/bindings/number.lm2#L8996):**

  ```lm2
  number\decimal\mpdecimal\qdivint(input_q input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4147)

  Источник: [mpdecimal.h.in:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-509) · [Адаптер LMX: number.lm2:8965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8965) · [mpdecimal.c:4147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6bf299916a8ad17c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qdivmod`](../../docs/core_catalog/bindings/number.lm2#L10259)

  integer деление с остатком.

  **Форма вызова [`mpd_qdivmod`](../../docs/core_catalog/bindings/number.lm2#L10259):**

  ```lm2
  number\decimal\mpdecimal\qdivmod(input_q input_r input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4094)

  Источник: [mpdecimal.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4092) · [mpdecimal.h.in:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-512) · [Адаптер LMX: number.lm2:10242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_340202c4d1e70c89).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qfma`](../../docs/core_catalog/bindings/number.lm2#L9330)

  Слитное умножение-сложение: (a * b) + c, с одним окончательным округлением.

  **Форма вызова [`mpd_qfma`](../../docs/core_catalog/bindings/number.lm2#L9330):**

  ```lm2
  number\decimal\mpdecimal\qfma(input_result input_a input_b input_c input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4635)

  Источник: [mpdecimal.c:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4633) · [mpdecimal.h.in:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-503) · [Адаптер LMX: number.lm2:9312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9312)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ec520e2df1f1eab2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul`](../../docs/core_catalog/bindings/number.lm2#L9172)

  Умножьте а и б.

  **Форма вызова [`mpd_qmul`](../../docs/core_catalog/bindings/number.lm2#L9172):**

  ```lm2
  number\decimal\mpdecimal\qmul(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6135)

  Источник: [mpdecimal.c:6133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6133) · [mpdecimal.h.in:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-498) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d863b5fe7cab85b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L8092)

  **Форма вызова [`mpd_qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L8092):**

  ```lm2
  number\decimal\mpdecimal\qmul_i32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6185)

  Источник: [mpdecimal.h.in:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-500) · [Адаптер LMX: number.lm2:8048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048) · [mpdecimal.c:6185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_19d79e50d213d26b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L8207)

  Умножьте десятичную дробь на int64_t.

  **Форма вызова [`mpd_qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L8207):**

  ```lm2
  number\decimal\mpdecimal\qmul_i64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:6200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6200) · [mpdecimal.c:6215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6215)

  Источник: [mpdecimal.c:6213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6213) · [mpdecimal.h.in:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-526) · [Адаптер LMX: number.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ac9baed4b96110e0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8322)

  Умножьте десятичную дробь на mpd_ssize_t.

  **Форма вызова [`mpd_qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8322):**

  ```lm2
  number\decimal\mpdecimal\qmul_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6158)

  Источник: [mpdecimal.c:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6156) · [mpdecimal.h.in:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-499) · [Адаптер LMX: number.lm2:8277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5e29d02cfcb3c6b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L10019)

  **Форма вызова [`mpd_qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L10019):**

  ```lm2
  number\decimal\mpdecimal\qmul_u32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6192)

  Источник: [mpdecimal.h.in:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-502) · [Адаптер LMX: number.lm2:9975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975) · [mpdecimal.c:6192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6f919e037927ea8c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L10134)

  Умножьте десятичную дробь на uint64_t.

  **Форма вызова [`mpd_qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L10134):**

  ```lm2
  number\decimal\mpdecimal\qmul_u64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:6207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6207) · [mpdecimal.c:6229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6229)

  Источник: [mpdecimal.c:6227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6227) · [mpdecimal.h.in:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-527) · [Адаптер LMX: number.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_49006c534c2dcd4a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8601)

  Умножьте десятичную дробь на mpd_uint_t.

  **Форма вызова [`mpd_qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8601):**

  ```lm2
  number\decimal\mpdecimal\qmul_uint(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6172)

  Источник: [mpdecimal.c:6170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6170) · [mpdecimal.h.in:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-501) · [Адаптер LMX: number.lm2:8556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_75a1678993e9aeb6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qplus`](../../docs/core_catalog/bindings/number.lm2#L8848)

  Как operator плюс.

  **Форма вызова [`mpd_qplus`](../../docs/core_catalog/bindings/number.lm2#L8848):**

  ```lm2
  number\decimal\mpdecimal\qplus(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6265)

  Источник: [mpdecimal.c:6263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6263) · [mpdecimal.h.in:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-480) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6466e823e524dba1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrem`](../../docs/core_catalog/bindings/number.lm2#L9015)

  **Форма вызова [`mpd_qrem`](../../docs/core_catalog/bindings/number.lm2#L9015):**

  ```lm2
  number\decimal\mpdecimal\qrem(input_r input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7215)

  Источник: [mpdecimal.h.in:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-510) · [Адаптер LMX: number.lm2:9000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9000) · [mpdecimal.c:7215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1673691791886939).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrem_near`](../../docs/core_catalog/bindings/number.lm2#L9027)

  **Форма вызова [`mpd_qrem_near`](../../docs/core_catalog/bindings/number.lm2#L9027):**

  ```lm2
  number\decimal\mpdecimal\qrem_near(input_r input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7252)

  Источник: [mpdecimal.h.in:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-511) · [Адаптер LMX: number.lm2:9000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9000) · [mpdecimal.c:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_df72f2e9d547c6ed).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub`](../../docs/core_catalog/bindings/number.lm2#L9272)

  Вычтите б из а.

  **Форма вызова [`mpd_qsub`](../../docs/core_catalog/bindings/number.lm2#L9272):**

  ```lm2
  number\decimal\mpdecimal\qsub(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3524)

  Источник: [mpdecimal.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3522) · [mpdecimal.h.in:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-493) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5fc2e21609a0d300).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L8106)

  Вычтите int32_t из десятичной дроби.

  **Форма вызова [`mpd_qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L8106):**

  ```lm2
  number\decimal\mpdecimal\qsub_i32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3673)

  Источник: [mpdecimal.c:3671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3671) · [mpdecimal.h.in:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-495) · [Адаптер LMX: number.lm2:8048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8048)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_424ad2423d51f09d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L8221)

  Вычтите int64_t из десятичной дроби.

  **Форма вызова [`mpd_qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L8221):**

  ```lm2
  number\decimal\mpdecimal\qsub_i64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:3690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3690) · [mpdecimal.c:3706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3706)

  Источник: [mpdecimal.c:3688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3688) · [mpdecimal.h.in:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-524) · [Адаптер LMX: number.lm2:8162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bf4435d33ecb474c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8336)

  Вычтите mpd_ssize_t из десятичной дроби.

  **Форма вызова [`mpd_qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8336):**

  ```lm2
  number\decimal\mpdecimal\qsub_ssize(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3583)

  Источник: [mpdecimal.c:3581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3581) · [mpdecimal.h.in:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-494) · [Адаптер LMX: number.lm2:8277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0c89616659ab257a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L10033)

  Вычтите uint32_t из десятичной дроби.

  **Форма вызова [`mpd_qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L10033):**

  ```lm2
  number\decimal\mpdecimal\qsub_u32(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3681)

  Источник: [mpdecimal.c:3679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3679) · [mpdecimal.h.in:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-497) · [Адаптер LMX: number.lm2:9975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_373a884711400340).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L10148)

  Вычтите uint64_t из десятичной дроби.

  **Форма вызова [`mpd_qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L10148):**

  ```lm2
  number\decimal\mpdecimal\qsub_u64(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3698) · [mpdecimal.c:3720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3720)

  Источник: [mpdecimal.c:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3696) · [mpdecimal.h.in:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-525) · [Адаптер LMX: number.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4dc04436fb9438c7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8615)

  Вычтите mpd_uint_t из десятичной дроби.

  **Форма вызова [`mpd_qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8615):**

  ```lm2
  number\decimal\mpdecimal\qsub_uint(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3597)

  Источник: [mpdecimal.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3595) · [mpdecimal.h.in:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-496) · [Адаптер LMX: number.lm2:8556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8556)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1b5f3e8fdb2876bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rem`](../../docs/core_catalog/bindings/number.lm2#L9437)

  **Форма вызова [`mpd_rem`](../../docs/core_catalog/bindings/number.lm2#L9437):**

  ```lm2
  number\decimal\mpdecimal\rem(input_r input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-897)

  Источник: [mpdecimal.h.in:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-641) · [Адаптер LMX: number.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9425) · [mpsignal.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-897)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_930566aece8b5697).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rem_near`](../../docs/core_catalog/bindings/number.lm2#L9447)

  **Форма вызова [`mpd_rem_near`](../../docs/core_catalog/bindings/number.lm2#L9447):**

  ```lm2
  number\decimal\mpdecimal\rem_near(input_r input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-905)

  Источник: [mpdecimal.h.in:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-642) · [Адаптер LMX: number.lm2:9425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9425) · [mpsignal.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e3dfa222a01b0454).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub`](../../docs/core_catalog/bindings/number.lm2#L9661)

  **Форма вызова [`mpd_sub`](../../docs/core_catalog/bindings/number.lm2#L9661):**

  ```lm2
  number\decimal\mpdecimal\sub(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-503)

  Источник: [mpdecimal.h.in:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-606) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_17e994e2adea7842).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_i32`](../../docs/core_catalog/bindings/number.lm2#L8157)

  **Форма вызова [`mpd_sub_i32`](../../docs/core_catalog/bindings/number.lm2#L8157):**

  ```lm2
  number\decimal\mpdecimal\sub_i32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-571)

  Источник: [mpdecimal.h.in:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-608) · [Адаптер LMX: number.lm2:8111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8111) · [mpsignal.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6c7b4439dea41840).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_i64`](../../docs/core_catalog/bindings/number.lm2#L8272)

  **Форма вызова [`mpd_sub_i64`](../../docs/core_catalog/bindings/number.lm2#L8272):**

  ```lm2
  number\decimal\mpdecimal\sub_i64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-580)

  Источник: [mpdecimal.h.in:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-653) · [Адаптер LMX: number.lm2:8226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8226) · [mpsignal.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-580)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_cf648ea1e37d78bf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8446)

  **Форма вызова [`mpd_sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8446):**

  ```lm2
  number\decimal\mpdecimal\sub_ssize(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-563)

  Источник: [mpdecimal.h.in:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-607) · [Адаптер LMX: number.lm2:8400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8400) · [mpsignal.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_48eeae7501a0b7f7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_u32`](../../docs/core_catalog/bindings/number.lm2#L10084)

  **Форма вызова [`mpd_sub_u32`](../../docs/core_catalog/bindings/number.lm2#L10084):**

  ```lm2
  number\decimal\mpdecimal\sub_u32(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-597)

  Источник: [mpdecimal.h.in:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-610) · [Адаптер LMX: number.lm2:10038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10038) · [mpsignal.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f208c54809865e57).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_u64`](../../docs/core_catalog/bindings/number.lm2#L10199)

  **Форма вызова [`mpd_sub_u64`](../../docs/core_catalog/bindings/number.lm2#L10199):**

  ```lm2
  number\decimal\mpdecimal\sub_u64(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-606)

  Источник: [mpdecimal.h.in:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-654) · [Адаптер LMX: number.lm2:10153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10153) · [mpsignal.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-606)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_11a7b35a18b2263b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8666)

  **Форма вызова [`mpd_sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8666):**

  ```lm2
  number\decimal\mpdecimal\sub_uint(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-589)

  Источник: [mpdecimal.h.in:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-609) · [Адаптер LMX: number.lm2:8620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8620) · [mpsignal.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7aedc756f877e822).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\uint_zero`](../../docs/core_catalog/bindings/number.lm2#L10476)

  Заполните пункт назначения нулями

  **Форма вызова [`mpd_uint_zero`](../../docs/core_catalog/bindings/number.lm2#L10476):**

  ```lm2
  number\decimal\mpdecimal\uint_zero(input_dest input_len)
  ```

  **Реализация C:** [mpdecimal.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-452)

  Источник: [mpdecimal.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-450) · [mpdecimal.h.in:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-790) · [Адаптер LMX: number.lm2:10469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d88161a96035c632).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11316)

  установить коэффициент равным нулю или всем девяткам

  **Форма вызова [`mpd_zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L11316):**

  ```lm2
  number\decimal\mpdecimal\zerocoeff(input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить коэффициент равным нулю

  </details>

  **Реализация C:** [mpdecimal.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-776)

  Источник: [mpdecimal.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-774) · [mpdecimal.h.in:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-397) · [Адаптер LMX: number.lm2:11210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_535f4954735a01ca).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5746)

  Вычислительный (результат — decQuad)

  **Форма вызова [`decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5746):**

  ```lm2
  number\decimal\decnumber\decQuadAbs(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1069 (decFloatAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1069)

  Источник: [decQuad.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decQuad.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5262ae8b8c671a1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5567)

  **Форма вызова [`decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5567):**

  ```lm2
  number\decimal\decnumber\decQuadAdd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1102 (decFloatAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102)

  Источник: [decQuad.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_379eb11a7e629a62).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5600)

  **Форма вызова [`decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5600):**

  ```lm2
  number\decimal\decnumber\decQuadDivide(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1963 (decFloatDivide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1963)

  Источник: [decQuad.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1955)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_16bd22f7721edda2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5608)

  **Форма вызова [`decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5608):**

  ```lm2
  number\decimal\decnumber\decQuadDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1979 (decFloatDivideInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1979)

  Источник: [decQuad.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_dd0e1c78b59106cb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5550)

  **Форма вызова [`decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5550):**

  ```lm2
  number\decimal\decnumber\decQuadFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [decBasic.c:1996 (decFloatFMA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1996)

  Источник: [decQuad.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:5537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5537) · [decBasic.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c15c8f260089248b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5753)

  **Форма вызова [`decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5753):**

  ```lm2
  number\decimal\decnumber\decQuadInvert(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2339 (decFloatInvert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2339)

  Источник: [decQuad.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a57cd15b133a59f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5648)

  **Форма вызова [`decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5648):**

  ```lm2
  number\decimal\decnumber\decQuadMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2659 (decFloatMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2659)

  Источник: [decQuad.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ff474e1d2976eccc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5788)

  **Форма вызова [`decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5788):**

  ```lm2
  number\decimal\decnumber\decQuadPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2879 (decFloatPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2879)

  Источник: [decQuad.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_11128a84c094657f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5680)

  **Форма вызова [`decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5680):**

  ```lm2
  number\decimal\decnumber\decQuadRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3226 (decFloatRemainder)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3226)

  Источник: [decQuad.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_41aed78c9356a4bf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5688)

  **Форма вызова [`decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5688):**

  ```lm2
  number\decimal\decnumber\decQuadRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3243 (decFloatRemainderNear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3243)

  Источник: [decQuad.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_38902307f5ef3adf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5723)

  **Форма вызова [`decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5723):**

  ```lm2
  number\decimal\decnumber\decQuadSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3457 (decFloatSubtract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3457)

  Источник: [decQuad.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8ce9940bce1ae040).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L6506)

  **Форма вызова [`decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L6506):**

  ```lm2
  number\decimal\decnumber\decQuadZero(input_arg1)
  ```

  <a id="worked-capi_eff61ca56b0e4818"></a>
  **Пример на LMX · `decQuadZero`**

  Сохраним адрес, возвращённый `decQuadZero`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadZero(inputDecQuad1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1760)

  Источник: [decQuad.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:6501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6501) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1755)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_eff61ca56b0e4818).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — Изменяемое число `decSingle`, в которое `decSingleZero` записывает ноль.

- [`number\decimal\decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L6516)

  **Форма вызова [`decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L6516):**

  ```lm2
  number\decimal\decnumber\decSingleZero(input_arg1)
  ```

  <a id="worked-capi_db5a651b988da88e"></a>
  **Пример на LMX · `decSingleZero`**

  Сохраним адрес, возвращённый `decSingleZero`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decSingle: address := number\decimal\decnumber\decSingleZero(inputDecSingle1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decCommon.c:1760 (decFloatZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1760)

  Источник: [decSingle.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:6511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6511) · [decCommon.c:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1755)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_db5a651b988da88e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
