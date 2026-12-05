# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\decimal`.

Prepare the context before calculating: choose precision, exponent limits, rounding and error handling. After an operation, read accumulated status flags, save them or clear them before the next calculation sequence.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L5575) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L10031) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-context"></a>
## Contexts, memory and diagnostics


<a id="family-context"></a>
### Context and state

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | For `decContext*`, the context being modified/read. In `TestSavedStatus`, previously saved flags. |
| `arg2`, `arg3` | Mask/saved flags; `RestoreStatus` takes the value in `arg2` and mask in `arg3`. For `Default`, `arg2` selects a standard settings set. |

- [`number\decimal\decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L16096)
- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L16081)
- [`number\decimal\decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L16082)
- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L16085)
- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L16086)
- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L16094)
- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L16095)

<a id="example-capi_29b390a260c00729"></a>
#### Example: `number\decimal\decContextTestSavedStatus`

Check whether a saved status word contains any bits selected by a mask.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\decimal\decnumber\prepared\decContextTestSavedStatus(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | `5` — Saved status bitset. |
| `arg2` | `1` — Mask selecting the low bit. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L66)


<a id="family-decimal64"></a>
### decimal64 format

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L16107)
- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L16108)
- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L16109)
- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L16111)
- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L16152)
- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L16175)


<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string. |
| `result`, `a`, `dec` | Destination number, input number or mutable mpdecimal object. |
| `nmemb`, `size`, `nwords`, `ptr` | Element count, size in bytes/machine words and existing block for memory management. |
| `prec`, `ctx` | Precision in decimal digits and context holding rounding, exponent limits and status flags. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L16187)
- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L16188)
- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L16189)
- [`number\decimal\decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L16237)
- [`number\decimal\alloc`](../../docs/core_catalog/bindings/number.lm2#L16056)
- [`number\decimal\basiccontext`](../../docs/core_catalog/bindings/number.lm2#L16060)
- [`number\decimal\calloc`](../../docs/core_catalog/bindings/number.lm2#L16061)
- [`number\decimal\callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L16062)
- [`number\decimal\clear_flags`](../../docs/core_catalog/bindings/number.lm2#L16068)
- [`number\decimal\copy`](../../docs/core_catalog/bindings/number.lm2#L16076)
- [`number\decimal\copy_abs`](../../docs/core_catalog/bindings/number.lm2#L16077)
- [`number\decimal\copy_flags`](../../docs/core_catalog/bindings/number.lm2#L16078)
- [`number\decimal\copy_negate`](../../docs/core_catalog/bindings/number.lm2#L16079)
- [`number\decimal\defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L16361)
- [`number\decimal\del`](../../docs/core_catalog/bindings/number.lm2#L16362)
- [`number\decimal\dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L16363)
- [`number\decimal\etiny`](../../docs/core_catalog/bindings/number.lm2#L16374)
- [`number\decimal\etop`](../../docs/core_catalog/bindings/number.lm2#L16375)
- [`number\decimal\init`](../../docs/core_catalog/bindings/number.lm2#L16403)
- [`number\decimal\lsd`](../../docs/core_catalog/bindings/number.lm2#L16434)
- [`number\decimal\msd`](../../docs/core_catalog/bindings/number.lm2#L16445)
- [`number\decimal\msword`](../../docs/core_catalog/bindings/number.lm2#L16446)
- [`number\decimal\new`](../../docs/core_catalog/bindings/number.lm2#L16454)
- [`number\decimal\qcopy`](../../docs/core_catalog/bindings/number.lm2#L16480)
- [`number\decimal\qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L16481)
- [`number\decimal\qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L16482)
- [`number\decimal\qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L16483)
- [`number\decimal\qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L16484)
- [`number\decimal\qncopy`](../../docs/core_catalog/bindings/number.lm2#L16529)
- [`number\decimal\qnew`](../../docs/core_catalog/bindings/number.lm2#L16530)
- [`number\decimal\qnew_size`](../../docs/core_catalog/bindings/number.lm2#L16531)
- [`number\decimal\qresize`](../../docs/core_catalog/bindings/number.lm2#L16545)
- [`number\decimal\qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L16546)
- [`number\decimal\radix`](../../docs/core_catalog/bindings/number.lm2#L16591)
- [`number\decimal\realloc`](../../docs/core_catalog/bindings/number.lm2#L16592)
- [`number\decimal\resize`](../../docs/core_catalog/bindings/number.lm2#L16597)
- [`number\decimal\resize_zero`](../../docs/core_catalog/bindings/number.lm2#L16598)
- [`number\decimal\sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L16628)
- [`number\decimal\sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L16635)
- [`number\decimal\trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L16655)
- [`number\decimal\validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L16658)
- [`number\decimal\version`](../../docs/core_catalog/bindings/number.lm2#L16659)
- [`number\decimal\word_digits`](../../docs/core_catalog/bindings/number.lm2#L16660)

<a id="example-capi_f065b1982630f0cd"></a>
#### Example: `number\decimal\radix`

Query the arithmetic radix.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\decimal\mpdecimal\prepared\radix(request := activeRequest)
```

The example check expects: `10`.

[LMX example](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L63)


<a id="family-decimal128"></a>
### decimal128 format

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L16252)
- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L16253)
- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L16254)
- [`number\decimal\decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L16256)
- [`number\decimal\decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L16296)
- [`number\decimal\decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L16318)


<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L16329)
- [`number\decimal\decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L16338)


[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
