# Арифметика

Арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Арифметика использует выбранную точность и режим округления. Обычное деление, целочисленное деление и остаток имеют разные результаты; FMA объединяет умножение и сложение с одним итоговым округлением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_decnumber.lm3) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-arithmetic"></a>
## Арифметика


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2733)
- [`number\decimal\decDoubleAdd`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2747)
- [`number\decimal\decDoubleDivide`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2937)
- [`number\decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2952)
- [`number\decimal\decDoubleFMA`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2967)
- [`number\decimal\decDoubleInvert`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3105)
- [`number\decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3375)
- [`number\decimal\decDoublePlus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3448)
- [`number\decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3503)
- [`number\decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3518)
- [`number\decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3632)
- [`number\decimal\decDoubleZero`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3825)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `c`, `result`, `q`, `r` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3837)
- [`number\decimal\decNumberAdd`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3851)
- [`number\decimal\decNumberDivide`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4019)
- [`number\decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4034)
- [`number\decimal\decNumberFMA`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4063)
- [`number\decimal\decNumberInvert`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4132)
- [`number\decimal\decNumberMultiply`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4288)
- [`number\decimal\decNumberPlus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4375)
- [`number\decimal\decNumberRemainder`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4433)
- [`number\decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4448)
- [`number\decimal\decNumberSubtract`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4565)
- [`number\decimal\decNumberZero`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4698)
- [`number\decimal\mpd_abs`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3051)
- [`number\decimal\mpd_abs_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3065)
- [`number\decimal\mpd_add`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3078)
- [`number\decimal\mpd_add_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3093)
- [`number\decimal\mpd_add_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3108)
- [`number\decimal\mpd_add_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3123)
- [`number\decimal\mpd_add_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3138)
- [`number\decimal\mpd_add_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3153)
- [`number\decimal\mpd_add_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3168)
- [`number\decimal\mpd_addstatus_raise`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3183)
- [`number\decimal\mpd_arith_sign`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3236)
- [`number\decimal\mpd_div`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3596)
- [`number\decimal\mpd_div_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3611)
- [`number\decimal\mpd_div_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3626)
- [`number\decimal\mpd_div_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3641)
- [`number\decimal\mpd_div_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3656)
- [`number\decimal\mpd_div_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3671)
- [`number\decimal\mpd_div_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3686)
- [`number\decimal\mpd_divint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3701)
- [`number\decimal\mpd_divmod`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3716)
- [`number\decimal\mpd_fma`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3841)
- [`number\decimal\mpd_invert`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4132)
- [`number\decimal\mpd_mul`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4681)
- [`number\decimal\mpd_mul_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4696)
- [`number\decimal\mpd_mul_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4711)
- [`number\decimal\mpd_mul_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4726)
- [`number\decimal\mpd_mul_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4741)
- [`number\decimal\mpd_mul_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4756)
- [`number\decimal\mpd_mul_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4771)
- [`number\decimal\mpd_plus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4870)
- [`number\decimal\mpd_qabs`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4927)
- [`number\decimal\mpd_qabs_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4942)
- [`number\decimal\mpd_qadd`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4955)
- [`number\decimal\mpd_qadd_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4971)
- [`number\decimal\mpd_qadd_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4987)
- [`number\decimal\mpd_qadd_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5003)
- [`number\decimal\mpd_qadd_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5019)
- [`number\decimal\mpd_qadd_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5035)
- [`number\decimal\mpd_qadd_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5051)
- [`number\decimal\mpd_qdiv`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5245)
- [`number\decimal\mpd_qdiv_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5261)
- [`number\decimal\mpd_qdiv_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5277)
- [`number\decimal\mpd_qdiv_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5293)
- [`number\decimal\mpd_qdiv_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5309)
- [`number\decimal\mpd_qdiv_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5325)
- [`number\decimal\mpd_qdiv_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5341)
- [`number\decimal\mpd_qdivint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5357)
- [`number\decimal\mpd_qdivmod`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5373)
- [`number\decimal\mpd_qfma`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5466)
- [`number\decimal\mpd_qmul`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5809)
- [`number\decimal\mpd_qmul_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5825)
- [`number\decimal\mpd_qmul_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5841)
- [`number\decimal\mpd_qmul_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5857)
- [`number\decimal\mpd_qmul_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5873)
- [`number\decimal\mpd_qmul_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5889)
- [`number\decimal\mpd_qmul_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5905)
- [`number\decimal\mpd_qplus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6018)
- [`number\decimal\mpd_qrem`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6097)
- [`number\decimal\mpd_qrem_near`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6113)
- [`number\decimal\mpd_qsub`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6682)
- [`number\decimal\mpd_qsub_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6698)
- [`number\decimal\mpd_qsub_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6714)
- [`number\decimal\mpd_qsub_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6730)
- [`number\decimal\mpd_qsub_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6746)
- [`number\decimal\mpd_qsub_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6762)
- [`number\decimal\mpd_qsub_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6778)
- [`number\decimal\mpd_rem`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6880)
- [`number\decimal\mpd_rem_near`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6895)
- [`number\decimal\mpd_sub`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7556)
- [`number\decimal\mpd_sub_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7571)
- [`number\decimal\mpd_sub_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7586)
- [`number\decimal\mpd_sub_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7601)
- [`number\decimal\mpd_sub_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7616)
- [`number\decimal\mpd_sub_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7631)
- [`number\decimal\mpd_sub_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7646)
- [`number\decimal\mpd_uint_zero`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7741)
- [`number\decimal\mpd_zerocoeff`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7804)


<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4740)
- [`number\decimal\decQuadAdd`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4754)
- [`number\decimal\decQuadDivide`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4944)
- [`number\decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4959)
- [`number\decimal\decQuadFMA`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4974)
- [`number\decimal\decQuadInvert`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5098)
- [`number\decimal\decQuadMultiply`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5368)
- [`number\decimal\decQuadPlus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5441)
- [`number\decimal\decQuadRemainder`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5496)
- [`number\decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5511)
- [`number\decimal\decQuadSubtract`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5625)
- [`number\decimal\decQuadZero`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5805)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — Изменяемое число `decSingle`, в которое `decSingleZero` записывает ноль.

- [`number\decimal\decSingleZero`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6057)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
