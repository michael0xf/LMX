# Преобразование и форматирование

Преобразование и форматирование — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Выберите исходное и целевое представления: текст, целое число, упакованный десятичный формат или значение с управляемой точностью. Размер выходного буфера и контекст округления относятся к выбранному преобразованию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L3359) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L6363) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-context"></a>
### Контекст и состояние

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Контекст для чтения/изменения режима округления и состояния. |
| `arg2` | Новое округление, флаги состояния либо их текстовое имя согласно `Set*`. |

- [`number\decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L5909)

  **Форма вызова [`decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L5909):**

  ```lm2
  number\decimal\decnumber\decContextGetRounding(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L239) · [decContext.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d5e2cb9251bf7022).

- [`number\decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L5918)

  **Форма вызова [`decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L5918):**

  ```lm2
  number\decimal\decnumber\decContextGetStatus(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L240) · [decContext.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_674e4e21cf941e37).

- [`number\decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4212)

  **Форма вызова [`decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4212):**

  ```lm2
  number\decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L243) · [decContext.c:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6fe45db96b355dd1).

- [`number\decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4249)

  **Форма вызова [`decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4249):**

  ```lm2
  number\decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91c6a5d7ad010199).

- [`number\decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4224)

  **Форма вызова [`decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4224):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L245) · [decContext.c:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a5387950c4e0e44a).

- [`number\decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4230)

  **Форма вызова [`decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4230):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L246) · [decContext.c:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d2bb62770d6c37c6).

- [`number\decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4255)

  **Форма вызова [`decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4255):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1a94f002b7163f6e).

- [`number\decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L3377)

  **Форма вызова [`decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L3377):**

  ```lm2
  number\decimal\decnumber\decContextStatusToString(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L248) · [decContext.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.c#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c71bc50fc8d7dca2).

- [`number\decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L3700)

  **Форма вызова [`decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L3700):**

  ```lm2
  number\decimal\decnumber\decContextTestEndian(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decContext.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ccd6f7c45cce979e).

<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L3417)

  **Форма вызова [`decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L3417):**

  ```lm2
  number\decimal\decnumber\decDoubleClassString(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L129) · [decBasic.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_58a8fdece990688d).

- [`number\decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4315)

  Утилиты и конвертации, экстракторы и т.д.)

  **Форма вызова [`decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4315):**

  ```lm2
  number\decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L58) · [decDouble.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_524743201b16b06f).

- [`number\decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4298)

  **Форма вызова [`decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4298):**

  ```lm2
  number\decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_36cf41fa25818e0f).

- [`number\decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4329)

  **Форма вызова [`decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4329):**

  ```lm2
  number\decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L61) · [decCommon.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_af51c4a249ca3684).

- [`number\decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4336)

  **Форма вызова [`decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4336):**

  ```lm2
  number\decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L62) · [decCommon.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_26f5079771c4c267).

- [`number\decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4350)

  **Форма вызова [`decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4350):**

  ```lm2
  number\decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L63) · [decCommon.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d435912bf867284d).

- [`number\decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4731)

  **Форма вызова [`decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4731):**

  ```lm2
  number\decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5119b9490698e524).

- [`number\decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4705)

  **Форма вызова [`decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4705):**

  ```lm2
  number\decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L65) · [decCommon.c:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3616e30f80687432).

- [`number\decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3809)

  **Форма вызова [`decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3809):**

  ```lm2
  number\decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L66) · [decCommon.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8cc4a09f027a89d9).

- [`number\decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3398)

  **Форма вызова [`decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3398):**

  ```lm2
  number\decimal\decnumber\decDoubleGetExponent(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L67) · [decCommon.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4e3e66e0357ed90f).

- [`number\decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4719)

  **Форма вызова [`decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4719):**

  ```lm2
  number\decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L68) · [decCommon.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_021b94c1761dfde4).

- [`number\decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4745)

  **Форма вызова [`decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4745):**

  ```lm2
  number\decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L69) · [decCommon.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e40b02f1737c3cf6).

- [`number\decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3723)

  **Форма вызова [`decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3723):**

  ```lm2
  number\decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L70) · [decCommon.c:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_109c66eb999af4c4).

- [`number\decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3790)

  **Форма вызова [`decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3790):**

  ```lm2
  number\decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L71) · [decCommon.c:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_290e0a6c1e585755).

- [`number\decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3821)

  **Форма вызова [`decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3821):**

  ```lm2
  number\decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L72) · [decCommon.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6a82adc9ec62aa01).

- [`number\decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3737)

  **Форма вызова [`decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3737):**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2fb30dd9fa691868).

- [`number\decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3744)

  **Форма вызова [`decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3744):**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cde5c427736c1c1b).

- [`number\decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4660)

  **Форма вызова [`decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4660):**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cfc16077f99843a7).

- [`number\decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4589)

  **Форма вызова [`decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4589):**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_233eabadce4a6f8e).

- [`number\decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3797)

  **Форма вызова [`decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3797):**

  ```lm2
  number\decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L75) · [decCommon.c:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_61af29be22baee9a).

- [`number\decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3827)

  **Форма вызова [`decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3827):**

  ```lm2
  number\decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L76) · [decCommon.c:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4e935c1108fb259f).

- [`number\decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3757)

  **Форма вызова [`decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3757):**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b4240de2602d6544).

- [`number\decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3764)

  **Форма вызова [`decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3764):**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c92702c116dc820c).

