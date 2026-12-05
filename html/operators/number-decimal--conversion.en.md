# Conversion and formatting

Conversion and formatting — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Choose source and destination representations: text, an integer, an encoded decimal format or a value with configurable precision. Output-buffer size and rounding context belong to the selected conversion.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_decnumber.lm3) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Context whose rounding mode or status is read/modified. |
| `arg2` | New rounding mode, status flags or their text name, as specified by `Set*`. |

- [`number\decimal\decContextGetRounding`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2555)
- [`number\decimal\decContextGetStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2567)
- [`number\decimal\decContextSetRounding`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2606)
- [`number\decimal\decContextSetStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2619)
- [`number\decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2632)
- [`number\decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2645)
- [`number\decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2658)
- [`number\decimal\decContextStatusToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2671)
- [`number\decimal\decContextTestEndian`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2683)


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decDoubleClassString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2802)
- [`number\decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2983)
- [`number\decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2998)
- [`number\decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3011)
- [`number\decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3025)
- [`number\decimal\decDoubleFromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3039)
- [`number\decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3053)
- [`number\decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3066)
- [`number\decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3080)
- [`number\decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3093)
- [`number\decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3576)
- [`number\decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3590)
- [`number\decimal\decDoubleShow`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3619)
- [`number\decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3647)
- [`number\decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3661)
- [`number\decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3674)
- [`number\decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3688)
- [`number\decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3702)
- [`number\decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3716)
- [`number\decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3731)
- [`number\decimal\decDoubleToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3745)
- [`number\decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3758)
- [`number\decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3772)
- [`number\decimal\decDoubleToWider`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3786)
- [`number\decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6266)
- [`number\decimal\decimal64FromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6280)
- [`number\decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6306)
- [`number\decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6319)
- [`number\decimal\decimal64ToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6332)


<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |
| `result`, `a`, `dec` | In mpdecimal, `result` receives the converted number and `a`/`dec` supplies the source. |
| `s`, `src`, `srcdata`, `srclen`, `srcsign`, `rdata`, `rlen`, `dest`, `fmt`, `base` | String or digit array, length/sign, output buffer and conversion format/radix. |
| `ctx` | Context defining decimal precision, rounding and exponent range. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberClassToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3894)
- [`number\decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4079)
- [`number\decimal\decNumberFromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4092)
- [`number\decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4106)
- [`number\decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4119)
- [`number\decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4522)
- [`number\decimal\decNumberToEngString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4580)
- [`number\decimal\decNumberToInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4593)
- [`number\decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4606)
- [`number\decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4620)
- [`number\decimal\decNumberToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4634)
- [`number\decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4647)
- [`number\decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4710)
- [`number\decimal\decPackedToNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4725)
- [`number\decimal\decShowNum`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5817)
- [`number\decimal\mpd_as_uint128_triple`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3248)
- [`number\decimal\mpd_digits_to_size`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3584)
- [`number\decimal\mpd_export_u16`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3782)
- [`number\decimal\mpd_export_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3798)
- [`number\decimal\mpd_format`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3857)
- [`number\decimal\mpd_fprint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3871)
- [`number\decimal\mpd_from_uint128_triple`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3884)
- [`number\decimal\mpd_get_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3898)
- [`number\decimal\mpd_get_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3911)
- [`number\decimal\mpd_get_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3924)
- [`number\decimal\mpd_get_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3937)
- [`number\decimal\mpd_get_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3950)
- [`number\decimal\mpd_get_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3963)
- [`number\decimal\mpd_getclamp`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3976)
- [`number\decimal\mpd_getcr`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3988)
- [`number\decimal\mpd_getemax`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4000)
- [`number\decimal\mpd_getemin`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4012)
- [`number\decimal\mpd_getprec`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4024)
- [`number\decimal\mpd_getround`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4036)
- [`number\decimal\mpd_getstatus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4048)
- [`number\decimal\mpd_gettraps`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4060)
- [`number\decimal\mpd_import_u16`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4085)
- [`number\decimal\mpd_import_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4102)
- [`number\decimal\mpd_lsnprint_flags`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4516)
- [`number\decimal\mpd_lsnprint_signals`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4531)
- [`number\decimal\mpd_parse_fmt_str`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4856)
- [`number\decimal\mpd_print`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4915)
- [`number\decimal\mpd_qexport_u16`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5405)
- [`number\decimal\mpd_qexport_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5421)
- [`number\decimal\mpd_qformat`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5483)
- [`number\decimal\mpd_qformat_spec`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5498)
- [`number\decimal\mpd_qget_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5513)
- [`number\decimal\mpd_qget_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5526)
- [`number\decimal\mpd_qget_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5539)
- [`number\decimal\mpd_qget_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5552)
- [`number\decimal\mpd_qget_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5565)
- [`number\decimal\mpd_qget_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5578)
- [`number\decimal\mpd_qimport_u16`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5591)
- [`number\decimal\mpd_qimport_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5609)
- [`number\decimal\mpd_qround_to_int`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6205)
- [`number\decimal\mpd_qround_to_intx`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6220)
- [`number\decimal\mpd_qset_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6251)
- [`number\decimal\mpd_qset_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6266)
- [`number\decimal\mpd_qset_i64_exact`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6281)
- [`number\decimal\mpd_qset_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6295)
- [`number\decimal\mpd_qset_string`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6310)
- [`number\decimal\mpd_qset_string_exact`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6325)
- [`number\decimal\mpd_qset_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6339)
- [`number\decimal\mpd_qset_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6354)
- [`number\decimal\mpd_qset_u64_exact`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6369)
- [`number\decimal\mpd_qset_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6383)
- [`number\decimal\mpd_qsetclamp`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6398)
- [`number\decimal\mpd_qsetcr`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6411)
- [`number\decimal\mpd_qsetemax`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6424)
- [`number\decimal\mpd_qsetemin`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6437)
- [`number\decimal\mpd_qsetprec`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6450)
- [`number\decimal\mpd_qsetround`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6463)
- [`number\decimal\mpd_qsetstatus`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6476)
- [`number\decimal\mpd_qsettraps`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6489)
- [`number\decimal\mpd_qsset_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6592)
- [`number\decimal\mpd_qsset_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6607)
- [`number\decimal\mpd_qsset_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6622)
- [`number\decimal\mpd_qsset_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6637)
- [`number\decimal\mpd_qsset_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6652)
- [`number\decimal\mpd_qsset_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6667)
- [`number\decimal\mpd_round_to_int`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6968)
- [`number\decimal\mpd_round_to_intx`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6982)
- [`number\decimal\mpd_set_const_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7024)
- [`number\decimal\mpd_set_dynamic`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7036)
- [`number\decimal\mpd_set_dynamic_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7048)
- [`number\decimal\mpd_set_flags`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7060)
- [`number\decimal\mpd_set_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7073)
- [`number\decimal\mpd_set_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7087)
- [`number\decimal\mpd_set_infinity`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7101)
- [`number\decimal\mpd_set_negative`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7113)
- [`number\decimal\mpd_set_positive`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7125)
- [`number\decimal\mpd_set_qnan`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7137)
- [`number\decimal\mpd_set_shared_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7149)
- [`number\decimal\mpd_set_sign`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7161)
- [`number\decimal\mpd_set_snan`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7174)
- [`number\decimal\mpd_set_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7186)
- [`number\decimal\mpd_set_static`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7200)
- [`number\decimal\mpd_set_static_data`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7212)
- [`number\decimal\mpd_set_string`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7224)
- [`number\decimal\mpd_set_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7238)
- [`number\decimal\mpd_set_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7252)
- [`number\decimal\mpd_set_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7266)
- [`number\decimal\mpd_setdigits`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7280)
- [`number\decimal\mpd_seterror`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7292)
- [`number\decimal\mpd_setminalloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7306)
- [`number\decimal\mpd_setspecial`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7318)
- [`number\decimal\mpd_snprint_flags`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7444)
- [`number\decimal\mpd_sset_i32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7472)
- [`number\decimal\mpd_sset_i64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7486)
- [`number\decimal\mpd_sset_ssize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7500)
- [`number\decimal\mpd_sset_u32`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7514)
- [`number\decimal\mpd_sset_u64`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7528)
- [`number\decimal\mpd_sset_uint`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7542)
- [`number\decimal\mpd_to_eng`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7661)
- [`number\decimal\mpd_to_eng_size`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7674)
- [`number\decimal\mpd_to_sci`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7688)
- [`number\decimal\mpd_to_sci_size`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7701)


