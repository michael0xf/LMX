# Преобразование и форматирование

Преобразование и форматирование — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `number.decimal`.

Выберите исходное и целевое представления: текст, целое число, упакованный десятичный формат или значение с управляемой точностью. Размер выходного буфера и контекст округления относятся к выбранному преобразованию.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3612) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6860) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-context"></a>
### Контекст и состояние

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Контекст для чтения/изменения режима округления и состояния. |
| `arg2` | Новое округление, флаги состояния либо их текстовое имя согласно `Set*`. |

- [`number.decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6285)

  **Форма вызова [`decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6285):**

  ```lm2
  number.decimal\decnumber\decContextGetRounding(input_arg1)
  ```

  **Реализация C:** [decContext.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-137)

  Источник: [decContext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-239) · [LMX adapter: number.lm2:6280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6280) · [decContext.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d5e2cb9251bf7022).

  <a id="reading-method-capi_d5e2cb9251bf7022"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6294)

  **Форма вызова [`decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6294):**

  ```lm2
  number.decimal\decnumber\decContextGetStatus(input_arg1)
  ```

  **Реализация C:** [decContext.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-149)

  Источник: [decContext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-240) · [LMX adapter: number.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6289) · [decContext.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_674e4e21cf941e37).

  <a id="reading-method-capi_674e4e21cf941e37"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4186)

  **Форма вызова [`decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4186):**

  ```lm2
  number.decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-195)

  Источник: [decContext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-243) · [LMX adapter: number.lm2:4179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4179) · [decContext.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6fe45db96b355dd1).

  <a id="reading-method-capi_6fe45db96b355dd1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4221)

  **Форма вызова [`decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4221):**

  ```lm2
  number.decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-211)

  Источник: [decContext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-244) · [LMX adapter: number.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4204) · [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91c6a5d7ad010199).

  <a id="reading-method-capi_91c6a5d7ad010199"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4168)

  **Форма вызова [`decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4168):**

  ```lm2
  number.decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-230)

  Источник: [decContext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-245) · [LMX adapter: number.lm2:4161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4161) · [decContext.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a5387950c4e0e44a).

  <a id="reading-method-capi_a5387950c4e0e44a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4174)

  **Форма вызова [`decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4174):**

  ```lm2
  number.decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-281)

  Источник: [decContext.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-246) · [LMX adapter: number.lm2:4161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4161) · [decContext.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d2bb62770d6c37c6).

  <a id="reading-method-capi_d2bb62770d6c37c6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4229)

  **Форма вызова [`decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4229):**

  ```lm2
  number.decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-327)

  Источник: [decContext.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-247) · [LMX adapter: number.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4204) · [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1a94f002b7163f6e).

  <a id="reading-method-capi_1a94f002b7163f6e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L5965)

  **Форма вызова [`decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L5965):**

  ```lm2
  number.decimal\decnumber\decContextStatusToString(input_arg1)
  ```

  **Реализация C:** [decContext.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-339)

  Источник: [decContext.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-248) · [LMX adapter: number.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5960) · [decContext.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c71bc50fc8d7dca2).

  <a id="reading-method-capi_c71bc50fc8d7dca2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6361)

  **Форма вызова [`decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6361):**

  ```lm2
  number.decimal\decnumber\decContextTestEndian(input_arg1)
  ```

  <a id="worked-capi_ccd6f7c45cce979e"></a>
  **Пример на LMX · `decContextTestEndian`**

  Сверим ответ `decContextTestEndian` с контрольным значением `expected` того же типа.

  ```lm2
  observed :int32_t number.decimal\decnumber\decContextTestEndian(inputUint8T1)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-377)

  Источник: [decContext.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-249) · [LMX adapter: number.lm2:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6356) · [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ccd6f7c45cce979e).

  <a id="reading-method-capi_ccd6f7c45cce979e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре adapter. |

