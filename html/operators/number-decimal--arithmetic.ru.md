# Арифметика

Арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Арифметика использует выбранную точность и режим округления. Обычное деление, целочисленное деление и остаток имеют разные результаты; FMA объединяет умножение и сложение с одним итоговым округлением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L3359) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L6363) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-arithmetic"></a>
## Арифметика


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L4604)

  Вычислительный (результат — decDouble)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L82) · [decDouble.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_884790423f84e797).

- [`number\decimal\decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L4412)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_36a4f31cea9c97bd).

- [`number\decimal\decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L4445)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0f4ddd7d78ce7947).

- [`number\decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L4453)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5db588c0dbc6f3d9).

- [`number\decimal\decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L4396)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_12b474623e05e9f9).

- [`number\decimal\decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L4611)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_89b6ac35ada267f0).

- [`number\decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L4493)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6a4ee95e031186d8).

- [`number\decimal\decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L4646)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoublePlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_738b98cc0c1c4be7).

- [`number\decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L4525)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_378253727df59869).

- [`number\decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L4533)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e086ad74fbd2ba29).

- [`number\decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L4565)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f2a555bf957fcad1).

- [`number\decimal\decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L5928)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decDoubleZero(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decDouble.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c75196c69b78055a).

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `c`, `result`, `q`, `r` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L4829)

  operator и элементарные function

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L109) · [decNumber.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e79e3cdf0f5aa609).

- [`number\decimal\decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L4966)

  Это просто вызывает процедуру, общую с Subtract.

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L758) · [decNumber.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2e1fc3233e6498ba).

- [`number\decimal\decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5014)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0f48797d23663d75).

- [`number\decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5022)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_52429a8c0d43bf1f).

- [`number\decimal\decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L4814)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a640bd3db377046c).

- [`number\decimal\decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L4843)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6326a713faa602d5).

- [`number\decimal\decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5062)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3a8588dcde5585a0).

- [`number\decimal\decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L4900)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9f7849a6b5e5aafa).

- [`number\decimal\decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5102)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3a84f88b7919600b).

- [`number\decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5110)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e94fca15ee372726).

- [`number\decimal\decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5150)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_174a33509817b343).

- [`number\decimal\decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L5944)

  Memset не используется, поскольку в некоторых средах он работает намного медленнее.

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decNumberZero(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decNumber.c:3585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3585) · [decNumber.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_77e9bdf974669374).