- [`number\decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3776)

  **Форма вызова [`decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3776):**

  ```lm2
  number\decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L79) · [decCommon.c:1703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91b2d0614845c9f9).

- [`number\decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5837)

  Преобразования decNumber

  **Форма вызова [`decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5837):**

  ```lm2
  number\decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal64.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L74) · [decimal64.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4aafd1953b532f3b).

- [`number\decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5822)

  Преобразования string

  **Форма вызова [`decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L5822):**

  ```lm2
  number\decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L69) · [decimal64.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9dbe4699655c028c).

- [`number\decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4166)

  **Форма вызова [`decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4166):**

  ```lm2
  number\decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bcceacd8f4e689f9).

- [`number\decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4154)

  **Форма вызова [`decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4154):**

  ```lm2
  number\decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal64.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L77) · [decimal64.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.c#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2a15a16da9f5038a).

- [`number\decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4172)

  **Форма вызова [`decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4172):**

  ```lm2
  number\decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal64.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f18520962ce3fbbc).

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |
| `result`, `a`, `dec` | В mpdecimal `result` получает преобразованное число; `a`/`dec` задают исходное число. |
| `s`, `src`, `srcdata`, `srclen`, `srcsign`, `rdata`, `rlen`, `dest`, `fmt`, `base` | Строка или массив цифр, их длина/знак, выходной буфер и формат/основание преобразования. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3367)

  **Форма вызова [`decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3367):**

  ```lm2
  number\decimal\decnumber\decNumberClassToString(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L152) · [decNumber.c:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bd038f274daf88e).

- [`number\decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4758)

  Конверсии

  **Форма вызова [`decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4758):**

  ```lm2
  number\decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L98) · [decNumber.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a11de71ff6110661).

- [`number\decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4772)

  **Форма вызова [`decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4772):**

  ```lm2
  number\decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L101) · [decNumber.c:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cd925b4b9fb536c1).

- [`number\decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5184)

  **Форма вызова [`decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5184):**

  ```lm2
  number\decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_085f6cd256db992e).

- [`number\decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3887)

  **Форма вызова [`decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L3887):**

  ```lm2
  number\decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_59ebd4d203e4d590).

- [`number\decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L5172)

  **Форма вызова [`decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L5172):**

  ```lm2
  number\decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7618bd67b05fd75a).

- [`number\decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3899)

  **Форма вызова [`decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3899):**

  ```lm2
  number\decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_808fa7a4ed45747b).

- [`number\decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3852)

  **Форма вызова [`decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L3852):**

  ```lm2
  number\decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_950d09c9247538d6).

- [`number\decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4921)

  **Форма вызова [`decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4921):**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L146) · [decNumber.c:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7b2f0ce86c8ecfa2).

- [`number\decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4928)

  **Форма вызова [`decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4928):**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7baff53195532044).

- [`number\decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3905)

  **Форма вызова [`decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3905):**

  ```lm2
  number\decimal\decnumber\decNumberToString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e6d2118bf042bb2e).

- [`number\decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3875)

  **Форма вызова [`decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3875):**

  ```lm2
  number\decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b25980f4583e47c0).

- [`number\decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5866)

  Конверсии

  **Форма вызова [`decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5866):**

  ```lm2
  number\decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decPacked.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L46) · [decPacked.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_695c0b8d0368871a).

- [`number\decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L4188)

  **Форма вызова [`decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L4188):**

  ```lm2
  number\decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decPacked.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f60686a060749105).

- [`number\decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3712)

  Частная универсальная (служебная) процедура

  **Форма вызова [`decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3712):**

  ```lm2
  number\decimal\decnumber\decShowNum(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumberLocal.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L352) · [decNumberLocal.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_39c38906bbbe35dd).

- [`number\decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L6436)

  **Форма вызова [`mpd_as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L6436):**

  ```lm2
  number\decimal\mpdecimal\as_uint128_triple(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a40066e5124980e8).

- [`number\decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L6703)

  размер коэффициента, необходимый для хранения 'digits'

  **Форма вызова [`mpd_digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L6703):**

  ```lm2
  number\decimal\mpdecimal\digits_to_size(input_digits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L245) · [mpdecimal.h.in:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L687)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d2ebf9001f6855f8).

- [`number\decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L9620)

  **Форма вызова [`mpd_export_u16`](../../docs/core_catalog/bindings/number.lm2#L9620):**

  ```lm2
  number\decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13ce664c69c3655c).

- [`number\decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L9659)

  **Форма вызова [`mpd_export_u32`](../../docs/core_catalog/bindings/number.lm2#L9659):**

  ```lm2
  number\decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6a144a1d01f65d62).

