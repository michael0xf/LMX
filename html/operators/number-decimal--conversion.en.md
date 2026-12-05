# Conversion and formatting

Conversion and formatting — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Choose source and destination representations: text, an integer, an encoded decimal format or a value with configurable precision. Output-buffer size and rounding context belong to the selected conversion.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L5005) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L8901) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | Context whose rounding mode or status is read/modified. |
| `arg2` | New rounding mode, status flags or their text name, as specified by `Set*`. |

- [`number\decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6480)
- [`number\decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6485)
- [`number\decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L5065)
- [`number\decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L5110)
- [`number\decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L6521)
- [`number\decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L6526)
- [`number\decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L5115)
- [`number\decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L6490)
- [`number\decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6621)


<a id="family-decimal64"></a>
### decimal64 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L6115)
- [`number\decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5207)
- [`number\decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5145)
- [`number\decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5168)
- [`number\decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5173)
- [`number\decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L5423)
- [`number\decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L6064)
- [`number\decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5499)
- [`number\decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5229)
- [`number\decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6125)
- [`number\decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5337)
- [`number\decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5342)
- [`number\decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L5234)
- [`number\decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L5428)
- [`number\decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L5239)
- [`number\decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L5375)
- [`number\decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L5380)
- [`number\decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5539)
- [`number\decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5678)
- [`number\decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L5433)
- [`number\decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L5244)
- [`number\decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L5385)
- [`number\decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L5390)
- [`number\decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L6366)
- [`number\decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5088)
- [`number\decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L6598)
- [`number\decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L6571)
- [`number\decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L5053)
- [`number\decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L6576)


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

- [`number\decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L6469)
- [`number\decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5150)
- [`number\decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L5438)
- [`number\decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L6069)
- [`number\decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L5254)
- [`number\decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L5481)
- [`number\decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L5269)
- [`number\decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L5274)
- [`number\decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5609)
- [`number\decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5614)
- [`number\decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L5279)
- [`number\decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L5284)
- [`number\decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L5026)
- [`number\decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L5031)
- [`number\decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L6531)
- [`number\decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10523)
- [`number\decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L11329)
- [`number\decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L8995)
- [`number\decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L9000)
- [`number\decimal\format`](../../docs/core_catalog/bindings/number.lm2#L9384)
- [`number\decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L8948)
- [`number\decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L9848)
- [`number\decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L10582)
- [`number\decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L10587)
- [`number\decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L10592)
- [`number\decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L10597)
- [`number\decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L10602)
- [`number\decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L10607)
- [`number\decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L10647)
- [`number\decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L10652)
- [`number\decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L10657)
- [`number\decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L10662)
- [`number\decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L10667)
- [`number\decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L10672)
- [`number\decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L10677)
- [`number\decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L10682)
- [`number\decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L9452)
- [`number\decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L9457)
- [`number\decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L8923)
- [`number\decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L8936)
- [`number\decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L9371)
- [`number\decimal\print`](../../docs/core_catalog/bindings/number.lm2#L10832)
- [`number\decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L9015)
- [`number\decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L9020)
- [`number\decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L9423)
- [`number\decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L9862)
- [`number\decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L9333)
- [`number\decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L9338)
- [`number\decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L9343)
- [`number\decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L9348)
- [`number\decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L9353)
- [`number\decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L9358)
- [`number\decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L9474)
- [`number\decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L9479)
- [`number\decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L9971)
- [`number\decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9976)
- [`number\decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L9052)
- [`number\decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L9102)
- [`number\decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L9088)
- [`number\decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9301)
- [`number\decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L9436)
- [`number\decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L9409)
- [`number\decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10401)
- [`number\decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10451)
- [`number\decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10437)
- [`number\decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L9306)
- [`number\decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L9130)
- [`number\decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L9135)
- [`number\decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L9174)
- [`number\decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L9185)
- [`number\decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L9201)
- [`number\decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L9146)
- [`number\decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L10351)
- [`number\decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L10356)
- [`number\decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L9057)
- [`number\decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L9107)
- [`number\decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9311)
- [`number\decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10406)
- [`number\decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10456)
- [`number\decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L9316)
- [`number\decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L11250)
- [`number\decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L11255)
- [`number\decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L10928)
- [`number\decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L10933)
- [`number\decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L10938)
- [`number\decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L10468)
- [`number\decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L9033)
- [`number\decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L9070)
- [`number\decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L10943)
- [`number\decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L10948)
- [`number\decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L10953)
- [`number\decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L10958)
- [`number\decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L10963)
- [`number\decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L10479)
- [`number\decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L10968)
- [`number\decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L9225)
- [`number\decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L10973)
- [`number\decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L10978)
- [`number\decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L9396)
- [`number\decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L10369)
- [`number\decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L10419)
- [`number\decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L9230)
- [`number\decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L10983)
- [`number\decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L10387)
- [`number\decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L11349)
- [`number\decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L10492)
- [`number\decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L8909)
- [`number\decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L9038)
- [`number\decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L9075)
- [`number\decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L9235)
- [`number\decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10374)
- [`number\decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10424)
- [`number\decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L9240)
- [`number\decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L9157)
- [`number\decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L8961)
- [`number\decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L9162)
- [`number\decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L8966)


<a id="family-decimal128"></a>
### decimal128 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6225)
- [`number\decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5212)
- [`number\decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5155)
- [`number\decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5178)
- [`number\decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5183)
- [`number\decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5443)
- [`number\decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L6074)
- [`number\decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5289)
- [`number\decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6235)
- [`number\decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5347)
- [`number\decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5352)
- [`number\decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L5294)
- [`number\decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L5448)
- [`number\decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L5299)
- [`number\decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L5395)
- [`number\decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L5400)
- [`number\decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5659)
- [`number\decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5683)
- [`number\decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L5453)
- [`number\decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L5304)
- [`number\decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L5405)
- [`number\decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L5410)
- [`number\decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5078)
- [`number\decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L6588)
- [`number\decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L6541)
- [`number\decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L5043)
- [`number\decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L6546)


<a id="family-decimal32"></a>
### decimal32 format

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For `From*`, `arg1` is the destination number and `arg2` the source string/number. In `ToString`/`ToEngString`, `arg1` is the input number and `arg2` the output text buffer. |
| `arg3`, `arg4` | Additional representation parameters: context/rounding or a digit array for BCD/packed forms, according to the exact adapter signature. |

- [`number\decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5217)
- [`number\decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5188)
- [`number\decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5193)
- [`number\decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5458)
- [`number\decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5664)
- [`number\decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5309)
- [`number\decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6320)
- [`number\decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5357)
- [`number\decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5362)
- [`number\decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L5314)
- [`number\decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L5463)
- [`number\decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L5319)
- [`number\decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L5468)
- [`number\decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L5324)
- [`number\decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L6411)
- [`number\decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5083)
- [`number\decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L6593)
- [`number\decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L6556)
- [`number\decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L5048)
- [`number\decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L6561)


[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