- [`number\decimal\abs`](../../docs/core_catalog/bindings/number.lm2#L8892)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\abs(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_54c0703bc5f4dc8d).

- [`number\decimal\abs_uint`](../../docs/core_catalog/bindings/number.lm2#L6955)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\abs_uint(a := input_a; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d83777c31763d2b4).

- [`number\decimal\add`](../../docs/core_catalog/bindings/number.lm2#L7724)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\add(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d87a24f4dd762bd7).

- [`number\decimal\add_i32`](../../docs/core_catalog/bindings/number.lm2#L7567)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\add_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_68ad8e1a4e9c673c).

- [`number\decimal\add_i64`](../../docs/core_catalog/bindings/number.lm2#L7433)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\add_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff35a1f3c059c417).

- [`number\decimal\add_ssize`](../../docs/core_catalog/bindings/number.lm2#L8439)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\add_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5ab9787ad4aaa6f6).

- [`number\decimal\add_u32`](../../docs/core_catalog/bindings/number.lm2#L8803)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\add_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_934ac655faad512b).

- [`number\decimal\add_u64`](../../docs/core_catalog/bindings/number.lm2#L8842)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\add_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d6030886b3dd0a2d).

- [`number\decimal\add_uint`](../../docs/core_catalog/bindings/number.lm2#L8400)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\add_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_47dc88f2ac17b13d).

- [`number\decimal\addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L7164)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\addstatus_raise(ctx := input_ctx; flags := input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_05f50e34b898f9de).

- [`number\decimal\arith_sign`](../../docs/core_catalog/bindings/number.lm2#L6518)

  1, если десятичное число положительное, -1, если десятичное число отрицательное.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\arith_sign(dec := input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L389) · [mpdecimal.h.in:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2be2cd5f09d47060).

- [`number\decimal\div`](../../docs/core_catalog/bindings/number.lm2#L7649)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\div(q := input_q; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_60e1bbab199aaa2e).

- [`number\decimal\div_i32`](../../docs/core_catalog/bindings/number.lm2#L7575)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\div_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4087326395df3b88).

- [`number\decimal\div_i64`](../../docs/core_catalog/bindings/number.lm2#L7441)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\div_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_450753ba58feee93).

- [`number\decimal\div_ssize`](../../docs/core_catalog/bindings/number.lm2#L8447)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\div_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_34bd045475ff1594).

- [`number\decimal\div_u32`](../../docs/core_catalog/bindings/number.lm2#L8811)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\div_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b7f6baae61fd6c0d).

- [`number\decimal\div_u64`](../../docs/core_catalog/bindings/number.lm2#L8850)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\div_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b42ee3d1a7292eef).

- [`number\decimal\div_uint`](../../docs/core_catalog/bindings/number.lm2#L8408)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\div_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1ef91d7a09b0ec73).

- [`number\decimal\divint`](../../docs/core_catalog/bindings/number.lm2#L7657)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\divint(q := input_q; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bb54c979b38dde56).

- [`number\decimal\divmod`](../../docs/core_catalog/bindings/number.lm2#L9542)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\divmod(q := input_q; r := input_r; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d7be5b6faaabec8e).

- [`number\decimal\fma`](../../docs/core_catalog/bindings/number.lm2#L7875)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\fma(result := input_result; a := input_a; b := input_b; c := input_c; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_01bc734b808fcb23).

- [`number\decimal\invert`](../../docs/core_catalog/bindings/number.lm2#L8948)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\invert(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ac06d3393d94ae30).

- [`number\decimal\mul`](../../docs/core_catalog/bindings/number.lm2#L7780)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\mul(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_658171793694bd94).

- [`number\decimal\mul_i32`](../../docs/core_catalog/bindings/number.lm2#L7583)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\mul_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7d4fbb46411386b2).

- [`number\decimal\mul_i64`](../../docs/core_catalog/bindings/number.lm2#L7449)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\mul_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6dfc76af2e264aa9).

- [`number\decimal\mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8455)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\mul_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7163c5353185566f).

- [`number\decimal\mul_u32`](../../docs/core_catalog/bindings/number.lm2#L8819)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\mul_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1b7c6b1492f30dbf).

- [`number\decimal\mul_u64`](../../docs/core_catalog/bindings/number.lm2#L8858)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\mul_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_93dce99ed77f0eba).

- [`number\decimal\mul_uint`](../../docs/core_catalog/bindings/number.lm2#L8416)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\mul_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8fddc64a4c26fa30).

- [`number\decimal\plus`](../../docs/core_catalog/bindings/number.lm2#L9004)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\plus(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3cf0f91b99ff1b71).

- [`number\decimal\qabs`](../../docs/core_catalog/bindings/number.lm2#L8240)

  Абсолютное значение А. Если a отрицательно, результат такой же, как и результат операции минус. В противном случае результат является результатом операции плюс.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qabs(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3285) · [mpdecimal.h.in:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b99290af41e6056e).

- [`number\decimal\qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L7032)

  То же, что и выше, но получает абсолютное значение, т. е. знак игнорируется.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qabs_uint(dec := input_dec; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1403) · [mpdecimal.h.in:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_71229a12ce10b866).

- [`number\decimal\qadd`](../../docs/core_catalog/bindings/number.lm2#L8047)

  Добавьте а и б.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qadd(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3491) · [mpdecimal.h.in:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b79dfc9443157755).

- [`number\decimal\qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L7475)

  Добавьте десятичную дробь и int32_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qadd_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3609) · [mpdecimal.h.in:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_606e3e1110cf4caa).

- [`number\decimal\qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L7522)

  Добавьте десятичную дробь и int64_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qadd_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3626) · [mpdecimal.h.in:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_883b11bcdea005c4).

- [`number\decimal\qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L8568)

  Добавьте десятичную дробь и mpd_ssize_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qadd_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3553) · [mpdecimal.h.in:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e0f96347066959b0).

- [`number\decimal\qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L8759)

  Добавьте десятичную дробь и uint32_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qadd_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3617) · [mpdecimal.h.in:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ddd8e28f7c76f34b).

- [`number\decimal\qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L8711)

  Добавьте десятичную дробь и uint64_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qadd_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3634) · [mpdecimal.h.in:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3ca6baf373ac8d93).

- [`number\decimal\qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L8663)

  Добавьте десятичную дробь и mpd_uint_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qadd_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3567) · [mpdecimal.h.in:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b0dfb4fa5a0cb834).

- [`number\decimal\qdiv`](../../docs/core_catalog/bindings/number.lm2#L7967)

  Разделить а на б.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdiv(q := input_q; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3875) · [mpdecimal.h.in:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_675e1a28f6926ab4).

- [`number\decimal\qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L7485)

  Разделите десятичную дробь на int32_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdiv_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4217) · [mpdecimal.h.in:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff9f4e346eb8a039).

- [`number\decimal\qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L7532)

  Разделите десятичную дробь на int64_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdiv_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4234) · [mpdecimal.h.in:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L528)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ca1392721b2366b2).

- [`number\decimal\qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L8578)

  Разделите десятичную дробь на mpd_ssize_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdiv_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4189) · [mpdecimal.h.in:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_016297d8bbf3779c).

- [`number\decimal\qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L8769)

  Разделите десятичную дробь на uint32_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdiv_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4225) · [mpdecimal.h.in:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_db968b725c18c373).

- [`number\decimal\qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L8721)

  Разделите десятичную дробь на uint64_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdiv_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4242) · [mpdecimal.h.in:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L529)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_efb3d7b071d5a085).

- [`number\decimal\qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L8673)

  Разделите десятичную дробь на mpd_uint_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdiv_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4203) · [mpdecimal.h.in:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e3cb76cb8e47cd87).

- [`number\decimal\qdivint`](../../docs/core_catalog/bindings/number.lm2#L7976)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdivint(q := input_q; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6bf299916a8ad17c).

- [`number\decimal\qdivmod`](../../docs/core_catalog/bindings/number.lm2#L9525)

  integer деление с остатком.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qdivmod(q := input_q; r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4092) · [mpdecimal.h.in:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_340202c4d1e70c89).

- [`number\decimal\qfma`](../../docs/core_catalog/bindings/number.lm2#L7911)

  Слитное умножение-сложение: (a * b) + c, с одним окончательным округлением.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qfma(result := input_result; a := input_a; b := input_b; c := input_c; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4633) · [mpdecimal.h.in:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ec520e2df1f1eab2).

- [`number\decimal\qmul`](../../docs/core_catalog/bindings/number.lm2#L8109)

  Умножьте а и б.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qmul(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:6133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6133) · [mpdecimal.h.in:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d863b5fe7cab85b2).

- [`number\decimal\qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L7494)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qmul_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_19d79e50d213d26b).

- [`number\decimal\qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L7542)

  Умножьте десятичную дробь на int64_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qmul_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:6213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6213) · [mpdecimal.h.in:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ac9baed4b96110e0).

- [`number\decimal\qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L8588)

  Умножьте десятичную дробь на mpd_ssize_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qmul_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6156) · [mpdecimal.h.in:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5e29d02cfcb3c6b0).

- [`number\decimal\qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L8778)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qmul_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6f919e037927ea8c).

- [`number\decimal\qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L8731)

  Умножьте десятичную дробь на uint64_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qmul_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6227) · [mpdecimal.h.in:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_49006c534c2dcd4a).

- [`number\decimal\qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L8683)

  Умножьте десятичную дробь на mpd_uint_t.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qmul_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6170) · [mpdecimal.h.in:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_75a1678993e9aeb6).

- [`number\decimal\qplus`](../../docs/core_catalog/bindings/number.lm2#L8345)

  Как operator плюс.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qplus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:6263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6263) · [mpdecimal.h.in:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6466e823e524dba1).

- [`number\decimal\qrem`](../../docs/core_catalog/bindings/number.lm2#L7992)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qrem(r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1673691791886939).

- [`number\decimal\qrem_near`](../../docs/core_catalog/bindings/number.lm2#L8001)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qrem_near(r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_df72f2e9d547c6ed).

- [`number\decimal\qsub`](../../docs/core_catalog/bindings/number.lm2#L8180)

  Вычтите б из а.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qsub(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3522) · [mpdecimal.h.in:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5fc2e21609a0d300).

- [`number\decimal\qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L7504)

  Вычтите int32_t из десятичной дроби.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qsub_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3671) · [mpdecimal.h.in:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_424ad2423d51f09d).

- [`number\decimal\qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L7552)

  Вычтите int64_t из десятичной дроби.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qsub_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3688) · [mpdecimal.h.in:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bf4435d33ecb474c).

- [`number\decimal\qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8598)

  Вычтите mpd_ssize_t из десятичной дроби.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qsub_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3581) · [mpdecimal.h.in:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0c89616659ab257a).

- [`number\decimal\qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L8788)

  Вычтите uint32_t из десятичной дроби.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qsub_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3679) · [mpdecimal.h.in:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_373a884711400340).

- [`number\decimal\qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L8741)

  Вычтите uint64_t из десятичной дроби.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qsub_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3696) · [mpdecimal.h.in:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4dc04436fb9438c7).

