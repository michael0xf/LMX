# Десятичная арифметика

Десятичная арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Десятичное значение хранит коэффициент и степень десяти. Контекст задаёт точность, округление и состояние ошибок. Фиксированные форматы decimal32/64/128 и значения с управляемой точностью используют разные семейства операций.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L3674) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L6937) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Преобразование и форматирование](number-decimal--conversion.ru.md) | 202 |
| [Сравнение и классификация чисел](number-decimal--comparison.ru.md) | 127 |
| [Арифметика](number-decimal--arithmetic.ru.md) | 114 |
| [Контексты, память и диагностика](number-decimal--context.ru.md) | 64 |

## Содержание

- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Делимость, простые числа и комбинаторика](#purpose-number-theory)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L4616)

  **Форма вызова [`decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L4616):**

  ```lm2
  number\decimal\decnumber\decDoubleAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1582 (decFloatAnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1582)

  Источник: [decDouble.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-85) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_357b00c9585bd4e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L4705)

  **Форма вызова [`decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L4705):**

  ```lm2
  number\decimal\decnumber\decDoubleOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <a id="worked-capi_be3fc3537f6277f1"></a>
  **Пример на LMX · `decDoubleOr`**

  Сохраним адрес, возвращённый `decDoubleOr`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleOr(inputDecDouble1 inputDecDouble2 inputDecDouble3 inputDecContext4)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:2845 (decFloatOr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2845)

  Источник: [decDouble.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_be3fc3537f6277f1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L4739)

  **Форма вызова [`decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L4739):**

  ```lm2
  number\decimal\decnumber\decDoubleRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3268 (decFloatRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  Источник: [decDouble.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_09d907b2cee53d4b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L4756)

  **Форма вызова [`decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L4756):**

  ```lm2
  number\decimal\decnumber\decDoubleShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3398 (decFloatShift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3398)

  Источник: [decDouble.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cf71b2fc203e3324).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L4772)

  **Форма вызова [`decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L4772):**

  ```lm2
  number\decimal\decnumber\decDoubleXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3528 (decFloatXor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3528)

  Источник: [decDouble.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_999abc65b468d894).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `n` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L5034)

  **Форма вызова [`decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L5034):**

  ```lm2
  number\decimal\decnumber\decNumberAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-785)

  Источник: [decNumber.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-775)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2e6cb7f0575570e1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L5149)

  **Форма вызова [`decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L5149):**

  ```lm2
  number\decimal\decnumber\decNumberOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1800)

  Источник: [decNumber.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bfb4210f117dca8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5212)

  **Форма вызова [`decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5212):**

  ```lm2
  number\decimal\decnumber\decNumberRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2450)

  Источник: [decNumber.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cc5de99d11fa0720).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5233)

  **Форма вызова [`decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5233):**

  ```lm2
  number\decimal\decnumber\decNumberShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2672)

  Источник: [decNumber.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_739abe9e8a50b74a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5249)

  **Форма вызова [`decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5249):**

  ```lm2
  number\decimal\decnumber\decNumberXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3232)

  Источник: [decNumber.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-148) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:3222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_acf919a920a6d31c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\and`](../../docs/core_catalog/bindings/number.lm2#L9520)

  **Форма вызова [`mpd_and`](../../docs/core_catalog/bindings/number.lm2#L9520):**

  ```lm2
  number\decimal\mpdecimal\and(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-324)

  Источник: [mpdecimal.h.in:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-581) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_76fc50d7bdb2d43c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\or`](../../docs/core_catalog/bindings/number.lm2#L9604)

  **Форма вызова [`mpd_or`](../../docs/core_catalog/bindings/number.lm2#L9604):**

  ```lm2
  number\decimal\mpdecimal\or(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-390)

  Источник: [mpdecimal.h.in:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-589) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1bc23dd33b6e319e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qand`](../../docs/core_catalog/bindings/number.lm2#L9103)

  Логическое И

  **Форма вызова [`mpd_qand`](../../docs/core_catalog/bindings/number.lm2#L9103):**

  ```lm2
  number\decimal\mpdecimal\qand(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2679)

  Источник: [mpdecimal.c:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2677) · [mpdecimal.h.in:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-445) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4f79ca6e450aac40).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qinvert`](../../docs/core_catalog/bindings/number.lm2#L8753)

  Логическое исключающее ИЛИ

  **Форма вызова [`mpd_qinvert`](../../docs/core_catalog/bindings/number.lm2#L8753):**

  ```lm2
  number\decimal\mpdecimal\qinvert(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2802)

  Источник: [mpdecimal.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2800) · [mpdecimal.h.in:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-446) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e3ebf7c4fd9cc377).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qor`](../../docs/core_catalog/bindings/number.lm2#L9200)

  Логическое Или

  **Форма вызова [`mpd_qor`](../../docs/core_catalog/bindings/number.lm2#L9200):**

  ```lm2
  number\decimal\mpdecimal\qor(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2870)

  Источник: [mpdecimal.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2868) · [mpdecimal.h.in:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-448) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_488391b1388b7c4c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrotate`](../../docs/core_catalog/bindings/number.lm2#L9227)

  Поверните коэффициент 'a' на цифры 'b'. 'b' должно быть integer с показателем 0.

  **Форма вызова [`mpd_qrotate`](../../docs/core_catalog/bindings/number.lm2#L9227):**

  ```lm2
  number\decimal\mpdecimal\qrotate(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2966)

  Источник: [mpdecimal.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2961) · [mpdecimal.h.in:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-453) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c9a9330bfe182707).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshift`](../../docs/core_catalog/bindings/number.lm2#L9257)

  То же, что и mpd_shiftn(), но сдвиг задается десятичной дробью b, которая должна быть integer с нулевым показателем степени. Бесконечность остается бесконечностью.

  **Форма вызова [`mpd_qshift`](../../docs/core_catalog/bindings/number.lm2#L9257):**

  ```lm2
  number\decimal\mpdecimal\qshift(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3144)

  Источник: [mpdecimal.c:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3139) · [mpdecimal.h.in:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-457) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c8c308eeae705e29).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftl`](../../docs/core_catalog/bindings/number.lm2#L8530)

  Сдвиг коэффициента операнда влево, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Если длину результата необходимо увеличить, mpd_qresize() может завершиться неудачей с MPD_Malloc_error.

  **Форма вызова [`mpd_qshiftl`](../../docs/core_catalog/bindings/number.lm2#L8530):**

  ```lm2
  number\decimal\mpdecimal\qshiftl(input_result input_a input_n input_status)
  ```

  **Реализация C:** [mpdecimal.c:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2503)

  Источник: [mpdecimal.c:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2497) · [mpdecimal.h.in:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-454) · [Адаптер LMX: number.lm2:8514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8514)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_658f87de6557b09a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftn`](../../docs/core_catalog/bindings/number.lm2#L8395)

  Сдвиньте коэффициент на n цифр, положительное n — сдвиг влево. В случае сдвига влево результат обезглавливается, чтобы соответствовать точности context. Если вы этого не хотите, используйте mpd_shiftl().

  **Форма вызова [`mpd_qshiftn`](../../docs/core_catalog/bindings/number.lm2#L8395):**

  ```lm2
  number\decimal\mpdecimal\qshiftn(input_result input_a input_n input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3112)

  Источник: [mpdecimal.c:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3106) · [mpdecimal.h.in:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-458) · [Адаптер LMX: number.lm2:8377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8eeb727359cdd77d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftr`](../../docs/core_catalog/bindings/number.lm2#L8551)

  Сдвиг коэффициента операнда вправо, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Возвращает индикатор округления, который будет использоваться функцией mpd_rnd_incr(). Если длину результата необходимо увеличить, mpd_qcopy() или mpd_qresize() может завершиться неудачей с MPD_Malloc_error. В этих случаях возвращается MPD_UINT_MAX.

  **Форма вызова [`mpd_qshiftr`](../../docs/core_catalog/bindings/number.lm2#L8551):**

  ```lm2
  number\decimal\mpdecimal\qshiftr(input_result input_a input_n input_status)
  ```

  **Реализация C:** [mpdecimal.c:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2630)

  Источник: [mpdecimal.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2622) · [mpdecimal.h.in:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-455) · [Адаптер LMX: number.lm2:8534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4f304f75db6656d5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L7793)

  Заместительный сдвиг коэффициента вправо, без проверки на спец. Возвращает индикатор округления для mpd_rnd_incr(). function не может дать сбой.

  **Форма вызова [`mpd_qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L7793):**

  ```lm2
  number\decimal\mpdecimal\qshiftr_inplace(input_result input_n)
  ```

  <a id="worked-capi_749f22bbac3b28ab"></a>
  **Пример на LMX · `mpd_qshiftr_inplace`**

  Соберём входные данные для `qshiftr_inplace` в одном описании метода.

  ```lm2
  ReadQshiftrInplace:
      @number\decimal\mpdecimal\mpd_t: givenResult
      number\decimal\mpdecimal\mpd_ssize_t: n
      return: number\decimal\mpdecimal\mpd_uint_t
      run:
          return: number\decimal\mpdecimal\qshiftr_inplace(givenResult n)
  ```

  При вызове `run` получим значение типа `mpd_uint_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [mpdecimal.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2593)

  Источник: [mpdecimal.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2587) · [mpdecimal.h.in:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-456) · [Адаптер LMX: number.lm2:7783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7783)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_749f22bbac3b28ab).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qxor`](../../docs/core_catalog/bindings/number.lm2#L9287)

  Логическое исключающее ИЛИ

  **Форма вызова [`mpd_qxor`](../../docs/core_catalog/bindings/number.lm2#L9287):**

  ```lm2
  number\decimal\mpdecimal\qxor(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3189)

  Источник: [mpdecimal.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3187) · [mpdecimal.h.in:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-450) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_cf938dd69d1ba55e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rotate`](../../docs/core_catalog/bindings/number.lm2#L9627)

  **Форма вызова [`mpd_rotate`](../../docs/core_catalog/bindings/number.lm2#L9627):**

  ```lm2
  number\decimal\mpdecimal\rotate(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-398)

  Источник: [mpdecimal.h.in:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-590) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c5c5029b23f8741e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shift`](../../docs/core_catalog/bindings/number.lm2#L9649)

  **Форма вызова [`mpd_shift`](../../docs/core_catalog/bindings/number.lm2#L9649):**

  ```lm2
  number\decimal\mpdecimal\shift(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-441)

  Источник: [mpdecimal.h.in:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-595) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ebbd3b7c86b18cb7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shiftl`](../../docs/core_catalog/bindings/number.lm2#L8498)

  **Форма вызова [`mpd_shiftl`](../../docs/core_catalog/bindings/number.lm2#L8498):**

  ```lm2
  number\decimal\mpdecimal\shiftl(input_result input_a input_n input_ctx)
  ```

  **Реализация C:** [mpsignal.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-414)

  Источник: [mpdecimal.h.in:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-592) · [Адаптер LMX: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_73d0eed52429178c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shiftn`](../../docs/core_catalog/bindings/number.lm2#L8509)

  **Форма вызова [`mpd_shiftn`](../../docs/core_catalog/bindings/number.lm2#L8509):**

  ```lm2
  number\decimal\mpdecimal\shiftn(input_result input_a input_n input_ctx)
  ```

  **Реализация C:** [mpsignal.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-433)

  Источник: [mpdecimal.h.in:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-594) · [Адаптер LMX: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_955eea628b7a2a13).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\shiftr`](../../docs/core_catalog/bindings/number.lm2#L8481)

  **Форма вызова [`mpd_shiftr`](../../docs/core_catalog/bindings/number.lm2#L8481):**

  ```lm2
  number\decimal\mpdecimal\shiftr(input_result input_a input_n input_ctx)
  ```

  **Реализация C:** [mpsignal.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-422)

  Источник: [mpdecimal.h.in:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-593) · [Адаптер LMX: number.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8467) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:8467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8af0624450a22123).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\xor`](../../docs/core_catalog/bindings/number.lm2#L9673)

  **Форма вызова [`mpd_xor`](../../docs/core_catalog/bindings/number.lm2#L9673):**

  ```lm2
  number\decimal\mpdecimal\xor(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-449)

  Источник: [mpdecimal.h.in:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-596) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-449)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_89c6527768ba62f2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5575)

  **Форма вызова [`decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5575):**

  ```lm2
  number\decimal\decnumber\decQuadAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1582 (decFloatAnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1582)

  Источник: [decQuad.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_fa5d03c11c12a315).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5664)

  **Форма вызова [`decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5664):**

  ```lm2
  number\decimal\decnumber\decQuadOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <a id="worked-capi_6c0bc4e5740f232e"></a>
  **Пример на LMX · `decQuadOr`**

  Сохраним адрес, возвращённый `decQuadOr`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadOr(inputDecQuad1 inputDecQuad2 inputDecQuad3 inputDecContext4)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:2845 (decFloatOr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2845)

  Источник: [decQuad.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6c0bc4e5740f232e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L5698)

  **Форма вызова [`decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L5698):**

  ```lm2
  number\decimal\decnumber\decQuadRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3268 (decFloatRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  Источник: [decQuad.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_37b0235df8bc1f0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L5715)

  **Форма вызова [`decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L5715):**

  ```lm2
  number\decimal\decnumber\decQuadShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3398 (decFloatShift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3398)

  Источник: [decQuad.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ae02991fab6799dc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L5731)

  **Форма вызова [`decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L5731):**

  ```lm2
  number\decimal\decnumber\decQuadXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3528 (decFloatXor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3528)

  Источник: [decQuad.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_461056df52e78387).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="purpose-rounding"></a>
## Округление и точность


<a id="family-decimal64-2"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L4527)

  Копии

  **Форма вызова [`decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L4527):**

  ```lm2
  number\decimal\decnumber\decDoubleCanonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2eca16938b6c5ecc"></a>
  **Пример на LMX · `decDoubleCanonical`**

  Сохраним адрес, возвращённый `decDoubleCanonical`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleCanonical(inputDecDouble1 inputDecDouble2)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:1611 (decFloatCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1611)

  Источник: [decDouble.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decDouble.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2eca16938b6c5ecc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4815)

  **Форма вызова [`decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4815):**

  ```lm2
  number\decimal\decnumber\decDoubleNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2692 (decFloatNextMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2692)

  Источник: [decDouble.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-97) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6824f6a902c4f1c3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4822)

  **Форма вызова [`decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4822):**

  ```lm2
  number\decimal\decnumber\decDoubleNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2735 (decFloatNextPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2735)

  Источник: [decDouble.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1e0dd0d195ca26cc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L4697)

  **Форма вызова [`decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L4697):**

  ```lm2
  number\decimal\decnumber\decDoubleNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2781 (decFloatNextToward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2781)

  Источник: [decDouble.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d9fbfde0fb537516).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L4713)

  **Форма вызова [`decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L4713):**

  ```lm2
  number\decimal\decnumber\decDoubleQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2899 (decFloatQuantize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2899)

  Источник: [decDouble.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_22f2977754e1214a).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L4748)

  **Форма вызова [`decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L4748):**

  ```lm2
  number\decimal\decnumber\decDoubleScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3353 (decFloatScaleB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  Источник: [decDouble.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_df6405f224787ee0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L6088)

  **Форма вызова [`decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L6088):**

  ```lm2
  number\decimal\decnumber\decimal64Canonical(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal64.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-479)

  Источник: [decimal64.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-81) · [Адаптер LMX: number.lm2:6081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6081) · [decimal64.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f744584c0028e24c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision-2"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `exp` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5315)

  **Форма вызова [`decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5315):**

  ```lm2
  number\decimal\decnumber\decNumberNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1656)

  Источник: [decNumber.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_082948a9eee0edb2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5323)

  **Форма вызова [`decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5323):**

  ```lm2
  number\decimal\decnumber\decNumberNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1692)

  Источник: [decNumber.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1686)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c1ee9b1ddce4b60e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L5141)

  **Форма вызова [`decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L5141):**

  ```lm2
  number\decimal\decnumber\decNumberNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1732)

  Источник: [decNumber.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-159) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1725)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1ba5712361e6082b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L5333)

  Ранее известный как Нормализовать

  **Форма вызова [`decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L5333):**

  ```lm2
  number\decimal\decnumber\decNumberNormalize(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2302)

  Источник: [decNumber.c:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2301) · [decNumber.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_54acd2e1c82beea8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5171)

  **Форма вызова [`decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5171):**

  ```lm2
  number\decimal\decnumber\decNumberQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2282)

  Источник: [decNumber.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-135) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2cbc4fecf54d0ce8).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5202)

  **Форма вызова [`decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5202):**

  ```lm2
  number\decimal\decnumber\decNumberRescale(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2371)

  Источник: [decNumber.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_676b03d3dc53c651).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5223)

  **Форма вызова [`decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5223):**

  ```lm2
  number\decimal\decnumber\decNumberScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2606)

  Источник: [decNumber.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3243e96508d10282).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L6490)

  **Форма вызова [`decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L6490):**

  ```lm2
  number\decimal\decnumber\decNumberTrim(input_arg1)
  ```

  <a id="worked-capi_b489eb12714725c3"></a>
  **Пример на LMX · `decNumberTrim`**

  Сохраним адрес, возвращённый `decNumberTrim`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberTrim(inputDecNumber1)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decNumber.c:3558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3558)

  Источник: [decNumber.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:6485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6485) · [decNumber.c:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b489eb12714725c3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\canonical`](../../docs/core_catalog/bindings/number.lm2#L9750)

  **Форма вызова [`mpd_canonical`](../../docs/core_catalog/bindings/number.lm2#L9750):**

  ```lm2
  number\decimal\mpdecimal\canonical(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-341)

  Источник: [mpdecimal.h.in:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-583) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0f5a5ffbe62022d2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ceil`](../../docs/core_catalog/bindings/number.lm2#L9759)

  **Форма вызова [`mpd_ceil`](../../docs/core_catalog/bindings/number.lm2#L9759):**

  ```lm2
  number\decimal\mpdecimal\ceil(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-945)

  Источник: [mpdecimal.h.in:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-647) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-945)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1f59d9a8652c9d20).

  **По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\finalize`](../../docs/core_catalog/bindings/number.lm2#L10229)

  **Форма вызова [`mpd_finalize`](../../docs/core_catalog/bindings/number.lm2#L10229):**

  ```lm2
  number\decimal\mpdecimal\finalize(input_result input_ctx)
  ```

  **Реализация C:** [mpsignal.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-88)

  Источник: [mpdecimal.h.in:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-555) · [Адаптер LMX: number.lm2:10221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10221) · [mpsignal.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_661fc13c131a8684).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\floor`](../../docs/core_catalog/bindings/number.lm2#L9804)

  **Форма вызова [`mpd_floor`](../../docs/core_catalog/bindings/number.lm2#L9804):**

  ```lm2
  number\decimal\mpdecimal\floor(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-937)

  Источник: [mpdecimal.h.in:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-646) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ed38237e0b8e590b).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\next_minus`](../../docs/core_catalog/bindings/number.lm2#L9868)

  **Форма вызова [`mpd_next_minus`](../../docs/core_catalog/bindings/number.lm2#L9868):**

  ```lm2
  number\decimal\mpdecimal\next_minus(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-824)

  Источник: [mpdecimal.h.in:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-632) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6ac4f06f9d02a7f7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\next_plus`](../../docs/core_catalog/bindings/number.lm2#L9877)

  **Форма вызова [`mpd_next_plus`](../../docs/core_catalog/bindings/number.lm2#L9877):**

  ```lm2
  number\decimal\mpdecimal\next_plus(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-832)

  Источник: [mpdecimal.h.in:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-633) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0d6b603ec2cf368e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\next_toward`](../../docs/core_catalog/bindings/number.lm2#L9592)

  **Форма вызова [`mpd_next_toward`](../../docs/core_catalog/bindings/number.lm2#L9592):**

  ```lm2
  number\decimal\mpdecimal\next_toward(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-840)

  Источник: [mpdecimal.h.in:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-634) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d674b8be1dd7f132).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qceil`](../../docs/core_catalog/bindings/number.lm2#L8717)

  **Форма вызова [`mpd_qceil`](../../docs/core_catalog/bindings/number.lm2#L8717):**

  ```lm2
  number\decimal\mpdecimal\qceil(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7519)

  Источник: [mpdecimal.h.in:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-472) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e5c59dd6791dd0ee).

  **По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qfinalize`](../../docs/core_catalog/bindings/number.lm2#L7995)

  Завершите все операции.

  **Форма вызова [`mpd_qfinalize`](../../docs/core_catalog/bindings/number.lm2#L7995):**

  ```lm2
  number\decimal\mpdecimal\qfinalize(input_result input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1965)

  Источник: [mpdecimal.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1963) · [mpdecimal.h.in:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-434) · [Адаптер LMX: number.lm2:7983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7983)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b2f41b533db33542).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qfloor`](../../docs/core_catalog/bindings/number.lm2#L8740)

  **Форма вызова [`mpd_qfloor`](../../docs/core_catalog/bindings/number.lm2#L8740):**

  ```lm2
  number\decimal\mpdecimal\qfloor(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7502)

  Источник: [mpdecimal.h.in:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-471) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_093dd491fc821701).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L8824)

  Наибольшее представимое число, меньшее операнда.

  **Форма вызова [`mpd_qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L8824):**

  ```lm2
  number\decimal\mpdecimal\qnext_minus(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6286)

  Источник: [mpdecimal.c:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6284) · [mpdecimal.h.in:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-481) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5b9fecbb7b8cfaf0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L8836)

  Наименьшее представимое число, большее операнда.

  **Форма вызова [`mpd_qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L8836):**

  ```lm2
  number\decimal\mpdecimal\qnext_plus(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6333)

  Источник: [mpdecimal.c:6331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6331) · [mpdecimal.h.in:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-482) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_96d85cd8365ae635).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L9185)

  Число, ближайшее к первому операнду и направленное ко второму операнду.

  **Форма вызова [`mpd_qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L9185):**

  ```lm2
  number\decimal\mpdecimal\qnext_toward(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6383)

  Источник: [mpdecimal.c:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6378) · [mpdecimal.h.in:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-483) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e26da8851357f325).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qquantize`](../../docs/core_catalog/bindings/number.lm2#L9213)

  **Форма вызова [`mpd_qquantize`](../../docs/core_catalog/bindings/number.lm2#L9213):**

  ```lm2
  number\decimal\mpdecimal\qquantize(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7104)

  Источник: [mpdecimal.h.in:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-484) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070) · [mpdecimal.c:7104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_67cacf9280bf8050).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

  <a id="scenario-more_science_round_money_to_cents"></a>
  **Округление денежной суммы до сотых**

  Округлим десятичное 1.005 до двух знаков после точки. Режим HALF_EVEN округляет точную середину к ближайшему значению с чётной последней цифрой.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_mpdecimal.lm2"

  RoundMoneyToCents:
      return: int
      run:
          number\decimal\mpdecimal\mpd_context_t: context
          uint32_t: status := 0
          number\decimal\defaultcontext(@context)
          context\prec := 28
          context\round := MpDecimalNative\roundHalfEven()
          context\traps := 0
          @number\decimal\mpdecimal\mpd_t: amount := number\decimal\qnew()
          @number\decimal\mpdecimal\mpd_t: quantum := number\decimal\qnew()
          @number\decimal\mpdecimal\mpd_t: rounded := number\decimal\qnew()
          Standard\assert(amount != 0 && quantum != 0 && rounded != 0)
          number\decimal\qset_string(amount "1.005" @context @status)
          number\decimal\qset_string(quantum "0.01" @context @status)
          Standard\assert(status = 0)
          number\decimal\qquantize(rounded amount quantum @context @status)
          Standard\assert(status = (MpDecimalNative\roundedFlag() | MpDecimalNative\inexactFlag()))
          @char: text := number\decimal\to_sci(rounded 1)
          Standard\assert(text != 0)
          Standard\assert(Standard\strcmp(text "1.00") = 0)
          MpDecimalNative\freeText(text)
          number\decimal\del(rounded)
          number\decimal\del(quantum)
          number\decimal\del(amount)
          Standard\puts("HALF_EVEN: 1.005 -> 1.00; Rounded + Inexact")
          return: 0
  ```

  Получаем 1.00. Флаги Rounded и Inexact показывают, что округление выполнено и исходное значение изменилось; строки и десятичные объекты освобождаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.lm3&lang=ru&ref=main#line-1)

- [`number\decimal\qreduce`](../../docs/core_catalog/bindings/number.lm2#L8859)

  **Форма вызова [`mpd_qreduce`](../../docs/core_catalog/bindings/number.lm2#L8859):**

  ```lm2
  number\decimal\mpdecimal\qreduce(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7178)

  Источник: [mpdecimal.h.in:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-487) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e485cf6bd2ae63ed).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrescale`](../../docs/core_catalog/bindings/number.lm2#L8358)

  Измените масштаб числа так, чтобы оно имело показатель 'exp'. Не учитывает точность context, emax, emin, но использует режим округления. Специальные номера спокойно копируются. Ограничения:

  **Форма вызова [`mpd_qrescale`](../../docs/core_catalog/bindings/number.lm2#L8358):**

  ```lm2
  number\decimal\mpdecimal\qrescale(input_result input_a input_exp input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
  result->цифры <= MPD_MAX_PREC+1

  </details>

  **Реализация C:** [mpdecimal.c:7403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7403)

  Источник: [mpdecimal.c:7394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7394) · [mpdecimal.h.in:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-485) · [Адаптер LMX: number.lm2:8340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8340)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c04bca4415f09a4d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L8373)

  То же, что mpd_qrescale, но с ослабленными ограничениями. Результат этой function следует использовать только для форматирования числа и никогда в качестве входных данных для других операций.

  **Форма вызова [`mpd_qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L8373):**

  ```lm2
  number\decimal\mpdecimal\qrescale_fmt(input_result input_a input_exp input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
  result->цифры <= MPD_MAX_PREC+1

  </details>

  **Реализация C:** [mpdecimal.c:7423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7423)

  Источник: [mpdecimal.c:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7414) · [mpdecimal.h.in:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-486) · [Адаптер LMX: number.lm2:8340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8340)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c39d576f5003d26d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qscaleb`](../../docs/core_catalog/bindings/number.lm2#L9242)

  b должно быть integer с показателем 0 и находиться в диапазоне +-2*(emax + prec). XXX: На мой взгляд +-(2*emax + prec) было бы более разумно. Результатом является a со значением b, добавленным к его показателю.

  **Форма вызова [`mpd_qscaleb`](../../docs/core_catalog/bindings/number.lm2#L9242):**

  ```lm2
  number\decimal\mpdecimal\qscaleb(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3042)

  Источник: [mpdecimal.c:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3036) · [mpdecimal.h.in:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-449) · [Адаптер LMX: number.lm2:9070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2db6aa67476e26f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qtrunc`](../../docs/core_catalog/bindings/number.lm2#L8905)

  **Форма вызова [`mpd_qtrunc`](../../docs/core_catalog/bindings/number.lm2#L8905):**

  ```lm2
  number\decimal\mpdecimal\qtrunc(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7490)

  Источник: [mpdecimal.h.in:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-470) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7490)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e49e59c223fd51e0).

  **По теме:** [DevDocs: trunc (связанная операция C)](https://devdocs.io/c/numeric/math/trunc) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\quantize`](../../docs/core_catalog/bindings/number.lm2#L9616)

  **Форма вызова [`mpd_quantize`](../../docs/core_catalog/bindings/number.lm2#L9616):**

  ```lm2
  number\decimal\mpdecimal\quantize(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-873)

  Источник: [mpdecimal.h.in:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-638) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_416c8d6d5b87b32e).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\rescale`](../../docs/core_catalog/bindings/number.lm2#L8463)

  **Форма вызова [`mpd_rescale`](../../docs/core_catalog/bindings/number.lm2#L8463):**

  ```lm2
  number\decimal\mpdecimal\rescale(input_result input_a input_exp input_ctx)
  ```

  **Реализация C:** [mpsignal.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-881)

  Источник: [mpdecimal.h.in:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-639) · [Адаптер LMX: number.lm2:8450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8450) · [mpsignal.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e46e832305fff667).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\scaleb`](../../docs/core_catalog/bindings/number.lm2#L9638)

  **Форма вызова [`mpd_scaleb`](../../docs/core_catalog/bindings/number.lm2#L9638):**

  ```lm2
  number\decimal\mpdecimal\scaleb(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-406)

  Источник: [mpdecimal.h.in:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-591) · [Адаптер LMX: number.lm2:9494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9494) · [mpsignal.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5d7cba2ff2aa429f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\trunc`](../../docs/core_catalog/bindings/number.lm2#L9933)

  **Форма вызова [`mpd_trunc`](../../docs/core_catalog/bindings/number.lm2#L9933):**

  ```lm2
  number\decimal\mpdecimal\trunc(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-929)

  Источник: [mpdecimal.h.in:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-645) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-929)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3dd4a717653dfa48).

  **По теме:** [DevDocs: trunc (связанная операция C)](https://devdocs.io/c/numeric/math/trunc) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128-2"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L5486)

  Копии

  **Форма вызова [`decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L5486):**

  ```lm2
  number\decimal\decnumber\decQuadCanonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_15e59e89f85bcd92"></a>
  **Пример на LMX · `decQuadCanonical`**

  Сохраним адрес, возвращённый `decQuadCanonical`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadCanonical(inputDecQuad1 inputDecQuad2)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:1611 (decFloatCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1611)

  Источник: [decQuad.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decQuad.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_15e59e89f85bcd92).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5774)

  **Форма вызова [`decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5774):**

  ```lm2
  number\decimal\decnumber\decQuadNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2692 (decFloatNextMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2692)

  Источник: [decQuad.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a7f79c395216d5bf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5781)

  **Форма вызова [`decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5781):**

  ```lm2
  number\decimal\decnumber\decQuadNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2735 (decFloatNextPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2735)

  Источник: [decQuad.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4187075ba1cd819e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5656)

  **Форма вызова [`decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5656):**

  ```lm2
  number\decimal\decnumber\decQuadNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2781 (decFloatNextToward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2781)

  Источник: [decQuad.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6b2ff677e0805733).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5672)

  **Форма вызова [`decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5672):**

  ```lm2
  number\decimal\decnumber\decQuadQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2899 (decFloatQuantize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2899)

  Источник: [decQuad.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a844711870e55c8d).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L5707)

  **Форма вызова [`decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L5707):**

  ```lm2
  number\decimal\decnumber\decQuadScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3353 (decFloatScaleB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  Источник: [decQuad.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:5555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_acf6f8a4e3440f72).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L5998)

  **Форма вызова [`decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L5998):**

  ```lm2
  number\decimal\decnumber\decimal128Canonical(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal128.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-490)

  Источник: [decimal128.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-79) · [Адаптер LMX: number.lm2:5991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5991) · [decimal128.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9b334bb507d58e49).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1`, `arg2` — В `decimal32Canonical` `arg1` — число назначения, `arg2` — исходное число.

- [`number\decimal\decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L6043)

  **Форма вызова [`decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L6043):**

  ```lm2
  number\decimal\decnumber\decimal32Canonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_541414a139afa667"></a>
  **Пример на LMX · `decimal32Canonical`**

  Сохраним адрес, возвращённый `decimal32Canonical`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decimal32: address := number\decimal\decnumber\decimal32Canonical(inputDecimal321 inputDecimal322)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal32.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-417)

  Источник: [decimal32.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-79) · [Адаптер LMX: number.lm2:6036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6036) · [decimal32.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_541414a139afa667).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `exp`, `base` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст задаёт точность, округление и диапазон экспоненты. |
| `status` | Место для флагов завершения quiet-форм `mpd_q*`. |

- [`number\decimal\decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L4801)

  **Форма вызова [`decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L4801):**

  ```lm2
  number\decimal\decnumber\decDoubleLogB(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2475 (decFloatLogB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2475)

  Источник: [decDouble.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_73e65a55969413d8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L5271)

  **Форма вызова [`decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L5271):**

  ```lm2
  number\decimal\decnumber\decNumberExp(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1036)

  Источник: [decNumber.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_05d2a931888bce6a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L5285)

  **Форма вызова [`decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L5285):**

  ```lm2
  number\decimal\decnumber\decNumberLn(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1256)

  Источник: [decNumber.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_60bfa78e4ccbcbfe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L5292)

  **Форма вызова [`decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L5292):**

  ```lm2
  number\decimal\decnumber\decNumberLog10(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1384)

  Источник: [decNumber.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_97204599a58ce902).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L5300)

  **Форма вызова [`decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L5300):**

  ```lm2
  number\decimal\decnumber\decNumberLogB(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1322)

  Источник: [decNumber.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_35f30280f8353aee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L5157)

  **Форма вызова [`decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L5157):**

  ```lm2
  number\decimal\decnumber\decNumberPower(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1937)

  Источник: [decNumber.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:5014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1916)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_22b499bf6aa46b1b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L5356)

  **Форма вызова [`decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L5356):**

  ```lm2
  number\decimal\decnumber\decNumberSquareRoot(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2801)

  Источник: [decNumber.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_82e239f1c8b7471b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5760)

  **Форма вызова [`decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5760):**

  ```lm2
  number\decimal\decnumber\decQuadLogB(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2475 (decFloatLogB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2475)

  Источник: [decQuad.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3fcdfeb0e19a5415).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\adjexp`](../../docs/core_catalog/bindings/number.lm2#L11104)

  Скорректированный показатель

  **Форма вызова [`mpd_adjexp`](../../docs/core_catalog/bindings/number.lm2#L11104):**

  ```lm2
  number\decimal\mpdecimal\adjexp(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-201)

  Источник: [mpdecimal.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-199) · [mpdecimal.h.in:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-678) · [Адаптер LMX: number.lm2:11097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5115331037ec5e03).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\exp`](../../docs/core_catalog/bindings/number.lm2#L9795)

  **Форма вызова [`mpd_exp`](../../docs/core_catalog/bindings/number.lm2#L9795):**

  ```lm2
  number\decimal\mpdecimal\exp(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-691)

  Источник: [mpdecimal.h.in:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-618) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_911d210cfafc27e6).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\exp_digits`](../../docs/core_catalog/bindings/number.lm2#L10684)

  количество цифр в показателе степени, неопределенное для MPD_SSIZE_MIN

  **Форма вызова [`mpd_exp_digits`](../../docs/core_catalog/bindings/number.lm2#L10684):**

  ```lm2
  number\decimal\mpdecimal\exp_digits(input_exp)
  ```

  <a id="worked-capi_fae44d789ee3a2fa"></a>
  **Пример на LMX · `mpd_exp_digits`**

  Сверим ответ `exp_digits` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := number\decimal\mpdecimal\exp_digits(exp)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество цифр в показателе степени. Не определено для MPD_SSIZE_MIN.

  </details>

  **Реализация C:** [mpdecimal.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-257)

  Источник: [mpdecimal.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-255) · [mpdecimal.h.in:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-689) · [Адаптер LMX: number.lm2:10678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fae44d789ee3a2fa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ieee_context`](../../docs/core_catalog/bindings/number.lm2#L7375)

  **Форма вызова [`mpd_ieee_context`](../../docs/core_catalog/bindings/number.lm2#L7375):**

  ```lm2
  number\decimal\mpdecimal\ieee_context(input_ctx input_bits)
  ```

  **Реализация C:** [context.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-128)

  Источник: [mpdecimal.h.in:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-274) · [Адаптер LMX: number.lm2:7367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7367) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c4ca99e5dfe1c8ed).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\invroot`](../../docs/core_catalog/bindings/number.lm2#L9823)

  **Форма вызова [`mpd_invroot`](../../docs/core_catalog/bindings/number.lm2#L9823):**

  ```lm2
  number\decimal\mpdecimal\invroot(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-961)

  Источник: [mpdecimal.h.in:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-649) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-961)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e22525231df81cfb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\ln`](../../docs/core_catalog/bindings/number.lm2#L9832)

  **Форма вызова [`mpd_ln`](../../docs/core_catalog/bindings/number.lm2#L9832):**

  ```lm2
  number\decimal\mpdecimal\ln(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-708)

  Источник: [mpdecimal.h.in:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-620) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9852f93ef4ffacc6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\log10`](../../docs/core_catalog/bindings/number.lm2#L9841)

  **Форма вызова [`mpd_log10`](../../docs/core_catalog/bindings/number.lm2#L9841):**

  ```lm2
  number\decimal\mpdecimal\log10(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-716)

  Источник: [mpdecimal.h.in:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-621) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0592de724d7cafab).

  **По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\logb`](../../docs/core_catalog/bindings/number.lm2#L9850)

  **Форма вызова [`mpd_logb`](../../docs/core_catalog/bindings/number.lm2#L9850):**

  ```lm2
  number\decimal\mpdecimal\logb(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-382)

  Источник: [mpdecimal.h.in:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-588) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6056ebc35b53b4b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\pow`](../../docs/core_catalog/bindings/number.lm2#L9689)

  **Форма вызова [`mpd_pow`](../../docs/core_catalog/bindings/number.lm2#L9689):**

  ```lm2
  number\decimal\mpdecimal\pow(input_result input_base input_exp input_ctx)
  ```

  **Реализация C:** [mpsignal.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-856)

  Источник: [mpdecimal.h.in:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-636) · [Адаптер LMX: number.lm2:9677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9677) · [mpsignal.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-856)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0ef0772c3b4bcb54).

  **По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qexp`](../../docs/core_catalog/bindings/number.lm2#L8729)

  опыт(а)

  **Форма вызова [`mpd_qexp`](../../docs/core_catalog/bindings/number.lm2#L8729):**

  ```lm2
  number\decimal\mpdecimal\qexp(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4494)

  Источник: [mpdecimal.c:4492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4492) · [mpdecimal.h.in:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-515) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_aef3fb57ade467d9).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qinvroot`](../../docs/core_catalog/bindings/number.lm2#L8764)

  **Форма вызова [`mpd_qinvroot`](../../docs/core_catalog/bindings/number.lm2#L8764):**

  ```lm2
  number\decimal\mpdecimal\qinvroot(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7996)

  Источник: [mpdecimal.h.in:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-520) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:7996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9bd682fa5402afbe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qln`](../../docs/core_catalog/bindings/number.lm2#L8776)

  пер(а)

  **Форма вызова [`mpd_qln`](../../docs/core_catalog/bindings/number.lm2#L8776):**

  ```lm2
  number\decimal\mpdecimal\qln(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:5059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5059)

  Источник: [mpdecimal.c:5057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5057) · [mpdecimal.h.in:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-517) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fabd6609c690af90).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qln10`](../../docs/core_catalog/bindings/number.lm2#L7919)

  Установите 'result' в журнал (10). Ошибка Ulp: abs(result - log(10)) < ulp(log(10)) Относительная ошибка: abs(result - log(10)) < 5 * 10**-prec * log(10)

  **Форма вызова [`mpd_qln10`](../../docs/core_catalog/bindings/number.lm2#L7919):**

  ```lm2
  number\decimal\mpdecimal\qln10(input_result input_prec input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Относительная ошибка не выводится из ошибки ulp, а рассчитывается отдельно с использованием того факта, что 23/10 < log(10) < 24/10.

  </details>

  **Реализация C:** [mpdecimal.c:4753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4753)

  Источник: [mpdecimal.c:4744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4744) · [mpdecimal.h.in:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-516) · [Адаптер LMX: number.lm2:7907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7907)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_37a30720fef15926).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qlog10`](../../docs/core_catalog/bindings/number.lm2#L8788)

  log10(а)

  **Форма вызова [`mpd_qlog10`](../../docs/core_catalog/bindings/number.lm2#L8788):**

  ```lm2
  number\decimal\mpdecimal\qlog10(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:5251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5251)

  Источник: [mpdecimal.c:5249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5249) · [mpdecimal.h.in:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-518) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8a17312f63bd317b).

  **По теме:** [DevDocs: log10 (связанная операция C)](https://devdocs.io/c/numeric/math/log10) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qlogb`](../../docs/core_catalog/bindings/number.lm2#L8800)

  Экспонента величины старшей цифры операнда.

  **Форма вызова [`mpd_qlogb`](../../docs/core_catalog/bindings/number.lm2#L8800):**

  ```lm2
  number\decimal\mpdecimal\qlogb(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2850)

  Источник: [mpdecimal.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2848) · [mpdecimal.h.in:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-447) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a5f5f85a75b8edd7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qpow`](../../docs/core_catalog/bindings/number.lm2#L9307)

  Степенная function: base**exp

  **Форма вызова [`mpd_qpow`](../../docs/core_catalog/bindings/number.lm2#L9307):**

  ```lm2
  number\decimal\mpdecimal\qpow(input_result input_base input_exp input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6851)

  Источник: [mpdecimal.c:6849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6849) · [mpdecimal.h.in:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-513) · [Адаптер LMX: number.lm2:9291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_79193ceb05a901f3).

  **По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsqrt`](../../docs/core_catalog/bindings/number.lm2#L8894)

  **Форма вызова [`mpd_qsqrt`](../../docs/core_catalog/bindings/number.lm2#L8894):**

  ```lm2
  number\decimal\mpdecimal\qsqrt(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8168)

  Источник: [mpdecimal.h.in:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-519) · [Адаптер LMX: number.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8691) · [mpdecimal.c:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f86e399e7488426c).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sqrt`](../../docs/core_catalog/bindings/number.lm2#L9924)

  **Форма вызова [`mpd_sqrt`](../../docs/core_catalog/bindings/number.lm2#L9924):**

  ```lm2
  number\decimal\mpdecimal\sqrt(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-953)

  Источник: [mpdecimal.h.in:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-648) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d37617e3865b5ae4).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="purpose-number-theory"></a>
## Делимость, простые числа и комбинаторика

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `result` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `exp`, `base`, `mod` | Показатель/число позиций, основание степени и модуль согласно операции. |
| `ctx` | Контекст задаёт точность, округление и диапазон экспоненты. |
| `status` | Место для флагов завершения quiet-форм `mpd_q*`. |

- [`number\decimal\decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L4836)

  **Форма вызова [`decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L4836):**

  ```lm2
  number\decimal\decnumber\decDoubleReduce(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3189 (decFloatReduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3189)

  Источник: [decDouble.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:4777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5a934efc247633d3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L5349)

  **Форма вызова [`decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L5349):**

  ```lm2
  number\decimal\decnumber\decNumberReduce(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_15cb34d884e11f88"></a>
  **Пример на LMX · `decNumberReduce`**

  Сохраним адрес, возвращённый `decNumberReduce`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberReduce(inputDecNumber1 inputDecNumber2 inputDecContext3)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decNumber.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2307)

  Источник: [decNumber.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:5254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_15cb34d884e11f88).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5795)

  **Форма вызова [`decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5795):**

  ```lm2
  number\decimal\decnumber\decQuadReduce(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3189 (decFloatReduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3189)

  Источник: [decQuad.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_78bfe599f8e24bd5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\powmod`](../../docs/core_catalog/bindings/number.lm2#L9391)

  **Форма вызова [`mpd_powmod`](../../docs/core_catalog/bindings/number.lm2#L9391):**

  ```lm2
  number\decimal\mpdecimal\powmod(input_result input_base input_exp input_mod input_ctx)
  ```

  **Реализация C:** [mpsignal.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-864)

  Источник: [mpdecimal.h.in:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-637) · [Адаптер LMX: number.lm2:9376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9376) · [mpsignal.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_cec3100ecd97d96f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qpowmod`](../../docs/core_catalog/bindings/number.lm2#L9353)

  function powmod: (base**exp) % mod

  **Форма вызова [`mpd_qpowmod`](../../docs/core_catalog/bindings/number.lm2#L9353):**

  ```lm2
  number\decimal\mpdecimal\qpowmod(input_result input_base input_exp input_mod input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6972)

  Источник: [mpdecimal.c:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6970) · [mpdecimal.h.in:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-514) · [Адаптер LMX: number.lm2:9334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_af078543fe38acf7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\reduce`](../../docs/core_catalog/bindings/number.lm2#L9895)

  **Форма вызова [`mpd_reduce`](../../docs/core_catalog/bindings/number.lm2#L9895):**

  ```lm2
  number\decimal\mpdecimal\reduce(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-889)

  Источник: [mpdecimal.h.in:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-640) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c6e3b286c77684b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

[Все группы операторов](../operators.ru.md)
