# Contexts, memory and diagnostics

Contexts, memory and diagnostics — the decNumber and mpdecimal libraries.

[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `arg1` | For `decContext*`, the context being modified/read. In `TestSavedStatus`, previously saved flags. |
| `arg2`, `arg3` | Mask/saved flags; `RestoreStatus` takes the value in `arg2` and mask in `arg3`. For `Default`, `arg2` selects a standard settings set. |

- [`number\decimal\decContextZeroStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2721)
- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2529)
- [`number\decimal\decContextDefault`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2542)
- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2579)
- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2593)
- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2695)
- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2708)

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

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2872)
- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2885)
- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2898)
- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2925)
- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3477)
- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3799)


<a id="family-precision"></a>
### Configurable precision

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string. |
| `result`, `a`, `dec` | Destination number, input number or mutable mpdecimal object. |
| `nmemb`, `size`, `nwords`, `ptr` | Element count, size in bytes/machine words and existing block for memory management. |
| `prec`, `ctx` | Precision in decimal digits and context holding rounding, exponent limits and status flags. |
| `status` | Result-status flags for quiet `mpd_q*` forms; ordinary forms update the context status. |

- [`number\decimal\decNumberCopy`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3966)
- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3979)
- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3992)
- [`number\decimal\decNumberVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4672)
- [`number\decimal\mpd_alloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3208)
- [`number\decimal\mpd_basiccontext`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3260)
- [`number\decimal\mpd_calloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3272)
- [`number\decimal\mpd_callocfunc_em`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3285)
- [`number\decimal\mpd_clear_flags`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3368)
- [`number\decimal\mpd_copy`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3478)
- [`number\decimal\mpd_copy_abs`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3492)
- [`number\decimal\mpd_copy_flags`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3506)
- [`number\decimal\mpd_copy_negate`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3519)
- [`number\decimal\mpd_defaultcontext`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3548)
- [`number\decimal\mpd_del`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3560)
- [`number\decimal\mpd_dflt_traphandler`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3572)
- [`number\decimal\mpd_etiny`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3732)
- [`number\decimal\mpd_etop`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3744)
- [`number\decimal\mpd_init`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4119)
- [`number\decimal\mpd_lsd`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4504)
- [`number\decimal\mpd_msd`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4657)
- [`number\decimal\mpd_msword`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4669)
- [`number\decimal\mpd_new`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4786)
- [`number\decimal\mpd_qcopy`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5175)
- [`number\decimal\mpd_qcopy_abs`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5189)
- [`number\decimal\mpd_qcopy_cxx`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5203)
- [`number\decimal\mpd_qcopy_negate`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5216)
- [`number\decimal\mpd_qcopy_sign`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5230)
- [`number\decimal\mpd_qncopy`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5921)
- [`number\decimal\mpd_qnew`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5933)
- [`number\decimal\mpd_qnew_size`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5944)
- [`number\decimal\mpd_qresize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6161)
- [`number\decimal\mpd_qresize_zero`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6175)
- [`number\decimal\mpd_radix`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6840)
- [`number\decimal\mpd_realloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6851)
- [`number\decimal\mpd_resize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6925)
- [`number\decimal\mpd_resize_zero`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6939)
- [`number\decimal\mpd_sh_alloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7332)
- [`number\decimal\mpd_sizeinbase`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7431)
- [`number\decimal\mpd_trail_zeros`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7715)
- [`number\decimal\mpd_validate_lconv`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7754)
- [`number\decimal\mpd_version`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7766)
- [`number\decimal\mpd_word_digits`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7777)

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

**Arguments:** `arg1`, `arg2` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decQuadCopy`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4879)
- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4892)
- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4905)
- [`number\decimal\decQuadDigits`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4932)
- [`number\decimal\decQuadRadix`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5470)
- [`number\decimal\decQuadVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5779)


<a id="family-decimal32"></a>
### decimal32 format

**Arguments:** `arg1` — In `Copy*`, `arg1` is destination and `arg2` source. `Digits`/`Radix` inspect `arg1`; `Version` takes no arguments and returns a version string.

- [`number\decimal\decSingleRadix`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5926)
- [`number\decimal\decSingleVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6046)


[All operator groups](../operators.en.md) · [Decimal arithmetic](number-decimal.en.md)