- [`number\decimal\qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L8693)

  Вычтите mpd_uint_t из десятичной дроби.

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\qsub_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3595) · [mpdecimal.h.in:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1b5f3e8fdb2876bb).

- [`number\decimal\rem`](../../docs/core_catalog/bindings/number.lm2#L7671)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\rem(r := input_r; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_930566aece8b5697).

- [`number\decimal\rem_near`](../../docs/core_catalog/bindings/number.lm2#L7679)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\rem_near(r := input_r; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e3dfa222a01b0454).

- [`number\decimal\sub`](../../docs/core_catalog/bindings/number.lm2#L7836)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\sub(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_17e994e2adea7842).

- [`number\decimal\sub_i32`](../../docs/core_catalog/bindings/number.lm2#L7591)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\sub_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L608)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6c7b4439dea41840).

- [`number\decimal\sub_i64`](../../docs/core_catalog/bindings/number.lm2#L7457)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\sub_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_cf648ea1e37d78bf).

- [`number\decimal\sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L8463)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\sub_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_48eeae7501a0b7f7).

- [`number\decimal\sub_u32`](../../docs/core_catalog/bindings/number.lm2#L8827)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\sub_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L610)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f208c54809865e57).

- [`number\decimal\sub_u64`](../../docs/core_catalog/bindings/number.lm2#L8866)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\sub_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L654)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_11a7b35a18b2263b).

- [`number\decimal\sub_uint`](../../docs/core_catalog/bindings/number.lm2#L8424)

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\sub_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.h.in:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7aedc756f877e822).

- [`number\decimal\uint_zero`](../../docs/core_catalog/bindings/number.lm2#L9554)

  Заполните пункт назначения нулями

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\uint_zero(dest := input_dest; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L450) · [mpdecimal.h.in:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d88161a96035c632).

- [`number\decimal\zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L9880)

  установить коэффициент равным нулю или всем девяткам

  **Форма вызова:**

  ```lm2
  number\decimal\mpdecimal\zerocoeff(result := input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mpdecimal.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L774) · [mpdecimal.h.in:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_535f4954735a01ca).

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5533)

  Вычислительный (результат — decQuad)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L104) · [decQuad.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5262ae8b8c671a1c).

- [`number\decimal\decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5295)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_379eb11a7e629a62).

- [`number\decimal\decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5328)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_16bd22f7721edda2).

- [`number\decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5336)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_dd0e1c78b59106cb).

- [`number\decimal\decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L5518)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c15c8f260089248b).

- [`number\decimal\decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5540)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a57cd15b133a59f5).

- [`number\decimal\decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5376)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ff474e1d2976eccc).

- [`number\decimal\decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5575)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_11128a84c094657f).

- [`number\decimal\decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5408)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_41aed78c9356a4bf).

- [`number\decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5416)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_38902307f5ef3adf).

- [`number\decimal\decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L5448)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8ce9940bce1ae040).

- [`number\decimal\decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L5954)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decQuadZero(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decQuad.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_eff61ca56b0e4818).

<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — Изменяемое число `decSingle`, в которое `decSingleZero` записывает ноль.

- [`number\decimal\decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L5964)

  **Форма вызова:**

  ```lm2
  number\decimal\decnumber\decSingleZero(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decSingle.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_db5a651b988da88e).

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
