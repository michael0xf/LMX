# Сравнение и классификация чисел

Сравнение и классификация чисел — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `number.decimal`.

Сравнение численных значений, классификация и полный порядок представлений отвечают на разные вопросы. Методы учитывают специальные значения, в том числе NaN и бесконечности; варианты total order задают порядок и для таких представлений.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3613) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6861) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |

- [`number.decimal\decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L5996)

  Невычислительный

  **Форма вызова [`decDoubleClass`](../../docs/core_catalog/bindings/number.lm2#L5996):**

  ```lm2
  number.decimal\decnumber\decDoubleClass(input_arg1)
  ```

  <a id="worked-capi_ac31d07fe619328e"></a>
  **Пример на LMX · `decDoubleClass`**

  Соберём входные данные для `decDoubleClass` в одном описании метода.

  ```lm2
  ReadDecDoubleClass:
      const: inputDecDouble1 :@number.decimal\decnumber\decDouble
      return: number.decimal\decnumber\enum_decClass
      run:
          return: number.decimal\decnumber\decDoubleClass(inputDecDouble1)
  ```

  При вызове `run` получим значение типа `enum_decClass`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1621)

  Источник: [decDouble.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-127) · [LMX adapter: number.lm2:5990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5990) · [decDouble.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-128) · [LMX adapter: number.lm2:5990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ac31d07fe619328e).

  <a id="reading-method-capi_ac31d07fe619328e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4460)

  Сравнения

  **Форма вызова [`decDoubleCompare`](../../docs/core_catalog/bindings/number.lm2#L4460):**

  ```lm2
  number.decimal\decnumber\decDoubleCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1677)

  Источник: [decDouble.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-114) · [LMX adapter: number.lm2:4432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4432) · [decDouble.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-115) · [LMX adapter: number.lm2:4432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4432)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e80856618a2dc53b).

  <a id="reading-method-capi_e80856618a2dc53b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4468)

  **Форма вызова [`decDoubleCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4468):**

  ```lm2
  number.decimal\decnumber\decDoubleCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1701)

  Источник: [decDouble.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-116) · [LMX adapter: number.lm2:4432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4432) · [decBasic.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e4a024fb58323a1a).

  <a id="reading-method-capi_e4a024fb58323a1a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4397)

  **Форма вызова [`decDoubleCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4397):**

  ```lm2
  number.decimal\decnumber\decDoubleCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1727)

  Источник: [decDouble.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-117) · [LMX adapter: number.lm2:4389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4389) · [decBasic.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_df373fc79bf7b89b).

  <a id="reading-method-capi_df373fc79bf7b89b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4404)

  **Форма вызова [`decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4404):**

  ```lm2
  number.decimal\decnumber\decDoubleCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1793)

  Источник: [decDouble.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-118) · [LMX adapter: number.lm2:4389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4389) · [decBasic.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1788)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_43585de139fb4697).

  <a id="reading-method-capi_43585de139fb4697"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4411)

  **Форма вызова [`decDoubleCopySign`](../../docs/core_catalog/bindings/number.lm2#L4411):**

  ```lm2
  number.decimal\decnumber\decDoubleCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1862)

  Источник: [decDouble.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-125) · [LMX adapter: number.lm2:4389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4389) · [decBasic.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1855)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0506323f97833766).

  <a id="reading-method-capi_0506323f97833766"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6019)

  **Форма вызова [`decDoubleIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6019):**

  ```lm2
  number.decimal\decnumber\decDoubleIsCanonical(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367)

  Источник: [decDouble.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-131) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4a7f56397e24ee6d).

  <a id="reading-method-capi_4a7f56397e24ee6d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6024)

  **Форма вызова [`decDoubleIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6024):**

  ```lm2
  number.decimal\decnumber\decDoubleIsFinite(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409)

  Источник: [decDouble.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-132) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_398a2b6688534158).

  <a id="reading-method-capi_398a2b6688534158"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6029)

  **Форма вызова [`decDoubleIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6029):**

  ```lm2
  number.decimal\decnumber\decDoubleIsInfinite(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412)

  Источник: [decDouble.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-133) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1ca5b3ed73203a21).

  <a id="reading-method-capi_1ca5b3ed73203a21"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6034)

  **Форма вызова [`decDoubleIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6034):**

  ```lm2
  number.decimal\decnumber\decDoubleIsInteger(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415)

  Источник: [decDouble.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-134) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5cc161ad10837f8b).

  <a id="reading-method-capi_5cc161ad10837f8b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6040)

  **Форма вызова [`decDoubleIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6040):**

  ```lm2
  number.decimal\decnumber\decDoubleIsLogical(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418)

  Источник: [decDouble.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-135) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_12a28dbd936a32bc).

  <a id="reading-method-capi_12a28dbd936a32bc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6045)

  **Форма вызова [`decDoubleIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6045):**

  ```lm2
  number.decimal\decnumber\decDoubleIsNaN(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421)

  Источник: [decDouble.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-136) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_44a72f80968ce10c).

  <a id="reading-method-capi_44a72f80968ce10c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6050)

  **Форма вызова [`decDoubleIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6050):**

  ```lm2
  number.decimal\decnumber\decDoubleIsNegative(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424)

  Источник: [decDouble.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-137) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_daa6dc5e7999144d).

  <a id="reading-method-capi_daa6dc5e7999144d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6055)

  **Форма вызова [`decDoubleIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6055):**

  ```lm2
  number.decimal\decnumber\decDoubleIsNormal(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427)

  Источник: [decDouble.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-138) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cc33c931d917a987).

  <a id="reading-method-capi_cc33c931d917a987"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6060)

  **Форма вызова [`decDoubleIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6060):**

  ```lm2
  number.decimal\decnumber\decDoubleIsPositive(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436)

  Источник: [decDouble.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-139) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5a56cc3076209d46).

  <a id="reading-method-capi_5a56cc3076209d46"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6065)

  **Форма вызова [`decDoubleIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6065):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSignaling(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439)

  Источник: [decDouble.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-140) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8eaa789ff815b49e).

  <a id="reading-method-capi_8eaa789ff815b49e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6070)

  **Форма вызова [`decDoubleIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6070):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSignalling(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442)

  Источник: [decDouble.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-141) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bc4730646dcaa3da).

  <a id="reading-method-capi_bc4730646dcaa3da"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6075)

  **Форма вызова [`decDoubleIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6075):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSigned(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445)

  Источник: [decDouble.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-142) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_df97131449046316).

  <a id="reading-method-capi_df97131449046316"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6080)

  **Форма вызова [`decDoubleIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6080):**

  ```lm2
  number.decimal\decnumber\decDoubleIsSubnormal(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448)

  Источник: [decDouble.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-143) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7d1b531edc0266d5).

  <a id="reading-method-capi_7d1b531edc0266d5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6085)

  **Форма вызова [`decDoubleIsZero`](../../docs/core_catalog/bindings/number.lm2#L6085):**

  ```lm2
  number.decimal\decnumber\decDoubleIsZero(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456)

  Источник: [decDouble.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-144) · [LMX adapter: number.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6009) · [decBasic.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7546796e9f90586a).

  <a id="reading-method-capi_7546796e9f90586a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4492)

  **Форма вызова [`decDoubleMax`](../../docs/core_catalog/bindings/number.lm2#L4492):**

  ```lm2
  number.decimal\decnumber\decDoubleMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2519)

  Источник: [decDouble.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-91) · [LMX adapter: number.lm2:4432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4432) · [decBasic.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2ce065a21db61d3a).

  <a id="reading-method-capi_2ce065a21db61d3a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4500)

  **Форма вызова [`decDoubleMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4500):**

  ```lm2
  number.decimal\decnumber\decDoubleMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2552)

  Источник: [decDouble.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-92) · [LMX adapter: number.lm2:4432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4432) · [decBasic.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_fa1213c6f40e529e).

  <a id="reading-method-capi_fa1213c6f40e529e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4508)

  **Форма вызова [`decDoubleMin`](../../docs/core_catalog/bindings/number.lm2#L4508):**

  ```lm2
  number.decimal\decnumber\decDoubleMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2578)

  Источник: [decDouble.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-93) · [LMX adapter: number.lm2:4432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4432) · [decBasic.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_10439ad64401696e).

  <a id="reading-method-capi_10439ad64401696e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4516)

  **Форма вызова [`decDoubleMinMag`](../../docs/core_catalog/bindings/number.lm2#L4516):**

  ```lm2
  number.decimal\decnumber\decDoubleMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2611)

  Источник: [decDouble.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-94) · [LMX adapter: number.lm2:4432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4432) · [decBasic.c:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6b6bfe87e5664498).

  <a id="reading-method-capi_6b6bfe87e5664498"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4643)

  **Форма вызова [`decDoubleMinus`](../../docs/core_catalog/bindings/number.lm2#L4643):**

  ```lm2
  number.decimal\decnumber\decDoubleMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2640)

  Источник: [decDouble.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-95) · [LMX adapter: number.lm2:4612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4612) · [decBasic.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b6b96432816e3d0a).

  <a id="reading-method-capi_b6b96432816e3d0a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L5977)

  **Форма вызова [`decDoubleSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L5977):**

  ```lm2
  number.decimal\decnumber\decDoubleSameQuantum(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3328)

  Источник: [decDouble.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-146) · [LMX adapter: number.lm2:5971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5971) · [decBasic.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_de9c8b8a5f57a236).

  <a id="reading-method-capi_de9c8b8a5f57a236"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6267)

  Утилиты, зависящие от format

  **Форма вызова [`decimal64IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6267):**

  ```lm2
  number.decimal\decnumber\decimal64IsCanonical(input_arg1)
  ```

  **Реализация C:** [decimal64.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-462)

  Источник: [decimal64.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-79) · [LMX adapter: number.lm2:6261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6261) · [decimal64.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-80) · [LMX adapter: number.lm2:6261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9c772766a00cc46f).

  <a id="reading-method-capi_9c772766a00cc46f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |
