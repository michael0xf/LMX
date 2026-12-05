# Арифметика

Арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Арифметика использует выбранную точность и режим округления. Обычное деление, целочисленное деление и остаток имеют разные результаты; FMA объединяет умножение и сложение с одним итоговым округлением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L5005) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L8901) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-arithmetic"></a>
## Арифметика


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L5494)
- [`number\decimal\decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L5697)
- [`number\decimal\decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L5717)
- [`number\decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5722)
- [`number\decimal\decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L6042)
- [`number\decimal\decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L5504)
- [`number\decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L5747)
- [`number\decimal\decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L5529)
- [`number\decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L5767)
- [`number\decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5772)
- [`number\decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L5792)
- [`number\decimal\decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L6205)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `c`, `result`, `q`, `r` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L5544)
- [`number\decimal\decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L5802)
- [`number\decimal\decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L5832)
- [`number\decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5837)
- [`number\decimal\decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L6047)
- [`number\decimal\decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L5554)
- [`number\decimal\decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L5862)
- [`number\decimal\decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L5594)
- [`number\decimal\decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L5887)
- [`number\decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L5892)
- [`number\decimal\decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L5917)
- [`number\decimal\decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L6215)
- [`number\decimal\abs`](../../docs/core_catalog/bindings/number.lm2#L11155)
- [`number\decimal\abs_uint`](../../docs/core_catalog/bindings/number.lm2#L10572)
- [`number\decimal\add`](../../docs/core_catalog/bindings/number.lm2#L11053)
- [`number\decimal\add_i32`](../../docs/core_catalog/bindings/number.lm2#L9493)
- [`number\decimal\add_i64`](../../docs/core_catalog/bindings/number.lm2#L9552)
- [`number\decimal\add_ssize`](../../docs/core_catalog/bindings/number.lm2#L9611)
- [`number\decimal\add_u32`](../../docs/core_catalog/bindings/number.lm2#L10207)
- [`number\decimal\add_u64`](../../docs/core_catalog/bindings/number.lm2#L10266)
- [`number\decimal\add_uint`](../../docs/core_catalog/bindings/number.lm2#L9616)
- [`number\decimal\addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L10346)
- [`number\decimal\arith_sign`](../../docs/core_catalog/bindings/number.lm2#L10707)
- [`number\decimal\div`](../../docs/core_catalog/bindings/number.lm2#L10871)
- [`number\decimal\div_i32`](../../docs/core_catalog/bindings/number.lm2#L9498)
- [`number\decimal\div_i64`](../../docs/core_catalog/bindings/number.lm2#L9557)
- [`number\decimal\div_ssize`](../../docs/core_catalog/bindings/number.lm2#L9621)
- [`number\decimal\div_u32`](../../docs/core_catalog/bindings/number.lm2#L10212)
- [`number\decimal\div_u64`](../../docs/core_catalog/bindings/number.lm2#L10271)
- [`number\decimal\div_uint`](../../docs/core_catalog/bindings/number.lm2#L9626)
- [`number\decimal\divint`](../../docs/core_catalog/bindings/number.lm2#L10876)
- [`number\decimal\divmod`](../../docs/core_catalog/bindings/number.lm2#L10890)
- [`number\decimal\fma`](../../docs/core_catalog/bindings/number.lm2#L11040)
- [`number\decimal\invert`](../../docs/core_catalog/bindings/number.lm2#L11200)
- [`number\decimal\mul`](../../docs/core_catalog/bindings/number.lm2#L11103)
- [`number\decimal\mul_i32`](../../docs/core_catalog/bindings/number.lm2#L9503)
- [`number\decimal\mul_i64`](../../docs/core_catalog/bindings/number.lm2#L9562)
- [`number\decimal\mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L9631)
- [`number\decimal\mul_u32`](../../docs/core_catalog/bindings/number.lm2#L10217)
- [`number\decimal\mul_u64`](../../docs/core_catalog/bindings/number.lm2#L10276)
- [`number\decimal\mul_uint`](../../docs/core_catalog/bindings/number.lm2#L9636)
- [`number\decimal\plus`](../../docs/core_catalog/bindings/number.lm2#L11240)
- [`number\decimal\qabs`](../../docs/core_catalog/bindings/number.lm2#L9901)
- [`number\decimal\qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L9328)
- [`number\decimal\qadd`](../../docs/core_catalog/bindings/number.lm2#L10053)
- [`number\decimal\qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L9523)
- [`number\decimal\qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L9582)
- [`number\decimal\qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L9716)
- [`number\decimal\qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L10237)
- [`number\decimal\qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L10296)
- [`number\decimal\qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L9721)
- [`number\decimal\qdiv`](../../docs/core_catalog/bindings/number.lm2#L10015)
- [`number\decimal\qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L9528)
- [`number\decimal\qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L9587)
- [`number\decimal\qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L9726)
- [`number\decimal\qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L10242)
- [`number\decimal\qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L10301)
- [`number\decimal\qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L9731)
- [`number\decimal\qdivint`](../../docs/core_catalog/bindings/number.lm2#L10020)
- [`number\decimal\qdivmod`](../../docs/core_catalog/bindings/number.lm2#L10163)
- [`number\decimal\qfma`](../../docs/core_catalog/bindings/number.lm2#L10178)
- [`number\decimal\qmul`](../../docs/core_catalog/bindings/number.lm2#L10093)
- [`number\decimal\qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L9533)
- [`number\decimal\qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L9592)
- [`number\decimal\qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L9736)
- [`number\decimal\qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L10247)
- [`number\decimal\qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L10306)
- [`number\decimal\qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L9741)
- [`number\decimal\qplus`](../../docs/core_catalog/bindings/number.lm2#L9961)
- [`number\decimal\qrem`](../../docs/core_catalog/bindings/number.lm2#L10034)
- [`number\decimal\qrem_near`](../../docs/core_catalog/bindings/number.lm2#L10039)
- [`number\decimal\qsub`](../../docs/core_catalog/bindings/number.lm2#L10128)
- [`number\decimal\qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L9538)
- [`number\decimal\qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L9597)
- [`number\decimal\qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L9746)
- [`number\decimal\qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L10252)
- [`number\decimal\qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L10311)
- [`number\decimal\qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L9751)
- [`number\decimal\rem`](../../docs/core_catalog/bindings/number.lm2#L10903)
- [`number\decimal\rem_near`](../../docs/core_catalog/bindings/number.lm2#L10908)
- [`number\decimal\sub`](../../docs/core_catalog/bindings/number.lm2#L11138)
- [`number\decimal\sub_i32`](../../docs/core_catalog/bindings/number.lm2#L9508)
- [`number\decimal\sub_i64`](../../docs/core_catalog/bindings/number.lm2#L9567)
- [`number\decimal\sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L9641)
- [`number\decimal\sub_u32`](../../docs/core_catalog/bindings/number.lm2#L10222)
- [`number\decimal\sub_u64`](../../docs/core_catalog/bindings/number.lm2#L10281)
- [`number\decimal\sub_uint`](../../docs/core_catalog/bindings/number.lm2#L9646)
- [`number\decimal\uint_zero`](../../docs/core_catalog/bindings/number.lm2#L10323)
- [`number\decimal\zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L10988)


<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L5619)
- [`number\decimal\decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L5927)
- [`number\decimal\decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L5947)
- [`number\decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L5952)
- [`number\decimal\decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L6052)
- [`number\decimal\decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L5624)
- [`number\decimal\decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L5977)
- [`number\decimal\decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L5649)
- [`number\decimal\decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L5997)
- [`number\decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L6002)
- [`number\decimal\decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L6022)
- [`number\decimal\decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L6315)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — Изменяемое число `decSingle`, в которое `decSingleZero` записывает ноль.

- [`number\decimal\decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L6330)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