- [`number\decimal\format`](../../docs/core_catalog/bindings/number.lm2#L6814)

  Сигнальные оболочки для тихих function в mpdecimal.c.

  **Форма вызова [`mpd_format`](../../docs/core_catalog/bindings/number.lm2#L6814):**

  ```lm2
  number\decimal\mpdecimal\format(input_dec input_fmt input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpsignal.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L34) · [mpdecimal.h.in:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7b783662234827b7).

- [`number\decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L7092)

  вывод в файл

  **Форма вызова [`mpd_fprint`](../../docs/core_catalog/bindings/number.lm2#L7092):**

  ```lm2
  number\decimal\mpdecimal\fprint(input_file input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1581) · [mpdecimal.h.in:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d38f4f547251826e).

- [`number\decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L9084)

  **Форма вызова [`mpd_from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L9084):**

  ```lm2
  number\decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1bbb20a34c40ade4).

- [`number\decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L6921)

  **Форма вызова [`mpd_get_i32`](../../docs/core_catalog/bindings/number.lm2#L6921):**

  ```lm2
  number\decimal\mpdecimal\get_i32(input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_435e1aecebe478d0).

- [`number\decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L6932)

  **Форма вызова [`mpd_get_i64`](../../docs/core_catalog/bindings/number.lm2#L6932):**

  ```lm2
  number\decimal\mpdecimal\get_i64(input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0afad6e2901594f6).

- [`number\decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L6944)

  преобразовать mpd в integer со знаком

  **Форма вызова [`mpd_get_ssize`](../../docs/core_catalog/bindings/number.lm2#L6944):**

  ```lm2
  number\decimal\mpdecimal\get_ssize(input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpsignal.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L241) · [mpdecimal.h.in:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5242fb07e1bc2329).

- [`number\decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L6972)

  **Форма вызова [`mpd_get_u32`](../../docs/core_catalog/bindings/number.lm2#L6972):**

  ```lm2
  number\decimal\mpdecimal\get_u32(input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L576)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5b6b75c11601fb0b).

- [`number\decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L6983)

  **Форма вызова [`mpd_get_u64`](../../docs/core_catalog/bindings/number.lm2#L6983):**

  ```lm2
  number\decimal\mpdecimal\get_u64(input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_712d27a88a56aeaa).

- [`number\decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L6961)

  **Форма вызова [`mpd_get_uint`](../../docs/core_catalog/bindings/number.lm2#L6961):**

  ```lm2
  number\decimal\mpdecimal\get_uint(input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_70c1fc322c4abf05).

- [`number\decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L6416)

  **Форма вызова [`mpd_getclamp`](../../docs/core_catalog/bindings/number.lm2#L6416):**

  ```lm2
  number\decimal\mpdecimal\getclamp(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13172771ffe6e2ab).

- [`number\decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L6421)

  **Форма вызова [`mpd_getcr`](../../docs/core_catalog/bindings/number.lm2#L6421):**

  ```lm2
  number\decimal\mpdecimal\getcr(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_145070c7718f46fe).

- [`number\decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L6383)

  **Форма вызова [`mpd_getemax`](../../docs/core_catalog/bindings/number.lm2#L6383):**

  ```lm2
  number\decimal\mpdecimal\getemax(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6fedd5139b965241).

- [`number\decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L6388)

  **Форма вызова [`mpd_getemin`](../../docs/core_catalog/bindings/number.lm2#L6388):**

  ```lm2
  number\decimal\mpdecimal\getemin(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4a1f18758f1a2cb7).

- [`number\decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L6393)

  **Форма вызова [`mpd_getprec`](../../docs/core_catalog/bindings/number.lm2#L6393):**

  ```lm2
  number\decimal\mpdecimal\getprec(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_08b7c7e3c17d284b).

- [`number\decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L6426)

  **Форма вызова [`mpd_getround`](../../docs/core_catalog/bindings/number.lm2#L6426):**

  ```lm2
  number\decimal\mpdecimal\getround(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7c729c39c08813ba).

- [`number\decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L6402)

  **Форма вызова [`mpd_getstatus`](../../docs/core_catalog/bindings/number.lm2#L6402):**

  ```lm2
  number\decimal\mpdecimal\getstatus(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff82cbb5d5755068).

- [`number\decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L6407)

  **Форма вызова [`mpd_gettraps`](../../docs/core_catalog/bindings/number.lm2#L6407):**

  ```lm2
  number\decimal\mpdecimal\gettraps(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_529227235a96e38d).

- [`number\decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L9126)

  **Форма вызова [`mpd_import_u16`](../../docs/core_catalog/bindings/number.lm2#L9126):**

  ```lm2
  number\decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_08e799d296751bd7).

- [`number\decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L9145)

  **Форма вызова [`mpd_import_u32`](../../docs/core_catalog/bindings/number.lm2#L9145):**

  ```lm2
  number\decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eccd2c01e9a87a8f).

- [`number\decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L9586)

  условия печати в buffer в виде списка

  **Форма вызова [`mpd_lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L9586):**

  ```lm2
  number\decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1501) · [mpdecimal.h.in:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e760e0d7a553359f).

- [`number\decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L9602)

  вывести сигналы в buffer в виде списка

  **Форма вызова [`mpd_lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L9602):**

  ```lm2
  number\decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1537) · [mpdecimal.h.in:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_36313788b7d65c73).

- [`number\decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7218)

  **Форма вызова [`mpd_parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7218):**

  ```lm2
  number\decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a808ad21e2c84351).

- [`number\decimal\print`](../../docs/core_catalog/bindings/number.lm2#L6658)

  **Форма вызова [`mpd_print`](../../docs/core_catalog/bindings/number.lm2#L6658):**

  ```lm2
  number\decimal\mpdecimal\print(input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8aadd68b829eada2).

- [`number\decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L9641)

  Преобразуйте integer mpd_t в integer множественной точности с основанием <= 2**16. . Наименьшее значащее слово результата — (*rdata)[0].

  **Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

  **Форма вызова [`mpd_qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L9641):**

  ```lm2
  number\decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:8506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8506) · [mpdecimal.h.in:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9647db99b3d1b28f).

- [`number\decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L9680)

  Преобразуйте integer mpd_t в integer множественной точности с основанием <= UINT32_MAX. Наименее значимое слово результата — (*rdata)[0].

  **Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

  **Форма вызова [`mpd_qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L9680):**

  ```lm2
  number\decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:8585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8585) · [mpdecimal.h.in:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0805eaa8914e5267).

- [`number\decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L6845)

  **Форма вызова [`mpd_qformat`](../../docs/core_catalog/bindings/number.lm2#L6845):**

  ```lm2
  number\decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9debdd19922f91b2).

- [`number\decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L6785)

  Возвращает строковое представление mpd_t, отформатированное в соответствии с 'spec'. Предполагается, что спецификация format действительна. Ошибки memory отображаются как обычно. Эта function работает тихо.

  **Форма вызова [`mpd_qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L6785):**

  ```lm2
  number\decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1250) · [mpdecimal.h.in:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_decd3c79bbfa1a25).

- [`number\decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L6996)

  спокойно получить int32_t из десятичной дроби

  **Форма вызова [`mpd_qget_i32`](../../docs/core_catalog/bindings/number.lm2#L6996):**

  ```lm2
  number\decimal\mpdecimal\qget_i32(input_dec input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1555) · [mpdecimal.h.in:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9e35051f12bc7545).

- [`number\decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7008)

  спокойно получить int64_t из десятичной дроби

  **Форма вызова [`mpd_qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7008):**

  ```lm2
  number\decimal\mpdecimal\qget_i64(input_dec input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1529) · [mpdecimal.h.in:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_41254ebc3e87e90a).

- [`number\decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7020)

  спокойно получить integer type C из mpd_t

  **Форма вызова [`mpd_qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7020):**

  ```lm2
  number\decimal\mpdecimal\qget_ssize(input_dec input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1410) · [mpdecimal.h.in:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_17241ea38e45538a).

- [`number\decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7051)

  спокойно получить uint32_t из десятичной дроби

  **Форма вызова [`mpd_qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7051):**

  ```lm2
  number\decimal\mpdecimal\qget_u32(input_dec input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1536) · [mpdecimal.h.in:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_dc79ed094fd93a9a).

- [`number\decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7063)

  спокойно получить uint64_t из десятичной дроби

  **Форма вызова [`mpd_qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7063):**

  ```lm2
  number\decimal\mpdecimal\qget_u64(input_dec input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1522) · [mpdecimal.h.in:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e1fc065c9085093b).

- [`number\decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7039)

  Устанавливает Invalid_operation для: - специальных чисел - отрицательных чисел (кроме отрицательного нуля) - нецелых чисел - переполнения

  **Форма вызова [`mpd_qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7039):**

  ```lm2
  number\decimal\mpdecimal\qget_uint(input_dec input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1390) · [mpdecimal.h.in:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d90f35955c7ddbdf).

- [`number\decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L9107)

  Преобразует integer множественной точности с основанием <= UINT16_MAX+1  в mpd_t. Наименее значимое слово источника — srcdata[0].

  **Форма вызова [`mpd_qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L9107):**

  ```lm2
  number\decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:8679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8679) · [mpdecimal.h.in:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_28e1cc46235459ac).

- [`number\decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L9168)

  Преобразует integer множественной точности с основанием <= UINT32_MAX в mpd_t. Наименее значимое слово источника — srcdata[0].

  **Форма вызова [`mpd_qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L9168):**

  ```lm2
  number\decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:8733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8733) · [mpdecimal.h.in:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2d674b5c4eb091cc).

- [`number\decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8361)

  **Форма вызова [`mpd_qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8361):**

  ```lm2
  number\decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6ac06cb7ec3cc9c9).

- [`number\decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8369)

  **Форма вызова [`mpd_qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8369):**

  ```lm2
  number\decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8956a9c8b7048a50).

- [`number\decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7234)

  спокойно установите десятичную дробь из int32_t

  **Форма вызова [`mpd_qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7234):**

  ```lm2
  number\decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1181) · [mpdecimal.h.in:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_30a11435d6e09686).

- [`number\decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7279)

  спокойно установите десятичную дробь из int64_t

  **Форма вызова [`mpd_qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7279):**

  ```lm2
  number\decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1260) · [mpdecimal.h.in:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e90730f1fcd7cc7e).

- [`number\decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7322)

  спокойно установите десятичную дробь из int64_t, используйте maxcontext для преобразования

  **Форма вызова [`mpd_qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7322):**

  ```lm2
  number\decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1272) · [mpdecimal.h.in:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c79286b082b0cf21).

- [`number\decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9198)

  спокойно присвойте integer type C mpd_t

  **Форма вызова [`mpd_qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9198):**

  ```lm2
  number\decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1163) · [mpdecimal.h.in:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a477bc711ace37b5).

- [`number\decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L7338)

  присвоение из string

  **Форма вызова [`mpd_qset_string`](../../docs/core_catalog/bindings/number.lm2#L7338):**

  ```lm2
  number\decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L196) · [mpdecimal.h.in:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b790c46b3c00b5e5).

- [`number\decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7365)

  преобразовать string символов в десятичную дробь, использовать maxcontext для преобразования

  **Форма вызова [`mpd_qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7365):**

  ```lm2
  number\decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L328) · [mpdecimal.h.in:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c6a984297435eba).

- [`number\decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L9349)

  спокойно установите десятичную дробь из uint32_t

  **Форма вызова [`mpd_qset_u32`](../../docs/core_catalog/bindings/number.lm2#L9349):**

  ```lm2
  number\decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1189) · [mpdecimal.h.in:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ac12e26543937568).

- [`number\decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L9408)

  спокойно установите десятичную дробь из uint64_t

  **Форма вызова [`mpd_qset_u64`](../../docs/core_catalog/bindings/number.lm2#L9408):**

  ```lm2
  number\decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1293) · [mpdecimal.h.in:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_beabe232dc00a5ce).

- [`number\decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L9451)

  спокойно установите десятичную дробь из uint64_t, используйте maxcontext для преобразования

  **Форма вызова [`mpd_qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L9451):**

  ```lm2
  number\decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1305) · [mpdecimal.h.in:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L410)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b38e775e5300a3e0).

- [`number\decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L9302)

  спокойно установите десятичную дробь из mpd_uint_t

  **Форма вызова [`mpd_qset_uint`](../../docs/core_catalog/bindings/number.lm2#L9302):**

  ```lm2
  number\decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1172) · [mpdecimal.h.in:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9e47ba39072b00e2).

- [`number\decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7187)

  **Форма вызова [`mpd_qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7187):**

  ```lm2
  number\decimal\mpdecimal\qsetclamp(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7bc1d0ca456c40b5).

- [`number\decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7193)

  **Форма вызова [`mpd_qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7193):**

  ```lm2
  number\decimal\mpdecimal\qsetcr(input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b3defecdc90d59ac).

- [`number\decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7104)

  **Форма вызова [`mpd_qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7104):**

  ```lm2
  number\decimal\mpdecimal\qsetemax(input_ctx input_emax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_badf01ca7f5be8f3).

- [`number\decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7115)

  **Форма вызова [`mpd_qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7115):**

  ```lm2
  number\decimal\mpdecimal\qsetemin(input_ctx input_emin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0dfc82c6c596b814).

- [`number\decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7126)

  **Форма вызова [`mpd_qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7126):**

  ```lm2
  number\decimal\mpdecimal\qsetprec(input_ctx input_prec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5629f1f936262237).

- [`number\decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L7204)

  **Форма вызова [`mpd_qsetround`](../../docs/core_catalog/bindings/number.lm2#L7204):**

  ```lm2
  number\decimal\mpdecimal\qsetround(input_ctx input_newround)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_efb307872f0d6af7).

- [`number\decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7148)

  **Форма вызова [`mpd_qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7148):**

  ```lm2
  number\decimal\mpdecimal\qsetstatus(input_ctx input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_00050a387be62d53).

- [`number\decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7154)

  **Форма вызова [`mpd_qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7154):**

  ```lm2
  number\decimal\mpdecimal\qsettraps(input_ctx input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_33ac85a9f1945ec6).

- [`number\decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7243)

  спокойно установите статическую десятичную дробь из int32_t

  **Форма вызова [`mpd_qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7243):**

  ```lm2
  number\decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1129) · [mpdecimal.h.in:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e163903178c6d215).

- [`number\decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7288)

  спокойно установите статическую десятичную дробь из int64_t

  **Форма вызова [`mpd_qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7288):**

  ```lm2
  number\decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1146) · [mpdecimal.h.in:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13254895d9bdcdab).

- [`number\decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9207)

  спокойно присвойте integer type C mpd_t со статическим коэффициентом

  **Форма вызова [`mpd_qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9207):**

  ```lm2
  number\decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1095) · [mpdecimal.h.in:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0cebec6b55f2d282).

- [`number\decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L9358)

  спокойно установите статическую десятичную дробь из uint32_t

  **Форма вызова [`mpd_qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L9358):**

  ```lm2
  number\decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1137) · [mpdecimal.h.in:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_811b08b4f675a6e2).

- [`number\decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L9417)

  спокойно установите статическую десятичную дробь из uint64_t

  **Форма вызова [`mpd_qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L9417):**

  ```lm2
  number\decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1154) · [mpdecimal.h.in:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e942bb9198ed978d).

- [`number\decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L9311)

  спокойно установите статическую десятичную дробь из mpd_uint_t

  **Форма вызова [`mpd_qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L9311):**

  ```lm2
  number\decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1120) · [mpdecimal.h.in:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f37720e9e6a0f6bf).

- [`number\decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9018)

  **Форма вызова [`mpd_round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9018):**

  ```lm2
  number\decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_86352a1681e974ab).

- [`number\decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9025)

  **Форма вызова [`mpd_round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9025):**

  ```lm2
  number\decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b9c598e307f2610e).

- [`number\decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L9808)

  Установить данные в константу

  **Форма вызова [`mpd_set_const_data`](../../docs/core_catalog/bindings/number.lm2#L9808):**

  ```lm2
  number\decimal\mpdecimal\set_const_data(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L715) · [mpdecimal.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7cdd6d59b4a78de9).

- [`number\decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L9814)

  Установить динамический

  **Форма вызова [`mpd_set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L9814):**

  ```lm2
  number\decimal\mpdecimal\set_dynamic(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L678) · [mpdecimal.h.in:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_696c1de3b48d09ac).

- [`number\decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L9820)

  Установите динамические данные

  **Форма вызова [`mpd_set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L9820):**

  ```lm2
  number\decimal\mpdecimal\set_dynamic_data(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L692) · [mpdecimal.h.in:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7fa2e124afca33ec).

- [`number\decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L9463)

  Установите flag, сохраняющие атрибуты memory.

  **Форма вызова [`mpd_set_flags`](../../docs/core_catalog/bindings/number.lm2#L9463):**

  ```lm2
  number\decimal\mpdecimal\set_flags(input_result input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L730) · [mpdecimal.h.in:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4a879a9d551a11b3).

- [`number\decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L7256)

  **Форма вызова [`mpd_set_i32`](../../docs/core_catalog/bindings/number.lm2#L7256):**

  ```lm2
  number\decimal\mpdecimal\set_i32(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_06e17d7748be1163).

- [`number\decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L7301)

  **Форма вызова [`mpd_set_i64`](../../docs/core_catalog/bindings/number.lm2#L7301):**

  ```lm2
  number\decimal\mpdecimal\set_i64(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eb87744862b1323b).

- [`number\decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L9826)

  Установить бесконечность

  **Форма вызова [`mpd_set_infinity`](../../docs/core_catalog/bindings/number.lm2#L9826):**

  ```lm2
  number\decimal\mpdecimal\set_infinity(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L640) · [mpdecimal.h.in:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c9572159f27bf97).

- [`number\decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L9832)

  Установить на отрицательный

  **Форма вызова [`mpd_set_negative`](../../docs/core_catalog/bindings/number.lm2#L9832):**

  ```lm2
  number\decimal\mpdecimal\set_negative(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L664) · [mpdecimal.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fb680819e2214c44).

- [`number\decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L9838)

  Настройтесь на позитив

  **Форма вызова [`mpd_set_positive`](../../docs/core_catalog/bindings/number.lm2#L9838):**

  ```lm2
  number\decimal\mpdecimal\set_positive(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L671) · [mpdecimal.h.in:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_62db07bba1f38cc0).

- [`number\decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L9844)

  Установить qNaN

  **Форма вызова [`mpd_set_qnan`](../../docs/core_catalog/bindings/number.lm2#L9844):**

  ```lm2
  number\decimal\mpdecimal\set_qnan(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L648) · [mpdecimal.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c2f97f04a02f75a1).

- [`number\decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L9850)

  Сделать данные общими

  **Форма вызова [`mpd_set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L9850):**

  ```lm2
  number\decimal\mpdecimal\set_shared_data(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L707) · [mpdecimal.h.in:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_845fb43957813535).

- [`number\decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L9474)

  Установить знак

  **Форма вызова [`mpd_set_sign`](../../docs/core_catalog/bindings/number.lm2#L9474):**

  ```lm2
  number\decimal\mpdecimal\set_sign(input_result input_sign)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L622) · [mpdecimal.h.in:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bcabcce5036cb73e).

- [`number\decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L9856)

  Установить sNaN

  **Форма вызова [`mpd_set_snan`](../../docs/core_catalog/bindings/number.lm2#L9856):**

  ```lm2
  number\decimal\mpdecimal\set_snan(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L656) · [mpdecimal.h.in:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6f0371a9040fc06d).

- [`number\decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L9221)

  установить mpd из integer со знаком

  **Форма вызова [`mpd_set_ssize`](../../docs/core_catalog/bindings/number.lm2#L9221):**

  ```lm2
  number\decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpsignal.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L187) · [mpdecimal.h.in:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a209d3fa84fe84a6).

- [`number\decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L9862)

  Статический

  **Форма вызова [`mpd_set_static`](../../docs/core_catalog/bindings/number.lm2#L9862):**

  ```lm2
  number\decimal\mpdecimal\set_static(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L685) · [mpdecimal.h.in:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L744)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fe43a77da9c31e6d).

- [`number\decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L9868)

  Установить статические данные

  **Форма вызова [`mpd_set_static_data`](../../docs/core_catalog/bindings/number.lm2#L9868):**

  ```lm2
  number\decimal\mpdecimal\set_static_data(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L699) · [mpdecimal.h.in:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_99cd67865d0c4ad2).

- [`number\decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L7351)

  **Форма вызова [`mpd_set_string`](../../docs/core_catalog/bindings/number.lm2#L7351):**

  ```lm2
  number\decimal\mpdecimal\set_string(input_result input_s input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eb39b3f1d3245c8c).

- [`number\decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L9371)

  **Форма вызова [`mpd_set_u32`](../../docs/core_catalog/bindings/number.lm2#L9371):**

  ```lm2
  number\decimal\mpdecimal\set_u32(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fa9d843549a2d233).

- [`number\decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L9430)

  **Форма вызова [`mpd_set_u64`](../../docs/core_catalog/bindings/number.lm2#L9430):**

  ```lm2
  number\decimal\mpdecimal\set_u64(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L570)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ed1508852758315e).

- [`number\decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L9325)

  установить mpd из unsigned integer

  **Форма вызова [`mpd_set_uint`](../../docs/core_catalog/bindings/number.lm2#L9325):**

  ```lm2
  number\decimal\mpdecimal\set_uint(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpsignal.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L214) · [mpdecimal.h.in:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c061783771108727).

- [`number\decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L9874)

  установить количество десятичных цифр в коэффициенте

  **Форма вызова [`mpd_setdigits`](../../docs/core_catalog/bindings/number.lm2#L9874):**

  ```lm2
  number\decimal\mpdecimal\setdigits(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L614) · [mpdecimal.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L733)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_20c51e6173227caf).

- [`number\decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L9392)

  установлен в NaN с flag ошибок

  **Форма вызова [`mpd_seterror`](../../docs/core_catalog/bindings/number.lm2#L9392):**

  ```lm2
  number\decimal\mpdecimal\seterror(input_result input_flags input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1084) · [mpdecimal.h.in:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d984798d3580c9d6).

- [`number\decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L6724)

  Установите гарантированное минимальное количество слов-коэффициентов. function можно использовать один раз при запуске программы. Установка MPD_MINALLOC значений, выходящих за пределы допустимого диапазона, является катастрофической ошибкой, поэтому в этом случае function завершается, а не полагается на то, что пользователь проверит return value.

  **Форма вызова [`mpd_setminalloc`](../../docs/core_catalog/bindings/number.lm2#L6724):**

  ```lm2
  number\decimal\mpdecimal\setminalloc(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [context.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L45) · [mpdecimal.h.in:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_449b5b3db138e472).

- [`number\decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L9488)

  установить специальное значение со знаком и type

  **Форма вызова [`mpd_setspecial`](../../docs/core_catalog/bindings/number.lm2#L9488):**

  ```lm2
  number\decimal\mpdecimal\setspecial(input_result input_sign input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1074) · [mpdecimal.h.in:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_73e9658e26b13252).

- [`number\decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L9569)

  условия печати в buffer, разделенные пробелами

  **Форма вызова [`mpd_snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L9569):**

  ```lm2
  number\decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1476) · [mpdecimal.h.in:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2f8fb6fa09f49f91).

- [`number\decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7263)

  **Форма вызова [`mpd_sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7263):**

  ```lm2
  number\decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_99e68c4ab8f4d054).

- [`number\decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7308)

  **Форма вызова [`mpd_sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7308):**

  ```lm2
  number\decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_43d6f20a463f848f).

- [`number\decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9229)

  установить статический mpd из integer со знаком

  **Форма вызова [`mpd_sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9229):**

  ```lm2
  number\decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpsignal.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L133) · [mpdecimal.h.in:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3d124cfe6ed39ab2).

- [`number\decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L9378)

  **Форма вызова [`mpd_sset_u32`](../../docs/core_catalog/bindings/number.lm2#L9378):**

  ```lm2
  number\decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_db361987e08c9cc8).

- [`number\decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L9437)

  **Форма вызова [`mpd_sset_u64`](../../docs/core_catalog/bindings/number.lm2#L9437):**

  ```lm2
  number\decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L670)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_03cd21ef3f5b8a7f).

- [`number\decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L9333)

  установить статический mpd из unsigned integer

  **Форма вызова [`mpd_sset_uint`](../../docs/core_catalog/bindings/number.lm2#L9333):**

  ```lm2
  number\decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpsignal.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L160) · [mpdecimal.h.in:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c380eb506f2570ac).

- [`number\decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L6902)

  **Форма вызова [`mpd_to_eng`](../../docs/core_catalog/bindings/number.lm2#L6902):**

  ```lm2
  number\decimal\mpdecimal\to_eng(input_dec input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_be3b64fd80f351ac).

- [`number\decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L9694)

  **Форма вызова [`mpd_to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L9694):**

  ```lm2
  number\decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_27bc65fbb08e2ac4).

- [`number\decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L6909)

  вывод в string

  **Форма вызова [`mpd_to_sci`](../../docs/core_catalog/bindings/number.lm2#L6909):**

  ```lm2
  number\decimal\mpdecimal\to_sci(input_dec input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L367) · [mpdecimal.h.in:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c66a0b2cee26d33b).

- [`number\decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L9701)

  **Форма вызова [`mpd_to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L9701):**

  ```lm2
  number\decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bb338f5ca9b58195).

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L3541)

  **Форма вызова [`decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L3541):**

  ```lm2
  number\decimal\decnumber\decQuadClassString(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L151) · [decBasic.c:1650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decBasic.c#L1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_922396eebd770d02).

- [`number\decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5234)

  Утилиты и конвертации, экстракторы и т.д.)

  **Форма вызова [`decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5234):**

  ```lm2
  number\decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L82) · [decQuad.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_72816b36f55f256d).

- [`number\decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5196)

  **Форма вызова [`decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5196):**

  ```lm2
  number\decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d384c570acc8ebe3).

- [`number\decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5210)

  **Форма вызова [`decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5210):**

  ```lm2
  number\decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L85) · [decCommon.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_dc732c1322a4da4c).

- [`number\decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5217)

  **Форма вызова [`decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5217):**

  ```lm2
  number\decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L86) · [decCommon.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_49daef7eacc123c6).

- [`number\decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5248)

  **Форма вызова [`decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5248):**

  ```lm2
  number\decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L87) · [decCommon.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_05207857cfaa479e).

- [`number\decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5615)

  **Форма вызова [`decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5615):**

  ```lm2
  number\decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a1c7d2bb66cd75c5).

- [`number\decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3990)

  **Форма вызова [`decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3990):**

  ```lm2
  number\decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L89) · [decCommon.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6832a3cedc6ae7c0).

- [`number\decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3522)

  **Форма вызова [`decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3522):**

  ```lm2
  number\decimal\decnumber\decQuadGetExponent(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L90) · [decCommon.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3d485108e85aacfe).

- [`number\decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5603)

  **Форма вызова [`decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5603):**

  ```lm2
  number\decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L91) · [decCommon.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e873aac6e620efdd).

- [`number\decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5629)

  **Форма вызова [`decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5629):**

  ```lm2
  number\decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L92) · [decCommon.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4d4ee9961f2b3304).

- [`number\decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3916)

  **Форма вызова [`decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L3916):**

  ```lm2
  number\decimal\decnumber\decQuadShow(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L93) · [decCommon.c:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_33473a4a5ecaf158).

- [`number\decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3971)

  **Форма вызова [`decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L3971):**

  ```lm2
  number\decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L94) · [decCommon.c:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d4aabec026564d22).

- [`number\decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L4002)

  **Форма вызова [`decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L4002):**

  ```lm2
  number\decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L95) · [decCommon.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_37dde2db560afc79).

- [`number\decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3930)

  **Форма вызова [`decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L3930):**

  ```lm2
  number\decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7b5dc7f8c8dc8a87).

- [`number\decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3937)

  **Форма вызова [`decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3937):**

  ```lm2
  number\decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ac8274b712698ae7).

- [`number\decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5589)

  **Форма вызова [`decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5589):**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bba5e66210bf5b1c).

- [`number\decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5472)

  **Форма вызова [`decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5472):**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7a3af058ae375a9d).

- [`number\decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3978)

  **Форма вызова [`decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L3978):**

  ```lm2
  number\decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L98) · [decCommon.c:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_575d78feb4daf59f).

- [`number\decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L4008)

  **Форма вызова [`decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L4008):**

  ```lm2
  number\decimal\decnumber\decQuadToString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L99) · [decCommon.c:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_418ecba25574ac32).

- [`number\decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3950)

  **Форма вызова [`decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3950):**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_82b8da62336bfa72).

- [`number\decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3957)

  **Форма вызова [`decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3957):**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b7a12e2de3a5afd1).

- [`number\decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5753)

  Преобразования decNumber

  **Форма вызова [`decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5753):**

  ```lm2
  number\decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal128.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L72) · [decimal128.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_95431fe9de508da7).

- [`number\decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5738)

  Преобразования string

  **Форма вызова [`decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5738):**

  ```lm2
  number\decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal128.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L67) · [decimal128.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c38a5d3b10539a7b).

- [`number\decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4106)

  **Форма вызова [`decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4106):**

  ```lm2
  number\decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal128.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b9586f949d78839a).

