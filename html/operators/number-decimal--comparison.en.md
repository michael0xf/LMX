# Comparison and number classification

Comparison and number classification — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Numerical comparison, classification and total ordering of representations answer different questions. Operations account for special values including NaNs and infinities; total-order variants also order those representations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_decnumber.lm3) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-comparison"></a>
## Comparison and number classification


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number\decimal\decDoubleClass`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2790)
- [`number\decimal\decDoubleCompare`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2814)
- [`number\decimal\decDoubleCompareSignal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2829)
- [`number\decimal\decDoubleCompareTotal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2844)
- [`number\decimal\decDoubleCompareTotalMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2858)
- [`number\decimal\decDoubleCopySign`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2911)
- [`number\decimal\decDoubleIsCanonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3119)
- [`number\decimal\decDoubleIsFinite`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3131)
- [`number\decimal\decDoubleIsInfinite`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3143)
- [`number\decimal\decDoubleIsInteger`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3155)
- [`number\decimal\decDoubleIsLogical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3167)
- [`number\decimal\decDoubleIsNaN`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3179)
- [`number\decimal\decDoubleIsNegative`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3191)
- [`number\decimal\decDoubleIsNormal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3203)
- [`number\decimal\decDoubleIsPositive`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3215)
- [`number\decimal\decDoubleIsSignaling`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3227)
- [`number\decimal\decDoubleIsSignalling`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3239)
- [`number\decimal\decDoubleIsSigned`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3251)
- [`number\decimal\decDoubleIsSubnormal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3263)
- [`number\decimal\decDoubleIsZero`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3275)
- [`number\decimal\decDoubleMax`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3301)
- [`number\decimal\decDoubleMaxMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3316)
- [`number\decimal\decDoubleMin`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3331)
- [`number\decimal\decDoubleMinMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3346)
- [`number\decimal\decDoubleMinus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3361)
- [`number\decimal\decDoubleSameQuantum`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3548)
- [`number\decimal\decimal64IsCanonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6294)


