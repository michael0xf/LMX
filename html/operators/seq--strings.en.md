# String sequences

String sequences — the Apache APR, klib, netCDF, SDL 3 and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2513) | Containers, hash tables, strings, sorting and numerical utilities. |
| STC | [Help](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L6253) | Typed containers, strings, views and regular expressions. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L6) | Arrays, tables and hash tables associated with APR memory pools. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5439) | Typed property tables, sorting and element lookup. |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L5238) | Reading and writing scientific arrays, dimensions, variables and metadata. |

<a id="purpose-strings"></a>
## String sequences

A string view describes a range without copying, while a mutable string owns its buffer. Search and splitting preserve that distinction; cregex separately compiles and applies a pattern.

### String views without copying

| Arguments | Meaning and use |
| --- | --- |
| `self` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | String views, a searched string/substring and separator. A view refers to source bytes, which must remain valid while it is used. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Slice position/length. U8pos/u8len counts UTF-8 code points, while ordinary view positions select byte ranges; p1/p2 supplies boundaries. |

- [`seq\csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6325)
- [`seq\csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7249)
- [`seq\csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7254)
- [`seq\csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7351)
- [`seq\csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6497)
- [`seq\csview_end`](../../docs/core_catalog/bindings/seq.lm2#L7259)
- [`seq\csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6502)
- [`seq\csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7356)
- [`seq\csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6507)
- [`seq\csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L7051)
- [`seq\csview_find`](../../docs/core_catalog/bindings/seq.lm2#L6512)
- [`seq\csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L7067)
- [`seq\csview_from`](../../docs/core_catalog/bindings/seq.lm2#L7310)
- [`seq\csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7361)
- [`seq\csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6517)
- [`seq\csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7366)
- [`seq\csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6522)
- [`seq\csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L7056)
- [`seq\csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7010)
- [`seq\csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6527)
- [`seq\csview_next`](../../docs/core_catalog/bindings/seq.lm2#L7148)
- [`seq\csview_size`](../../docs/core_catalog/bindings/seq.lm2#L7015)
- [`seq\csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L6425)
- [`seq\csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6532)
- [`seq\csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6437)
- [`seq\csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L6449)
- [`seq\csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6341)
- [`seq\csview_token`](../../docs/core_catalog/bindings/seq.lm2#L6597)
- [`seq\csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L7020)
- [`seq\csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L7025)
- [`seq\csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L7030)
- [`seq\csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6363)
- [`seq\csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L6713)
- [`seq\csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7035)
- [`seq\csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6461)
- [`seq\csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6352)
- [`seq\csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7040)
- [`seq\csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L6687)
- [`seq\zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L6330)
- [`seq\zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L7269)
- [`seq\zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L7274)
- [`seq\zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L7371)
- [`seq\zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L6554)
- [`seq\zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L7279)
- [`seq\zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L6559)
- [`seq\zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L7376)
- [`seq\zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L6564)
- [`seq\zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L6543)
- [`seq\zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L7315)
- [`seq\zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6385)
- [`seq\zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L7381)
- [`seq\zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L6569)
- [`seq\zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L7386)
- [`seq\zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L6574)
- [`seq\zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L7077)
- [`seq\zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L6579)
- [`seq\zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L7153)
- [`seq\zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L7082)
- [`seq\zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L6584)
- [`seq\zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L6473)
- [`seq\zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L7087)
- [`seq\zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L6374)
- [`seq\zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L6407)
- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L6412)
- [`seq\zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L7092)
- [`seq\zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L6485)
- [`seq\zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L6396)
- [`seq\zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L7097)

### Regular expressions

| Arguments | Meaning and use |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | A compiled regex, pattern/input, match array and replacement. Cflags/mflags/rflags separates compile, match and replacement options; transform processes a replacement fragment. |

- [`seq\cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L7185)
- [`seq\cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L7224)
- [`seq\cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L6801)
- [`seq\cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L7190)
- [`seq\cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L7163)
- [`seq\cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L7201)
- [`seq\cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L6633)
- [`seq\cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L6826)
- [`seq\cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L6814)
- [`seq\cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L6831)
- [`seq\cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L6783)
- [`seq\cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L6845)
- [`seq\cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L6788)
- [`seq\cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L7213)
- [`seq\cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L7175)
- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L6755)
- [`seq\cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L6770)

<a id="example-capi_db858b3d4647e394"></a>
#### Example: `seq\cregex_captures`

Count the explicit capturing groups in (a)(b).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: seq\stc\prepared\cregex_captures(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `re` | A cregex successfully compiled from the exact pattern (a)(b) with default flags. |

Conditions of this example:

- Check compilation success and retain the regex program through the query; release it with cregex_drop afterward.

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/base_stc.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/base_stc.help.lmx#L62)

### Mutable strings and joining

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `plist`, `props` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | A mutable string/source and length, join separator or format. Reading takes a stream/read function; offsets stores found positions. |

- [`seq\GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5577) — Get a string property from a group of properties.
- [`seq\array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L92) — Generate a new string from the apr_pool_t containing the concatenated sequence of substrings referenced as elements within the array.
- [`seq\kgetline`](../../docs/core_catalog/bindings/seq.lm2#L2968)
- [`seq\kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L2929)
- [`seq\kputc`](../../docs/core_catalog/bindings/seq.lm2#L2592)
- [`seq\kputc_`](../../docs/core_catalog/bindings/seq.lm2#L2597)
- [`seq\kputl`](../../docs/core_catalog/bindings/seq.lm2#L2701)
- [`seq\kputs`](../../docs/core_catalog/bindings/seq.lm2#L3792)
- [`seq\kputsn`](../../docs/core_catalog/bindings/seq.lm2#L2897)
- [`seq\kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L2902)
- [`seq\kputuw`](../../docs/core_catalog/bindings/seq.lm2#L3295)
- [`seq\kputw`](../../docs/core_catalog/bindings/seq.lm2#L2602)
- [`seq\ks_len`](../../docs/core_catalog/bindings/seq.lm2#L3843)
- [`seq\ks_release`](../../docs/core_catalog/bindings/seq.lm2#L3848)
- [`seq\ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L3233)
- [`seq\ks_str`](../../docs/core_catalog/bindings/seq.lm2#L3853)
- [`seq\ksplit`](../../docs/core_catalog/bindings/seq.lm2#L2914)
- [`seq\ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L2943)
- [`seq\ksprintf`](../../docs/core_catalog/bindings/seq.lm2#L3020)
- [`seq\kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L3101)
- [`seq\kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L3870)
- [`seq\kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L3882) — kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL.
- [`seq\kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3162)
- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L3858)
- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L5337)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