- [`number\decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4094)

  **Форма вызова [`decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4094):**

  ```lm2
  number\decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal128.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L75) · [decimal128.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.c#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91a0d1217b142049).

- [`number\decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4112)

  **Форма вызова [`decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4112):**

  ```lm2
  number\decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal128.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e2f2e264928b8e15).

<a id="family-decimal32"></a>
### Формат decimal32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5646)

  Утилиты (двоичные argument или результат, экстракторы и т. д.)

  **Форма вызова [`decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5646):**

  ```lm2
  number\decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L56) · [decSingle.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cf976dca26a472ef).

- [`number\decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5660)

  **Форма вызова [`decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5660):**

  ```lm2
  number\decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L58) · [decCommon.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bcdf1cfccd7c656).

- [`number\decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5667)

  **Форма вызова [`decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5667):**

  ```lm2
  number\decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L59) · [decCommon.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_602b65b8b50cf3a9).

- [`number\decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5681)

  **Форма вызова [`decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5681):**

  ```lm2
  number\decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L60) · [decCommon.c:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ad0fd95341f5dd91).

- [`number\decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5695)

  **Форма вызова [`decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5695):**

  ```lm2
  number\decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L61) · [decCommon.c:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_03a60060eb3b26b2).

