# Десятичная арифметика

Десятичная арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `number.decimal`.

Десятичное значение хранит коэффициент и степень десяти. Контекст задаёт точность, округление и состояние ошибок. Фиксированные форматы decimal32/64/128 и значения с управляемой точностью используют разные семейства операций.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3612) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6860) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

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

- [`number.decimal\decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L4450)

  **Форма вызова [`decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L4450):**

  ```lm2
  number.decimal\decnumber\decDoubleAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1582 (decFloatAnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1582)

  Источник: [decDouble.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-85) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_357b00c9585bd4e7).

  <a id="reading-method-capi_357b00c9585bd4e7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L4539)

  **Форма вызова [`decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L4539):**

  ```lm2
  number.decimal\decnumber\decDoubleOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <a id="worked-capi_be3fc3537f6277f1"></a>
  **Пример на LMX · `decDoubleOr`**

  Сохраним адрес, возвращённый `decDoubleOr`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decDouble number.decimal\decnumber\decDoubleOr(inputDecDouble1 inputDecDouble2 inputDecDouble3 inputDecContext4)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:2845 (decFloatOr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2845)

  Источник: [decDouble.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-100) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_be3fc3537f6277f1).

  <a id="reading-method-capi_be3fc3537f6277f1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L4573)

  **Форма вызова [`decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L4573):**

  ```lm2
  number.decimal\decnumber\decDoubleRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3268 (decFloatRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  Источник: [decDouble.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-106) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_09d907b2cee53d4b).

  <a id="reading-method-capi_09d907b2cee53d4b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L4590)

  **Форма вызова [`decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L4590):**

  ```lm2
  number.decimal\decnumber\decDoubleShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3398 (decFloatShift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3398)

  Источник: [decDouble.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-108) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cf71b2fc203e3324).

  <a id="reading-method-capi_cf71b2fc203e3324"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L4606)

  **Форма вызова [`decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L4606):**

  ```lm2
  number.decimal\decnumber\decDoubleXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3528 (decFloatXor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3528)

  Источник: [decDouble.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-112) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:3519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_999abc65b468d894).

  <a id="reading-method-capi_999abc65b468d894"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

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

- [`number.decimal\decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L4864)

  **Форма вызова [`decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L4864):**

  ```lm2
  number.decimal\decnumber\decNumberAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-785)

  Источник: [decNumber.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-112) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-775)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2e6cb7f0575570e1).

  <a id="reading-method-capi_2e6cb7f0575570e1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L4979)

  **Форма вызова [`decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L4979):**

  ```lm2
  number.decimal\decnumber\decNumberOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1800)

  Источник: [decNumber.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-132) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bfb4210f117dca8).

  <a id="reading-method-capi_2bfb4210f117dca8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5042)

  **Форма вызова [`decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5042):**

  ```lm2
  number.decimal\decnumber\decNumberRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2450)

  Источник: [decNumber.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-140) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:2431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cc5de99d11fa0720).

  <a id="reading-method-capi_cc5de99d11fa0720"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5063)

  **Форма вызова [`decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5063):**

  ```lm2
  number.decimal\decnumber\decNumberShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2672)

  Источник: [decNumber.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-143) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_739abe9e8a50b74a).

  <a id="reading-method-capi_739abe9e8a50b74a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5079)

  **Форма вызова [`decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5079):**

  ```lm2
  number.decimal\decnumber\decNumberXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3232)

  Источник: [decNumber.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-148) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:3222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_acf919a920a6d31c).

  <a id="reading-method-capi_acf919a920a6d31c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\and`](../../docs/core_catalog/bindings/number.lm2#L9422)

  **Форма вызова [`mpd_and`](../../docs/core_catalog/bindings/number.lm2#L9422):**

  ```lm2
  number.decimal\mpdecimal\and(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-324)

  Источник: [mpdecimal.h.in:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-581) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpsignal.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_76fc50d7bdb2d43c).

  <a id="reading-method-capi_76fc50d7bdb2d43c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\or`](../../docs/core_catalog/bindings/number.lm2#L9506)

  **Форма вызова [`mpd_or`](../../docs/core_catalog/bindings/number.lm2#L9506):**

  ```lm2
  number.decimal\mpdecimal\or(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-390)

  Источник: [mpdecimal.h.in:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-589) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpsignal.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1bc23dd33b6e319e).

  <a id="reading-method-capi_1bc23dd33b6e319e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qand`](../../docs/core_catalog/bindings/number.lm2#L9018)

  Логическое И

  **Форма вызова [`mpd_qand`](../../docs/core_catalog/bindings/number.lm2#L9018):**

  ```lm2
  number.decimal\mpdecimal\qand(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2679)

  Источник: [mpdecimal.c:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2677) · [mpdecimal.h.in:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-445) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4f79ca6e450aac40).

  <a id="reading-method-capi_4f79ca6e450aac40"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qinvert`](../../docs/core_catalog/bindings/number.lm2#L8674)

  Логическое исключающее ИЛИ

  **Форма вызова [`mpd_qinvert`](../../docs/core_catalog/bindings/number.lm2#L8674):**

  ```lm2
  number.decimal\mpdecimal\qinvert(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2802)

  Источник: [mpdecimal.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2800) · [mpdecimal.h.in:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-446) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e3ebf7c4fd9cc377).

  <a id="reading-method-capi_e3ebf7c4fd9cc377"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qor`](../../docs/core_catalog/bindings/number.lm2#L9115)

  Логическое Или

  **Форма вызова [`mpd_qor`](../../docs/core_catalog/bindings/number.lm2#L9115):**

  ```lm2
  number.decimal\mpdecimal\qor(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2870)

  Источник: [mpdecimal.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2868) · [mpdecimal.h.in:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-448) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_488391b1388b7c4c).

  <a id="reading-method-capi_488391b1388b7c4c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qrotate`](../../docs/core_catalog/bindings/number.lm2#L9142)

  Поверните коэффициент 'a' на цифры 'b'. 'b' должно быть integer с показателем 0.

  **Форма вызова [`mpd_qrotate`](../../docs/core_catalog/bindings/number.lm2#L9142):**

  ```lm2
  number.decimal\mpdecimal\qrotate(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2966)

  Источник: [mpdecimal.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2961) · [mpdecimal.h.in:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-453) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c9a9330bfe182707).

  <a id="reading-method-capi_c9a9330bfe182707"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qshift`](../../docs/core_catalog/bindings/number.lm2#L9172)

  То же, что и mpd_shiftn(), но сдвиг задается десятичной дробью b, которая должна быть integer с нулевым показателем степени. Бесконечность остается бесконечностью.

  **Форма вызова [`mpd_qshift`](../../docs/core_catalog/bindings/number.lm2#L9172):**

  ```lm2
  number.decimal\mpdecimal\qshift(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3144)

  Источник: [mpdecimal.c:3139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3139) · [mpdecimal.h.in:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-457) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c8c308eeae705e29).

  <a id="reading-method-capi_c8c308eeae705e29"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qshiftl`](../../docs/core_catalog/bindings/number.lm2#L8451)

  Сдвиг коэффициента операнда влево, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Если длину результата необходимо увеличить, mpd_qresize() может завершиться неудачей с MPD_Malloc_error.

  **Форма вызова [`mpd_qshiftl`](../../docs/core_catalog/bindings/number.lm2#L8451):**

  ```lm2
  number.decimal\mpdecimal\qshiftl(input_result input_a input_n input_status)
  ```

  **Реализация C:** [mpdecimal.c:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2503)

  Источник: [mpdecimal.c:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2497) · [mpdecimal.h.in:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-454) · [LMX adapter: number.lm2:8435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8435)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_658f87de6557b09a).

  <a id="reading-method-capi_658f87de6557b09a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qshiftn`](../../docs/core_catalog/bindings/number.lm2#L8316)

  Сдвиньте коэффициент на n цифр, положительное n — сдвиг влево. В случае сдвига влево результат обезглавливается, чтобы соответствовать точности context. Если вы этого не хотите, используйте mpd_shiftl().

  **Форма вызова [`mpd_qshiftn`](../../docs/core_catalog/bindings/number.lm2#L8316):**

  ```lm2
  number.decimal\mpdecimal\qshiftn(input_result input_a input_n input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3112)

  Источник: [mpdecimal.c:3106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3106) · [mpdecimal.h.in:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-458) · [LMX adapter: number.lm2:8298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8eeb727359cdd77d).

  <a id="reading-method-capi_8eeb727359cdd77d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qshiftr`](../../docs/core_catalog/bindings/number.lm2#L8472)

  Сдвиг коэффициента операнда вправо, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Возвращает индикатор округления, который будет использоваться функцией mpd_rnd_incr(). Если длину результата необходимо увеличить, mpd_qcopy() или mpd_qresize() может завершиться неудачей с MPD_Malloc_error. В этих случаях возвращается MPD_UINT_MAX.

  **Форма вызова [`mpd_qshiftr`](../../docs/core_catalog/bindings/number.lm2#L8472):**

  ```lm2
  number.decimal\mpdecimal\qshiftr(input_result input_a input_n input_status)
  ```

  **Реализация C:** [mpdecimal.c:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2630)

  Источник: [mpdecimal.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2622) · [mpdecimal.h.in:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-455) · [LMX adapter: number.lm2:8455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8455)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4f304f75db6656d5).

  <a id="reading-method-capi_4f304f75db6656d5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L7714)

  Заместительный сдвиг коэффициента вправо, без проверки на спец. Возвращает индикатор округления для mpd_rnd_incr(). function не может дать сбой.

  **Форма вызова [`mpd_qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L7714):**

  ```lm2
  number.decimal\mpdecimal\qshiftr_inplace(input_result input_n)
  ```

  <a id="worked-capi_749f22bbac3b28ab"></a>
  **Пример на LMX · `mpd_qshiftr_inplace`**

  Соберём входные данные для `qshiftr_inplace` в одном описании метода.

  ```lm2
  ReadQshiftrInplace:
      givenResult :@number.decimal\mpdecimal\mpd_t
      n :number.decimal\mpdecimal\mpd_ssize_t
      return: number.decimal\mpdecimal\mpd_uint_t
      run:
          return: number.decimal\mpdecimal\qshiftr_inplace(givenResult n)
  ```

  При вызове `run` получим значение типа `mpd_uint_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [mpdecimal.c:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2593)

  Источник: [mpdecimal.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2587) · [mpdecimal.h.in:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-456) · [LMX adapter: number.lm2:7704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_749f22bbac3b28ab).

  <a id="reading-method-capi_749f22bbac3b28ab"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qxor`](../../docs/core_catalog/bindings/number.lm2#L9202)

  Логическое исключающее ИЛИ

  **Форма вызова [`mpd_qxor`](../../docs/core_catalog/bindings/number.lm2#L9202):**

  ```lm2
  number.decimal\mpdecimal\qxor(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3189)

  Источник: [mpdecimal.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3187) · [mpdecimal.h.in:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-450) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_cf938dd69d1ba55e).

  <a id="reading-method-capi_cf938dd69d1ba55e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\rotate`](../../docs/core_catalog/bindings/number.lm2#L9529)

  **Форма вызова [`mpd_rotate`](../../docs/core_catalog/bindings/number.lm2#L9529):**

  ```lm2
  number.decimal\mpdecimal\rotate(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-398)

  Источник: [mpdecimal.h.in:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-590) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpsignal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c5c5029b23f8741e).

  <a id="reading-method-capi_c5c5029b23f8741e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\shift`](../../docs/core_catalog/bindings/number.lm2#L9551)

  **Форма вызова [`mpd_shift`](../../docs/core_catalog/bindings/number.lm2#L9551):**

  ```lm2
  number.decimal\mpdecimal\shift(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-441)

  Источник: [mpdecimal.h.in:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-595) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpsignal.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ebbd3b7c86b18cb7).

  <a id="reading-method-capi_ebbd3b7c86b18cb7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\shiftl`](../../docs/core_catalog/bindings/number.lm2#L8419)

  **Форма вызова [`mpd_shiftl`](../../docs/core_catalog/bindings/number.lm2#L8419):**

  ```lm2
  number.decimal\mpdecimal\shiftl(input_result input_a input_n input_ctx)
  ```

  **Реализация C:** [mpsignal.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-414)

  Источник: [mpdecimal.h.in:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-592) · [LMX adapter: number.lm2:8406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8406) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:8406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_73d0eed52429178c).

  <a id="reading-method-capi_73d0eed52429178c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\shiftn`](../../docs/core_catalog/bindings/number.lm2#L8430)

  **Форма вызова [`mpd_shiftn`](../../docs/core_catalog/bindings/number.lm2#L8430):**

  ```lm2
  number.decimal\mpdecimal\shiftn(input_result input_a input_n input_ctx)
  ```

  **Реализация C:** [mpsignal.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-433)

  Источник: [mpdecimal.h.in:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-594) · [LMX adapter: number.lm2:8406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8406) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:8406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_955eea628b7a2a13).

  <a id="reading-method-capi_955eea628b7a2a13"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\shiftr`](../../docs/core_catalog/bindings/number.lm2#L8402)

  **Форма вызова [`mpd_shiftr`](../../docs/core_catalog/bindings/number.lm2#L8402):**

  ```lm2
  number.decimal\mpdecimal\shiftr(input_result input_a input_n input_ctx)
  ```

  **Реализация C:** [mpsignal.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-422)

  Источник: [mpdecimal.h.in:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-593) · [LMX adapter: number.lm2:8388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8388) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:8388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8388)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8af0624450a22123).

  <a id="reading-method-capi_8af0624450a22123"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\xor`](../../docs/core_catalog/bindings/number.lm2#L9575)

  **Форма вызова [`mpd_xor`](../../docs/core_catalog/bindings/number.lm2#L9575):**

  ```lm2
  number.decimal\mpdecimal\xor(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-449)

  Источник: [mpdecimal.h.in:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-596) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpsignal.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-449)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_89c6527768ba62f2).

  <a id="reading-method-capi_89c6527768ba62f2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number.decimal\decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5401)

  **Форма вызова [`decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5401):**

  ```lm2
  number.decimal\decnumber\decQuadAnd(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1582 (decFloatAnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1582)

  Источник: [decQuad.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-107) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_fa5d03c11c12a315).

  <a id="reading-method-capi_fa5d03c11c12a315"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5490)

  **Форма вызова [`decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5490):**

  ```lm2
  number.decimal\decnumber\decQuadOr(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <a id="worked-capi_6c0bc4e5740f232e"></a>
  **Пример на LMX · `decQuadOr`**

  Сохраним адрес, возвращённый `decQuadOr`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decQuad number.decimal\decnumber\decQuadOr(inputDecQuad1 inputDecQuad2 inputDecQuad3 inputDecContext4)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:2845 (decFloatOr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2845)

  Источник: [decQuad.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-122) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:2836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2836)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6c0bc4e5740f232e).

  <a id="reading-method-capi_6c0bc4e5740f232e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L5524)

  **Форма вызова [`decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L5524):**

  ```lm2
  number.decimal\decnumber\decQuadRotate(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3268 (decFloatRotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  Источник: [decQuad.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-128) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_37b0235df8bc1f0f).

  <a id="reading-method-capi_37b0235df8bc1f0f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L5541)

  **Форма вызова [`decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L5541):**

  ```lm2
  number.decimal\decnumber\decQuadShift(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3398 (decFloatShift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3398)

  Источник: [decQuad.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-130) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ae02991fab6799dc).

  <a id="reading-method-capi_ae02991fab6799dc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L5557)

  **Форма вызова [`decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L5557):**

  ```lm2
  number.decimal\decnumber\decQuadXor(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3528 (decFloatXor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3528)

  Источник: [decQuad.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-134) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:3519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_461056df52e78387).

  <a id="reading-method-capi_461056df52e78387"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="purpose-rounding"></a>
## Округление и точность


<a id="family-decimal64-2"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number.decimal\decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L4365)

  Копии

  **Форма вызова [`decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L4365):**

  ```lm2
  number.decimal\decnumber\decDoubleCanonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2eca16938b6c5ecc"></a>
  **Пример на LMX · `decDoubleCanonical`**

  Сохраним адрес, возвращённый `decDoubleCanonical`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decDouble number.decimal\decnumber\decDoubleCanonical(inputDecDouble1 inputDecDouble2)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:1611 (decFloatCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1611)

  Источник: [decDouble.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-120) · [LMX adapter: number.lm2:4357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4357) · [decDouble.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-121) · [LMX adapter: number.lm2:4357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4357)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2eca16938b6c5ecc).

  <a id="reading-method-capi_2eca16938b6c5ecc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4649)

  **Форма вызова [`decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4649):**

  ```lm2
  number.decimal\decnumber\decDoubleNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2692 (decFloatNextMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2692)

  Источник: [decDouble.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-97) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4611) · [decBasic.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6824f6a902c4f1c3).

  <a id="reading-method-capi_6824f6a902c4f1c3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4656)

  **Форма вызова [`decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4656):**

  ```lm2
  number.decimal\decnumber\decDoubleNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2735 (decFloatNextPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2735)

  Источник: [decDouble.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-98) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4611) · [decBasic.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1e0dd0d195ca26cc).

  <a id="reading-method-capi_1e0dd0d195ca26cc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L4531)

  **Форма вызова [`decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L4531):**

  ```lm2
  number.decimal\decnumber\decDoubleNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2781 (decFloatNextToward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2781)

  Источник: [decDouble.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-99) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d9fbfde0fb537516).

  <a id="reading-method-capi_d9fbfde0fb537516"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L4547)

  **Форма вызова [`decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L4547):**

  ```lm2
  number.decimal\decnumber\decDoubleQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2899 (decFloatQuantize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2899)

  Источник: [decDouble.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-102) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_22f2977754e1214a).

  <a id="reading-method-capi_22f2977754e1214a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L4582)

  **Форма вызова [`decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L4582):**

  ```lm2
  number.decimal\decnumber\decDoubleScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3353 (decFloatScaleB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  Источник: [decDouble.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-107) · [LMX adapter: number.lm2:4431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4431) · [decBasic.c:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_df6405f224787ee0).

  <a id="reading-method-capi_df6405f224787ee0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L5914)

  **Форма вызова [`decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L5914):**

  ```lm2
  number.decimal\decnumber\decimal64Canonical(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal64.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-479)

  Источник: [decimal64.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-81) · [LMX adapter: number.lm2:5907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5907) · [decimal64.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f744584c0028e24c).

  <a id="reading-method-capi_f744584c0028e24c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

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

- [`number.decimal\decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5145)

  **Форма вызова [`decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5145):**

  ```lm2
  number.decimal\decnumber\decNumberNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1656)

  Источник: [decNumber.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-157) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_082948a9eee0edb2).

  <a id="reading-method-capi_082948a9eee0edb2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5153)

  **Форма вызова [`decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5153):**

  ```lm2
  number.decimal\decnumber\decNumberNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1692)

  Источник: [decNumber.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-158) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:1686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1686)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c1ee9b1ddce4b60e).

  <a id="reading-method-capi_c1ee9b1ddce4b60e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L4971)

  **Форма вызова [`decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L4971):**

  ```lm2
  number.decimal\decnumber\decNumberNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1732)

  Источник: [decNumber.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-159) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1725)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1ba5712361e6082b).

  <a id="reading-method-capi_1ba5712361e6082b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L5163)

  Ранее известный как Нормализовать

  **Форма вызова [`decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L5163):**

  ```lm2
  number.decimal\decnumber\decNumberNormalize(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2302)

  Источник: [decNumber.c:2301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2301) · [decNumber.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-131) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_54acd2e1c82beea8).

  <a id="reading-method-capi_54acd2e1c82beea8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5001)

  **Форма вызова [`decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5001):**

  ```lm2
  number.decimal\decnumber\decNumberQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2282)

  Источник: [decNumber.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-135) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2cbc4fecf54d0ce8).

  <a id="reading-method-capi_2cbc4fecf54d0ce8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5032)

  **Форма вызова [`decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5032):**

  ```lm2
  number.decimal\decnumber\decNumberRescale(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2371)

  Источник: [decNumber.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-139) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_676b03d3dc53c651).

  <a id="reading-method-capi_676b03d3dc53c651"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5053)

  **Форма вызова [`decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5053):**

  ```lm2
  number.decimal\decnumber\decNumberScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2606)

  Источник: [decNumber.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-142) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3243e96508d10282).

  <a id="reading-method-capi_3243e96508d10282"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L6314)

  **Форма вызова [`decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L6314):**

  ```lm2
  number.decimal\decnumber\decNumberTrim(input_arg1)
  ```

  <a id="worked-capi_b489eb12714725c3"></a>
  **Пример на LMX · `decNumberTrim`**

  Сохраним адрес, возвращённый `decNumberTrim`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decNumberTrim(inputDecNumber1)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decNumber.c:3558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3558)

  Источник: [decNumber.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-160) · [LMX adapter: number.lm2:6309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6309) · [decNumber.c:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b489eb12714725c3).

  <a id="reading-method-capi_b489eb12714725c3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\canonical`](../../docs/core_catalog/bindings/number.lm2#L9650)

  **Форма вызова [`mpd_canonical`](../../docs/core_catalog/bindings/number.lm2#L9650):**

  ```lm2
  number.decimal\mpdecimal\canonical(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-341)

  Источник: [mpdecimal.h.in:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-583) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0f5a5ffbe62022d2).

  <a id="reading-method-capi_0f5a5ffbe62022d2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\ceil`](../../docs/core_catalog/bindings/number.lm2#L9659)

  **Форма вызова [`mpd_ceil`](../../docs/core_catalog/bindings/number.lm2#L9659):**

  ```lm2
  number.decimal\mpdecimal\ceil(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-945)

  Источник: [mpdecimal.h.in:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-647) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-945)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1f59d9a8652c9d20).

  <a id="reading-method-capi_1f59d9a8652c9d20"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\finalize`](../../docs/core_catalog/bindings/number.lm2#L10129)

  **Форма вызова [`mpd_finalize`](../../docs/core_catalog/bindings/number.lm2#L10129):**

  ```lm2
  number.decimal\mpdecimal\finalize(input_result input_ctx)
  ```

  **Реализация C:** [mpsignal.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-88)

  Источник: [mpdecimal.h.in:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-555) · [LMX adapter: number.lm2:10121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10121) · [mpsignal.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_661fc13c131a8684).

  <a id="reading-method-capi_661fc13c131a8684"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\floor`](../../docs/core_catalog/bindings/number.lm2#L9704)

  **Форма вызова [`mpd_floor`](../../docs/core_catalog/bindings/number.lm2#L9704):**

  ```lm2
  number.decimal\mpdecimal\floor(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-937)

  Источник: [mpdecimal.h.in:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-646) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ed38237e0b8e590b).

  <a id="reading-method-capi_ed38237e0b8e590b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\next_minus`](../../docs/core_catalog/bindings/number.lm2#L9768)

  **Форма вызова [`mpd_next_minus`](../../docs/core_catalog/bindings/number.lm2#L9768):**

  ```lm2
  number.decimal\mpdecimal\next_minus(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-824)

  Источник: [mpdecimal.h.in:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-632) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6ac4f06f9d02a7f7).

  <a id="reading-method-capi_6ac4f06f9d02a7f7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\next_plus`](../../docs/core_catalog/bindings/number.lm2#L9777)

  **Форма вызова [`mpd_next_plus`](../../docs/core_catalog/bindings/number.lm2#L9777):**

  ```lm2
  number.decimal\mpdecimal\next_plus(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-832)

  Источник: [mpdecimal.h.in:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-633) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0d6b603ec2cf368e).

  <a id="reading-method-capi_0d6b603ec2cf368e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\next_toward`](../../docs/core_catalog/bindings/number.lm2#L9494)

  **Форма вызова [`mpd_next_toward`](../../docs/core_catalog/bindings/number.lm2#L9494):**

  ```lm2
  number.decimal\mpdecimal\next_toward(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-840)

  Источник: [mpdecimal.h.in:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-634) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpsignal.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d674b8be1dd7f132).

  <a id="reading-method-capi_d674b8be1dd7f132"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qceil`](../../docs/core_catalog/bindings/number.lm2#L8638)

  **Форма вызова [`mpd_qceil`](../../docs/core_catalog/bindings/number.lm2#L8638):**

  ```lm2
  number.decimal\mpdecimal\qceil(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7519)

  Источник: [mpdecimal.h.in:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-472) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:7519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e5c59dd6791dd0ee).

  <a id="reading-method-capi_e5c59dd6791dd0ee"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qfinalize`](../../docs/core_catalog/bindings/number.lm2#L7916)

  Завершите все операции.

  **Форма вызова [`mpd_qfinalize`](../../docs/core_catalog/bindings/number.lm2#L7916):**

  ```lm2
  number.decimal\mpdecimal\qfinalize(input_result input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1965)

  Источник: [mpdecimal.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1963) · [mpdecimal.h.in:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-434) · [LMX adapter: number.lm2:7904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7904)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b2f41b533db33542).

  <a id="reading-method-capi_b2f41b533db33542"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qfloor`](../../docs/core_catalog/bindings/number.lm2#L8661)

  **Форма вызова [`mpd_qfloor`](../../docs/core_catalog/bindings/number.lm2#L8661):**

  ```lm2
  number.decimal\mpdecimal\qfloor(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7502)

  Источник: [mpdecimal.h.in:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-471) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:7502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_093dd491fc821701).

  <a id="reading-method-capi_093dd491fc821701"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L8745)

  Наибольшее представимое число, меньшее операнда.

  **Форма вызова [`mpd_qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L8745):**

  ```lm2
  number.decimal\mpdecimal\qnext_minus(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6286)

  Источник: [mpdecimal.c:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6284) · [mpdecimal.h.in:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-481) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5b9fecbb7b8cfaf0).

  <a id="reading-method-capi_5b9fecbb7b8cfaf0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L8757)

  Наименьшее представимое число, большее операнда.

  **Форма вызова [`mpd_qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L8757):**

  ```lm2
  number.decimal\mpdecimal\qnext_plus(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6333)

  Источник: [mpdecimal.c:6331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6331) · [mpdecimal.h.in:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-482) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_96d85cd8365ae635).

  <a id="reading-method-capi_96d85cd8365ae635"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L9100)

  Число, ближайшее к первому операнду и направленное ко второму операнду.

  **Форма вызова [`mpd_qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L9100):**

  ```lm2
  number.decimal\mpdecimal\qnext_toward(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6383)

  Источник: [mpdecimal.c:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6378) · [mpdecimal.h.in:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-483) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e26da8851357f325).

  <a id="reading-method-capi_e26da8851357f325"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qquantize`](../../docs/core_catalog/bindings/number.lm2#L9128)

  **Форма вызова [`mpd_qquantize`](../../docs/core_catalog/bindings/number.lm2#L9128):**

  ```lm2
  number.decimal\mpdecimal\qquantize(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7104)

  Источник: [mpdecimal.h.in:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-484) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986) · [mpdecimal.c:7104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_67cacf9280bf8050).

  <a id="reading-method-capi_67cacf9280bf8050"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

  <a id="scenario-more_science_round_money_to_cents"></a>
  **Округление денежной суммы до сотых**

  Округлим десятичное 1.005 до двух знаков после точки. Режим HALF_EVEN округляет точную середину к ближайшему значению с чётной последней цифрой.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_mpdecimal.lm2"

  RoundMoneyToCents:
      return: int
      run:
          context :number.decimal\mpdecimal\mpd_context_t
          status :uint32_t 0
          number.decimal\defaultcontext(@context)
          context\prec := 28
          context\round := base_mpdecimal.roundHalfEven()
          context\traps := 0
          @number.decimal\mpdecimal\mpd_t:
              amount := number.decimal\qnew()
              quantum := number.decimal\qnew()
              rounded := number.decimal\qnew()
          standard.assert(amount != 0 && quantum != 0 && rounded != 0)
          number.decimal\qset_string(amount "1.005" @context @status)
          number.decimal\qset_string(quantum "0.01" @context @status)
          standard.assert(status = 0)
          number.decimal\qquantize(rounded amount quantum @context @status)
          standard.assert(status = (base_mpdecimal.roundedFlag() | base_mpdecimal.inexactFlag()))
          text :@char number.decimal\to_sci(rounded 1)
          standard.assert(text != 0)
          standard.assert(standard.strcmp(text "1.00") = 0)
          base_mpdecimal.freeText(text)
          number.decimal\del(rounded)
          number.decimal\del(quantum)
          number.decimal\del(amount)
          standard.puts("HALF_EVEN: 1.005 -> 1.00; Rounded + Inexact")
          return: 0
  ```

  Получаем 1.00. Флаги Rounded и Inexact показывают, что округление выполнено и исходное значение изменилось; строки и десятичные объекты освобождаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_round_money_to_cents.lm3&lang=ru&ref=main#line-1)

- [`number.decimal\qreduce`](../../docs/core_catalog/bindings/number.lm2#L8780)

  **Форма вызова [`mpd_qreduce`](../../docs/core_catalog/bindings/number.lm2#L8780):**

  ```lm2
  number.decimal\mpdecimal\qreduce(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7178)

  Источник: [mpdecimal.h.in:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-487) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:7178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e485cf6bd2ae63ed).

  <a id="reading-method-capi_e485cf6bd2ae63ed"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qrescale`](../../docs/core_catalog/bindings/number.lm2#L8279)

  Измените масштаб числа так, чтобы оно имело показатель 'exp'. Не учитывает точность context, emax, emin, но использует режим округления. Специальные номера спокойно копируются. Ограничения:

  **Форма вызова [`mpd_qrescale`](../../docs/core_catalog/bindings/number.lm2#L8279):**

  ```lm2
  number.decimal\mpdecimal\qrescale(input_result input_a input_exp input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
  result->цифры <= MPD_MAX_PREC+1

  </details>

  **Реализация C:** [mpdecimal.c:7403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7403)

  Источник: [mpdecimal.c:7394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7394) · [mpdecimal.h.in:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-485) · [LMX adapter: number.lm2:8261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c04bca4415f09a4d).

  <a id="reading-method-capi_c04bca4415f09a4d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L8294)

  То же, что mpd_qrescale, но с ослабленными ограничениями. Результат этой function следует использовать только для форматирования числа и никогда в качестве входных данных для других операций.

  **Форма вызова [`mpd_qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L8294):**

  ```lm2
  number.decimal\mpdecimal\qrescale_fmt(input_result input_a input_exp input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
  result->цифры <= MPD_MAX_PREC+1

  </details>

  **Реализация C:** [mpdecimal.c:7423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7423)

  Источник: [mpdecimal.c:7414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7414) · [mpdecimal.h.in:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-486) · [LMX adapter: number.lm2:8261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c39d576f5003d26d).

  <a id="reading-method-capi_c39d576f5003d26d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qscaleb`](../../docs/core_catalog/bindings/number.lm2#L9157)

  b должно быть integer с показателем 0 и находиться в диапазоне +-2*(emax + prec). XXX: На мой взгляд +-(2*emax + prec) было бы более разумно. Результатом является a со значением b, добавленным к его показателю.

  **Форма вызова [`mpd_qscaleb`](../../docs/core_catalog/bindings/number.lm2#L9157):**

  ```lm2
  number.decimal\mpdecimal\qscaleb(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3042)

  Источник: [mpdecimal.c:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-3036) · [mpdecimal.h.in:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-449) · [LMX adapter: number.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2db6aa67476e26f4).

  <a id="reading-method-capi_2db6aa67476e26f4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qtrunc`](../../docs/core_catalog/bindings/number.lm2#L8826)

  **Форма вызова [`mpd_qtrunc`](../../docs/core_catalog/bindings/number.lm2#L8826):**

  ```lm2
  number.decimal\mpdecimal\qtrunc(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7490)

  Источник: [mpdecimal.h.in:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-470) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7490)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e49e59c223fd51e0).

  <a id="reading-method-capi_e49e59c223fd51e0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\quantize`](../../docs/core_catalog/bindings/number.lm2#L9518)

  **Форма вызова [`mpd_quantize`](../../docs/core_catalog/bindings/number.lm2#L9518):**

  ```lm2
  number.decimal\mpdecimal\quantize(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-873)

  Источник: [mpdecimal.h.in:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-638) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_416c8d6d5b87b32e).

  <a id="reading-method-capi_416c8d6d5b87b32e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\rescale`](../../docs/core_catalog/bindings/number.lm2#L8384)

  **Форма вызова [`mpd_rescale`](../../docs/core_catalog/bindings/number.lm2#L8384):**

  ```lm2
  number.decimal\mpdecimal\rescale(input_result input_a input_exp input_ctx)
  ```

  **Реализация C:** [mpsignal.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-881)

  Источник: [mpdecimal.h.in:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-639) · [LMX adapter: number.lm2:8371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8371) · [mpsignal.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e46e832305fff667).

  <a id="reading-method-capi_e46e832305fff667"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\scaleb`](../../docs/core_catalog/bindings/number.lm2#L9540)

  **Форма вызова [`mpd_scaleb`](../../docs/core_catalog/bindings/number.lm2#L9540):**

  ```lm2
  number.decimal\mpdecimal\scaleb(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-406)

  Источник: [mpdecimal.h.in:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-591) · [LMX adapter: number.lm2:9397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9397) · [mpsignal.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5d7cba2ff2aa429f).

  <a id="reading-method-capi_5d7cba2ff2aa429f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\trunc`](../../docs/core_catalog/bindings/number.lm2#L9833)

  **Форма вызова [`mpd_trunc`](../../docs/core_catalog/bindings/number.lm2#L9833):**

  ```lm2
  number.decimal\mpdecimal\trunc(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-929)

  Источник: [mpdecimal.h.in:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-645) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-929)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3dd4a717653dfa48).

  <a id="reading-method-capi_3dd4a717653dfa48"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal128-2"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number.decimal\decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L5316)

  Копии

  **Форма вызова [`decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L5316):**

  ```lm2
  number.decimal\decnumber\decQuadCanonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_15e59e89f85bcd92"></a>
  **Пример на LMX · `decQuadCanonical`**

  Сохраним адрес, возвращённый `decQuadCanonical`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decQuad number.decimal\decnumber\decQuadCanonical(inputDecQuad1 inputDecQuad2)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decBasic.c:1611 (decFloatCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1611)

  Источник: [decQuad.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-142) · [LMX adapter: number.lm2:5308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5308) · [decQuad.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-143) · [LMX adapter: number.lm2:5308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_15e59e89f85bcd92).

  <a id="reading-method-capi_15e59e89f85bcd92"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5600)

  **Форма вызова [`decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5600):**

  ```lm2
  number.decimal\decnumber\decQuadNextMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2692 (decFloatNextMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2692)

  Источник: [decQuad.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-119) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5562) · [decBasic.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a7f79c395216d5bf).

  <a id="reading-method-capi_a7f79c395216d5bf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5607)

  **Форма вызова [`decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5607):**

  ```lm2
  number.decimal\decnumber\decQuadNextPlus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2735 (decFloatNextPlus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2735)

  Источник: [decQuad.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-120) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5562) · [decBasic.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4187075ba1cd819e).

  <a id="reading-method-capi_4187075ba1cd819e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5482)

  **Форма вызова [`decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5482):**

  ```lm2
  number.decimal\decnumber\decQuadNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2781 (decFloatNextToward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2781)

  Источник: [decQuad.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-121) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6b2ff677e0805733).

  <a id="reading-method-capi_6b2ff677e0805733"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5498)

  **Форма вызова [`decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5498):**

  ```lm2
  number.decimal\decnumber\decQuadQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2899 (decFloatQuantize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2899)

  Источник: [decQuad.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-124) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a844711870e55c8d).

  <a id="reading-method-capi_a844711870e55c8d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L5533)

  **Форма вызова [`decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L5533):**

  ```lm2
  number.decimal\decnumber\decQuadScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3353 (decFloatScaleB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  Источник: [decQuad.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-129) · [LMX adapter: number.lm2:5382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5382) · [decBasic.c:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_acf6f8a4e3440f72).

  <a id="reading-method-capi_acf6f8a4e3440f72"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L5824)

  **Форма вызова [`decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L5824):**

  ```lm2
  number.decimal\decnumber\decimal128Canonical(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal128.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-490)

  Источник: [decimal128.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-79) · [LMX adapter: number.lm2:5817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5817) · [decimal128.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9b334bb507d58e49).

  <a id="reading-method-capi_9b334bb507d58e49"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1`, `arg2` — В `decimal32Canonical` `arg1` — число назначения, `arg2` — исходное число.

- [`number.decimal\decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L5869)

  **Форма вызова [`decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L5869):**

  ```lm2
  number.decimal\decnumber\decimal32Canonical(input_arg1 input_arg2)
  ```

  <a id="worked-capi_541414a139afa667"></a>
  **Пример на LMX · `decimal32Canonical`**

  Сохраним адрес, возвращённый `decimal32Canonical`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decimal32 number.decimal\decnumber\decimal32Canonical(inputDecimal321 inputDecimal322)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal32.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-417)

  Источник: [decimal32.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-79) · [LMX adapter: number.lm2:5862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5862) · [decimal32.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_541414a139afa667).

  <a id="reading-method-capi_541414a139afa667"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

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

- [`number.decimal\decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L4635)

  **Форма вызова [`decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L4635):**

  ```lm2
  number.decimal\decnumber\decDoubleLogB(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2475 (decFloatLogB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2475)

  Источник: [decDouble.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-90) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4611) · [decBasic.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_73e65a55969413d8).

  <a id="reading-method-capi_73e65a55969413d8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L5101)

  **Форма вызова [`decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L5101):**

  ```lm2
  number.decimal\decnumber\decNumberExp(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1036)

  Источник: [decNumber.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-119) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1016)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_05d2a931888bce6a).

  <a id="reading-method-capi_05d2a931888bce6a"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L5115)

  **Форма вызова [`decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L5115):**

  ```lm2
  number.decimal\decnumber\decNumberLn(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1256)

  Источник: [decNumber.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-122) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_60bfa78e4ccbcbfe).

  <a id="reading-method-capi_60bfa78e4ccbcbfe"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L5122)

  **Форма вызова [`decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L5122):**

  ```lm2
  number.decimal\decnumber\decNumberLog10(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1384)

  Источник: [decNumber.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-124) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_97204599a58ce902).

  <a id="reading-method-capi_97204599a58ce902"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L5130)

  **Форма вызова [`decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L5130):**

  ```lm2
  number.decimal\decnumber\decNumberLogB(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1322)

  Источник: [decNumber.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-123) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_35f30280f8353aee).

  <a id="reading-method-capi_35f30280f8353aee"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L4987)

  **Форма вызова [`decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L4987):**

  ```lm2
  number.decimal\decnumber\decNumberPower(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1937)

  Источник: [decNumber.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-134) · [LMX adapter: number.lm2:4845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4845) · [decNumber.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1916)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_22b499bf6aa46b1b).

  <a id="reading-method-capi_22b499bf6aa46b1b"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L5186)

  **Форма вызова [`decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L5186):**

  ```lm2
  number.decimal\decnumber\decNumberSquareRoot(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2801)

  Источник: [decNumber.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-144) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_82e239f1c8b7471b).

  <a id="reading-method-capi_82e239f1c8b7471b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5586)

  **Форма вызова [`decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5586):**

  ```lm2
  number.decimal\decnumber\decQuadLogB(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2475 (decFloatLogB)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2475)

  Источник: [decQuad.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-112) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5562) · [decBasic.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3fcdfeb0e19a5415).

  <a id="reading-method-capi_3fcdfeb0e19a5415"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\adjexp`](../../docs/core_catalog/bindings/number.lm2#L10925)

  Скорректированный показатель

  **Форма вызова [`mpd_adjexp`](../../docs/core_catalog/bindings/number.lm2#L10925):**

  ```lm2
  number.decimal\mpdecimal\adjexp(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-201)

  Источник: [mpdecimal.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-199) · [mpdecimal.h.in:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-678) · [LMX adapter: number.lm2:10918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10918)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5115331037ec5e03).

  <a id="reading-method-capi_5115331037ec5e03"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\exp`](../../docs/core_catalog/bindings/number.lm2#L9695)

  **Форма вызова [`mpd_exp`](../../docs/core_catalog/bindings/number.lm2#L9695):**

  ```lm2
  number.decimal\mpdecimal\exp(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-691)

  Источник: [mpdecimal.h.in:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-618) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_911d210cfafc27e6).

  <a id="reading-method-capi_911d210cfafc27e6"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\exp_digits`](../../docs/core_catalog/bindings/number.lm2#L10536)

  количество цифр в показателе степени, неопределенное для MPD_SSIZE_MIN

  **Форма вызова [`mpd_exp_digits`](../../docs/core_catalog/bindings/number.lm2#L10536):**

  ```lm2
  number.decimal\mpdecimal\exp_digits(input_exp)
  ```

  <a id="worked-capi_fae44d789ee3a2fa"></a>
  **Пример на LMX · `mpd_exp_digits`**

  Сверим ответ `exp_digits` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := number.decimal\mpdecimal\exp_digits(exp), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество цифр в показателе степени. Не определено для MPD_SSIZE_MIN.

  </details>

  **Реализация C:** [mpdecimal.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-257)

  Источник: [mpdecimal.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-255) · [mpdecimal.h.in:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-689) · [LMX adapter: number.lm2:10530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fae44d789ee3a2fa).

  <a id="reading-method-capi_fae44d789ee3a2fa"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\ieee_context`](../../docs/core_catalog/bindings/number.lm2#L7296)

  **Форма вызова [`mpd_ieee_context`](../../docs/core_catalog/bindings/number.lm2#L7296):**

  ```lm2
  number.decimal\mpdecimal\ieee_context(input_ctx input_bits)
  ```

  **Реализация C:** [context.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-128)

  Источник: [mpdecimal.h.in:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-274) · [LMX adapter: number.lm2:7288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7288) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c4ca99e5dfe1c8ed).

  <a id="reading-method-capi_c4ca99e5dfe1c8ed"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\invroot`](../../docs/core_catalog/bindings/number.lm2#L9723)

  **Форма вызова [`mpd_invroot`](../../docs/core_catalog/bindings/number.lm2#L9723):**

  ```lm2
  number.decimal\mpdecimal\invroot(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-961)

  Источник: [mpdecimal.h.in:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-649) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-961)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e22525231df81cfb).

  <a id="reading-method-capi_e22525231df81cfb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\ln`](../../docs/core_catalog/bindings/number.lm2#L9732)

  **Форма вызова [`mpd_ln`](../../docs/core_catalog/bindings/number.lm2#L9732):**

  ```lm2
  number.decimal\mpdecimal\ln(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-708)

  Источник: [mpdecimal.h.in:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-620) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9852f93ef4ffacc6).

  <a id="reading-method-capi_9852f93ef4ffacc6"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\log10`](../../docs/core_catalog/bindings/number.lm2#L9741)

  **Форма вызова [`mpd_log10`](../../docs/core_catalog/bindings/number.lm2#L9741):**

  ```lm2
  number.decimal\mpdecimal\log10(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-716)

  Источник: [mpdecimal.h.in:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-621) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0592de724d7cafab).

  <a id="reading-method-capi_0592de724d7cafab"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\logb`](../../docs/core_catalog/bindings/number.lm2#L9750)

  **Форма вызова [`mpd_logb`](../../docs/core_catalog/bindings/number.lm2#L9750):**

  ```lm2
  number.decimal\mpdecimal\logb(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-382)

  Источник: [mpdecimal.h.in:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-588) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6056ebc35b53b4b3).

  <a id="reading-method-capi_6056ebc35b53b4b3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\pow`](../../docs/core_catalog/bindings/number.lm2#L9590)

  **Форма вызова [`mpd_pow`](../../docs/core_catalog/bindings/number.lm2#L9590):**

  ```lm2
  number.decimal\mpdecimal\pow(input_result input_base input_exp input_ctx)
  ```

  **Реализация C:** [mpsignal.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-856)

  Источник: [mpdecimal.h.in:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-636) · [LMX adapter: number.lm2:9579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9579) · [mpsignal.c:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-856)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0ef0772c3b4bcb54).

  <a id="reading-method-capi_0ef0772c3b4bcb54"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\qexp`](../../docs/core_catalog/bindings/number.lm2#L8650)

  опыт(а)

  **Форма вызова [`mpd_qexp`](../../docs/core_catalog/bindings/number.lm2#L8650):**

  ```lm2
  number.decimal\mpdecimal\qexp(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4494)

  Источник: [mpdecimal.c:4492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4492) · [mpdecimal.h.in:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-515) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_aef3fb57ade467d9).

  <a id="reading-method-capi_aef3fb57ade467d9"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\qinvroot`](../../docs/core_catalog/bindings/number.lm2#L8685)

  **Форма вызова [`mpd_qinvroot`](../../docs/core_catalog/bindings/number.lm2#L8685):**

  ```lm2
  number.decimal\mpdecimal\qinvroot(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7996)

  Источник: [mpdecimal.h.in:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-520) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:7996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9bd682fa5402afbe).

  <a id="reading-method-capi_9bd682fa5402afbe"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qln`](../../docs/core_catalog/bindings/number.lm2#L8697)

  пер(а)

  **Форма вызова [`mpd_qln`](../../docs/core_catalog/bindings/number.lm2#L8697):**

  ```lm2
  number.decimal\mpdecimal\qln(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:5059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5059)

  Источник: [mpdecimal.c:5057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5057) · [mpdecimal.h.in:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-517) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fabd6609c690af90).

  <a id="reading-method-capi_fabd6609c690af90"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\qln10`](../../docs/core_catalog/bindings/number.lm2#L7840)

  Установите 'result' в журнал (10). Ошибка Ulp: abs(result - log(10)) < ulp(log(10)) Относительная ошибка: abs(result - log(10)) < 5 * 10**-prec * log(10)

  **Форма вызова [`mpd_qln10`](../../docs/core_catalog/bindings/number.lm2#L7840):**

  ```lm2
  number.decimal\mpdecimal\qln10(input_result input_prec input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Относительная ошибка не выводится из ошибки ulp, а рассчитывается отдельно с использованием того факта, что 23/10 < log(10) < 24/10.

  </details>

  **Реализация C:** [mpdecimal.c:4753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4753)

  Источник: [mpdecimal.c:4744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-4744) · [mpdecimal.h.in:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-516) · [LMX adapter: number.lm2:7828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7828)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_37a30720fef15926).

  <a id="reading-method-capi_37a30720fef15926"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qlog10`](../../docs/core_catalog/bindings/number.lm2#L8709)

  log10(а)

  **Форма вызова [`mpd_qlog10`](../../docs/core_catalog/bindings/number.lm2#L8709):**

  ```lm2
  number.decimal\mpdecimal\qlog10(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:5251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5251)

  Источник: [mpdecimal.c:5249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5249) · [mpdecimal.h.in:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-518) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8a17312f63bd317b).

  <a id="reading-method-capi_8a17312f63bd317b"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\qlogb`](../../docs/core_catalog/bindings/number.lm2#L8721)

  Экспонента величины старшей цифры операнда.

  **Форма вызова [`mpd_qlogb`](../../docs/core_catalog/bindings/number.lm2#L8721):**

  ```lm2
  number.decimal\mpdecimal\qlogb(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2850)

  Источник: [mpdecimal.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2848) · [mpdecimal.h.in:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-447) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a5f5f85a75b8edd7).

  <a id="reading-method-capi_a5f5f85a75b8edd7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qpow`](../../docs/core_catalog/bindings/number.lm2#L9221)

  Степенная function: base**exp

  **Форма вызова [`mpd_qpow`](../../docs/core_catalog/bindings/number.lm2#L9221):**

  ```lm2
  number.decimal\mpdecimal\qpow(input_result input_base input_exp input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6851)

  Источник: [mpdecimal.c:6849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6849) · [mpdecimal.h.in:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-513) · [LMX adapter: number.lm2:9206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_79193ceb05a901f3).

  <a id="reading-method-capi_79193ceb05a901f3"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\qsqrt`](../../docs/core_catalog/bindings/number.lm2#L8815)

  **Форма вызова [`mpd_qsqrt`](../../docs/core_catalog/bindings/number.lm2#L8815):**

  ```lm2
  number.decimal\mpdecimal\qsqrt(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8168)

  Источник: [mpdecimal.h.in:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-519) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f86e399e7488426c).

  <a id="reading-method-capi_f86e399e7488426c"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\sqrt`](../../docs/core_catalog/bindings/number.lm2#L9824)

  **Форма вызова [`mpd_sqrt`](../../docs/core_catalog/bindings/number.lm2#L9824):**

  ```lm2
  number.decimal\mpdecimal\sqrt(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-953)

  Источник: [mpdecimal.h.in:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-648) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d37617e3865b5ae4).

  <a id="reading-method-capi_d37617e3865b5ae4"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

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

- [`number.decimal\decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L4670)

  **Форма вызова [`decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L4670):**

  ```lm2
  number.decimal\decnumber\decDoubleReduce(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3189 (decFloatReduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3189)

  Источник: [decDouble.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-103) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4611) · [decBasic.c:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5a934efc247633d3).

  <a id="reading-method-capi_5a934efc247633d3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L5179)

  **Форма вызова [`decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L5179):**

  ```lm2
  number.decimal\decnumber\decNumberReduce(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_15cb34d884e11f88"></a>
  **Пример на LMX · `decNumberReduce`**

  Сохраним адрес, возвращённый `decNumberReduce`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decNumberReduce(inputDecNumber1 inputDecNumber2 inputDecContext3)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decNumber.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2307)

  Источник: [decNumber.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-136) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2307)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_15cb34d884e11f88).

  <a id="reading-method-capi_15cb34d884e11f88"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5621)

  **Форма вызова [`decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5621):**

  ```lm2
  number.decimal\decnumber\decQuadReduce(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3189 (decFloatReduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3189)

  Источник: [decQuad.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-125) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5562) · [decBasic.c:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_78bfe599f8e24bd5).

  <a id="reading-method-capi_78bfe599f8e24bd5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\powmod`](../../docs/core_catalog/bindings/number.lm2#L9297)

  **Форма вызова [`mpd_powmod`](../../docs/core_catalog/bindings/number.lm2#L9297):**

  ```lm2
  number.decimal\mpdecimal\powmod(input_result input_base input_exp input_mod input_ctx)
  ```

  **Реализация C:** [mpsignal.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-864)

  Источник: [mpdecimal.h.in:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-637) · [LMX adapter: number.lm2:9284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9284) · [mpsignal.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_cec3100ecd97d96f).

  <a id="reading-method-capi_cec3100ecd97d96f"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\qpowmod`](../../docs/core_catalog/bindings/number.lm2#L9263)

  function powmod: (base**exp) % mod

  **Форма вызова [`mpd_qpowmod`](../../docs/core_catalog/bindings/number.lm2#L9263):**

  ```lm2
  number.decimal\mpdecimal\qpowmod(input_result input_base input_exp input_mod input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6972)

  Источник: [mpdecimal.c:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6970) · [mpdecimal.h.in:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-514) · [LMX adapter: number.lm2:9246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_af078543fe38acf7).

  <a id="reading-method-capi_af078543fe38acf7"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`number.decimal\reduce`](../../docs/core_catalog/bindings/number.lm2#L9795)

  **Форма вызова [`mpd_reduce`](../../docs/core_catalog/bindings/number.lm2#L9795):**

  ```lm2
  number.decimal\mpdecimal\reduce(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-889)

  Источник: [mpdecimal.h.in:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-640) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c6e3b286c77684b).

  <a id="reading-method-capi_9c6e3b286c77684b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