- [`number.decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L5985)

  **Форма вызова [`decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L5985):**

  ```lm2
  number.decimal\decnumber\decDoubleClassString(input_arg1)
  ```

  **Реализация C:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1653)

  Источник: [decDouble.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-129) · [LMX adapter: number.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5980) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_58a8fdece990688d).

  <a id="reading-method-capi_58a8fdece990688d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4352)

  Утилиты и конвертации, экстракторы и т.д.)

  **Форма вызова [`decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4352):**

  ```lm2
  number.decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

  Источник: [decDouble.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-58) · [LMX adapter: number.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4337) · [decDouble.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-59) · [LMX adapter: number.lm2:4337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_524743201b16b06f).

  <a id="reading-method-capi_524743201b16b06f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4304)

  **Форма вызова [`decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4304):**

  ```lm2
  number.decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  Источник: [decDouble.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-60) · [LMX adapter: number.lm2:4297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4297) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_36cf41fa25818e0f).

  <a id="reading-method-capi_36cf41fa25818e0f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4322)

  **Форма вызова [`decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4322):**

  ```lm2
  number.decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

  Источник: [decDouble.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-61) · [LMX adapter: number.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4309) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_af51c4a249ca3684).

  <a id="reading-method-capi_af51c4a249ca3684"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4332)

  **Форма вызова [`decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4332):**

  ```lm2
  number.decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

  Источник: [decDouble.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-62) · [LMX adapter: number.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4309) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_26f5079771c4c267).

  <a id="reading-method-capi_26f5079771c4c267"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4277)

  **Форма вызова [`decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4277):**

  ```lm2
  number.decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

  Источник: [decDouble.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-63) · [LMX adapter: number.lm2:4267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4267) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d435912bf867284d).

  <a id="reading-method-capi_d435912bf867284d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4736)

  **Форма вызова [`decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4736):**

  ```lm2
  number.decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  Источник: [decDouble.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-64) · [LMX adapter: number.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4729) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5119b9490698e524).

  <a id="reading-method-capi_5119b9490698e524"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4710)

  **Форма вызова [`decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4710):**

  ```lm2
  number.decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1018)

  Источник: [decDouble.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-65) · [LMX adapter: number.lm2:4701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4701) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3616e30f80687432).

  <a id="reading-method-capi_3616e30f80687432"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3789)

  **Форма вызова [`decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3789):**

  ```lm2
  number.decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

  Источник: [decDouble.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-66) · [LMX adapter: number.lm2:3781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3781) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8cc4a09f027a89d9).

  <a id="reading-method-capi_8cc4a09f027a89d9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6004)

  **Форма вызова [`decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6004):**

  ```lm2
  number.decimal\decnumber\decDoubleGetExponent(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

  Источник: [decDouble.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-67) · [LMX adapter: number.lm2:5999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5999) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4e3e66e0357ed90f).

  <a id="reading-method-capi_4e3e66e0357ed90f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4292)

  **Форма вызова [`decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4292):**

  ```lm2
  number.decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

  Источник: [decDouble.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-68) · [LMX adapter: number.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4282) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_021b94c1761dfde4).

  <a id="reading-method-capi_021b94c1761dfde4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4724)

  **Форма вызова [`decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4724):**

  ```lm2
  number.decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

  Источник: [decDouble.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-69) · [LMX adapter: number.lm2:4715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4715) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e40b02f1737c3cf6).

  <a id="reading-method-capi_e40b02f1737c3cf6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3671)

  **Форма вызова [`decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3671):**

  ```lm2
  number.decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

  Источник: [decDouble.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-70) · [LMX adapter: number.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3665) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_109c66eb999af4c4).

  <a id="reading-method-capi_109c66eb999af4c4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3766)

  **Форма вызова [`decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3766):**

  ```lm2
  number.decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

  Источник: [decDouble.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-71) · [LMX adapter: number.lm2:3755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3755) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_290e0a6c1e585755).

  <a id="reading-method-capi_290e0a6c1e585755"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3683)

  **Форма вызова [`decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3683):**

  ```lm2
  number.decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

  Источник: [decDouble.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-72) · [LMX adapter: number.lm2:3676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3676) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6a82adc9ec62aa01).

  <a id="reading-method-capi_6a82adc9ec62aa01"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3705)

  **Форма вызова [`decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3705):**

  ```lm2
  number.decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  Источник: [decDouble.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-73) · [LMX adapter: number.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3694) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2fb30dd9fa691868).

  <a id="reading-method-capi_2fb30dd9fa691868"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3714)

  **Форма вызова [`decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3714):**

  ```lm2
  number.decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  Источник: [decDouble.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-74) · [LMX adapter: number.lm2:3694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3694) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cde5c427736c1c1b).

  <a id="reading-method-capi_cde5c427736c1c1b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4678)

  **Форма вызова [`decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4678):**

  ```lm2
  number.decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  Источник: [decDouble.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-111) · [LMX adapter: number.lm2:4611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4611) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cfc16077f99843a7).

  <a id="reading-method-capi_cfc16077f99843a7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4696)

  **Форма вызова [`decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4696):**

  ```lm2
  number.decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  Источник: [decDouble.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-110) · [LMX adapter: number.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4683) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_233eabadce4a6f8e).

  <a id="reading-method-capi_233eabadce4a6f8e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3776)

  **Форма вызова [`decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3776):**

  ```lm2
  number.decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

  Источник: [decDouble.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-75) · [LMX adapter: number.lm2:3755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3755) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_61af29be22baee9a).

  <a id="reading-method-capi_61af29be22baee9a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3689)

  **Форма вызова [`decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3689):**

  ```lm2
  number.decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

  Источник: [decDouble.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-76) · [LMX adapter: number.lm2:3676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3676) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4e935c1108fb259f).

  <a id="reading-method-capi_4e935c1108fb259f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3729)

  **Форма вызова [`decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3729):**

  ```lm2
  number.decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  Источник: [decDouble.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-77) · [LMX adapter: number.lm2:3718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3718) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b4240de2602d6544).

  <a id="reading-method-capi_b4240de2602d6544"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3738)

  **Форма вызова [`decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3738):**

  ```lm2
  number.decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  Источник: [decDouble.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-78) · [LMX adapter: number.lm2:3718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3718) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c92702c116dc820c).

  <a id="reading-method-capi_c92702c116dc820c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3750)

  **Форма вызова [`decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3750):**

  ```lm2
  number.decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1714)

  Источник: [decDouble.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-79) · [LMX adapter: number.lm2:3743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3743) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91b2d0614845c9f9).

  <a id="reading-method-capi_91b2d0614845c9f9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5902)

  Преобразования decNumber

  **Форма вызова [`decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5902):**

  ```lm2
  number.decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal64.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-80)

  Источник: [decimal64.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-74) · [LMX adapter: number.lm2:5891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5891) · [decimal64.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-75) · [LMX adapter: number.lm2:5891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5891)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4aafd1953b532f3b).

  <a id="reading-method-capi_4aafd1953b532f3b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5886)

  Преобразования string

  **Форма вызова [`decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5886):**

  ```lm2
  number.decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal64.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-439)

  Источник: [decimal64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-69) · [LMX adapter: number.lm2:5874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5874) · [decimal64.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-70) · [LMX adapter: number.lm2:5874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5874)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9dbe4699655c028c).

  <a id="reading-method-capi_9dbe4699655c028c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4138)

  **Форма вызова [`decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4138):**

  ```lm2
  number.decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-285)

  Источник: [decimal64.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-72) · [LMX adapter: number.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4131) · [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bcceacd8f4e689f9).

  <a id="reading-method-capi_bcceacd8f4e689f9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4156)

  **Форма вызова [`decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4156):**

  ```lm2
  number.decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2a15a16da9f5038a"></a>
  **Пример на LMX · `decimal64ToNumber`**

  Сохраним адрес, возвращённый `decimal64ToNumber`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decimal64ToNumber(inputDecimal641 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal64.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-206)

  Источник: [decimal64.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-77) · [LMX adapter: number.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4149) · [decimal64.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2a15a16da9f5038a).

  <a id="reading-method-capi_2a15a16da9f5038a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4144)

  **Форма вызова [`decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4144):**

  ```lm2
  number.decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-292)

  Источник: [decimal64.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-71) · [LMX adapter: number.lm2:4131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4131) · [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f18520962ce3fbbc).

  <a id="reading-method-capi_f18520962ce3fbbc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре adapter. |
| `result`, `a`, `dec` | В mpdecimal `result` получает преобразованное число; `a`/`dec` задают исходное число. |
| `s`, `src`, `srcdata`, `srclen`, `srcsign`, `rdata`, `rlen`, `dest`, `fmt`, `base` | Строка или массив цифр, их длина/знак, выходной буфер и формат/основание преобразования. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number.decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3631)

  **Форма вызова [`decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3631):**

  ```lm2
  number.decimal\decnumber\decNumberClassToString(input_arg1)
  ```

  **Реализация C:** [decNumber.c:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3325)

  Источник: [decNumber.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-152) · [LMX adapter: number.lm2:3626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3626) · [decNumber.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bd038f274daf88e).

  <a id="reading-method-capi_2bd038f274daf88e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4779)

  Конверсии

  **Форма вызова [`decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4779):**

  ```lm2
  number.decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-334)

  Источник: [decNumber.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-98) · [LMX adapter: number.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4771) · [decNumber.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-99) · [LMX adapter: number.lm2:4771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a11de71ff6110661).

  <a id="reading-method-capi_a11de71ff6110661"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4752)

  **Форма вызова [`decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4752):**

  ```lm2
  number.decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-478)

  Источник: [decNumber.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-101) · [LMX adapter: number.lm2:4741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4741) · [decNumber.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cd925b4b9fb536c1).

  <a id="reading-method-capi_cd925b4b9fb536c1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5213)

  **Форма вызова [`decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5213):**

  ```lm2
  number.decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-347)

  Источник: [decNumber.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-100) · [LMX adapter: number.lm2:5206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5206) · [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_085f6cd256db992e).

  <a id="reading-method-capi_085f6cd256db992e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3869)

  **Форма вызова [`decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3869):**

  ```lm2
  number.decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3455)

  Источник: [decNumber.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-106) · [LMX adapter: number.lm2:3862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3862) · [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3455)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_59ebd4d203e4d590).

  <a id="reading-method-capi_59ebd4d203e4d590"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4766)

  **Форма вызова [`decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4766):**

  ```lm2
  number.decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3489)

  Источник: [decNumber.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-107) · [LMX adapter: number.lm2:4757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4757) · [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7618bd67b05fd75a).

  <a id="reading-method-capi_7618bd67b05fd75a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3801)

  **Форма вызова [`decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3801):**

  ```lm2
  number.decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-453)

  Источник: [decNumber.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-103) · [LMX adapter: number.lm2:3794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3794) · [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_808fa7a4ed45747b).

  <a id="reading-method-capi_808fa7a4ed45747b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3845)

  **Форма вызова [`decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3845):**

  ```lm2
  number.decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-369)

  Источник: [decNumber.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-105) · [LMX adapter: number.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3824) · [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_950d09c9247538d6).

  <a id="reading-method-capi_950d09c9247538d6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5193)

  **Форма вызова [`decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5193):**

  ```lm2
  number.decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3176)

  Источник: [decNumber.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-146) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7b2f0ce86c8ecfa2).

  <a id="reading-method-capi_7b2f0ce86c8ecfa2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5201)

  **Форма вызова [`decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5201):**

  ```lm2
  number.decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3206)

  Источник: [decNumber.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-147) · [LMX adapter: number.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5084) · [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7baff53195532044).

  <a id="reading-method-capi_7baff53195532044"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3807)

  **Форма вызова [`decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3807):**

  ```lm2
  number.decimal\decnumber\decNumberToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-448)

  Источник: [decNumber.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-102) · [LMX adapter: number.lm2:3794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3794) · [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e6d2118bf042bb2e).

  <a id="reading-method-capi_e6d2118bf042bb2e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3857)

  **Форма вызова [`decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3857):**

  ```lm2
  number.decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-405)

  Источник: [decNumber.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-104) · [LMX adapter: number.lm2:3849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3849) · [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b25980f4583e47c0).

  <a id="reading-method-capi_b25980f4583e47c0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5931)

  Конверсии

  **Форма вызова [`decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5931):**

  ```lm2
  number.decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decPacked.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-59)

  Источник: [decPacked.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-46) · [LMX adapter: number.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5919) · [decPacked.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-47) · [LMX adapter: number.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_695c0b8d0368871a).

  <a id="reading-method-capi_695c0b8d0368871a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3648)

  **Форма вызова [`decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3648):**

  ```lm2
  number.decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-147)

  Источник: [decPacked.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-49) · [LMX adapter: number.lm2:3636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3636) · [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f60686a060749105).

  <a id="reading-method-capi_f60686a060749105"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3660)

  Частная универсальная (служебная) процедура

  **Форма вызова [`decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3660):**

  ```lm2
  number.decimal\decnumber\decShowNum(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1784)

  Источник: [decNumberLocal.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-352) · [LMX adapter: number.lm2:3653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3653) · [decNumberLocal.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-354) · [LMX adapter: number.lm2:3653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_39c38906bbbe35dd).

  <a id="reading-method-capi_39c38906bbbe35dd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10707)

  **Форма вызова [`mpd_as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10707):**

  ```lm2
  number.decimal\mpdecimal\as_uint128_triple(input_a)
  ```

  **Реализация C:** [mpdecimal.c:9140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-9140)

  Источник: [mpdecimal.h.in:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-346) · [LMX adapter: number.lm2:10701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10701) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:10701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10701)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a40066e5124980e8).

  <a id="reading-method-capi_a40066e5124980e8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10526)

  размер коэффициента, необходимый для хранения 'digits'

  **Форма вызова [`mpd_digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10526):**

  ```lm2
  number.decimal\mpdecimal\digits_to_size(input_digits)
  ```

  <a id="worked-capi_d2ebf9001f6855f8"></a>
  **Пример на LMX · `mpd_digits_to_size`**

  Соберём входные данные для `digits_to_size` в одном описании метода.

  ```lm2
  ReadDigitsToSize:
      digits :number.decimal\mpdecimal\mpd_ssize_t
      return: number.decimal\mpdecimal\mpd_ssize_t
      run:
          return: number.decimal\mpdecimal\digits_to_size(digits)
  ```

  При вызове `run` получим значение типа `mpd_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размер коэффициента, необходимый для хранения 'digits'

  </details>

  **Реализация C:** [mpdecimal.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-247)

  Источник: [mpdecimal.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-245) · [mpdecimal.h.in:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-687) · [LMX adapter: number.lm2:10520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10520)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d2ebf9001f6855f8).

  <a id="reading-method-capi_d2ebf9001f6855f8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L10415)

  **Форма вызова [`mpd_export_u16`](../../docs/core_catalog/bindings/number.lm2#L10415):**

  ```lm2
  number.decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **Реализация C:** [mpsignal.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-66)

  Источник: [mpdecimal.h.in:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-553) · [LMX adapter: number.lm2:10399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10399) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10399)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13ce664c69c3655c).

  <a id="reading-method-capi_13ce664c69c3655c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L10460)

  **Форма вызова [`mpd_export_u32`](../../docs/core_catalog/bindings/number.lm2#L10460):**

  ```lm2
  number.decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **Реализация C:** [mpsignal.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-77)

  Источник: [mpdecimal.h.in:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-554) · [LMX adapter: number.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10444) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10444)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6a144a1d01f65d62).

  <a id="reading-method-capi_6a144a1d01f65d62"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\format`](../../docs/core_catalog/bindings/number.lm2#L6972)

  Сигнальные оболочки для тихих function в mpdecimal.c.

  **Форма вызова [`mpd_format`](../../docs/core_catalog/bindings/number.lm2#L6972):**

  ```lm2
  number.decimal\mpdecimal\format(input_dec input_fmt input_ctx)
  ```

  **Реализация C:** [mpsignal.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-38)

  Источник: [mpsignal.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-34) · [mpdecimal.h.in:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-550) · [LMX adapter: number.lm2:6960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7b783662234827b7).

  <a id="reading-method-capi_7b783662234827b7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L6872)

  вывод в файл

  **Форма вызова [`mpd_fprint`](../../docs/core_catalog/bindings/number.lm2#L6872):**

  ```lm2
  number.decimal\mpdecimal\fprint(input_file input_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие две function в основном предназначены для отладки.

  </details>

  **Реализация C:** [io.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1583)

  Источник: [io.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1581) · [mpdecimal.h.in:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-385) · [LMX adapter: number.lm2:6864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d38f4f547251826e).

  <a id="reading-method-capi_d38f4f547251826e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10116)

  **Форма вызова [`mpd_from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10116):**

  ```lm2
  number.decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
  ```

  **Реализация C:** [mpdecimal.c:8916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8916)

  Источник: [mpdecimal.h.in:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-345) · [LMX adapter: number.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10104) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:10104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1bbb20a34c40ade4).

  <a id="reading-method-capi_1bbb20a34c40ade4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L7100)

  **Форма вызова [`mpd_get_i32`](../../docs/core_catalog/bindings/number.lm2#L7100):**

  ```lm2
  number.decimal\mpdecimal\get_i32(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-254)

  Источник: [mpdecimal.h.in:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-575) · [LMX adapter: number.lm2:7091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7091) · [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_435e1aecebe478d0).

  <a id="reading-method-capi_435e1aecebe478d0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L7113)

  **Форма вызова [`mpd_get_i64`](../../docs/core_catalog/bindings/number.lm2#L7113):**

  ```lm2
  number.decimal\mpdecimal\get_i64(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-266)

  Источник: [mpdecimal.h.in:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-578) · [LMX adapter: number.lm2:7104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7104) · [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0afad6e2901594f6).

  <a id="reading-method-capi_0afad6e2901594f6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7127)

  преобразовать mpd в integer со знаком

  **Форма вызова [`mpd_get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7127):**

  ```lm2
  number.decimal\mpdecimal\get_ssize(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-243)

  Источник: [mpsignal.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-241) · [mpdecimal.h.in:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-572) · [LMX adapter: number.lm2:7117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5242fb07e1bc2329).

  <a id="reading-method-capi_5242fb07e1bc2329"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L7162)

  **Форма вызова [`mpd_get_u32`](../../docs/core_catalog/bindings/number.lm2#L7162):**

  ```lm2
  number.decimal\mpdecimal\get_u32(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-300)

  Источник: [mpdecimal.h.in:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-576) · [LMX adapter: number.lm2:7153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7153) · [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5b6b75c11601fb0b).

  <a id="reading-method-capi_5b6b75c11601fb0b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L7175)

  **Форма вызова [`mpd_get_u64`](../../docs/core_catalog/bindings/number.lm2#L7175):**

  ```lm2
  number.decimal\mpdecimal\get_u64(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-312)

  Источник: [mpdecimal.h.in:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-579) · [LMX adapter: number.lm2:7166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7166) · [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-312)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_712d27a88a56aeaa).

  <a id="reading-method-capi_712d27a88a56aeaa"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L7149)

  **Форма вызова [`mpd_get_uint`](../../docs/core_catalog/bindings/number.lm2#L7149):**

  ```lm2
  number.decimal\mpdecimal\get_uint(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-278)

  Источник: [mpdecimal.h.in:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-573) · [LMX adapter: number.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7131) · [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_70c1fc322c4abf05).

  <a id="reading-method-capi_70c1fc322c4abf05"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L10632)

  **Форма вызова [`mpd_getclamp`](../../docs/core_catalog/bindings/number.lm2#L10632):**

  ```lm2
  number.decimal\mpdecimal\getclamp(input_ctx)
  ```

  **Реализация C:** [context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-184)

  Источник: [mpdecimal.h.in:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-282) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10626) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13172771ffe6e2ab).

  <a id="reading-method-capi_13172771ffe6e2ab"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L10638)

  **Форма вызова [`mpd_getcr`](../../docs/core_catalog/bindings/number.lm2#L10638):**

  ```lm2
  number.decimal\mpdecimal\getcr(input_ctx)
  ```

  **Реализация C:** [context.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-190)

  Источник: [mpdecimal.h.in:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-283) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10626) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_145070c7718f46fe).

  <a id="reading-method-capi_145070c7718f46fe"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L10668)

  **Форма вызова [`mpd_getemax`](../../docs/core_catalog/bindings/number.lm2#L10668):**

  ```lm2
  number.decimal\mpdecimal\getemax(input_ctx)
  ```

  **Реализация C:** [context.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-154)

  Источник: [mpdecimal.h.in:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-277) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10648) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6fedd5139b965241).

  <a id="reading-method-capi_6fedd5139b965241"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L10674)

  **Форма вызова [`mpd_getemin`](../../docs/core_catalog/bindings/number.lm2#L10674):**

  ```lm2
  number.decimal\mpdecimal\getemin(input_ctx)
  ```

  **Реализация C:** [context.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-160)

  Источник: [mpdecimal.h.in:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-278) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10648) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4a1f18758f1a2cb7).

  <a id="reading-method-capi_4a1f18758f1a2cb7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L10680)

  **Форма вызова [`mpd_getprec`](../../docs/core_catalog/bindings/number.lm2#L10680):**

  ```lm2
  number.decimal\mpdecimal\getprec(input_ctx)
  ```

  **Реализация C:** [context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-148)

  Источник: [mpdecimal.h.in:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-276) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10648) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_08b7c7e3c17d284b).

  <a id="reading-method-capi_08b7c7e3c17d284b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L10644)

  **Форма вызова [`mpd_getround`](../../docs/core_catalog/bindings/number.lm2#L10644):**

  ```lm2
  number.decimal\mpdecimal\getround(input_ctx)
  ```

  **Реализация C:** [context.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-166)

  Источник: [mpdecimal.h.in:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-279) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10626) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7c729c39c08813ba).

  <a id="reading-method-capi_7c729c39c08813ba"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L10690)

  **Форма вызова [`mpd_getstatus`](../../docs/core_catalog/bindings/number.lm2#L10690):**

  ```lm2
  number.decimal\mpdecimal\getstatus(input_ctx)
  ```

  **Реализация C:** [context.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-178)

  Источник: [mpdecimal.h.in:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-281) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10684) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff82cbb5d5755068).

  <a id="reading-method-capi_ff82cbb5d5755068"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L10696)

  **Форма вызова [`mpd_gettraps`](../../docs/core_catalog/bindings/number.lm2#L10696):**

  ```lm2
  number.decimal\mpdecimal\gettraps(input_ctx)
  ```

  **Реализация C:** [context.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-172)

  Источник: [mpdecimal.h.in:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-280) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10684) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:10684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_529227235a96e38d).

  <a id="reading-method-capi_529227235a96e38d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L7522)

  **Форма вызова [`mpd_import_u16`](../../docs/core_catalog/bindings/number.lm2#L7522):**

  ```lm2
  number.decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **Реализация C:** [mpsignal.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-48)

  Источник: [mpdecimal.h.in:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-551) · [LMX adapter: number.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7506) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7506)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_08e799d296751bd7).

  <a id="reading-method-capi_08e799d296751bd7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L7569)

  **Форма вызова [`mpd_import_u32`](../../docs/core_catalog/bindings/number.lm2#L7569):**

  ```lm2
  number.decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **Реализация C:** [mpsignal.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-57)

  Источник: [mpdecimal.h.in:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-552) · [LMX adapter: number.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7553) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7553)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eccd2c01e9a87a8f).

  <a id="reading-method-capi_eccd2c01e9a87a8f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6920)

  условия печати в buffer в виде списка

  **Форма вызова [`mpd_lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6920):**

  ```lm2
  number.decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
  ```

  **Реализация C:** [io.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1503)

  Источник: [io.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1501) · [mpdecimal.h.in:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-382) · [LMX adapter: number.lm2:6908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6908)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e760e0d7a553359f).

  <a id="reading-method-capi_e760e0d7a553359f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L6936)

  вывести сигналы в buffer в виде списка

  **Форма вызова [`mpd_lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L6936):**

  ```lm2
  number.decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
  ```

  **Реализация C:** [io.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1539)

  Источник: [io.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1537) · [mpdecimal.h.in:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-383) · [LMX adapter: number.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6924)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_36313788b7d65c73).

  <a id="reading-method-capi_36313788b7d65c73"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7422)

  **Форма вызова [`mpd_parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7422):**

  ```lm2
  number.decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
  ```

  **Реализация C:** [io.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-790)

  Источник: [mpdecimal.h.in:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-373) · [LMX adapter: number.lm2:7412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7412) · [mpdecimal.h.in:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-354) · [LMX adapter: number.lm2:7412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a808ad21e2c84351).

  <a id="reading-method-capi_a808ad21e2c84351"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\print`](../../docs/core_catalog/bindings/number.lm2#L10963)

  **Форма вызова [`mpd_print`](../../docs/core_catalog/bindings/number.lm2#L10963):**

  ```lm2
  number.decimal\mpdecimal\print(input_dec)
  ```

  **Реализация C:** [io.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1598)

  Источник: [mpdecimal.h.in:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-387) · [LMX adapter: number.lm2:10958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10958) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:10958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10958)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8aadd68b829eada2).

  <a id="reading-method-capi_8aadd68b829eada2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10439)

  Преобразуйте integer mpd_t в integer множественной точности с основанием <= 2**16. . Наименьшее значащее слово результата — (*rdata)[0].

  **Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

  **Форма вызова [`mpd_qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10439):**

  ```lm2
  number.decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
  В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

  Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

  </details>

  **Реализация C:** [mpdecimal.c:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8522)

  Источник: [mpdecimal.c:8506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8506) · [mpdecimal.h.in:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-540) · [LMX adapter: number.lm2:10420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9647db99b3d1b28f).

  <a id="reading-method-capi_9647db99b3d1b28f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10484)

  Преобразуйте integer mpd_t в integer множественной точности с основанием <= UINT32_MAX. Наименее значимое слово результата — (*rdata)[0].

  **Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

  **Форма вызова [`mpd_qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10484):**

  ```lm2
  number.decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
  В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

  Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

  </details>

  **Реализация C:** [mpdecimal.c:8601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8601)

  Источник: [mpdecimal.c:8585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8585) · [mpdecimal.h.in:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-542) · [LMX adapter: number.lm2:10465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0805eaa8914e5267).

  <a id="reading-method-capi_0805eaa8914e5267"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L6955)

  **Форма вызова [`mpd_qformat`](../../docs/core_catalog/bindings/number.lm2#L6955):**

  ```lm2
  number.decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
  ```

  **Реализация C:** [io.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1413)

  Источник: [mpdecimal.h.in:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-375) · [LMX adapter: number.lm2:6941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6941) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:6941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6941)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9debdd19922f91b2).

  <a id="reading-method-capi_9debdd19922f91b2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7053)

  Возвращает строковое представление mpd_t, отформатированное в соответствии с 'spec'. Предполагается, что спецификация format действительна. Ошибки memory отображаются как обычно. Эта function работает тихо.

  **Форма вызова [`mpd_qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7053):**

  ```lm2
  number.decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
  ```

  **Реализация C:** [io.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1256)

  Источник: [io.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1250) · [mpdecimal.h.in:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-374) · [LMX adapter: number.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_decd3c79bbfa1a25).

  <a id="reading-method-capi_decd3c79bbfa1a25"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7190)

  спокойно получить int32_t из десятичной дроби

  **Форма вызова [`mpd_qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7190):**

  ```lm2
  number.decimal\mpdecimal\qget_i32(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1557) · [mpdecimal.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1605)

  Источник: [mpdecimal.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1555) · [mpdecimal.h.in:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-424) · [LMX adapter: number.lm2:7180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9e35051f12bc7545).

  <a id="reading-method-capi_9e35051f12bc7545"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7204)

  спокойно получить int64_t из десятичной дроби

  **Форма вызова [`mpd_qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7204):**

  ```lm2
  number.decimal\mpdecimal\qget_i64(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1531) · [mpdecimal.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1587)

  Источник: [mpdecimal.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1529) · [mpdecimal.h.in:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-427) · [LMX adapter: number.lm2:7194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7194)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_41254ebc3e87e90a).

  <a id="reading-method-capi_41254ebc3e87e90a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7218)

  спокойно получить integer type C из mpd_t

  **Форма вызова [`mpd_qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7218):**

  ```lm2
  number.decimal\mpdecimal\qget_ssize(input_dec input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  спокойно получить mpd_ssize_t из десятичной дроби

  </details>

  **Реализация C:** [mpdecimal.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1412)

  Источник: [mpdecimal.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1410) · [mpdecimal.h.in:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-419) · [LMX adapter: number.lm2:7208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_17241ea38e45538a).

  <a id="reading-method-capi_17241ea38e45538a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7255)

  спокойно получить uint32_t из десятичной дроби

  **Форма вызова [`mpd_qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7255):**

  ```lm2
  number.decimal\mpdecimal\qget_u32(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1538) · [mpdecimal.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1598)

  Источник: [mpdecimal.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1536) · [mpdecimal.h.in:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-425) · [LMX adapter: number.lm2:7245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_dc79ed094fd93a9a).

  <a id="reading-method-capi_dc79ed094fd93a9a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7269)

  спокойно получить uint64_t из десятичной дроби

  **Форма вызова [`mpd_qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7269):**

  ```lm2
  number.decimal\mpdecimal\qget_u64(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1524) · [mpdecimal.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1577)

  Источник: [mpdecimal.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1522) · [mpdecimal.h.in:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-428) · [LMX adapter: number.lm2:7259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7259)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e1fc065c9085093b).

  <a id="reading-method-capi_e1fc065c9085093b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7241)

  Устанавливает Invalid_operation для: - специальных чисел - отрицательных чисел (кроме отрицательного нуля) - нецелых чисел - переполнения

  **Форма вызова [`mpd_qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7241):**

  ```lm2
  number.decimal\mpdecimal\qget_uint(input_dec input_status)
  ```

  **Реализация C:** [mpdecimal.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1398)

  Источник: [mpdecimal.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1390) · [mpdecimal.h.in:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-421) · [LMX adapter: number.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d90f35955c7ddbdf).

  <a id="reading-method-capi_d90f35955c7ddbdf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7501)

  Преобразует integer множественной точности с основанием <= UINT16_MAX+1  в mpd_t. Наименее значимое слово источника — srcdata[0].

  **Форма вызова [`mpd_qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7501):**

  ```lm2
  number.decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:8684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8684)

  Источник: [mpdecimal.c:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8679) · [mpdecimal.h.in:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-534) · [LMX adapter: number.lm2:7480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_28e1cc46235459ac).

  <a id="reading-method-capi_28e1cc46235459ac"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7548)

  Преобразует integer множественной точности с основанием <= UINT32_MAX в mpd_t. Наименее значимое слово источника — srcdata[0].

  **Форма вызова [`mpd_qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7548):**

  ```lm2
  number.decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:8738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8738)

  Источник: [mpdecimal.c:8733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8733) · [mpdecimal.h.in:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-537) · [LMX adapter: number.lm2:7527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2d674b5c4eb091cc).

  <a id="reading-method-capi_2d674b5c4eb091cc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8792)

  **Форма вызова [`mpd_qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8792):**

  ```lm2
  number.decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7483)

  Источник: [mpdecimal.h.in:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-469) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6ac06cb7ec3cc9c9).

  <a id="reading-method-capi_6ac06cb7ec3cc9c9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8804)

  **Форма вызова [`mpd_qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8804):**

  ```lm2
  number.decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7476)

  Источник: [mpdecimal.h.in:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-468) · [LMX adapter: number.lm2:8612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8612) · [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8956a9c8b7048a50).

  <a id="reading-method-capi_8956a9c8b7048a50"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7588)

  спокойно установите десятичную дробь из int32_t

  **Форма вызова [`mpd_qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7588):**

  ```lm2
  number.decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1183)

  Источник: [mpdecimal.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1181) · [mpdecimal.h.in:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-403) · [LMX adapter: number.lm2:7574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7574)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_30a11435d6e09686).

  <a id="reading-method-capi_30a11435d6e09686"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7645)

  спокойно установите десятичную дробь из int64_t

  **Форма вызова [`mpd_qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7645):**

  ```lm2
  number.decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1262)

  Источник: [mpdecimal.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1260) · [mpdecimal.h.in:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-407) · [LMX adapter: number.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e90730f1fcd7cc7e).

  <a id="reading-method-capi_e90730f1fcd7cc7e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7699)

  спокойно установите десятичную дробь из int64_t, используйте maxcontext для преобразования

  **Форма вызова [`mpd_qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7699):**

  ```lm2
  number.decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
  ```

  **Реализация C:** [mpdecimal.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1274)

  Источник: [mpdecimal.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1272) · [mpdecimal.h.in:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-409) · [LMX adapter: number.lm2:7688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c79286b082b0cf21).

  <a id="reading-method-capi_c79286b082b0cf21"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7733)

  спокойно присвойте integer type C mpd_t

  **Форма вызова [`mpd_qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7733):**

  ```lm2
  number.decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  спокойно установите десятичную дробь из mpd_ssize_t

  </details>

  **Реализация C:** [mpdecimal.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1165)

  Источник: [mpdecimal.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1163) · [mpdecimal.h.in:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-401) · [LMX adapter: number.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7719)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a477bc711ace37b5).

  <a id="reading-method-capi_a477bc711ace37b5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L7442)

  присвоение из string

  **Форма вызова [`mpd_qset_string`](../../docs/core_catalog/bindings/number.lm2#L7442):**

  ```lm2
  number.decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать string символов в десятичную дробь

  </details>

  **Реализация C:** [io.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-198)

  Источник: [io.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-196) · [mpdecimal.h.in:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-389) · [LMX adapter: number.lm2:7427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b790c46b3c00b5e5).

  <a id="reading-method-capi_b790c46b3c00b5e5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7475)

  преобразовать string символов в десятичную дробь, использовать maxcontext для преобразования

  **Форма вызова [`mpd_qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7475):**

  ```lm2
  number.decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
  ```

  **Реализация C:** [io.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-330)

  Источник: [io.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-328) · [mpdecimal.h.in:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-391) · [LMX adapter: number.lm2:7463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c6a984297435eba).

  <a id="reading-method-capi_9c6a984297435eba"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10192)

  спокойно установите десятичную дробь из uint32_t

  **Форма вызова [`mpd_qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10192):**

  ```lm2
  number.decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1191)

  Источник: [mpdecimal.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1189) · [mpdecimal.h.in:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-405) · [LMX adapter: number.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ac12e26543937568).

  <a id="reading-method-capi_ac12e26543937568"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10266)

  спокойно установите десятичную дробь из uint64_t

  **Форма вызова [`mpd_qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10266):**

  ```lm2
  number.decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1295)

  Источник: [mpdecimal.c:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1293) · [mpdecimal.h.in:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-408) · [LMX adapter: number.lm2:10252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_beabe232dc00a5ce).

  <a id="reading-method-capi_beabe232dc00a5ce"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10320)

  спокойно установите десятичную дробь из uint64_t, используйте maxcontext для преобразования

  **Форма вызова [`mpd_qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10320):**

  ```lm2
  number.decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
  ```

  **Реализация C:** [mpdecimal.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1307)

  Источник: [mpdecimal.c:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1305) · [mpdecimal.h.in:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-410) · [LMX adapter: number.lm2:10309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b38e775e5300a3e0).

  <a id="reading-method-capi_b38e775e5300a3e0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7859)

  спокойно установите десятичную дробь из mpd_uint_t

  **Форма вызова [`mpd_qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7859):**

  ```lm2
  number.decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1174)

  Источник: [mpdecimal.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1172) · [mpdecimal.h.in:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-404) · [LMX adapter: number.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9e47ba39072b00e2).

  <a id="reading-method-capi_9e47ba39072b00e2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7308)

  **Форма вызова [`mpd_qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7308):**

  ```lm2
  number.decimal\mpdecimal\qsetclamp(input_ctx input_c)
  ```

  **Реализация C:** [context.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-257)

  Источник: [mpdecimal.h.in:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-291) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7300) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7bc1d0ca456c40b5).

  <a id="reading-method-capi_7bc1d0ca456c40b5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7315)

  **Форма вызова [`mpd_qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7315):**

  ```lm2
  number.decimal\mpdecimal\qsetcr(input_ctx input_c)
  ```

  **Реализация C:** [context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-267)

  Источник: [mpdecimal.h.in:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-292) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7300) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b3defecdc90d59ac).

  <a id="reading-method-capi_b3defecdc90d59ac"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7340)

  **Форма вызова [`mpd_qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7340):**

  ```lm2
  number.decimal\mpdecimal\qsetemax(input_ctx input_emax)
  ```

  **Реализация C:** [context.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-207)

  Источник: [mpdecimal.h.in:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-286) · [LMX adapter: number.lm2:7332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7332) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_badf01ca7f5be8f3).

  <a id="reading-method-capi_badf01ca7f5be8f3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7352)

  **Форма вызова [`mpd_qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7352):**

  ```lm2
  number.decimal\mpdecimal\qsetemin(input_ctx input_emin)
  ```

  **Реализация C:** [context.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-217)

  Источник: [mpdecimal.h.in:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-287) · [LMX adapter: number.lm2:7344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7344) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0dfc82c6c596b814).

  <a id="reading-method-capi_0dfc82c6c596b814"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7364)

  **Форма вызова [`mpd_qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7364):**

  ```lm2
  number.decimal\mpdecimal\qsetprec(input_ctx input_prec)
  ```

  **Реализация C:** [context.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-197)

  Источник: [mpdecimal.h.in:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-285) · [LMX adapter: number.lm2:7356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7356) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5629f1f936262237).

  <a id="reading-method-capi_5629f1f936262237"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L7327)

  **Форма вызова [`mpd_qsetround`](../../docs/core_catalog/bindings/number.lm2#L7327):**

  ```lm2
  number.decimal\mpdecimal\qsetround(input_ctx input_newround)
  ```

  **Реализация C:** [context.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-227)

  Источник: [mpdecimal.h.in:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-288) · [LMX adapter: number.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7319) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_efb307872f0d6af7).

  <a id="reading-method-capi_efb307872f0d6af7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7388)

  **Форма вызова [`mpd_qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7388):**

  ```lm2
  number.decimal\mpdecimal\qsetstatus(input_ctx input_flags)
  ```

  **Реализация C:** [context.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-247)

  Источник: [mpdecimal.h.in:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-290) · [LMX adapter: number.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7380) · [context.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_00050a387be62d53).

  <a id="reading-method-capi_00050a387be62d53"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7395)

  **Форма вызова [`mpd_qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7395):**

  ```lm2
  number.decimal\mpdecimal\qsettraps(input_ctx input_flags)
  ```

  **Реализация C:** [context.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-237)

  Источник: [mpdecimal.h.in:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-289) · [LMX adapter: number.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7380) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [LMX adapter: number.lm2:7380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7380)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_33ac85a9f1945ec6).

  <a id="reading-method-capi_33ac85a9f1945ec6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7601)

  спокойно установите статическую десятичную дробь из int32_t

  **Форма вызова [`mpd_qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7601):**

  ```lm2
  number.decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1131)

  Источник: [mpdecimal.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1129) · [mpdecimal.h.in:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-415) · [LMX adapter: number.lm2:7574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7574)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e163903178c6d215).

  <a id="reading-method-capi_e163903178c6d215"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7658)

  спокойно установите статическую десятичную дробь из int64_t

  **Форма вызова [`mpd_qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7658):**

  ```lm2
  number.decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1148)

  Источник: [mpdecimal.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1146) · [mpdecimal.h.in:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-667) · [LMX adapter: number.lm2:7631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13254895d9bdcdab).

  <a id="reading-method-capi_13254895d9bdcdab"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7746)

  спокойно присвойте integer type C mpd_t со статическим коэффициентом

  **Форма вызова [`mpd_qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7746):**

  ```lm2
  number.decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  спокойно установите статическую десятичную дробь из mpd_ssize_t

  </details>

  **Реализация C:** [mpdecimal.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1097)

  Источник: [mpdecimal.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1095) · [mpdecimal.h.in:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-413) · [LMX adapter: number.lm2:7719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7719)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0cebec6b55f2d282).

  <a id="reading-method-capi_0cebec6b55f2d282"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10205)

  спокойно установите статическую десятичную дробь из uint32_t

  **Форма вызова [`mpd_qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10205):**

  ```lm2
  number.decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1139)

  Источник: [mpdecimal.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1137) · [mpdecimal.h.in:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-417) · [LMX adapter: number.lm2:10178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_811b08b4f675a6e2).

  <a id="reading-method-capi_811b08b4f675a6e2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10279)

  спокойно установите статическую десятичную дробь из uint64_t

  **Форма вызова [`mpd_qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10279):**

  ```lm2
  number.decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1156)

  Источник: [mpdecimal.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1154) · [mpdecimal.h.in:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-668) · [LMX adapter: number.lm2:10252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e942bb9198ed978d).

  <a id="reading-method-capi_e942bb9198ed978d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7872)

  спокойно установите статическую десятичную дробь из mpd_uint_t

  **Форма вызова [`mpd_qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7872):**

  ```lm2
  number.decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1122)

  Источник: [mpdecimal.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1120) · [mpdecimal.h.in:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-416) · [LMX adapter: number.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f37720e9e6a0f6bf).

  <a id="reading-method-capi_f37720e9e6a0f6bf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9805)

  **Форма вызова [`mpd_round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9805):**

  ```lm2
  number.decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-921)

  Источник: [mpdecimal.h.in:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-644) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-921)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_86352a1681e974ab).

  <a id="reading-method-capi_86352a1681e974ab"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9815)

  **Форма вызова [`mpd_round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9815):**

  ```lm2
  number.decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-913)

  Источник: [mpdecimal.h.in:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-643) · [LMX adapter: number.lm2:9630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9630) · [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b9c598e307f2610e).

  <a id="reading-method-capi_b9c598e307f2610e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11053)

  Установить данные в константу

  **Форма вызова [`mpd_set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11053):**

  ```lm2
  number.decimal\mpdecimal\set_const_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-717)

  Источник: [mpdecimal.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-715) · [mpdecimal.h.in:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-748) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7cdd6d59b4a78de9).

  <a id="reading-method-capi_7cdd6d59b4a78de9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11060)

  Установить динамический

  **Форма вызова [`mpd_set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11060):**

  ```lm2
  number.decimal\mpdecimal\set_dynamic(input_result)
  ```

  **Реализация C:** [mpdecimal.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-680)

  Источник: [mpdecimal.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-678) · [mpdecimal.h.in:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-743) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_696c1de3b48d09ac).

  <a id="reading-method-capi_696c1de3b48d09ac"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11067)

  Установите динамические данные

  **Форма вызова [`mpd_set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11067):**

  ```lm2
  number.decimal\mpdecimal\set_dynamic_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-694)

  Источник: [mpdecimal.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-692) · [mpdecimal.h.in:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-745) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7fa2e124afca33ec).

  <a id="reading-method-capi_7fa2e124afca33ec"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L10333)

  Установите flag, сохраняющие атрибуты memory.

  **Форма вызова [`mpd_set_flags`](../../docs/core_catalog/bindings/number.lm2#L10333):**

  ```lm2
  number.decimal\mpdecimal\set_flags(input_result input_flags)
  ```

  **Реализация C:** [mpdecimal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-732)

  Источник: [mpdecimal.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-730) · [mpdecimal.h.in:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-750) · [LMX adapter: number.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4a879a9d551a11b3).

  <a id="reading-method-capi_4a879a9d551a11b3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L7616)

  **Форма вызова [`mpd_set_i32`](../../docs/core_catalog/bindings/number.lm2#L7616):**

  ```lm2
  number.decimal\mpdecimal\set_i32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-197)

  Источник: [mpdecimal.h.in:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-565) · [LMX adapter: number.lm2:7606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7606) · [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_06e17d7748be1163).

  <a id="reading-method-capi_06e17d7748be1163"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L7673)

  **Форма вызова [`mpd_set_i64`](../../docs/core_catalog/bindings/number.lm2#L7673):**

  ```lm2
  number.decimal\mpdecimal\set_i64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-206)

  Источник: [mpdecimal.h.in:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-569) · [LMX adapter: number.lm2:7663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7663) · [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eb87744862b1323b).

  <a id="reading-method-capi_eb87744862b1323b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11074)

  Установить бесконечность

  **Форма вызова [`mpd_set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11074):**

  ```lm2
  number.decimal\mpdecimal\set_infinity(input_result)
  ```

  **Реализация C:** [mpdecimal.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-642)

  Источник: [mpdecimal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-640) · [mpdecimal.h.in:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-738) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c9572159f27bf97).

  <a id="reading-method-capi_9c9572159f27bf97"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L11081)

  Установить на отрицательный

  **Форма вызова [`mpd_set_negative`](../../docs/core_catalog/bindings/number.lm2#L11081):**

  ```lm2
  number.decimal\mpdecimal\set_negative(input_result)
  ```

  **Реализация C:** [mpdecimal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-666)

  Источник: [mpdecimal.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-664) · [mpdecimal.h.in:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-741) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fb680819e2214c44).

  <a id="reading-method-capi_fb680819e2214c44"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L11088)

  Настройтесь на позитив

  **Форма вызова [`mpd_set_positive`](../../docs/core_catalog/bindings/number.lm2#L11088):**

  ```lm2
  number.decimal\mpdecimal\set_positive(input_result)
  ```

  **Реализация C:** [mpdecimal.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-673)

  Источник: [mpdecimal.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-671) · [mpdecimal.h.in:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-742) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_62db07bba1f38cc0).

  <a id="reading-method-capi_62db07bba1f38cc0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11095)

  Установить qNaN

  **Форма вызова [`mpd_set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11095):**

  ```lm2
  number.decimal\mpdecimal\set_qnan(input_result)
  ```

  **Реализация C:** [mpdecimal.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-650)

  Источник: [mpdecimal.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-648) · [mpdecimal.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-739) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c2f97f04a02f75a1).

  <a id="reading-method-capi_c2f97f04a02f75a1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11102)

  Сделать данные общими

  **Форма вызова [`mpd_set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11102):**

  ```lm2
  number.decimal\mpdecimal\set_shared_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-709)

  Источник: [mpdecimal.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-707) · [mpdecimal.h.in:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-747) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_845fb43957813535).

  <a id="reading-method-capi_845fb43957813535"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L10345)

  Установить знак

  **Форма вызова [`mpd_set_sign`](../../docs/core_catalog/bindings/number.lm2#L10345):**

  ```lm2
  number.decimal\mpdecimal\set_sign(input_result input_sign)
  ```

  **Реализация C:** [mpdecimal.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-624)

  Источник: [mpdecimal.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-622) · [mpdecimal.h.in:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-735) · [LMX adapter: number.lm2:10337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bcabcce5036cb73e).

  <a id="reading-method-capi_bcabcce5036cb73e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L11109)

  Установить sNaN

  **Форма вызова [`mpd_set_snan`](../../docs/core_catalog/bindings/number.lm2#L11109):**

  ```lm2
  number.decimal\mpdecimal\set_snan(input_result)
  ```

  **Реализация C:** [mpdecimal.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-658)

  Источник: [mpdecimal.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-656) · [mpdecimal.h.in:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-740) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6f0371a9040fc06d).

  <a id="reading-method-capi_6f0371a9040fc06d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7762)

  установить mpd из integer со знаком

  **Форма вызова [`mpd_set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7762):**

  ```lm2
  number.decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-189)

  Источник: [mpsignal.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-187) · [mpdecimal.h.in:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-564) · [LMX adapter: number.lm2:7751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a209d3fa84fe84a6).

  <a id="reading-method-capi_a209d3fa84fe84a6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L11116)

  Статический

  **Форма вызова [`mpd_set_static`](../../docs/core_catalog/bindings/number.lm2#L11116):**

  ```lm2
  number.decimal\mpdecimal\set_static(input_result)
  ```

  **Реализация C:** [mpdecimal.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-687)

  Источник: [mpdecimal.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-685) · [mpdecimal.h.in:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-744) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fe43a77da9c31e6d).

  <a id="reading-method-capi_fe43a77da9c31e6d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11123)

  Установить статические данные

  **Форма вызова [`mpd_set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11123):**

  ```lm2
  number.decimal\mpdecimal\set_static_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-701)

  Источник: [mpdecimal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-699) · [mpdecimal.h.in:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-746) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_99cd67865d0c4ad2).

  <a id="reading-method-capi_99cd67865d0c4ad2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L7458)

  **Форма вызова [`mpd_set_string`](../../docs/core_catalog/bindings/number.lm2#L7458):**

  ```lm2
  number.decimal\mpdecimal\set_string(input_result input_s input_ctx)
  ```

  **Реализация C:** [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-118)

  Источник: [mpdecimal.h.in:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-558) · [LMX adapter: number.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7447) · [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eb39b3f1d3245c8c).

  <a id="reading-method-capi_eb39b3f1d3245c8c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L10220)

  **Форма вызова [`mpd_set_u32`](../../docs/core_catalog/bindings/number.lm2#L10220):**

  ```lm2
  number.decimal\mpdecimal\set_u32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-224)

  Источник: [mpdecimal.h.in:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-567) · [LMX adapter: number.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10210) · [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fa9d843549a2d233).

  <a id="reading-method-capi_fa9d843549a2d233"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L10294)

  **Форма вызова [`mpd_set_u64`](../../docs/core_catalog/bindings/number.lm2#L10294):**

  ```lm2
  number.decimal\mpdecimal\set_u64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-233)

  Источник: [mpdecimal.h.in:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-570) · [LMX adapter: number.lm2:10284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10284) · [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ed1508852758315e).

  <a id="reading-method-capi_ed1508852758315e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L7888)

  установить mpd из unsigned integer

  **Форма вызова [`mpd_set_uint`](../../docs/core_catalog/bindings/number.lm2#L7888):**

  ```lm2
  number.decimal\mpdecimal\set_uint(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-216)

  Источник: [mpsignal.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-214) · [mpdecimal.h.in:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-566) · [LMX adapter: number.lm2:7877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7877)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c061783771108727).

  <a id="reading-method-capi_c061783771108727"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L11130)

  установить количество десятичных цифр в коэффициенте

  **Форма вызова [`mpd_setdigits`](../../docs/core_catalog/bindings/number.lm2#L11130):**

  ```lm2
  number.decimal\mpdecimal\setdigits(input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите цифры. Предположение: result->len инициализирован и > 0.

  </details>

  **Реализация C:** [mpdecimal.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-616)

  Источник: [mpdecimal.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-614) · [mpdecimal.h.in:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-733) · [LMX adapter: number.lm2:11031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_20c51e6173227caf).

  <a id="reading-method-capi_20c51e6173227caf"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L10247)

  установлен в NaN с flag ошибок

  **Форма вызова [`mpd_seterror`](../../docs/core_catalog/bindings/number.lm2#L10247):**

  ```lm2
  number.decimal\mpdecimal\seterror(input_result input_flags input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить результат NaN со статусом ошибки

  </details>

  **Реализация C:** [mpdecimal.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1086)

  Источник: [mpdecimal.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1084) · [mpdecimal.h.in:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-393) · [LMX adapter: number.lm2:10235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d984798d3580c9d6).

  <a id="reading-method-capi_d984798d3580c9d6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10547)

  Установите гарантированное минимальное количество слов-коэффициентов. function можно использовать один раз при запуске программы. Установка MPD_MINALLOC значений, выходящих за пределы допустимого диапазона, является катастрофической ошибкой, поэтому в этом случае function завершается, а не полагается на то, что пользователь проверит return value.

  **Форма вызова [`mpd_setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10547):**

  ```lm2
  number.decimal\mpdecimal\setminalloc(input_n)
  ```

  **Реализация C:** [context.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-50)

  Источник: [context.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-45) · [mpdecimal.h.in:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-268) · [LMX adapter: number.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_449b5b3db138e472).

  <a id="reading-method-capi_449b5b3db138e472"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L10359)

  установить специальное значение со знаком и type

  **Форма вызова [`mpd_setspecial`](../../docs/core_catalog/bindings/number.lm2#L10359):**

  ```lm2
  number.decimal\mpdecimal\setspecial(input_result input_sign input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить специальный номер из тройки

  </details>

  **Реализация C:** [mpdecimal.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1076)

  Источник: [mpdecimal.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1074) · [mpdecimal.h.in:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-395) · [LMX adapter: number.lm2:10350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_73e9658e26b13252).

  <a id="reading-method-capi_73e9658e26b13252"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6903)

  условия печати в buffer, разделенные пробелами

  **Форма вызова [`mpd_snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L6903):**

  ```lm2
  number.decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
  ```

  **Реализация C:** [io.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1478)

  Источник: [io.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1476) · [mpdecimal.h.in:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-381) · [LMX adapter: number.lm2:6893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6893)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2f8fb6fa09f49f91).

  <a id="reading-method-capi_2f8fb6fa09f49f91"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7626)

  **Форма вызова [`mpd_sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7626):**

  ```lm2
  number.decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-143)

  Источник: [mpdecimal.h.in:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-561) · [LMX adapter: number.lm2:7606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7606) · [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_99e68c4ab8f4d054).

  <a id="reading-method-capi_99e68c4ab8f4d054"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7683)

  **Форма вызова [`mpd_sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7683):**

  ```lm2
  number.decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-152)

  Источник: [mpdecimal.h.in:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-669) · [LMX adapter: number.lm2:7663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7663) · [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-152)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_43d6f20a463f848f).

  <a id="reading-method-capi_43d6f20a463f848f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7773)

  установить статический mpd из integer со знаком

  **Форма вызова [`mpd_sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7773):**

  ```lm2
  number.decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-135)

  Источник: [mpsignal.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-133) · [mpdecimal.h.in:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-560) · [LMX adapter: number.lm2:7751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3d124cfe6ed39ab2).

  <a id="reading-method-capi_3d124cfe6ed39ab2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10230)

  **Форма вызова [`mpd_sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10230):**

  ```lm2
  number.decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-170)

  Источник: [mpdecimal.h.in:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-563) · [LMX adapter: number.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10210) · [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_db361987e08c9cc8).

  <a id="reading-method-capi_db361987e08c9cc8"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10304)

  **Форма вызова [`mpd_sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10304):**

  ```lm2
  number.decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-179)

  Источник: [mpdecimal.h.in:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-670) · [LMX adapter: number.lm2:10284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10284) · [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_03cd21ef3f5b8a7f).

  <a id="reading-method-capi_03cd21ef3f5b8a7f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L7899)

  установить статический mpd из unsigned integer

  **Форма вызова [`mpd_sset_uint`](../../docs/core_catalog/bindings/number.lm2#L7899):**

  ```lm2
  number.decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-162)

  Источник: [mpsignal.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-160) · [mpdecimal.h.in:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-562) · [LMX adapter: number.lm2:7877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7877)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c380eb506f2570ac).

  <a id="reading-method-capi_c380eb506f2570ac"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L6985)

  **Форма вызова [`mpd_to_eng`](../../docs/core_catalog/bindings/number.lm2#L6985):**

  ```lm2
  number.decimal\mpdecimal\to_eng(input_dec input_fmt)
  ```

  **Реализация C:** [io.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-660)

  Источник: [mpdecimal.h.in:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-369) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6977) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_be3b64fd80f351ac).

  <a id="reading-method-capi_be3b64fd80f351ac"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10386)

  **Форма вызова [`mpd_to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10386):**

  ```lm2
  number.decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
  ```

  **Реализация C:** [io.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-680)

  Источник: [mpdecimal.h.in:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-371) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10376) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10376)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_27bc65fbb08e2ac4).

  <a id="reading-method-capi_27bc65fbb08e2ac4"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L6993)

  вывод в string

  **Форма вызова [`mpd_to_sci`](../../docs/core_catalog/bindings/number.lm2#L6993):**

  ```lm2
  number.decimal\mpdecimal\to_sci(input_dec input_fmt)
  ```

  **Реализация C:** [io.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-649)

  Источник: [mpdecimal.h.in:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-367) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6977) · [mpdecimal.h.in:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-368) · [LMX adapter: number.lm2:6977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c66a0b2cee26d33b).

  <a id="reading-method-capi_c66a0b2cee26d33b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10394)

  **Форма вызова [`mpd_to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10394):**

  ```lm2
  number.decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
  ```

  **Реализация C:** [io.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-671)

  Источник: [mpdecimal.h.in:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-370) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10376) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [LMX adapter: number.lm2:10376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10376)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bb338f5ca9b58195).

  <a id="reading-method-capi_bb338f5ca9b58195"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре adapter. |

- [`number.decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6109)

  **Форма вызова [`decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6109):**

  ```lm2
  number.decimal\decnumber\decQuadClassString(input_arg1)
  ```

  **Реализация C:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1653)

  Источник: [decQuad.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-151) · [LMX adapter: number.lm2:6104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6104) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_922396eebd770d02).

  <a id="reading-method-capi_922396eebd770d02"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5303)

  Утилиты и конвертации, экстракторы и т.д.)

  **Форма вызова [`decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5303):**

  ```lm2
  number.decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

  Источник: [decQuad.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-82) · [LMX adapter: number.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5288) · [decQuad.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-83) · [LMX adapter: number.lm2:5288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_72816b36f55f256d).

  <a id="reading-method-capi_72816b36f55f256d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5255)

  **Форма вызова [`decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5255):**

  ```lm2
  number.decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  Источник: [decQuad.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-84) · [LMX adapter: number.lm2:5248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5248) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d384c570acc8ebe3).

  <a id="reading-method-capi_d384c570acc8ebe3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5273)

  **Форма вызова [`decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5273):**

  ```lm2
  number.decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

  Источник: [decQuad.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-85) · [LMX adapter: number.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5260) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_dc732c1322a4da4c).

  <a id="reading-method-capi_dc732c1322a4da4c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5283)

  **Форма вызова [`decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5283):**

  ```lm2
  number.decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

  Источник: [decQuad.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-86) · [LMX adapter: number.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5260) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_49daef7eacc123c6).

  <a id="reading-method-capi_49daef7eacc123c6"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5228)

  **Форма вызова [`decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5228):**

  ```lm2
  number.decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

  Источник: [decQuad.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-87) · [LMX adapter: number.lm2:5218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5218) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_05207857cfaa479e).

  <a id="reading-method-capi_05207857cfaa479e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5673)

  **Форма вызова [`decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5673):**

  ```lm2
  number.decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  Источник: [decQuad.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-88) · [LMX adapter: number.lm2:5666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5666) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a1c7d2bb66cd75c5).

  <a id="reading-method-capi_a1c7d2bb66cd75c5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3986)

  **Форма вызова [`decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3986):**

  ```lm2
  number.decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

  Источник: [decQuad.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-89) · [LMX adapter: number.lm2:3978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3978) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6832a3cedc6ae7c0).

  <a id="reading-method-capi_6832a3cedc6ae7c0"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6128)

  **Форма вызова [`decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6128):**

  ```lm2
  number.decimal\decnumber\decQuadGetExponent(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

  Источник: [decQuad.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-90) · [LMX adapter: number.lm2:6123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6123) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3d485108e85aacfe).

  <a id="reading-method-capi_3d485108e85aacfe"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5243)

  **Форма вызова [`decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5243):**

  ```lm2
  number.decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

  Источник: [decQuad.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-91) · [LMX adapter: number.lm2:5233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5233) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e873aac6e620efdd).

  <a id="reading-method-capi_e873aac6e620efdd"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5661)

  **Форма вызова [`decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5661):**

  ```lm2
  number.decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

  Источник: [decQuad.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-92) · [LMX adapter: number.lm2:5652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5652) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4d4ee9961f2b3304).

  <a id="reading-method-capi_4d4ee9961f2b3304"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3880)

  **Форма вызова [`decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3880):**

  ```lm2
  number.decimal\decnumber\decQuadShow(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

  Источник: [decQuad.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-93) · [LMX adapter: number.lm2:3874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3874) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_33473a4a5ecaf158).

  <a id="reading-method-capi_33473a4a5ecaf158"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3963)

  **Форма вызова [`decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3963):**

  ```lm2
  number.decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

  Источник: [decQuad.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-94) · [LMX adapter: number.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3952) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d4aabec026564d22).

  <a id="reading-method-capi_d4aabec026564d22"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L3892)

  **Форма вызова [`decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L3892):**

  ```lm2
  number.decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

  Источник: [decQuad.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-95) · [LMX adapter: number.lm2:3885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3885) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_37dde2db560afc79).

  <a id="reading-method-capi_37dde2db560afc79"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3914)

  **Форма вызова [`decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3914):**

  ```lm2
  number.decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  Источник: [decQuad.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-96) · [LMX adapter: number.lm2:3903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3903) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7b5dc7f8c8dc8a87).

  <a id="reading-method-capi_7b5dc7f8c8dc8a87"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3923)

  **Форма вызова [`decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3923):**

  ```lm2
  number.decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  Источник: [decQuad.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-97) · [LMX adapter: number.lm2:3903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3903) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ac8274b712698ae7).

  <a id="reading-method-capi_ac8274b712698ae7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5629)

  **Форма вызова [`decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5629):**

  ```lm2
  number.decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  Источник: [decQuad.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-133) · [LMX adapter: number.lm2:5562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5562) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bba5e66210bf5b1c).

  <a id="reading-method-capi_bba5e66210bf5b1c"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5647)

  **Форма вызова [`decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5647):**

  ```lm2
  number.decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  Источник: [decQuad.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-132) · [LMX adapter: number.lm2:5634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5634) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7a3af058ae375a9d).

  <a id="reading-method-capi_7a3af058ae375a9d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3973)

  **Форма вызова [`decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3973):**

  ```lm2
  number.decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

  Источник: [decQuad.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-98) · [LMX adapter: number.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3952) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_575d78feb4daf59f).

  <a id="reading-method-capi_575d78feb4daf59f"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L3898)

  **Форма вызова [`decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L3898):**

  ```lm2
  number.decimal\decnumber\decQuadToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

  Источник: [decQuad.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-99) · [LMX adapter: number.lm2:3885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3885) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_418ecba25574ac32).

  <a id="reading-method-capi_418ecba25574ac32"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3938)

  **Форма вызова [`decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3938):**

  ```lm2
  number.decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  Источник: [decQuad.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-100) · [LMX adapter: number.lm2:3927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3927) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_82b8da62336bfa72).

  <a id="reading-method-capi_82b8da62336bfa72"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3947)

  **Форма вызова [`decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3947):**

  ```lm2
  number.decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  Источник: [decQuad.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-101) · [LMX adapter: number.lm2:3927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3927) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b7a12e2de3a5afd1).

  <a id="reading-method-capi_b7a12e2de3a5afd1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5812)

  Преобразования decNumber

  **Форма вызова [`decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5812):**

  ```lm2
  number.decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal128.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-74)

  Источник: [decimal128.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-72) · [LMX adapter: number.lm2:5801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5801) · [decimal128.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-73) · [LMX adapter: number.lm2:5801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5801)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_95431fe9de508da7).

  <a id="reading-method-capi_95431fe9de508da7"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5796)

  Преобразования string

  **Форма вызова [`decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5796):**

  ```lm2
  number.decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal128.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-451)

  Источник: [decimal128.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-67) · [LMX adapter: number.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5784) · [decimal128.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-68) · [LMX adapter: number.lm2:5784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c38a5d3b10539a7b).

  <a id="reading-method-capi_c38a5d3b10539a7b"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4078)

  **Форма вызова [`decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4078):**

  ```lm2
  number.decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-269)

  Источник: [decimal128.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-70) · [LMX adapter: number.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4071) · [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b9586f949d78839a).

  <a id="reading-method-capi_b9586f949d78839a"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4096)

  **Форма вызова [`decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4096):**

  ```lm2
  number.decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_91a0d1217b142049"></a>
  **Пример на LMX · `decimal128ToNumber`**

  Сохраним адрес, возвращённый `decimal128ToNumber`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decimal128ToNumber(inputDecimal1281 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal128.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-189)

  Источник: [decimal128.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-75) · [LMX adapter: number.lm2:4089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4089) · [decimal128.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91a0d1217b142049).

  <a id="reading-method-capi_91a0d1217b142049"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4084)

  **Форма вызова [`decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4084):**

  ```lm2
  number.decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-276)

  Источник: [decimal128.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-69) · [LMX adapter: number.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4071) · [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-276)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e2f2e264928b8e15).

  <a id="reading-method-capi_e2f2e264928b8e15"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="family-decimal32"></a>
### Формат decimal32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре adapter. |

- [`number.decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5751)

  Утилиты (двоичные argument или результат, экстракторы и т. д.)

  **Форма вызова [`decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5751):**

  ```lm2
  number.decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

  Источник: [decSingle.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-56) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decSingle.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-57) · [LMX adapter: number.lm2:5736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cf976dca26a472ef).

  <a id="reading-method-capi_cf976dca26a472ef"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5721)

  **Форма вызова [`decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5721):**

  ```lm2
  number.decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

  Источник: [decSingle.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-58) · [LMX adapter: number.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5708) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bcdf1cfccd7c656).

  <a id="reading-method-capi_2bcdf1cfccd7c656"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5731)

  **Форма вызова [`decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5731):**

  ```lm2
  number.decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

  Источник: [decSingle.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-59) · [LMX adapter: number.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5708) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_602b65b8b50cf3a9).

  <a id="reading-method-capi_602b65b8b50cf3a9"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5688)

  **Форма вызова [`decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5688):**

  ```lm2
  number.decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

  Источник: [decSingle.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-60) · [LMX adapter: number.lm2:5678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5678) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ad0fd95341f5dd91).

  <a id="reading-method-capi_ad0fd95341f5dd91"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5765)

  **Форма вызова [`decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5765):**

  ```lm2
  number.decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1018)

  Источник: [decSingle.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-61) · [LMX adapter: number.lm2:5756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5756) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_03a60060eb3b26b2).

  <a id="reading-method-capi_03a60060eb3b26b2"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4066)

  **Форма вызова [`decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4066):**

  ```lm2
  number.decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

  Источник: [decSingle.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-62) · [LMX adapter: number.lm2:4058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4058) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f93ff981eb41c900).

  <a id="reading-method-capi_f93ff981eb41c900"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6223)

  **Форма вызова [`decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6223):**

  ```lm2
  number.decimal\decnumber\decSingleGetExponent(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

  Источник: [decSingle.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-63) · [LMX adapter: number.lm2:6218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6218) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8520f675cf5f8b55).

  <a id="reading-method-capi_8520f675cf5f8b55"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5703)

  **Форма вызова [`decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5703):**

  ```lm2
  number.decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

  Источник: [decSingle.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-64) · [LMX adapter: number.lm2:5693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5693) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bc20bf1a11dcc32e).

  <a id="reading-method-capi_bc20bf1a11dcc32e"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5779)

  **Форма вызова [`decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5779):**

  ```lm2
  number.decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

  Источник: [decSingle.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-65) · [LMX adapter: number.lm2:5770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5770) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_19b6ab2c1f7a875d).

  <a id="reading-method-capi_19b6ab2c1f7a875d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L3997)

  **Форма вызова [`decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L3997):**

  ```lm2
  number.decimal\decnumber\decSingleShow(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

  Источник: [decSingle.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-66) · [LMX adapter: number.lm2:3991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3991) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0eb08595f8565dbe).

  <a id="reading-method-capi_0eb08595f8565dbe"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4043)

  **Форма вызова [`decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4043):**

  ```lm2
  number.decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

  Источник: [decSingle.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-67) · [LMX adapter: number.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4032) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0113dadab6370ce3).

  <a id="reading-method-capi_0113dadab6370ce3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4009)

  **Форма вызова [`decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4009):**

  ```lm2
  number.decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

  Источник: [decSingle.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-68) · [LMX adapter: number.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4002) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9559c02dfa211e84).

  <a id="reading-method-capi_9559c02dfa211e84"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4053)

  **Форма вызова [`decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4053):**

  ```lm2
  number.decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

  Источник: [decSingle.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-69) · [LMX adapter: number.lm2:4032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4032) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_079be26c5df97cb1).

  <a id="reading-method-capi_079be26c5df97cb1"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4015)

  **Форма вызова [`decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4015):**

  ```lm2
  number.decimal\decnumber\decSingleToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

  Источник: [decSingle.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-70) · [LMX adapter: number.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4002) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2263f3ddd7255a59).

  <a id="reading-method-capi_2263f3ddd7255a59"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4027)

  **Форма вызова [`decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4027):**

  ```lm2
  number.decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1714)

  Источник: [decSingle.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-71) · [LMX adapter: number.lm2:4020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4020) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a112334e94791ebc).

  <a id="reading-method-capi_a112334e94791ebc"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5857)

  Преобразования decNumber

  **Форма вызова [`decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5857):**

  ```lm2
  number.decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal32.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-74)

  Источник: [decimal32.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-72) · [LMX adapter: number.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5846) · [decimal32.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-73) · [LMX adapter: number.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5846)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0efa4c72367f9cdb).

  <a id="reading-method-capi_0efa4c72367f9cdb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5841)

  Преобразования string

  **Форма вызова [`decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5841):**

  ```lm2
  number.decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal32.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-378)

  Источник: [decimal32.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-67) · [LMX adapter: number.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5829) · [decimal32.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-68) · [LMX adapter: number.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5829)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d5a7e94343a976f3).

  <a id="reading-method-capi_d5a7e94343a976f3"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4108)

  **Форма вызова [`decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4108):**

  ```lm2
  number.decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-240)

  Источник: [decimal32.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-70) · [LMX adapter: number.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4101) · [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1a14a53fe85953cb).

  <a id="reading-method-capi_1a14a53fe85953cb"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4126)

  **Форма вызова [`decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4126):**

  ```lm2
  number.decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_8efa091a8ee2e453"></a>
  **Пример на LMX · `decimal32ToNumber`**

  Сохраним адрес, возвращённый `decimal32ToNumber`, и проверим его перед обращением к данным.

  ```lm2
  address :@number.decimal\decnumber\decNumber number.decimal\decnumber\decimal32ToNumber(inputDecimal321 inputDecNumber2)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal32.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-179)

  Источник: [decimal32.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-75) · [LMX adapter: number.lm2:4119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4119) · [decimal32.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8efa091a8ee2e453).

  <a id="reading-method-capi_8efa091a8ee2e453"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`number.decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4114)

  **Форма вызова [`decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4114):**

  ```lm2
  number.decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-247)

  Источник: [decimal32.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-69) · [LMX adapter: number.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4101) · [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c2831c7d932e9b11).

  <a id="reading-method-capi_c2831c7d932e9b11"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