- [`number\decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4064)

  **Форма вызова [`decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4064):**

  ```lm2
  number\decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L62) · [decCommon.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f93ff981eb41c900).

- [`number\decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3635)

  **Форма вызова [`decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L3635):**

  ```lm2
  number\decimal\decnumber\decSingleGetExponent(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L63) · [decCommon.c:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8520f675cf5f8b55).

- [`number\decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5709)

  **Форма вызова [`decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5709):**

  ```lm2
  number\decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L64) · [decCommon.c:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bc20bf1a11dcc32e).

- [`number\decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5723)

  **Форма вызова [`decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5723):**

  ```lm2
  number\decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L65) · [decCommon.c:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_19b6ab2c1f7a875d).

- [`number\decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L4019)

  **Форма вызова [`decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L4019):**

  ```lm2
  number\decimal\decnumber\decSingleShow(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L66) · [decCommon.c:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0eb08595f8565dbe).

- [`number\decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4045)

  **Форма вызова [`decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4045):**

  ```lm2
  number\decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L67) · [decCommon.c:1180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0113dadab6370ce3).

- [`number\decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4076)

  **Форма вызова [`decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4076):**

  ```lm2
  number\decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L68) · [decCommon.c:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9559c02dfa211e84).

- [`number\decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4052)

  **Форма вызова [`decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4052):**

  ```lm2
  number\decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L69) · [decCommon.c:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_079be26c5df97cb1).

