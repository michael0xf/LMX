# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Group: `number\decimal`.

Prepare the context before calculating: choose precision, exponent limits, rounding and error handling. After an operation, read accumulated status flags, save them or clear them before the next calculation sequence.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| decNumber | [Help](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_decnumber.lm3) | Decimal arithmetic with explicit precision, rounding and status contexts. |
| mpdecimal | [Help](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Arbitrary-precision decimal arithmetic controlled by explicit rounding and status contexts. |

<a id="purpose-context"></a>
## Contexts, memory and diagnostics


<a id="family-context"></a>
### Context and state

- `number\decimal\decContextZeroStatus`
- `number\decimal\decContextClearStatus`
- `number\decimal\decContextDefault`
- `number\decimal\decContextRestoreStatus`
- `number\decimal\decContextSaveStatus`
- `number\decimal\decContextTestSavedStatus`
- `number\decimal\decContextTestStatus`

<a id="example-capi_29b390a260c00729"></a>
#### Example: `number\decimal\decContextTestSavedStatus`

Check whether a saved status word contains any bits selected by a mask.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_decnumber\capi_29b390a260c00729(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | `5` — Saved status bitset. |
| `arg2` | `1` — Mask selecting the low bit. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L65)


<a id="family-decimal64"></a>
### decimal64 format

- `number\decimal\decDoubleCopy`
- `number\decimal\decDoubleCopyAbs`
- `number\decimal\decDoubleCopyNegate`
- `number\decimal\decDoubleDigits`
- `number\decimal\decDoubleRadix`
- `number\decimal\decDoubleVersion`


<a id="family-precision"></a>
### Configurable precision

- `number\decimal\decNumberCopy`
- `number\decimal\decNumberCopyAbs`
- `number\decimal\decNumberCopyNegate`
- `number\decimal\decNumberVersion`
- `number\decimal\mpd_alloc`
- `number\decimal\mpd_basiccontext`
- `number\decimal\mpd_calloc`
- `number\decimal\mpd_callocfunc_em`
- `number\decimal\mpd_clear_flags`
- `number\decimal\mpd_copy`
- `number\decimal\mpd_copy_abs`
- `number\decimal\mpd_copy_flags`
- `number\decimal\mpd_copy_negate`
- `number\decimal\mpd_defaultcontext`
- `number\decimal\mpd_del`
- `number\decimal\mpd_dflt_traphandler`
- `number\decimal\mpd_etiny`
- `number\decimal\mpd_etop`
- `number\decimal\mpd_init`
- `number\decimal\mpd_lsd`
- `number\decimal\mpd_msd`
- `number\decimal\mpd_msword`
- `number\decimal\mpd_new`
- `number\decimal\mpd_qcopy`
- `number\decimal\mpd_qcopy_abs`
- `number\decimal\mpd_qcopy_cxx`
- `number\decimal\mpd_qcopy_negate`
- `number\decimal\mpd_qcopy_sign`
- `number\decimal\mpd_qncopy`
- `number\decimal\mpd_qnew`
- `number\decimal\mpd_qnew_size`
- `number\decimal\mpd_qresize`
- `number\decimal\mpd_qresize_zero`
- `number\decimal\mpd_radix`
- `number\decimal\mpd_realloc`
- `number\decimal\mpd_resize`
- `number\decimal\mpd_resize_zero`
- `number\decimal\mpd_sh_alloc`
- `number\decimal\mpd_sizeinbase`
- `number\decimal\mpd_trail_zeros`
- `number\decimal\mpd_validate_lconv`
- `number\decimal\mpd_version`
- `number\decimal\mpd_word_digits`

<a id="example-capi_f065b1982630f0cd"></a>
#### Example: `number\decimal\mpd_radix`

Query the arithmetic radix.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_mpdecimal\capi_f065b1982630f0cd(request := activeRequest)
```

The example check expects: `10`.

[LMX example](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L62)


<a id="family-decimal128"></a>
### decimal128 format

- `number\decimal\decQuadCopy`
- `number\decimal\decQuadCopyAbs`
- `number\decimal\decQuadCopyNegate`
- `number\decimal\decQuadDigits`
- `number\decimal\decQuadRadix`
- `number\decimal\decQuadVersion`


<a id="family-decimal32"></a>
### decimal32 format

- `number\decimal\decSingleRadix`
- `number\decimal\decSingleVersion`


[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