<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decQuadClassString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4809)
- [`number\decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4990)
- [`number\decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5005)
- [`number\decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5018)
- [`number\decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5032)
- [`number\decimal\decQuadFromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5046)
- [`number\decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5060)
- [`number\decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5073)
- [`number\decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5086)
- [`number\decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5569)
- [`number\decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5583)
- [`number\decimal\decQuadShow`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5612)
- [`number\decimal\decQuadToBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5640)
- [`number\decimal\decQuadToEngString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5654)
- [`number\decimal\decQuadToInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5667)
- [`number\decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5681)
- [`number\decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5695)
- [`number\decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5709)
- [`number\decimal\decQuadToPacked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5724)
- [`number\decimal\decQuadToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5738)
- [`number\decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5751)
- [`number\decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5765)
- [`number\decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6082)
- [`number\decimal\decimal128FromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6096)
- [`number\decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6122)
- [`number\decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6135)
- [`number\decimal\decimal128ToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6148)


<a id="family-decimal32"></a>
### decimal32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5830)
- [`number\decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5845)
- [`number\decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5859)
- [`number\decimal\decSingleFromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5873)
- [`number\decimal\decSingleFromWider`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5887)
- [`number\decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5901)
- [`number\decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5914)
- [`number\decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5938)
- [`number\decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5952)
- [`number\decimal\decSingleShow`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5966)
- [`number\decimal\decSingleToBCD`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5979)
- [`number\decimal\decSingleToEngString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5993)
- [`number\decimal\decSingleToPacked`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6006)
- [`number\decimal\decSingleToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6020)
- [`number\decimal\decSingleToWider`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6033)
- [`number\decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6174)
- [`number\decimal\decimal32FromString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6188)
- [`number\decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6214)
- [`number\decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6227)
- [`number\decimal\decimal32ToString`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6240)


[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
