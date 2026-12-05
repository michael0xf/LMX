# String sequences

String sequences — the Apache APR, klib, netCDF, SDL 3 and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_klib.lm3) | Containers, hash tables, strings, sorting and numerical utilities. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_stc.lm3) | Typed containers, strings, views and regular expressions. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Arrays, tables and hash tables associated with APR memory pools. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-strings"></a>
## String sequences

A string view describes a range without copying, while a mutable string owns its buffer. Search and splitting preserve that distinction; cregex separately compiles and applies a pattern.

### String views without copying

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | String views, a searched string/substring and separator. A view refers to source bytes, which must remain valid while it is used. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Slice position/length. U8pos/u8len counts UTF-8 code points, while ordinary view positions select byte ranges; p1/p2 supplies boundaries. |

- [`seq\csview_advance`](../../docs/core_catalog/bindings/base_stc.lm3#L2144)
- [`seq\csview_begin`](../../docs/core_catalog/bindings/base_stc.lm3#L2157)
- [`seq\csview_clear`](../../docs/core_catalog/bindings/base_stc.lm3#L2169)
- [`seq\csview_cmp`](../../docs/core_catalog/bindings/base_stc.lm3#L2181)
- [`seq\csview_contains`](../../docs/core_catalog/bindings/base_stc.lm3#L2194)
- [`seq\csview_end`](../../docs/core_catalog/bindings/base_stc.lm3#L2207)
- [`seq\csview_ends_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2219)
- [`seq\csview_eq`](../../docs/core_catalog/bindings/base_stc.lm3#L2232)
- [`seq\csview_equals`](../../docs/core_catalog/bindings/base_stc.lm3#L2245)
- [`seq\csview_equals_sv`](../../docs/core_catalog/bindings/base_stc.lm3#L2258)
- [`seq\csview_find`](../../docs/core_catalog/bindings/base_stc.lm3#L2271)
- [`seq\csview_find_sv`](../../docs/core_catalog/bindings/base_stc.lm3#L2284)
- [`seq\csview_from`](../../docs/core_catalog/bindings/base_stc.lm3#L2297)
- [`seq\csview_icmp`](../../docs/core_catalog/bindings/base_stc.lm3#L2321)
- [`seq\csview_iends_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2334)
- [`seq\csview_ieq`](../../docs/core_catalog/bindings/base_stc.lm3#L2347)
- [`seq\csview_iequals`](../../docs/core_catalog/bindings/base_stc.lm3#L2360)
- [`seq\csview_iequals_sv`](../../docs/core_catalog/bindings/base_stc.lm3#L2373)
- [`seq\csview_is_empty`](../../docs/core_catalog/bindings/base_stc.lm3#L2386)
- [`seq\csview_istarts_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2398)
- [`seq\csview_next`](../../docs/core_catalog/bindings/base_stc.lm3#L2411)
- [`seq\csview_size`](../../docs/core_catalog/bindings/base_stc.lm3#L2423)
- [`seq\csview_slice`](../../docs/core_catalog/bindings/base_stc.lm3#L2435)
- [`seq\csview_starts_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2449)
- [`seq\csview_subview`](../../docs/core_catalog/bindings/base_stc.lm3#L2462)
- [`seq\csview_subview_pro`](../../docs/core_catalog/bindings/base_stc.lm3#L2476)
- [`seq\csview_tail`](../../docs/core_catalog/bindings/base_stc.lm3#L2490)
- [`seq\csview_token`](../../docs/core_catalog/bindings/base_stc.lm3#L2503)
- [`seq\csview_trim`](../../docs/core_catalog/bindings/base_stc.lm3#L2517)
- [`seq\csview_trim_end`](../../docs/core_catalog/bindings/base_stc.lm3#L2529)
- [`seq\csview_trim_start`](../../docs/core_catalog/bindings/base_stc.lm3#L2541)
- [`seq\csview_u8_at`](../../docs/core_catalog/bindings/base_stc.lm3#L2553)
- [`seq\csview_u8_from`](../../docs/core_catalog/bindings/base_stc.lm3#L2566)
- [`seq\csview_u8_size`](../../docs/core_catalog/bindings/base_stc.lm3#L2580)
- [`seq\csview_u8_subview`](../../docs/core_catalog/bindings/base_stc.lm3#L2592)
- [`seq\csview_u8_tail`](../../docs/core_catalog/bindings/base_stc.lm3#L2606)
- [`seq\csview_u8_valid`](../../docs/core_catalog/bindings/base_stc.lm3#L2619)
- [`seq\csview_with_n`](../../docs/core_catalog/bindings/base_stc.lm3#L2631)
- [`seq\zsview_advance`](../../docs/core_catalog/bindings/base_stc.lm3#L2644)
- [`seq\zsview_begin`](../../docs/core_catalog/bindings/base_stc.lm3#L2657)
- [`seq\zsview_clear`](../../docs/core_catalog/bindings/base_stc.lm3#L2669)
- [`seq\zsview_cmp`](../../docs/core_catalog/bindings/base_stc.lm3#L2681)
- [`seq\zsview_contains`](../../docs/core_catalog/bindings/base_stc.lm3#L2694)
- [`seq\zsview_end`](../../docs/core_catalog/bindings/base_stc.lm3#L2707)
- [`seq\zsview_ends_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2719)
- [`seq\zsview_eq`](../../docs/core_catalog/bindings/base_stc.lm3#L2732)
- [`seq\zsview_equals`](../../docs/core_catalog/bindings/base_stc.lm3#L2745)
- [`seq\zsview_find`](../../docs/core_catalog/bindings/base_stc.lm3#L2758)
- [`seq\zsview_from`](../../docs/core_catalog/bindings/base_stc.lm3#L2771)
- [`seq\zsview_from_pos`](../../docs/core_catalog/bindings/base_stc.lm3#L2783)
- [`seq\zsview_icmp`](../../docs/core_catalog/bindings/base_stc.lm3#L2808)
- [`seq\zsview_iends_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2821)
- [`seq\zsview_ieq`](../../docs/core_catalog/bindings/base_stc.lm3#L2834)
- [`seq\zsview_iequals`](../../docs/core_catalog/bindings/base_stc.lm3#L2847)
- [`seq\zsview_is_empty`](../../docs/core_catalog/bindings/base_stc.lm3#L2860)
- [`seq\zsview_istarts_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2872)
- [`seq\zsview_next`](../../docs/core_catalog/bindings/base_stc.lm3#L2885)
- [`seq\zsview_size`](../../docs/core_catalog/bindings/base_stc.lm3#L2897)
- [`seq\zsview_starts_with`](../../docs/core_catalog/bindings/base_stc.lm3#L2909)
- [`seq\zsview_subview`](../../docs/core_catalog/bindings/base_stc.lm3#L2922)
- [`seq\zsview_sv`](../../docs/core_catalog/bindings/base_stc.lm3#L2936)
- [`seq\zsview_tail`](../../docs/core_catalog/bindings/base_stc.lm3#L2948)
- [`seq\zsview_u8_at`](../../docs/core_catalog/bindings/base_stc.lm3#L2961)
- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/bindings/base_stc.lm3#L2974)
- [`seq\zsview_u8_size`](../../docs/core_catalog/bindings/base_stc.lm3#L2987)
- [`seq\zsview_u8_subview`](../../docs/core_catalog/bindings/base_stc.lm3#L2999)
- [`seq\zsview_u8_tail`](../../docs/core_catalog/bindings/base_stc.lm3#L3013)
- [`seq\zsview_u8_valid`](../../docs/core_catalog/bindings/base_stc.lm3#L3026)

### Regular expressions

| Arguments | Meaning and use |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | A compiled regex, pattern/input, match array and replacement. Cflags/mflags/rflags separates compile, match and replacement options; transform processes a replacement fragment. |

- [`seq\cregex_captures`](../../docs/core_catalog/bindings/base_stc.lm3#L1908)
- [`seq\cregex_compile`](../../docs/core_catalog/bindings/base_stc.lm3#L1920)
- [`seq\cregex_compile_pro`](../../docs/core_catalog/bindings/base_stc.lm3#L1933)
- [`seq\cregex_drop`](../../docs/core_catalog/bindings/base_stc.lm3#L1947)
- [`seq\cregex_from`](../../docs/core_catalog/bindings/base_stc.lm3#L1959)
- [`seq\cregex_is_match`](../../docs/core_catalog/bindings/base_stc.lm3#L1971)
- [`seq\cregex_make`](../../docs/core_catalog/bindings/base_stc.lm3#L1984)
- [`seq\cregex_match`](../../docs/core_catalog/bindings/base_stc.lm3#L1997)
- [`seq\cregex_match_aio`](../../docs/core_catalog/bindings/base_stc.lm3#L2011)
- [`seq\cregex_match_next`](../../docs/core_catalog/bindings/base_stc.lm3#L2025)
- [`seq\cregex_match_next_sv`](../../docs/core_catalog/bindings/base_stc.lm3#L2039)
- [`seq\cregex_match_pro`](../../docs/core_catalog/bindings/base_stc.lm3#L2053)
- [`seq\cregex_match_sv`](../../docs/core_catalog/bindings/base_stc.lm3#L2068)
- [`seq\cregex_replace`](../../docs/core_catalog/bindings/base_stc.lm3#L2082)
- [`seq\cregex_replace_aio`](../../docs/core_catalog/bindings/base_stc.lm3#L2096)
- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/bindings/base_stc.lm3#L2110)
- [`seq\cregex_replace_pro`](../../docs/core_catalog/bindings/base_stc.lm3#L2127)

<a id="example-capi_db858b3d4647e394"></a>
#### Example: `seq\cregex_captures`

Count the explicit capturing groups in (a)(b).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_stc\capi_db858b3d4647e394(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `re` | A cregex successfully compiled from the exact pattern (a)(b) with default flags. |

Conditions of this example:

- Check compilation success and retain the regex program through the query; release it with cregex_drop afterward.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/base_stc.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/base_stc.help.lmx#L61)

### Mutable strings and joining

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `plist`, `props` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | A mutable string/source and length, join separator or format. Reading takes a stream/read function; offsets stores found positions. |

- [`seq\SDL_GetStringProperty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49851) — Get a string property from a group of properties.
- [`seq\apr_array_pstrcat`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5262) — Generate a new string from the apr_pool_t containing the concatenated sequence of substrings referenced as elements within the array.
- [`seq\kgetline`](../../docs/core_catalog/bindings/base_klib.lm3#L2163)
- [`seq\kmemmem`](../../docs/core_catalog/bindings/base_klib.lm3#L2300)
- [`seq\kputc`](../../docs/core_catalog/bindings/base_klib.lm3#L2529)
- [`seq\kputc_`](../../docs/core_catalog/bindings/base_klib.lm3#L2542)
- [`seq\kputl`](../../docs/core_catalog/bindings/base_klib.lm3#L2555)
- [`seq\kputs`](../../docs/core_catalog/bindings/base_klib.lm3#L2568)
- [`seq\kputsn`](../../docs/core_catalog/bindings/base_klib.lm3#L2581)
- [`seq\kputsn_`](../../docs/core_catalog/bindings/base_klib.lm3#L2595)
- [`seq\kputuw`](../../docs/core_catalog/bindings/base_klib.lm3#L2609)
- [`seq\kputw`](../../docs/core_catalog/bindings/base_klib.lm3#L2622)
- [`seq\ks_len`](../../docs/core_catalog/bindings/base_klib.lm3#L2724)
- [`seq\ks_release`](../../docs/core_catalog/bindings/base_klib.lm3#L2736)
- [`seq\ks_resize`](../../docs/core_catalog/bindings/base_klib.lm3#L2748)
- [`seq\ks_str`](../../docs/core_catalog/bindings/base_klib.lm3#L2761)
- [`seq\ksplit`](../../docs/core_catalog/bindings/base_klib.lm3#L2907)
- [`seq\ksplit_core`](../../docs/core_catalog/bindings/base_klib.lm3#L2921)
- [`seq\ksprintf`](../../docs/core_catalog/bindings/base_klib.lm3#L2936)
- [`seq\kstrnstr`](../../docs/core_catalog/bindings/base_klib.lm3#L2950)
- [`seq\kstrstr`](../../docs/core_catalog/bindings/base_klib.lm3#L2965)
- [`seq\kstrtok`](../../docs/core_catalog/bindings/base_klib.lm3#L2979) — kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL.
- [`seq\kvsprintf`](../../docs/core_catalog/bindings/base_klib.lm3#L3188)
- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/base_klib.lm3#L3202)
- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11630)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