<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |
| `a`, `b`, `dec`, `result`, `nanresult` | In mpdecimal, `a`/`b` are compared values and `dec` the predicate input; `result` receives a decimal result and `nanresult` a NaN-comparison result. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberClass`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3881)
- [`number\decimal\decNumberCompare`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3906)
- [`number\decimal\decNumberCompareSignal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3921)
- [`number\decimal\decNumberCompareTotal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3936)
- [`number\decimal\decNumberCompareTotalMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3951)
- [`number\decimal\decNumberCopySign`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4005)
- [`number\decimal\decNumberIsNormal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4146)
- [`number\decimal\decNumberIsSubnormal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4159)
- [`number\decimal\decNumberMax`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4214)
- [`number\decimal\decNumberMaxMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4229)
- [`number\decimal\decNumberMin`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4244)
- [`number\decimal\decNumberMinMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4259)
- [`number\decimal\decNumberMinus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4274)
- [`number\decimal\decNumberSameQuantum`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4493)
- [`number\decimal\mpd_check_nan`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3326)
- [`number\decimal\mpd_check_nans`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3340)
- [`number\decimal\mpd_class`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3355)
- [`number\decimal\mpd_cmp`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3380)
- [`number\decimal\mpd_cmp_total`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3394)
- [`number\decimal\mpd_cmp_total_mag`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3407)
- [`number\decimal\mpd_compare`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3420)
- [`number\decimal\mpd_compare_signal`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3435)
- [`number\decimal\mpd_compare_total`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3450)
- [`number\decimal\mpd_compare_total_mag`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3464)
- [`number\decimal\mpd_copy_sign`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3533)
- [`number\decimal\mpd_iscanonical`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4160)
- [`number\decimal\mpd_isconst_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4172)
- [`number\decimal\mpd_isdynamic`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4184)
- [`number\decimal\mpd_isdynamic_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4196)
- [`number\decimal\mpd_iseven`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4208)
- [`number\decimal\mpd_isfinite`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4220)
- [`number\decimal\mpd_isinfinite`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4232)
- [`number\decimal\mpd_isinteger`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4244)
- [`number\decimal\mpd_isnan`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4256)
- [`number\decimal\mpd_isnegative`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4268)
- [`number\decimal\mpd_isnormal`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4280)
- [`number\decimal\mpd_isodd`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4293)
- [`number\decimal\mpd_isoddcoeff`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4305)
- [`number\decimal\mpd_isoddword`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4317)
- [`number\decimal\mpd_ispositive`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4329)
- [`number\decimal\mpd_isqnan`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4341)
- [`number\decimal\mpd_isshared_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4353)
- [`number\decimal\mpd_issigned`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4365)
- [`number\decimal\mpd_issnan`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4377)
- [`number\decimal\mpd_isspecial`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4389)
- [`number\decimal\mpd_isstatic`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4401)
- [`number\decimal\mpd_isstatic_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4413)
- [`number\decimal\mpd_issubnormal`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4425)
- [`number\decimal\mpd_iszero`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4438)
- [`number\decimal\mpd_iszerocoeff`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4450)
- [`number\decimal\mpd_max`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4546)
- [`number\decimal\mpd_max_mag`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4561)
- [`number\decimal\mpd_maxcoeff`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4576)
- [`number\decimal\mpd_maxcontext`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4589)
- [`number\decimal\mpd_min`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4601)
- [`number\decimal\mpd_min_mag`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4616)
- [`number\decimal\mpd_minalloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4631)
- [`number\decimal\mpd_minus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4643)
- [`number\decimal\mpd_qcheck_nan`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5098)
- [`number\decimal\mpd_qcheck_nans`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5113)
- [`number\decimal\mpd_qcmp`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5129)
- [`number\decimal\mpd_qcompare`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5143)
- [`number\decimal\mpd_qcompare_signal`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5159)
- [`number\decimal\mpd_qmax`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5716)
- [`number\decimal\mpd_qmax_mag`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5732)
- [`number\decimal\mpd_qmaxcoeff`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5748)
- [`number\decimal\mpd_qmin`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5762)
- [`number\decimal\mpd_qmin_mag`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5778)
- [`number\decimal\mpd_qminus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5794)
- [`number\decimal\mpd_same_quantum`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6996)
- [`number\decimal\mpd_sign`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7406)
- [`number\decimal\mpd_signcpy`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7418)


<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect. |
| `arg4` | Decimal-operation context when present in the signature. |

- [`number\decimal\decQuadClass`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4797)
- [`number\decimal\decQuadCompare`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4821)
- [`number\decimal\decQuadCompareSignal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4836)
- [`number\decimal\decQuadCompareTotal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4851)
- [`number\decimal\decQuadCompareTotalMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4865)
- [`number\decimal\decQuadCopySign`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4918)
- [`number\decimal\decQuadIsCanonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5112)
- [`number\decimal\decQuadIsFinite`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5124)
- [`number\decimal\decQuadIsInfinite`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5136)
- [`number\decimal\decQuadIsInteger`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5148)
- [`number\decimal\decQuadIsLogical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5160)
- [`number\decimal\decQuadIsNaN`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5172)
- [`number\decimal\decQuadIsNegative`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5184)
- [`number\decimal\decQuadIsNormal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5196)
- [`number\decimal\decQuadIsPositive`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5208)
- [`number\decimal\decQuadIsSignaling`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5220)
- [`number\decimal\decQuadIsSignalling`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5232)
- [`number\decimal\decQuadIsSigned`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5244)
- [`number\decimal\decQuadIsSubnormal`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5256)
- [`number\decimal\decQuadIsZero`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5268)
- [`number\decimal\decQuadMax`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5294)
- [`number\decimal\decQuadMaxMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5309)
- [`number\decimal\decQuadMin`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5324)
- [`number\decimal\decQuadMinMag`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5339)
- [`number\decimal\decQuadMinus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5354)
- [`number\decimal\decQuadSameQuantum`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5541)
- [`number\decimal\decimal128IsCanonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6110)


<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Compare*`, `Min`/`Max` and `CopySign`: `arg1` is the result, `arg2`/`arg3` the operands. In `Is*`, `Class` and property queries, `arg1` is the number to inspect.

- [`number\decimal\decimal32IsCanonical`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6202)


[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