| `a`, `b`, `dec`, `result`, `nanresult` | В mpdecimal `a`/`b` — сравниваемые значения, `dec` — значение предиката; `result` получает десятичный результат, `nanresult` — результат сравнения с NaN. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number.decimal\decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3821)

  Утилиты

  **Форма вызова [`decNumberClass`](../../docs/core_catalog/bindings/number.lm2#L3821):**

  ```lm2
  number.decimal\decnumber\decNumberClass(input_arg1 input_arg2)
  ```

  <a id="worked-capi_975d5892d3a7c2ba"></a>
  **Пример на LMX · `decNumberClass`**

  Соберём входные данные для `decNumberClass` в одном описании метода.

  ```lm2
  ReadDecNumberClass:
      const: inputDecNumber1 :@number.decimal\decnumber\decNumber
      inputDecContext2 :@number.decimal\decnumber\decContext
      return: number.decimal\decnumber\enum_decClass
      run:
          return: number.decimal\decnumber\decNumberClass(inputDecNumber1 inputDecContext2)
  ```

  При вызове `run` получим значение типа `enum_decClass`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [decNumber.c:3297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3297)

  Источник: [decNumber.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-150) · [LMX adapter: number.lm2:3813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3813) · [decNumber.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-151) · [LMX adapter: number.lm2:3813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3813)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_975d5892d3a7c2ba).

  <a id="reading-method-capi_975d5892d3a7c2ba"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L4873)

  **Форма вызова [`decNumberCompare`](../../docs/core_catalog/bindings/number.lm2#L4873):**

  ```lm2
  number.decimal\decnumber\decNumberCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-853)

  Источник: [decNumber.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-113) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-846)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_48a8fb30259da612).

  <a id="reading-method-capi_48a8fb30259da612"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4881)

  **Форма вызова [`decNumberCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L4881):**

  ```lm2
  number.decimal\decnumber\decNumberCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-873)

  Источник: [decNumber.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-114) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-866)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_dcc5568685397e91).

  <a id="reading-method-capi_dcc5568685397e91"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4890)

  **Форма вызова [`decNumberCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L4890):**

  ```lm2
  number.decimal\decnumber\decNumberCompareTotal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-894)

  Источник: [decNumber.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-115) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9d9d1561aa80c83d).

  <a id="reading-method-capi_9d9d1561aa80c83d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4899)

  **Форма вызова [`decNumberCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L4899):**

  ```lm2
  number.decimal\decnumber\decNumberCompareTotalMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-915)

  Источник: [decNumber.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-116) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-907)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_295b071c8af3b68f).

  <a id="reading-method-capi_295b071c8af3b68f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4817)

  **Форма вызова [`decNumberCopySign`](../../docs/core_catalog/bindings/number.lm2#L4817):**

  ```lm2
  number.decimal\decnumber\decNumberCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3432)

  Источник: [decNumber.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-156) · [LMX adapter: number.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4809) · [decNumber.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_240244022eaff9d4).

  <a id="reading-method-capi_240244022eaff9d4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3833)

  function для тестирования decNumbers (нормальность зависит от context)

  **Форма вызова [`decNumberIsNormal`](../../docs/core_catalog/bindings/number.lm2#L3833):**

  ```lm2
  number.decimal\decnumber\decNumberIsNormal(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:3514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3514)

  Источник: [decNumber.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-164) · [LMX adapter: number.lm2:3825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3825) · [decNumber.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-165) · [LMX adapter: number.lm2:3825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_406b3dd40005bc77).

  <a id="reading-method-capi_406b3dd40005bc77"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3839)

  **Форма вызова [`decNumberIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L3839):**

  ```lm2
  number.decimal\decnumber\decNumberIsSubnormal(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:3534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3534)

  Источник: [decNumber.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-166) · [LMX adapter: number.lm2:3825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3825) · [decNumber.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_64b5c74b6749fbcd).

  <a id="reading-method-capi_64b5c74b6749fbcd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L4925)

  **Форма вызова [`decNumberMax`](../../docs/core_catalog/bindings/number.lm2#L4925):**

  ```lm2
  number.decimal\decnumber\decNumberMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1532)

  Источник: [decNumber.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-125) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_99f1effb978a4964).

  <a id="reading-method-capi_99f1effb978a4964"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4934)

  **Форма вызова [`decNumberMaxMag`](../../docs/core_catalog/bindings/number.lm2#L4934):**

  ```lm2
  number.decimal\decnumber\decNumberMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1555)

  Источник: [decNumber.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-126) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f3d8c1a3fb1c5518).

  <a id="reading-method-capi_f3d8c1a3fb1c5518"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L4943)

  **Форма вызова [`decNumberMin`](../../docs/core_catalog/bindings/number.lm2#L4943):**

  ```lm2
  number.decimal\decnumber\decNumberMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1578)

  Источник: [decNumber.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-127) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_064f0f7cdf65754d).

  <a id="reading-method-capi_064f0f7cdf65754d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L4952)

  **Форма вызова [`decNumberMinMag`](../../docs/core_catalog/bindings/number.lm2#L4952):**

  ```lm2
  number.decimal\decnumber\decNumberMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decNumber.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1601)

  Источник: [decNumber.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-128) · [LMX adapter: number.lm2:4846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4846) · [decNumber.c:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6b36e0c0f89b2ffe).

  <a id="reading-method-capi_6b36e0c0f89b2ffe"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5138)

  **Форма вызова [`decNumberMinus`](../../docs/core_catalog/bindings/number.lm2#L5138):**

  ```lm2
  number.decimal\decnumber\decNumberMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1626)

  Источник: [decNumber.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-129) · [LMX adapter: number.lm2:5085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5085) · [decNumber.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e1df28337a7e007f).

  <a id="reading-method-capi_e1df28337a7e007f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4824)

  **Форма вызова [`decNumberSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L4824):**

  ```lm2
  number.decimal\decnumber\decNumberSameQuantum(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2571)

  Источник: [decNumber.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-141) · [LMX adapter: number.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4809) · [decNumber.c:2565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e19b2e669755bdc0).

  <a id="reading-method-capi_e19b2e669755bdc0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\check_nan`](../../docs/core_catalog/bindings/number.lm2#L9627)

  **Форма вызова [`mpd_check_nan`](../../docs/core_catalog/bindings/number.lm2#L9627):**

  ```lm2
  number.decimal\mpdecimal\check_nan(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-96)

  Источник: [mpdecimal.h.in:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-556) · [LMX adapter: number.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9615) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:9615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fc7cb7e461644a1c).

  <a id="reading-method-capi_fc7cb7e461644a1c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\check_nans`](../../docs/core_catalog/bindings/number.lm2#L9370)

  **Форма вызова [`mpd_check_nans`](../../docs/core_catalog/bindings/number.lm2#L9370):**

  ```lm2
  number.decimal\mpdecimal\check_nans(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-107)

  Источник: [mpdecimal.h.in:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-557) · [LMX adapter: number.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9356) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_238596d59f321874).

  <a id="reading-method-capi_238596d59f321874"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\class`](../../docs/core_catalog/bindings/number.lm2#L7009)

  class операнда. Возвращает pointer на имя константы.

  **Форма вызова [`mpd_class`](../../docs/core_catalog/bindings/number.lm2#L7009):**

  ```lm2
  number.decimal\mpdecimal\class(input_a input_ctx)
  ```

  **Реализация C:** [mpdecimal.c:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2770)

  Источник: [mpdecimal.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2768) · [mpdecimal.h.in:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-436) · [LMX adapter: number.lm2:6999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_210e99190114787b).

  <a id="reading-method-capi_210e99190114787b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\cmp`](../../docs/core_catalog/bindings/number.lm2#L7070)

  **Форма вызова [`mpd_cmp`](../../docs/core_catalog/bindings/number.lm2#L7070):**

  ```lm2
  number.decimal\mpdecimal\cmp(input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-465)

  Источник: [mpdecimal.h.in:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-598) · [LMX adapter: number.lm2:7059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7059) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:7059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f8f815a30849e2a4).

  <a id="reading-method-capi_f8f815a30849e2a4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10733)

  Сравните операнды, используя общий порядок.

  **Форма вызова [`mpd_cmp_total`](../../docs/core_catalog/bindings/number.lm2#L10733):**

  ```lm2
  number.decimal\mpdecimal\cmp_total(input_a input_b)
  ```

  **Реализация C:** [mpdecimal.c:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2381)

  Источник: [mpdecimal.c:2379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2379) · [mpdecimal.h.in:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-463) · [LMX adapter: number.lm2:10724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8889ab3be814e46d).

  <a id="reading-method-capi_8889ab3be814e46d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10742)

  Сравните величину операндов, используя общий порядок.

  **Форма вызова [`mpd_cmp_total_mag`](../../docs/core_catalog/bindings/number.lm2#L10742):**

  ```lm2
  number.decimal\mpdecimal\cmp_total_mag(input_a input_b)
  ```

  **Реализация C:** [mpdecimal.c:2444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2444)

  Источник: [mpdecimal.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2442) · [mpdecimal.h.in:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-464) · [LMX adapter: number.lm2:10724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_cf962dd08bc51b90).

  <a id="reading-method-capi_cf962dd08bc51b90"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\compare`](../../docs/core_catalog/bindings/number.lm2#L9382)

  **Форма вызова [`mpd_compare`](../../docs/core_catalog/bindings/number.lm2#L9382):**

  ```lm2
  number.decimal\mpdecimal\compare(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-475)

  Источник: [mpdecimal.h.in:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-599) · [LMX adapter: number.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9356) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_513390e4d0eabf7c).

  <a id="reading-method-capi_513390e4d0eabf7c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9394)

  **Форма вызова [`mpd_compare_signal`](../../docs/core_catalog/bindings/number.lm2#L9394):**

  ```lm2
  number.decimal\mpdecimal\compare_signal(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-485)

  Источник: [mpdecimal.h.in:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-600) · [LMX adapter: number.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9356) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:9356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_940d8725ef7370e8).

  <a id="reading-method-capi_940d8725ef7370e8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\compare_total`](../../docs/core_catalog/bindings/number.lm2#L8845)

  Сравните a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

  **Форма вызова [`mpd_compare_total`](../../docs/core_catalog/bindings/number.lm2#L8845):**

  ```lm2
  number.decimal\mpdecimal\compare_total(input_result input_a input_b)
  ```

  **Реализация C:** [mpdecimal.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2433)

  Источник: [mpdecimal.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2427) · [mpdecimal.h.in:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-465) · [LMX adapter: number.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_14e96d582e165003).

  <a id="reading-method-capi_14e96d582e165003"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8857)

  Сравните величину a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

  **Форма вызова [`mpd_compare_total_mag`](../../docs/core_catalog/bindings/number.lm2#L8857):**

  ```lm2
  number.decimal\mpdecimal\compare_total_mag(input_result input_a input_b)
  ```

  **Реализация C:** [mpdecimal.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2463)

  Источник: [mpdecimal.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2457) · [mpdecimal.h.in:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-466) · [LMX adapter: number.lm2:8832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e6a9e9adeb873489).

  <a id="reading-method-capi_e6a9e9adeb873489"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9433)

  **Форма вызова [`mpd_copy_sign`](../../docs/core_catalog/bindings/number.lm2#L9433):**

  ```lm2
  number.decimal\mpdecimal\copy_sign(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-365)

  Источник: [mpdecimal.h.in:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-586) · [LMX adapter: number.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9398) · [mpsignal.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_143cf3cda58797c6).

  <a id="reading-method-capi_143cf3cda58797c6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10768)

  Канонический

  **Форма вызова [`mpd_iscanonical`](../../docs/core_catalog/bindings/number.lm2#L10768):**

  ```lm2
  number.decimal\mpdecimal\iscanonical(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-265)

  Источник: [mpdecimal.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-263) · [mpdecimal.h.in:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-691) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a2f12331cb3937ba).

  <a id="reading-method-capi_a2f12331cb3937ba"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10775)

  Данные десятичной дроби являются константой

  **Форма вызова [`mpd_isconst_data`](../../docs/core_catalog/bindings/number.lm2#L10775):**

  ```lm2
  number.decimal\mpdecimal\isconst_data(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-440)

  Источник: [mpdecimal.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-438) · [mpdecimal.h.in:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-725) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_71ec1312554d65d6).

  <a id="reading-method-capi_71ec1312554d65d6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10782)

  Динамический десятичный

  **Форма вызова [`mpd_isdynamic`](../../docs/core_catalog/bindings/number.lm2#L10782):**

  ```lm2
  number.decimal\mpdecimal\isdynamic(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-405)

  Источник: [mpdecimal.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-403) · [mpdecimal.h.in:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-720) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5e5c6e384e7409b8).

  <a id="reading-method-capi_5e5c6e384e7409b8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10789)

  Данные десятичной дроби являются динамическими

  **Форма вызова [`mpd_isdynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10789):**

  ```lm2
  number.decimal\mpdecimal\isdynamic_data(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-419)

  Источник: [mpdecimal.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-417) · [mpdecimal.h.in:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-722) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d73a84583b8f4765).

  <a id="reading-method-capi_d73a84583b8f4765"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\iseven`](../../docs/core_catalog/bindings/number.lm2#L10796)

  даже десятичное, определено только для целых чисел

  **Форма вызова [`mpd_iseven`](../../docs/core_catalog/bindings/number.lm2#L10796):**

  ```lm2
  number.decimal\mpdecimal\iseven(input_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Четное: Не определено для нецелых чисел!

  </details>

  **Реализация C:** [mpdecimal.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1042)

  Источник: [mpdecimal.c:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1040) · [mpdecimal.h.in:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-713) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f5dd710f31057ab6).

  <a id="reading-method-capi_f5dd710f31057ab6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isfinite`](../../docs/core_catalog/bindings/number.lm2#L10803)

  Конечный

  **Форма вызова [`mpd_isfinite`](../../docs/core_catalog/bindings/number.lm2#L10803):**

  ```lm2
  number.decimal\mpdecimal\isfinite(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-273)

  Источник: [mpdecimal.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-271) · [mpdecimal.h.in:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-692) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6a6b415d6a11242a).

  <a id="reading-method-capi_6a6b415d6a11242a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10810)

  бесконечный

  **Форма вызова [`mpd_isinfinite`](../../docs/core_catalog/bindings/number.lm2#L10810):**

  ```lm2
  number.decimal\mpdecimal\isinfinite(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-280)

  Источник: [mpdecimal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-278) · [mpdecimal.h.in:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-693) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c7b483e2e0620cda).

  <a id="reading-method-capi_c7b483e2e0620cda"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isinteger`](../../docs/core_catalog/bindings/number.lm2#L10817)

  integer

  **Форма вызова [`mpd_isinteger`](../../docs/core_catalog/bindings/number.lm2#L10817):**

  ```lm2
  number.decimal\mpdecimal\isinteger(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-963)

  Источник: [mpdecimal.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-961) · [mpdecimal.h.in:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-694) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fd44a07c1065ed64).

  <a id="reading-method-capi_fd44a07c1065ed64"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isnan`](../../docs/core_catalog/bindings/number.lm2#L10824)

  NaN

  **Форма вызова [`mpd_isnan`](../../docs/core_catalog/bindings/number.lm2#L10824):**

  ```lm2
  number.decimal\mpdecimal\isnan(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-287)

  Источник: [mpdecimal.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-285) · [mpdecimal.h.in:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-695) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f9b9bcda6a9ed3b3).

  <a id="reading-method-capi_f9b9bcda6a9ed3b3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isnegative`](../../docs/core_catalog/bindings/number.lm2#L10831)

  Отрицательный

  **Форма вызова [`mpd_isnegative`](../../docs/core_catalog/bindings/number.lm2#L10831):**

  ```lm2
  number.decimal\mpdecimal\isnegative(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-294)

  Источник: [mpdecimal.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-292) · [mpdecimal.h.in:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-696) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_592e38f9dfe2d49d).

  <a id="reading-method-capi_592e38f9dfe2d49d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isnormal`](../../docs/core_catalog/bindings/number.lm2#L7023)

  Нормальный

  **Форма вызова [`mpd_isnormal`](../../docs/core_catalog/bindings/number.lm2#L7023):**

  ```lm2
  number.decimal\mpdecimal\isnormal(input_dec input_ctx)
  ```

  **Реализация C:** [mpdecimal.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-350)

  Источник: [mpdecimal.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-348) · [mpdecimal.h.in:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-705) · [LMX adapter: number.lm2:7013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7013)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0475f1eeda7df703).

  <a id="reading-method-capi_0475f1eeda7df703"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isodd`](../../docs/core_catalog/bindings/number.lm2#L10838)

  нечетное десятичное число, определено только для целых чисел

  **Форма вызова [`mpd_isodd`](../../docs/core_catalog/bindings/number.lm2#L10838):**

  ```lm2
  number.decimal\mpdecimal\isodd(input_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Нечетное десятичное число: не определено для нецелых чисел!

  </details>

  **Реализация C:** [mpdecimal.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1027)

  Источник: [mpdecimal.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1025) · [mpdecimal.h.in:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-711) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e615780f3b646b67).

  <a id="reading-method-capi_e615780f3b646b67"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L10845)

  нечетный коэффициент

  **Форма вызова [`mpd_isoddcoeff`](../../docs/core_catalog/bindings/number.lm2#L10845):**

  ```lm2
  number.decimal\mpdecimal\isoddcoeff(input_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Нечетный коэффициент

  </details>

  **Реализация C:** [mpdecimal.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-377)

  Источник: [mpdecimal.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-375) · [mpdecimal.h.in:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-709) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_68c290204d363445).

  <a id="reading-method-capi_68c290204d363445"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isoddword`](../../docs/core_catalog/bindings/number.lm2#L10588)

  странное слово

  **Форма вызова [`mpd_isoddword`](../../docs/core_catalog/bindings/number.lm2#L10588):**

  ```lm2
  number.decimal\mpdecimal\isoddword(input_word)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Странное слово

  </details>

  **Реализация C:** [mpdecimal.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-370)

  Источник: [mpdecimal.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-368) · [mpdecimal.h.in:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-707) · [LMX adapter: number.lm2:10581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10581)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c03cff54fa9a8e02).

  <a id="reading-method-capi_c03cff54fa9a8e02"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\ispositive`](../../docs/core_catalog/bindings/number.lm2#L10852)

  Позитивный

  **Форма вызова [`mpd_ispositive`](../../docs/core_catalog/bindings/number.lm2#L10852):**

  ```lm2
  number.decimal\mpdecimal\ispositive(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-301)

  Источник: [mpdecimal.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-299) · [mpdecimal.h.in:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-697) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e041158fb91b2036).

  <a id="reading-method-capi_e041158fb91b2036"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isqnan`](../../docs/core_catalog/bindings/number.lm2#L10859)

  qNaN

  **Форма вызова [`mpd_isqnan`](../../docs/core_catalog/bindings/number.lm2#L10859):**

  ```lm2
  number.decimal\mpdecimal\isqnan(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-308)

  Источник: [mpdecimal.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-306) · [mpdecimal.h.in:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-698) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8f6cb5d4c8418cfc).

  <a id="reading-method-capi_8f6cb5d4c8418cfc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isshared_data`](../../docs/core_catalog/bindings/number.lm2#L10866)

  Данные десятичной дроби являются общими

  **Форма вызова [`mpd_isshared_data`](../../docs/core_catalog/bindings/number.lm2#L10866):**

  ```lm2
  number.decimal\mpdecimal\isshared_data(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-433)

  Источник: [mpdecimal.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-431) · [mpdecimal.h.in:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-724) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1a75c510f43ce698).

  <a id="reading-method-capi_1a75c510f43ce698"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\issigned`](../../docs/core_catalog/bindings/number.lm2#L10873)

  Подписано

  **Форма вызова [`mpd_issigned`](../../docs/core_catalog/bindings/number.lm2#L10873):**

  ```lm2
  number.decimal\mpdecimal\issigned(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-315)

  Источник: [mpdecimal.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-313) · [mpdecimal.h.in:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-699) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_358fd1cd648c302d).

  <a id="reading-method-capi_358fd1cd648c302d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\issnan`](../../docs/core_catalog/bindings/number.lm2#L10880)

  sNaN

  **Форма вызова [`mpd_issnan`](../../docs/core_catalog/bindings/number.lm2#L10880):**

  ```lm2
  number.decimal\mpdecimal\issnan(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-322)

  Источник: [mpdecimal.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-320) · [mpdecimal.h.in:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-700) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_20e50fd967f98896).

  <a id="reading-method-capi_20e50fd967f98896"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isspecial`](../../docs/core_catalog/bindings/number.lm2#L10887)

  Специальный

  **Форма вызова [`mpd_isspecial`](../../docs/core_catalog/bindings/number.lm2#L10887):**

  ```lm2
  number.decimal\mpdecimal\isspecial(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-329)

  Источник: [mpdecimal.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-327) · [mpdecimal.h.in:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-701) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5061a32c3bfa2262).

  <a id="reading-method-capi_5061a32c3bfa2262"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isstatic`](../../docs/core_catalog/bindings/number.lm2#L10894)

  Статическая десятичная дробь

  **Форма вызова [`mpd_isstatic`](../../docs/core_catalog/bindings/number.lm2#L10894):**

  ```lm2
  number.decimal\mpdecimal\isstatic(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-412)

  Источник: [mpdecimal.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-410) · [mpdecimal.h.in:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-721) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bcc6e5530a67a0fb).

  <a id="reading-method-capi_bcc6e5530a67a0fb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L10901)

  Данные десятичной дроби являются статическими

  **Форма вызова [`mpd_isstatic_data`](../../docs/core_catalog/bindings/number.lm2#L10901):**

  ```lm2
  number.decimal\mpdecimal\isstatic_data(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-426)

  Источник: [mpdecimal.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-424) · [mpdecimal.h.in:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-723) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_262d570a2a8963ff).

  <a id="reading-method-capi_262d570a2a8963ff"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7032)

  Субнормальный

  **Форма вызова [`mpd_issubnormal`](../../docs/core_catalog/bindings/number.lm2#L7032):**

  ```lm2
  number.decimal\mpdecimal\issubnormal(input_dec input_ctx)
  ```

  **Реализация C:** [mpdecimal.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-360)

  Источник: [mpdecimal.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-358) · [mpdecimal.h.in:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-706) · [LMX adapter: number.lm2:7013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7013)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e046a8b57bffed16).

  <a id="reading-method-capi_e046a8b57bffed16"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\iszero`](../../docs/core_catalog/bindings/number.lm2#L10908)

  Ноль

  **Форма вызова [`mpd_iszero`](../../docs/core_catalog/bindings/number.lm2#L10908):**

  ```lm2
  number.decimal\mpdecimal\iszero(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-336)

  Источник: [mpdecimal.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-334) · [mpdecimal.h.in:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-702) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e851652c9faba5b2).

  <a id="reading-method-capi_e851652c9faba5b2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10915)

  не определено для специальных номеров

  **Форма вызова [`mpd_iszerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10915):**

  ```lm2
  number.decimal\mpdecimal\iszerocoeff(input_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверка на ноль, если специальные предложения уже исключены

  </details>

  **Реализация C:** [mpdecimal.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-343)

  Источник: [mpdecimal.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-341) · [mpdecimal.h.in:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-703) · [LMX adapter: number.lm2:10754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a8f774903c308497).

  <a id="reading-method-capi_a8f774903c308497"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\max`](../../docs/core_catalog/bindings/number.lm2#L9443)

  **Форма вызова [`mpd_max`](../../docs/core_catalog/bindings/number.lm2#L9443):**

  ```lm2
  number.decimal\mpdecimal\max(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-724)

  Источник: [mpdecimal.h.in:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-622) · [LMX adapter: number.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9398) · [mpsignal.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_93d79bb5ae1d6dfb).

  <a id="reading-method-capi_93d79bb5ae1d6dfb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\max_mag`](../../docs/core_catalog/bindings/number.lm2#L9453)

  **Форма вызова [`mpd_max_mag`](../../docs/core_catalog/bindings/number.lm2#L9453):**

  ```lm2
  number.decimal\mpdecimal\max_mag(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-732)

  Источник: [mpdecimal.h.in:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-623) · [LMX adapter: number.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9398) · [mpsignal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-732)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a91ab4677f5752cc).

  <a id="reading-method-capi_a91ab4677f5752cc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10138)

  **Форма вызова [`mpd_maxcoeff`](../../docs/core_catalog/bindings/number.lm2#L10138):**

  ```lm2
  number.decimal\mpdecimal\maxcoeff(input_result input_ctx)
  ```

  **Реализация C:** [mpsignal.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-126)

  Источник: [mpdecimal.h.in:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-559) · [LMX adapter: number.lm2:10122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10122) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1befae0ab82d0953).

  <a id="reading-method-capi_1befae0ab82d0953"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\maxcontext`](../../docs/core_catalog/bindings/number.lm2#L11006)

  **Форма вызова [`mpd_maxcontext`](../../docs/core_catalog/bindings/number.lm2#L11006):**

  ```lm2
  number.decimal\mpdecimal\maxcontext(input_ctx)
  ```

  **Реализация C:** [context.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-86)

  Источник: [mpdecimal.h.in:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-271) · [LMX adapter: number.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10989) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2e1278f284eda99b).

  <a id="reading-method-capi_2e1278f284eda99b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\min`](../../docs/core_catalog/bindings/number.lm2#L9463)

  **Форма вызова [`mpd_min`](../../docs/core_catalog/bindings/number.lm2#L9463):**

  ```lm2
  number.decimal\mpdecimal\min(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-740)

  Источник: [mpdecimal.h.in:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-624) · [LMX adapter: number.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9398) · [mpsignal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_02d329312e25acd8).

  <a id="reading-method-capi_02d329312e25acd8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\min_mag`](../../docs/core_catalog/bindings/number.lm2#L9473)

  **Форма вызова [`mpd_min_mag`](../../docs/core_catalog/bindings/number.lm2#L9473):**

  ```lm2
  number.decimal\mpdecimal\min_mag(input_result input_a input_b input_ctx)
  ```

  **Реализация C:** [mpsignal.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-748)

  Источник: [mpdecimal.h.in:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-625) · [LMX adapter: number.lm2:9398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9398) · [mpsignal.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-748)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f4a3d6c350632d60).

  <a id="reading-method-capi_f4a3d6c350632d60"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\minalloc`](../../docs/core_catalog/bindings/number.lm2#L11047)

  Уменьшите размер memory для коэффициента до MPD_MINALLOC. Теоретически, realloc может дать сбой даже при уменьшении размера memory. Но в этом случае старая область memory всегда достаточно велика, поэтому проверка MPD_Malloc_error не является обязательной.

  **Форма вызова [`mpd_minalloc`](../../docs/core_catalog/bindings/number.lm2#L11047):**

  ```lm2
  number.decimal\mpdecimal\minalloc(input_result)
  ```

  **Реализация C:** [mpdecimal.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-572)

  Источник: [mpdecimal.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-565) · [mpdecimal.h.in:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-793) · [LMX adapter: number.lm2:11032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_992d33353bcc8903).

  <a id="reading-method-capi_992d33353bcc8903"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\minus`](../../docs/core_catalog/bindings/number.lm2#L9760)

  **Форма вызова [`mpd_minus`](../../docs/core_catalog/bindings/number.lm2#L9760):**

  ```lm2
  number.decimal\mpdecimal\minus(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-756)

  Источник: [mpdecimal.h.in:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-626) · [LMX adapter: number.lm2:9631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9631) · [mpsignal.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ee73ef4823f9361a).

  <a id="reading-method-capi_ee73ef4823f9361a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8609)

  тихие function

  **Форма вызова [`mpd_qcheck_nan`](../../docs/core_catalog/bindings/number.lm2#L8609):**

  ```lm2
  number.decimal\mpdecimal\qcheck_nan(input_nanresult input_a input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте, является ли операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

  </details>

  **Реализация C:** [mpdecimal.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1622)

  Источник: [mpdecimal.c:1616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1616) · [mpdecimal.h.in:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-431) · [LMX adapter: number.lm2:8593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_670008978d38ee2a).

  <a id="reading-method-capi_670008978d38ee2a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8881)

  Проверьте, является ли какой-либо операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

  **Форма вызова [`mpd_qcheck_nans`](../../docs/core_catalog/bindings/number.lm2#L8881):**

  ```lm2
  number.decimal\mpdecimal\qcheck_nans(input_nanresult input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1641)

  Источник: [mpdecimal.c:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1635) · [mpdecimal.h.in:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-433) · [LMX adapter: number.lm2:8862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8862)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bcc60070c8ec89c0).

  <a id="reading-method-capi_bcc60070c8ec89c0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qcmp`](../../docs/core_catalog/bindings/number.lm2#L7087)

  Сравните два значения и верните integer результат.

  **Форма вызова [`mpd_qcmp`](../../docs/core_catalog/bindings/number.lm2#L7087):**

  ```lm2
  number.decimal\mpdecimal\qcmp(input_a input_b input_status)
  ```

  **Реализация C:** [mpdecimal.c:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2326)

  Источник: [mpdecimal.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2324) · [mpdecimal.h.in:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-460) · [LMX adapter: number.lm2:7075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7075)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_020356dd5cf38d5f).

  <a id="reading-method-capi_020356dd5cf38d5f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qcompare`](../../docs/core_catalog/bindings/number.lm2#L8968)

  Сравните a и b, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения. Сравнения с участием NaN возвращают NaN/INT_MAX.

  **Форма вызова [`mpd_qcompare`](../../docs/core_catalog/bindings/number.lm2#L8968):**

  ```lm2
  number.decimal\mpdecimal\qcompare(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2344)

  Источник: [mpdecimal.c:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2338) · [mpdecimal.h.in:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-461) · [LMX adapter: number.lm2:8949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8949)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7f9ce503b5d41254).

  <a id="reading-method-capi_7f9ce503b5d41254"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L8983)

  То же, что mpd_compare(), но сигнал для всех NaN, т. е. также для тихих NaN.

  **Форма вызова [`mpd_qcompare_signal`](../../docs/core_catalog/bindings/number.lm2#L8983):**

  ```lm2
  number.decimal\mpdecimal\qcompare_signal(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2362)

  Источник: [mpdecimal.c:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2360) · [mpdecimal.h.in:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-462) · [LMX adapter: number.lm2:8949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8949)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_efb7fa4825a621ec).

  <a id="reading-method-capi_efb7fa4825a621ec"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qmax`](../../docs/core_catalog/bindings/number.lm2#L9033)

  Максимум из двух операндов.

  **Форма вызова [`mpd_qmax`](../../docs/core_catalog/bindings/number.lm2#L9033):**

  ```lm2
  number.decimal\mpdecimal\qmax(input_result input_a input_b input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Максимум из двух операндов.

  Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

  </details>

  **Реализация C:** [mpdecimal.c:5416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5416)

  Источник: [mpdecimal.c:5410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5410) · [mpdecimal.h.in:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-475) · [LMX adapter: number.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9e3d6c3a1bd9eabb).

  <a id="reading-method-capi_9e3d6c3a1bd9eabb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L9046)

  Максимальная величина: То же, что и mpd_max(), но операнды сравниваются без учета их знака.

  **Форма вызова [`mpd_qmax_mag`](../../docs/core_catalog/bindings/number.lm2#L9046):**

  ```lm2
  number.decimal\mpdecimal\qmax_mag(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:5452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5452)

  Источник: [mpdecimal.c:5447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5447) · [mpdecimal.h.in:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-476) · [LMX adapter: number.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0cb14819fcddb332).

  <a id="reading-method-capi_0cb14819fcddb332"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L7928)

  Установите коэффициент на все девятки.

  **Форма вызова [`mpd_qmaxcoeff`](../../docs/core_catalog/bindings/number.lm2#L7928):**

  ```lm2
  number.decimal\mpdecimal\qmaxcoeff(input_result input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-786)

  Источник: [mpdecimal.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-784) · [mpdecimal.h.in:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-399) · [LMX adapter: number.lm2:7905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_93920f6cab7b1740).

  <a id="reading-method-capi_93920f6cab7b1740"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qmin`](../../docs/core_catalog/bindings/number.lm2#L9060)

  Минимум из двух операндов.

  **Форма вызова [`mpd_qmin`](../../docs/core_catalog/bindings/number.lm2#L9060):**

  ```lm2
  number.decimal\mpdecimal\qmin(input_result input_a input_b input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Минимум из двух операндов.

  Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

  </details>

  **Реализация C:** [mpdecimal.c:5489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5489)

  Источник: [mpdecimal.c:5483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5483) · [mpdecimal.h.in:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-477) · [LMX adapter: number.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8a9ca3aa9ce56c3e).

  <a id="reading-method-capi_8a9ca3aa9ce56c3e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9073)

  Минимальная величина: То же, что и mpd_min(), но операнды сравниваются без учета их знака.

  **Форма вызова [`mpd_qmin_mag`](../../docs/core_catalog/bindings/number.lm2#L9073):**

  ```lm2
  number.decimal\mpdecimal\qmin_mag(input_result input_a input_b input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5525)

  Источник: [mpdecimal.c:5520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-5520) · [mpdecimal.h.in:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-478) · [LMX adapter: number.lm2:8987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d2a60ea2ddc2db9a).

  <a id="reading-method-capi_d2a60ea2ddc2db9a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qminus`](../../docs/core_catalog/bindings/number.lm2#L8734)

  Как operator минус.

  **Форма вызова [`mpd_qminus`](../../docs/core_catalog/bindings/number.lm2#L8734):**

  ```lm2
  number.decimal\mpdecimal\qminus(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:6244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6244)

  Источник: [mpdecimal.c:6242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-6242) · [mpdecimal.h.in:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-479) · [LMX adapter: number.lm2:8613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8613)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ef03962884862062).

  <a id="reading-method-capi_ef03962884862062"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10750)

  **Форма вызова [`mpd_same_quantum`](../../docs/core_catalog/bindings/number.lm2#L10750):**

  ```lm2
  number.decimal\mpdecimal\same_quantum(input_a input_b)
  ```

  **Реализация C:** [mpdecimal.c:7536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7536)

  Источник: [mpdecimal.h.in:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-451) · [LMX adapter: number.lm2:10724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10724) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:10724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_efadacc0e1ed6a0d).

  <a id="reading-method-capi_efadacc0e1ed6a0d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\sign`](../../docs/core_catalog/bindings/number.lm2#L10955)

  0, если десятичное число положительное, 1, если десятичное число отрицательное.

  **Форма вызова [`mpd_sign`](../../docs/core_catalog/bindings/number.lm2#L10955):**

  ```lm2
  number.decimal\mpdecimal\sign(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-384)

  Источник: [mpdecimal.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-382) · [mpdecimal.h.in:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-715) · [LMX adapter: number.lm2:10948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d34a5e3ddeed4266).

  <a id="reading-method-capi_d34a5e3ddeed4266"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\signcpy`](../../docs/core_catalog/bindings/number.lm2#L7965)

  скопировать знак из другой десятичной дроби

  **Форма вызова [`mpd_signcpy`](../../docs/core_catalog/bindings/number.lm2#L7965):**

  ```lm2
  number.decimal\mpdecimal\signcpy(input_result input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скопировать знак из другой десятичной дроби

  </details>

  **Реализация C:** [mpdecimal.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-632)

  Источник: [mpdecimal.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-630) · [mpdecimal.h.in:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-736) · [LMX adapter: number.lm2:7947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7947)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6b30829bfd70e2c6).

  <a id="reading-method-capi_6b30829bfd70e2c6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число. |
| `arg4` | Контекст десятичной операции, если он входит в сигнатуру. |

- [`number.decimal\decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6120)

  Невычислительный

  **Форма вызова [`decQuadClass`](../../docs/core_catalog/bindings/number.lm2#L6120):**

  ```lm2
  number.decimal\decnumber\decQuadClass(input_arg1)
  ```

  <a id="worked-capi_7c6b18ee2f4851bf"></a>
  **Пример на LMX · `decQuadClass`**

  Соберём входные данные для `decQuadClass` в одном описании метода.

  ```lm2
  ReadDecQuadClass:
      const: inputDecQuad1 :@number.decimal\decnumber\decQuad
      return: number.decimal\decnumber\enum_decClass
      run:
          return: number.decimal\decnumber\decQuadClass(inputDecQuad1)
  ```

  При вызове `run` получим значение типа `enum_decClass`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [decBasic.c:1621 (decFloatClass)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1621)

  Источник: [decQuad.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-149) · [LMX adapter: number.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6114) · [decQuad.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-150) · [LMX adapter: number.lm2:6114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7c6b18ee2f4851bf).

  <a id="reading-method-capi_7c6b18ee2f4851bf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5411)

  Сравнения

  **Форма вызова [`decQuadCompare`](../../docs/core_catalog/bindings/number.lm2#L5411):**

  ```lm2
  number.decimal\decnumber\decQuadCompare(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1677 (decFloatCompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1677)

  Источник: [decQuad.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-136) · [LMX adapter: number.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5383) · [decQuad.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-137) · [LMX adapter: number.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bfa83fae26e60a31).

  <a id="reading-method-capi_bfa83fae26e60a31"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5419)

  **Форма вызова [`decQuadCompareSignal`](../../docs/core_catalog/bindings/number.lm2#L5419):**

  ```lm2
  number.decimal\decnumber\decQuadCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:1701 (decFloatCompareSignal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1701)

  Источник: [decQuad.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-138) · [LMX adapter: number.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5383) · [decBasic.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6a6707d8706aa3ac).

  <a id="reading-method-capi_6a6707d8706aa3ac"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5348)

  **Форма вызова [`decQuadCompareTotal`](../../docs/core_catalog/bindings/number.lm2#L5348):**

  ```lm2
  number.decimal\decnumber\decQuadCompareTotal(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1727 (decFloatCompareTotal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1727)

  Источник: [decQuad.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-139) · [LMX adapter: number.lm2:5340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5340) · [decBasic.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_53fcd9b15eaddb46).

  <a id="reading-method-capi_53fcd9b15eaddb46"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5355)

  **Форма вызова [`decQuadCompareTotalMag`](../../docs/core_catalog/bindings/number.lm2#L5355):**

  ```lm2
  number.decimal\decnumber\decQuadCompareTotalMag(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1793 (decFloatCompareTotalMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1793)

  Источник: [decQuad.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-140) · [LMX adapter: number.lm2:5340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5340) · [decBasic.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1788)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5171d1b1856921dc).

  <a id="reading-method-capi_5171d1b1856921dc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5362)

  **Форма вызова [`decQuadCopySign`](../../docs/core_catalog/bindings/number.lm2#L5362):**

  ```lm2
  number.decimal\decnumber\decQuadCopySign(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:1862 (decFloatCopySign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1862)

  Источник: [decQuad.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-147) · [LMX adapter: number.lm2:5340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5340) · [decBasic.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1855)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_15f94310d8d06b44).

  <a id="reading-method-capi_15f94310d8d06b44"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6143)

  **Форма вызова [`decQuadIsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6143):**

  ```lm2
  number.decimal\decnumber\decQuadIsCanonical(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2367 (decFloatIsCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367)

  Источник: [decQuad.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-153) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_19c15d4329b203dc).

  <a id="reading-method-capi_19c15d4329b203dc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6148)

  **Форма вызова [`decQuadIsFinite`](../../docs/core_catalog/bindings/number.lm2#L6148):**

  ```lm2
  number.decimal\decnumber\decQuadIsFinite(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2409 (decFloatIsFinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409)

  Источник: [decQuad.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-154) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9b6a6db9be4c643b).

  <a id="reading-method-capi_9b6a6db9be4c643b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6153)

  **Форма вызова [`decQuadIsInfinite`](../../docs/core_catalog/bindings/number.lm2#L6153):**

  ```lm2
  number.decimal\decnumber\decQuadIsInfinite(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2412 (decFloatIsInfinite)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412)

  Источник: [decQuad.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-157) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_374ed0348890e16a).

  <a id="reading-method-capi_374ed0348890e16a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6158)

  **Форма вызова [`decQuadIsInteger`](../../docs/core_catalog/bindings/number.lm2#L6158):**

  ```lm2
  number.decimal\decnumber\decQuadIsInteger(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2415 (decFloatIsInteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415)

  Источник: [decQuad.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-155) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2b75e21bd76bca36).

  <a id="reading-method-capi_2b75e21bd76bca36"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6164)

  **Форма вызова [`decQuadIsLogical`](../../docs/core_catalog/bindings/number.lm2#L6164):**

  ```lm2
  number.decimal\decnumber\decQuadIsLogical(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2418 (decFloatIsLogical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418)

  Источник: [decQuad.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-156) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9aa9d19ac65da2bd).

  <a id="reading-method-capi_9aa9d19ac65da2bd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6169)

  **Форма вызова [`decQuadIsNaN`](../../docs/core_catalog/bindings/number.lm2#L6169):**

  ```lm2
  number.decimal\decnumber\decQuadIsNaN(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2421 (decFloatIsNaN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421)

  Источник: [decQuad.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-158) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0a5680cbcf8b3601).

  <a id="reading-method-capi_0a5680cbcf8b3601"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6174)

  **Форма вызова [`decQuadIsNegative`](../../docs/core_catalog/bindings/number.lm2#L6174):**

  ```lm2
  number.decimal\decnumber\decQuadIsNegative(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2424 (decFloatIsNegative)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424)

  Источник: [decQuad.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-159) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c0cd1e990ad4996c).

  <a id="reading-method-capi_c0cd1e990ad4996c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6179)

  **Форма вызова [`decQuadIsNormal`](../../docs/core_catalog/bindings/number.lm2#L6179):**

  ```lm2
  number.decimal\decnumber\decQuadIsNormal(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2427 (decFloatIsNormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427)

  Источник: [decQuad.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-160) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_545ff471fdaa6145).

  <a id="reading-method-capi_545ff471fdaa6145"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6184)

  **Форма вызова [`decQuadIsPositive`](../../docs/core_catalog/bindings/number.lm2#L6184):**

  ```lm2
  number.decimal\decnumber\decQuadIsPositive(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2436 (decFloatIsPositive)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436)

  Источник: [decQuad.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-161) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e619483da43eae93).

  <a id="reading-method-capi_e619483da43eae93"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6189)

  **Форма вызова [`decQuadIsSignaling`](../../docs/core_catalog/bindings/number.lm2#L6189):**

  ```lm2
  number.decimal\decnumber\decQuadIsSignaling(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2439 (decFloatIsSignaling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439)

  Источник: [decQuad.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-162) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7f62b4e285bd603f).

  <a id="reading-method-capi_7f62b4e285bd603f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6194)

  **Форма вызова [`decQuadIsSignalling`](../../docs/core_catalog/bindings/number.lm2#L6194):**

  ```lm2
  number.decimal\decnumber\decQuadIsSignalling(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2442 (decFloatIsSignalling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442)

  Источник: [decQuad.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-163) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b2e8103fca5dfb4a).

  <a id="reading-method-capi_b2e8103fca5dfb4a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6199)

  **Форма вызова [`decQuadIsSigned`](../../docs/core_catalog/bindings/number.lm2#L6199):**

  ```lm2
  number.decimal\decnumber\decQuadIsSigned(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2445 (decFloatIsSigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445)

  Источник: [decQuad.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-164) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_478e792455e47f00).

  <a id="reading-method-capi_478e792455e47f00"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6204)

  **Форма вызова [`decQuadIsSubnormal`](../../docs/core_catalog/bindings/number.lm2#L6204):**

  ```lm2
  number.decimal\decnumber\decQuadIsSubnormal(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2448 (decFloatIsSubnormal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448)

  Источник: [decQuad.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-165) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_46b4d449801064a2).

  <a id="reading-method-capi_46b4d449801064a2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6209)

  **Форма вызова [`decQuadIsZero`](../../docs/core_catalog/bindings/number.lm2#L6209):**

  ```lm2
  number.decimal\decnumber\decQuadIsZero(input_arg1)
  ```

  **Реализация C:** [decBasic.c:2456 (decFloatIsZero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456)

  Источник: [decQuad.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-166) · [LMX adapter: number.lm2:6133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6133) · [decBasic.c:2456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_482b7ae5b6eb98b4).

  <a id="reading-method-capi_482b7ae5b6eb98b4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5443)

  **Форма вызова [`decQuadMax`](../../docs/core_catalog/bindings/number.lm2#L5443):**

  ```lm2
  number.decimal\decnumber\decQuadMax(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2519 (decFloatMax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2519)

  Источник: [decQuad.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-113) · [LMX adapter: number.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5383) · [decBasic.c:2511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d9f1bf633cf763ce).

  <a id="reading-method-capi_d9f1bf633cf763ce"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5451)

  **Форма вызова [`decQuadMaxMag`](../../docs/core_catalog/bindings/number.lm2#L5451):**

  ```lm2
  number.decimal\decnumber\decQuadMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2552 (decFloatMaxMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2552)

  Источник: [decQuad.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-114) · [LMX adapter: number.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5383) · [decBasic.c:2543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f87f10d2dd7114db).

  <a id="reading-method-capi_f87f10d2dd7114db"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5459)

  **Форма вызова [`decQuadMin`](../../docs/core_catalog/bindings/number.lm2#L5459):**

  ```lm2
  number.decimal\decnumber\decQuadMin(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2578 (decFloatMin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2578)

  Источник: [decQuad.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-115) · [LMX adapter: number.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5383) · [decBasic.c:2570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_06fe49c682046e35).

  <a id="reading-method-capi_06fe49c682046e35"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5467)

  **Форма вызова [`decQuadMinMag`](../../docs/core_catalog/bindings/number.lm2#L5467):**

  ```lm2
  number.decimal\decnumber\decQuadMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:2611 (decFloatMinMag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2611)

  Источник: [decQuad.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-116) · [LMX adapter: number.lm2:5383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5383) · [decBasic.c:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4da224abc3359f56).

  <a id="reading-method-capi_4da224abc3359f56"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5594)

  **Форма вызова [`decQuadMinus`](../../docs/core_catalog/bindings/number.lm2#L5594):**

  ```lm2
  number.decimal\decnumber\decQuadMinus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:2640 (decFloatMinus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2640)

  Источник: [decQuad.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-117) · [LMX adapter: number.lm2:5563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5563) · [decBasic.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_18fe58ef3ee48548).

  <a id="reading-method-capi_18fe58ef3ee48548"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6101)

  **Форма вызова [`decQuadSameQuantum`](../../docs/core_catalog/bindings/number.lm2#L6101):**

  ```lm2
  number.decimal\decnumber\decQuadSameQuantum(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:3328 (decFloatSameQuantum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3328)

  Источник: [decQuad.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-168) · [LMX adapter: number.lm2:6095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6095) · [decBasic.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7cb9e2645af1a6b7).

  <a id="reading-method-capi_7cb9e2645af1a6b7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6245)

  Утилиты, зависящие от format

  **Форма вызова [`decimal128IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6245):**

  ```lm2
  number.decimal\decnumber\decimal128IsCanonical(input_arg1)
  ```

  **Реализация C:** [decimal128.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-473)

  Источник: [decimal128.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-77) · [LMX adapter: number.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6239) · [decimal128.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-78) · [LMX adapter: number.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_adc44cfb9b739ddd).

  <a id="reading-method-capi_adc44cfb9b739ddd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — В `Compare*`, `Min`/`Max` и `CopySign`: `arg1` — результат, `arg2`/`arg3` — операнды. В `Is*`, `Class` и чтении свойств `arg1` — проверяемое число.

- [`number.decimal\decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6256)

  Утилиты, зависящие от format

  **Форма вызова [`decimal32IsCanonical`](../../docs/core_catalog/bindings/number.lm2#L6256):**

  ```lm2
  number.decimal\decnumber\decimal32IsCanonical(input_arg1)
  ```

  <a id="worked-capi_6a5b88abb3794986"></a>
  **Пример на LMX · `decimal32IsCanonical`**

  Сохраним ответ `decimal32IsCanonical` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :uint32_t number.decimal\decnumber\decimal32IsCanonical(inputDecimal321)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [decimal32.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-400)

  Источник: [decimal32.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-77) · [LMX adapter: number.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6250) · [decimal32.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-78) · [LMX adapter: number.lm2:6250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6a5b88abb3794986).

  <a id="reading-method-capi_6a5b88abb3794986"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
