# Decimal arithmetic

Decimal arithmetic — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

A decimal value stores a coefficient and a power of ten. Its context specifies precision, rounding and error status. Fixed decimal32/64/128 formats and values with configurable precision use distinct operation families.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L3359) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L6363) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Conversion and formatting](number-decimal--conversion.en.md) | 202 |
| [Comparison and number classification](number-decimal--comparison.en.md) | 127 |
| [Arithmetic](number-decimal--arithmetic.en.md) | 114 |
| [Contexts, memory and diagnostics](number-decimal--context.en.md) | 64 |

## Contents

- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Powers, roots and special functions](#purpose-transcendental)
- [Divisibility, primes and combinatorics](#purpose-number-theory)

<a id="purpose-bits"></a>
## Bit operations and shifts


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleAnd`](../../docs/core_catalog/bindings/number.lm2#L4420)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_357b00c9585bd4e7).

- [`number\decimal\decDoubleOr`](../../docs/core_catalog/bindings/number.lm2#L4509)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_be3fc3537f6277f1).

- [`number\decimal\decDoubleRotate`](../../docs/core_catalog/bindings/number.lm2#L4541)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_09d907b2cee53d4b).

- [`number\decimal\decDoubleShift`](../../docs/core_catalog/bindings/number.lm2#L4557)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cf71b2fc203e3324).

- [`number\decimal\decDoubleXor`](../../docs/core_catalog/bindings/number.lm2#L4573)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_999abc65b468d894).

<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `b`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `n` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberAnd`](../../docs/core_catalog/bindings/number.lm2#L4974)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2e6cb7f0575570e1).

- [`number\decimal\decNumberOr`](../../docs/core_catalog/bindings/number.lm2#L5078)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2bfb4210f117dca8).

- [`number\decimal\decNumberRotate`](../../docs/core_catalog/bindings/number.lm2#L5126)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_cc5de99d11fa0720).

- [`number\decimal\decNumberShift`](../../docs/core_catalog/bindings/number.lm2#L5142)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_739abe9e8a50b74a).

- [`number\decimal\decNumberXor`](../../docs/core_catalog/bindings/number.lm2#L5158)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_acf919a920a6d31c).

- [`number\decimal\and`](../../docs/core_catalog/bindings/number.lm2#L7732)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\and(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_76fc50d7bdb2d43c).

- [`number\decimal\or`](../../docs/core_catalog/bindings/number.lm2#L7796)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\or(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1bc23dd33b6e319e).

- [`number\decimal\qand`](../../docs/core_catalog/bindings/number.lm2#L8057)

  Logical And

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qand(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2677) · [mpdecimal.h.in:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4f79ca6e450aac40).

- [`number\decimal\qinvert`](../../docs/core_catalog/bindings/number.lm2#L8274)

  Logical Xor

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qinvert(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2800) · [mpdecimal.h.in:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e3ebf7c4fd9cc377).

- [`number\decimal\qor`](../../docs/core_catalog/bindings/number.lm2#L8129)

  Logical Or

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qor(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2868) · [mpdecimal.h.in:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_488391b1388b7c4c).

- [`number\decimal\qrotate`](../../docs/core_catalog/bindings/number.lm2#L8148)

  Rotate the coefficient of 'a' by 'b' digits. 'b' must be an integer with exponent 0.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qrotate(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2961) · [mpdecimal.h.in:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c9a9330bfe182707).

- [`number\decimal\qshift`](../../docs/core_catalog/bindings/number.lm2#L8170)

  Same as mpd_shiftn(), but the shift is specified by the decimal b, which must be an integer with a zero exponent. Infinities remain infinities.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qshift(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3139) · [mpdecimal.h.in:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c8c308eeae705e29).

- [`number\decimal\qshiftl`](../../docs/core_catalog/bindings/number.lm2#L8550)

  Shift the coefficient of the operand to the left, no check for specials. Both operands may be the same pointer. If the result length has to be increased, mpd_qresize() might fail with MPD_Malloc_error.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qshiftl(result := input_result; a := input_a; n := input_n; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2497) · [mpdecimal.h.in:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_658f87de6557b09a).

- [`number\decimal\qshiftn`](../../docs/core_catalog/bindings/number.lm2#L8645)

  Shift the coefficient by n digits, positive n is a left shift. In the case of a left shift, the result is decapitated to fit the context precision. If you don't want that, use mpd_shiftl().

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qshiftn(result := input_result; a := input_a; n := input_n; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3106) · [mpdecimal.h.in:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8eeb727359cdd77d).

- [`number\decimal\qshiftr`](../../docs/core_catalog/bindings/number.lm2#L8533)

  Shift the coefficient of the operand to the right, no check for specials. Both operands may be the same pointer. Returns the rounding indicator to be used by mpd_rnd_incr(). If the result length has to be increased, mpd_qcopy() or mpd_qresize() might fail with MPD_Malloc_error. In those cases, MPD_UINT_MAX is returned.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qshiftr(result := input_result; a := input_a; n := input_n; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2622) · [mpdecimal.h.in:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_4f304f75db6656d5).

- [`number\decimal\qshiftr_inplace`](../../docs/core_catalog/bindings/number.lm2#L9182)

  Inplace shift of the coefficient to the right, no check for specials. Returns the rounding indicator for mpd_rnd_incr(). The function cannot fail.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qshiftr_inplace(result := input_result; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2587) · [mpdecimal.h.in:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_749f22bbac3b28ab).

- [`number\decimal\qxor`](../../docs/core_catalog/bindings/number.lm2#L8190)

  Logical Xor

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qxor(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3187) · [mpdecimal.h.in:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cf938dd69d1ba55e).

- [`number\decimal\rotate`](../../docs/core_catalog/bindings/number.lm2#L7812)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\rotate(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c5c5029b23f8741e).

- [`number\decimal\shift`](../../docs/core_catalog/bindings/number.lm2#L7828)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\shift(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ebbd3b7c86b18cb7).

- [`number\decimal\shiftl`](../../docs/core_catalog/bindings/number.lm2#L8506)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\shiftl(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_73d0eed52429178c).

- [`number\decimal\shiftn`](../../docs/core_catalog/bindings/number.lm2#L8514)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\shiftn(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_955eea628b7a2a13).

- [`number\decimal\shiftr`](../../docs/core_catalog/bindings/number.lm2#L8492)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\shiftr(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8af0624450a22123).

- [`number\decimal\xor`](../../docs/core_catalog/bindings/number.lm2#L7844)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\xor(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_89c6527768ba62f2).

<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadAnd`](../../docs/core_catalog/bindings/number.lm2#L5303)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_fa5d03c11c12a315).

- [`number\decimal\decQuadOr`](../../docs/core_catalog/bindings/number.lm2#L5392)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6c0bc4e5740f232e).

- [`number\decimal\decQuadRotate`](../../docs/core_catalog/bindings/number.lm2#L5424)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_37b0235df8bc1f0f).

- [`number\decimal\decQuadShift`](../../docs/core_catalog/bindings/number.lm2#L5440)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_ae02991fab6799dc).

- [`number\decimal\decQuadXor`](../../docs/core_catalog/bindings/number.lm2#L5456)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_461056df52e78387).

<a id="purpose-rounding"></a>
## Rounding and precision


<a id="family-decimal64-2"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decDoubleCanonical`](../../docs/core_catalog/bindings/number.lm2#L4673)

  Copies

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleCanonical(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L120) · [decDouble.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2eca16938b6c5ecc).

- [`number\decimal\decDoubleNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4632)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6824f6a902c4f1c3).

- [`number\decimal\decDoubleNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4639)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1e0dd0d195ca26cc).

- [`number\decimal\decDoubleNextToward`](../../docs/core_catalog/bindings/number.lm2#L4501)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_d9fbfde0fb537516).

- [`number\decimal\decDoubleQuantize`](../../docs/core_catalog/bindings/number.lm2#L4517)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_22f2977754e1214a).

- [`number\decimal\decDoubleScaleB`](../../docs/core_catalog/bindings/number.lm2#L4549)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_df6405f224787ee0).

- [`number\decimal\decimal64Canonical`](../../docs/core_catalog/bindings/number.lm2#L5849)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal64Canonical(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal64.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_f744584c0028e24c).

<a id="family-precision-2"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `b`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `exp` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberNextMinus`](../../docs/core_catalog/bindings/number.lm2#L4878)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_082948a9eee0edb2).

- [`number\decimal\decNumberNextPlus`](../../docs/core_catalog/bindings/number.lm2#L4885)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_c1ee9b1ddce4b60e).

- [`number\decimal\decNumberNextToward`](../../docs/core_catalog/bindings/number.lm2#L5070)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_1ba5712361e6082b).

- [`number\decimal\decNumberNormalize`](../../docs/core_catalog/bindings/number.lm2#L4893)

  Previously known as Normalize

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberNormalize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.c:2301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2301) · [decNumber.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_54acd2e1c82beea8).

- [`number\decimal\decNumberQuantize`](../../docs/core_catalog/bindings/number.lm2#L5094)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_2cbc4fecf54d0ce8).

- [`number\decimal\decNumberRescale`](../../docs/core_catalog/bindings/number.lm2#L5118)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberRescale(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_676b03d3dc53c651).

- [`number\decimal\decNumberScaleB`](../../docs/core_catalog/bindings/number.lm2#L5134)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3243e96508d10282).

- [`number\decimal\decNumberTrim`](../../docs/core_catalog/bindings/number.lm2#L5938)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberTrim(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_b489eb12714725c3).

- [`number\decimal\canonical`](../../docs/core_catalog/bindings/number.lm2#L8899)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\canonical(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L583)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0f5a5ffbe62022d2).

- [`number\decimal\ceil`](../../docs/core_catalog/bindings/number.lm2#L8906)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\ceil(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L647)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_1f59d9a8652c9d20).

- [`number\decimal\finalize`](../../docs/core_catalog/bindings/number.lm2#L9499)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\finalize(result := input_result; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_661fc13c131a8684).

- [`number\decimal\floor`](../../docs/core_catalog/bindings/number.lm2#L8941)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\floor(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_ed38237e0b8e590b).

- [`number\decimal\next_minus`](../../docs/core_catalog/bindings/number.lm2#L8990)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\next_minus(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L632)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6ac4f06f9d02a7f7).

- [`number\decimal\next_plus`](../../docs/core_catalog/bindings/number.lm2#L8997)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\next_plus(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0d6b603ec2cf368e).

- [`number\decimal\next_toward`](../../docs/core_catalog/bindings/number.lm2#L7788)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\next_toward(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d674b8be1dd7f132).

- [`number\decimal\qceil`](../../docs/core_catalog/bindings/number.lm2#L8248)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qceil(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e5c59dd6791dd0ee).

- [`number\decimal\qfinalize`](../../docs/core_catalog/bindings/number.lm2#L7379)

  Finalize all operations.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qfinalize(result := input_result; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1963) · [mpdecimal.h.in:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_b2f41b533db33542).

- [`number\decimal\qfloor`](../../docs/core_catalog/bindings/number.lm2#L8265)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qfloor(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_093dd491fc821701).

- [`number\decimal\qnext_minus`](../../docs/core_catalog/bindings/number.lm2#L8327)

  The largest representable number that is smaller than the operand.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qnext_minus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6284) · [mpdecimal.h.in:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5b9fecbb7b8cfaf0).

- [`number\decimal\qnext_plus`](../../docs/core_catalog/bindings/number.lm2#L8336)

  The smallest representable number that is larger than the operand.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qnext_plus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6331) · [mpdecimal.h.in:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_96d85cd8365ae635).

- [`number\decimal\qnext_toward`](../../docs/core_catalog/bindings/number.lm2#L8119)

  The number closest to the first operand that is in the direction towards the second operand.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qnext_toward(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6378) · [mpdecimal.h.in:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e26da8851357f325).

- [`number\decimal\qquantize`](../../docs/core_catalog/bindings/number.lm2#L8138)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qquantize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L484)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_67cacf9280bf8050).

- [`number\decimal\qreduce`](../../docs/core_catalog/bindings/number.lm2#L8353)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qreduce(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e485cf6bd2ae63ed).

- [`number\decimal\qrescale`](../../docs/core_catalog/bindings/number.lm2#L8616)

  Rescale a number so that it has exponent 'exp'. Does not regard context precision, emax, emin, but uses the rounding mode. Special numbers are quietly copied. Restrictions:

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qrescale(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:7394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7394) · [mpdecimal.h.in:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c04bca4415f09a4d).

- [`number\decimal\qrescale_fmt`](../../docs/core_catalog/bindings/number.lm2#L8627)

  Same as mpd_qrescale, but with relaxed restrictions. The result of this function should only be used for formatting a number and never as input for other operations.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qrescale_fmt(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7414) · [mpdecimal.h.in:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c39d576f5003d26d).

- [`number\decimal\qscaleb`](../../docs/core_catalog/bindings/number.lm2#L8159)

  b must be an integer with exponent 0 and in the range +-2*(emax + prec). XXX: In my opinion +-(2*emax + prec) would be more sensible. The result is a with the value of b added to its exponent.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qscaleb(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:3036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3036) · [mpdecimal.h.in:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_2db6aa67476e26f4).

- [`number\decimal\qtrunc`](../../docs/core_catalog/bindings/number.lm2#L8385)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qtrunc(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e49e59c223fd51e0).

- [`number\decimal\quantize`](../../docs/core_catalog/bindings/number.lm2#L7804)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\quantize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_416c8d6d5b87b32e).

- [`number\decimal\rescale`](../../docs/core_catalog/bindings/number.lm2#L8477)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\rescale(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e46e832305fff667).

- [`number\decimal\scaleb`](../../docs/core_catalog/bindings/number.lm2#L7820)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\scaleb(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5d7cba2ff2aa429f).

- [`number\decimal\trunc`](../../docs/core_catalog/bindings/number.lm2#L9039)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\trunc(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L645)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_3dd4a717653dfa48).

<a id="family-decimal128-2"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |

- [`number\decimal\decQuadCanonical`](../../docs/core_catalog/bindings/number.lm2#L5261)

  Copies

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadCanonical(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L142) · [decQuad.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_15e59e89f85bcd92).

- [`number\decimal\decQuadNextMinus`](../../docs/core_catalog/bindings/number.lm2#L5561)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a7f79c395216d5bf).

- [`number\decimal\decQuadNextPlus`](../../docs/core_catalog/bindings/number.lm2#L5568)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_4187075ba1cd819e).

- [`number\decimal\decQuadNextToward`](../../docs/core_catalog/bindings/number.lm2#L5384)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_6b2ff677e0805733).

- [`number\decimal\decQuadQuantize`](../../docs/core_catalog/bindings/number.lm2#L5400)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_a844711870e55c8d).

- [`number\decimal\decQuadScaleB`](../../docs/core_catalog/bindings/number.lm2#L5432)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_acf6f8a4e3440f72).

- [`number\decimal\decimal128Canonical`](../../docs/core_catalog/bindings/number.lm2#L5765)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal128Canonical(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal128.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_9b334bb507d58e49).

<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1`, `arg2` — In `decimal32Canonical`, `arg1` is the destination number and `arg2` the source number.

- [`number\decimal\decimal32Canonical`](../../docs/core_catalog/bindings/number.lm2#L5807)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decimal32Canonical(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decimal32.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_541414a139afa667).

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3`, `arg4` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `exp`, `base` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context sets precision, rounding and exponent range. |
| `status` | Destination for completion flags of quiet `mpd_q*` forms. |

- [`number\decimal\decDoubleLogB`](../../docs/core_catalog/bindings/number.lm2#L4618)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_73e65a55969413d8).

- [`number\decimal\decNumberExp`](../../docs/core_catalog/bindings/number.lm2#L4836)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberExp(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_05d2a931888bce6a).

- [`number\decimal\decNumberLn`](../../docs/core_catalog/bindings/number.lm2#L4850)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberLn(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_60bfa78e4ccbcbfe).

- [`number\decimal\decNumberLog10`](../../docs/core_catalog/bindings/number.lm2#L4857)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberLog10(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_97204599a58ce902).

- [`number\decimal\decNumberLogB`](../../docs/core_catalog/bindings/number.lm2#L4864)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_35f30280f8353aee).

- [`number\decimal\decNumberPower`](../../docs/core_catalog/bindings/number.lm2#L5086)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberPower(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_22b499bf6aa46b1b).

- [`number\decimal\decNumberSquareRoot`](../../docs/core_catalog/bindings/number.lm2#L4914)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberSquareRoot(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_82e239f1c8b7471b).

- [`number\decimal\decQuadLogB`](../../docs/core_catalog/bindings/number.lm2#L5547)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_3fcdfeb0e19a5415).

- [`number\decimal\adjexp`](../../docs/core_catalog/bindings/number.lm2#L6482)

  Adjusted exponent

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\adjexp(dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L199) · [mpdecimal.h.in:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_5115331037ec5e03).

- [`number\decimal\exp`](../../docs/core_catalog/bindings/number.lm2#L8934)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\exp(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_911d210cfafc27e6).

- [`number\decimal\exp_digits`](../../docs/core_catalog/bindings/number.lm2#L6713)

  number of digits in the exponent, undefined for MPD_SSIZE_MIN

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\exp_digits(exp := input_exp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L255) · [mpdecimal.h.in:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L689)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fae44d789ee3a2fa).

- [`number\decimal\ieee_context`](../../docs/core_catalog/bindings/number.lm2#L7176)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\ieee_context(ctx := input_ctx; bits := input_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_c4ca99e5dfe1c8ed).

- [`number\decimal\invroot`](../../docs/core_catalog/bindings/number.lm2#L8955)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\invroot(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_e22525231df81cfb).

- [`number\decimal\ln`](../../docs/core_catalog/bindings/number.lm2#L8962)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\ln(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L620)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9852f93ef4ffacc6).

- [`number\decimal\log10`](../../docs/core_catalog/bindings/number.lm2#L8969)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\log10(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0592de724d7cafab).

- [`number\decimal\logb`](../../docs/core_catalog/bindings/number.lm2#L8976)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\logb(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_6056ebc35b53b4b3).

- [`number\decimal\pow`](../../docs/core_catalog/bindings/number.lm2#L7858)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\pow(result := input_result; base := input_base; exp := input_exp; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L636)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_0ef0772c3b4bcb54).

- [`number\decimal\qexp`](../../docs/core_catalog/bindings/number.lm2#L8257)

  exp(a)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qexp(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4492) · [mpdecimal.h.in:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_aef3fb57ade467d9).

- [`number\decimal\qinvroot`](../../docs/core_catalog/bindings/number.lm2#L8282)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qinvroot(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9bd682fa5402afbe).

- [`number\decimal\qln`](../../docs/core_catalog/bindings/number.lm2#L8291)

  ln(a)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qln(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:5057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5057) · [mpdecimal.h.in:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_fabd6609c690af90).

- [`number\decimal\qln10`](../../docs/core_catalog/bindings/number.lm2#L9286)

  Set 'result' to log(10). Ulp error: abs(result - log(10)) < ulp(log(10)) Relative error: abs(result - log(10)) < 5 * 10**-prec * log(10)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qln10(result := input_result; prec := input_prec; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:4744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4744) · [mpdecimal.h.in:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_37a30720fef15926).

- [`number\decimal\qlog10`](../../docs/core_catalog/bindings/number.lm2#L8300)

  log10(a)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qlog10(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5249) · [mpdecimal.h.in:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_8a17312f63bd317b).

- [`number\decimal\qlogb`](../../docs/core_catalog/bindings/number.lm2#L8309)

  Exponent of the magnitude of the most significant digit of the operand.

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qlogb(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2848) · [mpdecimal.h.in:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_a5f5f85a75b8edd7).

- [`number\decimal\qpow`](../../docs/core_catalog/bindings/number.lm2#L8207)

  The power function: base**exp

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qpow(result := input_result; base := input_base; exp := input_exp; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6849) · [mpdecimal.h.in:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_79193ceb05a901f3).

- [`number\decimal\qsqrt`](../../docs/core_catalog/bindings/number.lm2#L8377)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qsqrt(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_f86e399e7488426c).

- [`number\decimal\sqrt`](../../docs/core_catalog/bindings/number.lm2#L9032)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\sqrt(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_d37617e3865b5ae4).

<a id="purpose-number-theory"></a>
## Divisibility, primes and combinatorics

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | In computational `decDouble*`, `decQuad*`, `decNumber*`, destination storage for the result. |
| `arg2`, `arg3` | Operands follow the destination, then the context: `arg3` for unary operations, `arg4` for binary operations, `arg5` for `FMA`. |
| `a`, `result` | In mpdecimal, `a`, `b`, `c` are inputs and `result` the result; divmod separately writes quotient `q` and remainder `r`. |
| `exp`, `base`, `mod` | Exponent/position count, power base and modulus as used by the operation. |
| `ctx` | Context sets precision, rounding and exponent range. |
| `status` | Destination for completion flags of quiet `mpd_q*` forms. |

- [`number\decimal\decDoubleReduce`](../../docs/core_catalog/bindings/number.lm2#L4653)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decDoubleReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decDouble.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_5a934efc247633d3).

- [`number\decimal\decNumberReduce`](../../docs/core_catalog/bindings/number.lm2#L4907)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decNumberReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decNumber.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_15cb34d884e11f88).

- [`number\decimal\decQuadReduce`](../../docs/core_catalog/bindings/number.lm2#L5582)

  **Call shape:**

  ```lm2
  number\decimal\decnumber\decQuadReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decQuad.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_decnumber.md#method-capi_78bfe599f8e24bd5).

- [`number\decimal\powmod`](../../docs/core_catalog/bindings/number.lm2#L7891)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\powmod(result := input_result; base := input_base; exp := input_exp; mod := input_mod; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L637)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_cec3100ecd97d96f).

- [`number\decimal\qpowmod`](../../docs/core_catalog/bindings/number.lm2#L7930)

  The powmod function: (base**exp) % mod

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\qpowmod(result := input_result; base := input_base; exp := input_exp; mod := input_mod; ctx := input_ctx; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.c:6970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6970) · [mpdecimal.h.in:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_af078543fe38acf7).

- [`number\decimal\reduce`](../../docs/core_catalog/bindings/number.lm2#L9011)

  **Call shape:**

  ```lm2
  number\decimal\mpdecimal\reduce(result := input_result; a := input_a; ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mpdecimal.h.in:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mpdecimal.md#method-capi_9c6e3b286c77684b).

[All operator groups](../operators.en.md)
