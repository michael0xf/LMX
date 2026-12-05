# Арифметика

Арифметика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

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

- `number\decimal\decDoubleAbs`
- `number\decimal\decDoubleAdd`
- `number\decimal\decDoubleDivide`
- `number\decimal\decDoubleDivideInteger`
- `number\decimal\decDoubleFMA`
- `number\decimal\decDoubleInvert`
- `number\decimal\decDoubleMultiply`
- `number\decimal\decDoublePlus`
- `number\decimal\decDoubleRemainder`
- `number\decimal\decDoubleRemainderNear`
- `number\decimal\decDoubleSubtract`
- `number\decimal\decDoubleZero`


<a id="family-precision"></a>
### Управляемая точность

- `number\decimal\decNumberAbs`
- `number\decimal\decNumberAdd`
- `number\decimal\decNumberDivide`
- `number\decimal\decNumberDivideInteger`
- `number\decimal\decNumberFMA`
- `number\decimal\decNumberInvert`
- `number\decimal\decNumberMultiply`
- `number\decimal\decNumberPlus`
- `number\decimal\decNumberRemainder`
- `number\decimal\decNumberRemainderNear`
- `number\decimal\decNumberSubtract`
- `number\decimal\decNumberZero`
- `number\decimal\mpd_abs`
- `number\decimal\mpd_abs_uint`
- `number\decimal\mpd_add`
- `number\decimal\mpd_add_i32`
- `number\decimal\mpd_add_i64`
- `number\decimal\mpd_add_ssize`
- `number\decimal\mpd_add_u32`
- `number\decimal\mpd_add_u64`
- `number\decimal\mpd_add_uint`
- `number\decimal\mpd_addstatus_raise`
- `number\decimal\mpd_arith_sign`
- `number\decimal\mpd_div`
- `number\decimal\mpd_div_i32`
- `number\decimal\mpd_div_i64`
- `number\decimal\mpd_div_ssize`
- `number\decimal\mpd_div_u32`
- `number\decimal\mpd_div_u64`
- `number\decimal\mpd_div_uint`
- `number\decimal\mpd_divint`
- `number\decimal\mpd_divmod`
- `number\decimal\mpd_fma`
- `number\decimal\mpd_invert`
- `number\decimal\mpd_mul`
- `number\decimal\mpd_mul_i32`
- `number\decimal\mpd_mul_i64`
- `number\decimal\mpd_mul_ssize`
- `number\decimal\mpd_mul_u32`
- `number\decimal\mpd_mul_u64`
- `number\decimal\mpd_mul_uint`
- `number\decimal\mpd_plus`
- `number\decimal\mpd_qabs`
- `number\decimal\mpd_qabs_uint`
- `number\decimal\mpd_qadd`
- `number\decimal\mpd_qadd_i32`
- `number\decimal\mpd_qadd_i64`
- `number\decimal\mpd_qadd_ssize`
- `number\decimal\mpd_qadd_u32`
- `number\decimal\mpd_qadd_u64`
- `number\decimal\mpd_qadd_uint`
- `number\decimal\mpd_qdiv`
- `number\decimal\mpd_qdiv_i32`
- `number\decimal\mpd_qdiv_i64`
- `number\decimal\mpd_qdiv_ssize`
- `number\decimal\mpd_qdiv_u32`
- `number\decimal\mpd_qdiv_u64`
- `number\decimal\mpd_qdiv_uint`
- `number\decimal\mpd_qdivint`
- `number\decimal\mpd_qdivmod`
- `number\decimal\mpd_qfma`
- `number\decimal\mpd_qmul`
- `number\decimal\mpd_qmul_i32`
- `number\decimal\mpd_qmul_i64`
- `number\decimal\mpd_qmul_ssize`
- `number\decimal\mpd_qmul_u32`
- `number\decimal\mpd_qmul_u64`
- `number\decimal\mpd_qmul_uint`
- `number\decimal\mpd_qplus`
- `number\decimal\mpd_qrem`
- `number\decimal\mpd_qrem_near`
- `number\decimal\mpd_qsub`
- `number\decimal\mpd_qsub_i32`
- `number\decimal\mpd_qsub_i64`
- `number\decimal\mpd_qsub_ssize`
- `number\decimal\mpd_qsub_u32`
- `number\decimal\mpd_qsub_u64`
- `number\decimal\mpd_qsub_uint`
- `number\decimal\mpd_rem`
- `number\decimal\mpd_rem_near`
- `number\decimal\mpd_sub`
- `number\decimal\mpd_sub_i32`
- `number\decimal\mpd_sub_i64`
- `number\decimal\mpd_sub_ssize`
- `number\decimal\mpd_sub_u32`
- `number\decimal\mpd_sub_u64`
- `number\decimal\mpd_sub_uint`
- `number\decimal\mpd_uint_zero`
- `number\decimal\mpd_zerocoeff`


<a id="family-decimal128"></a>
### Формат decimal128

- `number\decimal\decQuadAbs`
- `number\decimal\decQuadAdd`
- `number\decimal\decQuadDivide`
- `number\decimal\decQuadDivideInteger`
- `number\decimal\decQuadFMA`
- `number\decimal\decQuadInvert`
- `number\decimal\decQuadMultiply`
- `number\decimal\decQuadPlus`
- `number\decimal\decQuadRemainder`
- `number\decimal\decQuadRemainderNear`
- `number\decimal\decQuadSubtract`
- `number\decimal\decQuadZero`


<a id="family-decimal32"></a>
### Формат decimal32

- `number\decimal\decSingleZero`


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