- [`number\decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4082)

  **Форма вызова [`decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4082):**

  ```lm2
  number\decimal\decnumber\decSingleToString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L70) · [decCommon.c:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2263f3ddd7255a59).

- [`number\decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4031)

  **Форма вызова [`decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4031):**

  ```lm2
  number\decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L71) · [decCommon.c:1703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decCommon.c#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a112334e94791ebc).

- [`number\decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5795)

  Преобразования decNumber

  **Форма вызова [`decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5795):**

  ```lm2
  number\decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal32.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L72) · [decimal32.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0efa4c72367f9cdb).

- [`number\decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5780)

  Преобразования string

  **Форма вызова [`decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L5780):**

  ```lm2
  number\decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal32.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L67) · [decimal32.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d5a7e94343a976f3).

- [`number\decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4136)

  **Форма вызова [`decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4136):**

  ```lm2
  number\decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal32.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1a14a53fe85953cb).

- [`number\decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4124)

  **Форма вызова [`decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4124):**

  ```lm2
  number\decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal32.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L75) · [decimal32.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.c#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8efa091a8ee2e453).

- [`number\decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4142)

  **Форма вызова [`decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4142):**

  ```lm2
  number\decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decimal32.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c2831c7d932e9b11).

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
