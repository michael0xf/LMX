# Арифметика

Арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Арифметика использует выбранную точность и режим округления. Обычное деление, целочисленное деление и остаток имеют разные результаты; FMA объединяет умножение и сложение с одним итоговым округлением.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L5575) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L10031) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-arithmetic"></a>
## Арифметика


<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decDoubleAbs`](../../docs/core_catalog/bindings/number.lm2#L16097)
- [`number\decimal\decDoubleAdd`](../../docs/core_catalog/bindings/number.lm2#L16098)
- [`number\decimal\decDoubleDivide`](../../docs/core_catalog/bindings/number.lm2#L16112)
- [`number\decimal\decDoubleDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L16113)
- [`number\decimal\decDoubleFMA`](../../docs/core_catalog/bindings/number.lm2#L16114)
- [`number\decimal\decDoubleInvert`](../../docs/core_catalog/bindings/number.lm2#L16124)
- [`number\decimal\decDoubleMultiply`](../../docs/core_catalog/bindings/number.lm2#L16145)
- [`number\decimal\decDoublePlus`](../../docs/core_catalog/bindings/number.lm2#L16150)
- [`number\decimal\decDoubleRemainder`](../../docs/core_catalog/bindings/number.lm2#L16154)
- [`number\decimal\decDoubleRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L16155)
- [`number\decimal\decDoubleSubtract`](../../docs/core_catalog/bindings/number.lm2#L16163)
- [`number\decimal\decDoubleZero`](../../docs/core_catalog/bindings/number.lm2#L16177)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |
| `a`, `b`, `c`, `result`, `q`, `r` | В mpdecimal `a`, `b`, `c` — входные значения, `result` — результат; divmod отдельно записывает частное `q` и остаток `r`. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberAbs`](../../docs/core_catalog/bindings/number.lm2#L16178)
- [`number\decimal\decNumberAdd`](../../docs/core_catalog/bindings/number.lm2#L16179)
- [`number\decimal\decNumberDivide`](../../docs/core_catalog/bindings/number.lm2#L16191)
- [`number\decimal\decNumberDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L16192)
- [`number\decimal\decNumberFMA`](../../docs/core_catalog/bindings/number.lm2#L16194)
- [`number\decimal\decNumberInvert`](../../docs/core_catalog/bindings/number.lm2#L16199)
- [`number\decimal\decNumberMultiply`](../../docs/core_catalog/bindings/number.lm2#L16210)
- [`number\decimal\decNumberPlus`](../../docs/core_catalog/bindings/number.lm2#L16216)
- [`number\decimal\decNumberRemainder`](../../docs/core_catalog/bindings/number.lm2#L16220)
- [`number\decimal\decNumberRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L16221)
- [`number\decimal\decNumberSubtract`](../../docs/core_catalog/bindings/number.lm2#L16229)
- [`number\decimal\decNumberZero`](../../docs/core_catalog/bindings/number.lm2#L16239)
- [`number\decimal\abs`](../../docs/core_catalog/bindings/number.lm2#L16045)
- [`number\decimal\abs_uint`](../../docs/core_catalog/bindings/number.lm2#L16046)
- [`number\decimal\add`](../../docs/core_catalog/bindings/number.lm2#L16047)
- [`number\decimal\add_i32`](../../docs/core_catalog/bindings/number.lm2#L16048)
- [`number\decimal\add_i64`](../../docs/core_catalog/bindings/number.lm2#L16049)
- [`number\decimal\add_ssize`](../../docs/core_catalog/bindings/number.lm2#L16050)
- [`number\decimal\add_u32`](../../docs/core_catalog/bindings/number.lm2#L16051)
- [`number\decimal\add_u64`](../../docs/core_catalog/bindings/number.lm2#L16052)
- [`number\decimal\add_uint`](../../docs/core_catalog/bindings/number.lm2#L16053)
- [`number\decimal\addstatus_raise`](../../docs/core_catalog/bindings/number.lm2#L16054)
- [`number\decimal\arith_sign`](../../docs/core_catalog/bindings/number.lm2#L16058)
- [`number\decimal\div`](../../docs/core_catalog/bindings/number.lm2#L16365)
- [`number\decimal\div_i32`](../../docs/core_catalog/bindings/number.lm2#L16366)
- [`number\decimal\div_i64`](../../docs/core_catalog/bindings/number.lm2#L16367)
- [`number\decimal\div_ssize`](../../docs/core_catalog/bindings/number.lm2#L16368)
- [`number\decimal\div_u32`](../../docs/core_catalog/bindings/number.lm2#L16369)
- [`number\decimal\div_u64`](../../docs/core_catalog/bindings/number.lm2#L16370)
- [`number\decimal\div_uint`](../../docs/core_catalog/bindings/number.lm2#L16371)
- [`number\decimal\divint`](../../docs/core_catalog/bindings/number.lm2#L16372)
- [`number\decimal\divmod`](../../docs/core_catalog/bindings/number.lm2#L16373)
- [`number\decimal\fma`](../../docs/core_catalog/bindings/number.lm2#L16382)
- [`number\decimal\invert`](../../docs/core_catalog/bindings/number.lm2#L16404)
- [`number\decimal\mul`](../../docs/core_catalog/bindings/number.lm2#L16447)
- [`number\decimal\mul_i32`](../../docs/core_catalog/bindings/number.lm2#L16448)
- [`number\decimal\mul_i64`](../../docs/core_catalog/bindings/number.lm2#L16449)
- [`number\decimal\mul_ssize`](../../docs/core_catalog/bindings/number.lm2#L16450)
- [`number\decimal\mul_u32`](../../docs/core_catalog/bindings/number.lm2#L16451)
- [`number\decimal\mul_u64`](../../docs/core_catalog/bindings/number.lm2#L16452)
- [`number\decimal\mul_uint`](../../docs/core_catalog/bindings/number.lm2#L16453)
- [`number\decimal\plus`](../../docs/core_catalog/bindings/number.lm2#L16460)
- [`number\decimal\qabs`](../../docs/core_catalog/bindings/number.lm2#L16464)
- [`number\decimal\qabs_uint`](../../docs/core_catalog/bindings/number.lm2#L16465)
- [`number\decimal\qadd`](../../docs/core_catalog/bindings/number.lm2#L16466)
- [`number\decimal\qadd_i32`](../../docs/core_catalog/bindings/number.lm2#L16467)
- [`number\decimal\qadd_i64`](../../docs/core_catalog/bindings/number.lm2#L16468)
- [`number\decimal\qadd_ssize`](../../docs/core_catalog/bindings/number.lm2#L16469)
- [`number\decimal\qadd_u32`](../../docs/core_catalog/bindings/number.lm2#L16470)
- [`number\decimal\qadd_u64`](../../docs/core_catalog/bindings/number.lm2#L16471)
- [`number\decimal\qadd_uint`](../../docs/core_catalog/bindings/number.lm2#L16472)
- [`number\decimal\qdiv`](../../docs/core_catalog/bindings/number.lm2#L16485)
- [`number\decimal\qdiv_i32`](../../docs/core_catalog/bindings/number.lm2#L16486)
- [`number\decimal\qdiv_i64`](../../docs/core_catalog/bindings/number.lm2#L16487)
- [`number\decimal\qdiv_ssize`](../../docs/core_catalog/bindings/number.lm2#L16488)
- [`number\decimal\qdiv_u32`](../../docs/core_catalog/bindings/number.lm2#L16489)
- [`number\decimal\qdiv_u64`](../../docs/core_catalog/bindings/number.lm2#L16490)
- [`number\decimal\qdiv_uint`](../../docs/core_catalog/bindings/number.lm2#L16491)
- [`number\decimal\qdivint`](../../docs/core_catalog/bindings/number.lm2#L16492)
- [`number\decimal\qdivmod`](../../docs/core_catalog/bindings/number.lm2#L16493)
- [`number\decimal\qfma`](../../docs/core_catalog/bindings/number.lm2#L16499)
- [`number\decimal\qmul`](../../docs/core_catalog/bindings/number.lm2#L16522)
- [`number\decimal\qmul_i32`](../../docs/core_catalog/bindings/number.lm2#L16523)
- [`number\decimal\qmul_i64`](../../docs/core_catalog/bindings/number.lm2#L16524)
- [`number\decimal\qmul_ssize`](../../docs/core_catalog/bindings/number.lm2#L16525)
- [`number\decimal\qmul_u32`](../../docs/core_catalog/bindings/number.lm2#L16526)
- [`number\decimal\qmul_u64`](../../docs/core_catalog/bindings/number.lm2#L16527)
- [`number\decimal\qmul_uint`](../../docs/core_catalog/bindings/number.lm2#L16528)
- [`number\decimal\qplus`](../../docs/core_catalog/bindings/number.lm2#L16536)
- [`number\decimal\qrem`](../../docs/core_catalog/bindings/number.lm2#L16541)
- [`number\decimal\qrem_near`](../../docs/core_catalog/bindings/number.lm2#L16542)
- [`number\decimal\qsub`](../../docs/core_catalog/bindings/number.lm2#L16581)
- [`number\decimal\qsub_i32`](../../docs/core_catalog/bindings/number.lm2#L16582)
- [`number\decimal\qsub_i64`](../../docs/core_catalog/bindings/number.lm2#L16583)
- [`number\decimal\qsub_ssize`](../../docs/core_catalog/bindings/number.lm2#L16584)
- [`number\decimal\qsub_u32`](../../docs/core_catalog/bindings/number.lm2#L16585)
- [`number\decimal\qsub_u64`](../../docs/core_catalog/bindings/number.lm2#L16586)
- [`number\decimal\qsub_uint`](../../docs/core_catalog/bindings/number.lm2#L16587)
- [`number\decimal\rem`](../../docs/core_catalog/bindings/number.lm2#L16594)
- [`number\decimal\rem_near`](../../docs/core_catalog/bindings/number.lm2#L16595)
- [`number\decimal\sub`](../../docs/core_catalog/bindings/number.lm2#L16644)
- [`number\decimal\sub_i32`](../../docs/core_catalog/bindings/number.lm2#L16645)
- [`number\decimal\sub_i64`](../../docs/core_catalog/bindings/number.lm2#L16646)
- [`number\decimal\sub_ssize`](../../docs/core_catalog/bindings/number.lm2#L16647)
- [`number\decimal\sub_u32`](../../docs/core_catalog/bindings/number.lm2#L16648)
- [`number\decimal\sub_u64`](../../docs/core_catalog/bindings/number.lm2#L16649)
- [`number\decimal\sub_uint`](../../docs/core_catalog/bindings/number.lm2#L16650)
- [`number\decimal\uint_zero`](../../docs/core_catalog/bindings/number.lm2#L16657)
- [`number\decimal\zerocoeff`](../../docs/core_catalog/bindings/number.lm2#L16662)


<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В вычислительных `decDouble*`, `decQuad*`, `decNumber*` — место для результата. |
| `arg2`, `arg3`, `arg4`, `arg5` | Операнды идут после назначения, затем контекст; у унарных операций контекст — `arg3`, у бинарных — `arg4`, у `FMA` — `arg5`. |

- [`number\decimal\decQuadAbs`](../../docs/core_catalog/bindings/number.lm2#L16242)
- [`number\decimal\decQuadAdd`](../../docs/core_catalog/bindings/number.lm2#L16243)
- [`number\decimal\decQuadDivide`](../../docs/core_catalog/bindings/number.lm2#L16257)
- [`number\decimal\decQuadDivideInteger`](../../docs/core_catalog/bindings/number.lm2#L16258)
- [`number\decimal\decQuadFMA`](../../docs/core_catalog/bindings/number.lm2#L16259)
- [`number\decimal\decQuadInvert`](../../docs/core_catalog/bindings/number.lm2#L16268)
- [`number\decimal\decQuadMultiply`](../../docs/core_catalog/bindings/number.lm2#L16289)
- [`number\decimal\decQuadPlus`](../../docs/core_catalog/bindings/number.lm2#L16294)
- [`number\decimal\decQuadRemainder`](../../docs/core_catalog/bindings/number.lm2#L16298)
- [`number\decimal\decQuadRemainderNear`](../../docs/core_catalog/bindings/number.lm2#L16299)
- [`number\decimal\decQuadSubtract`](../../docs/core_catalog/bindings/number.lm2#L16307)
- [`number\decimal\decQuadZero`](../../docs/core_catalog/bindings/number.lm2#L16320)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — Изменяемое число `decSingle`, в которое `decSingleZero` записывает ноль.

- [`number\decimal\decSingleZero`](../../docs/core_catalog/bindings/number.lm2#L16339)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
