# String sequences

String sequences — the Apache APR, klib, netCDF, SDL 3 and STC libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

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

- `seq\csview_advance`
- `seq\csview_begin`
- `seq\csview_clear`
- `seq\csview_cmp`
- `seq\csview_contains`
- `seq\csview_end`
- `seq\csview_ends_with`
- `seq\csview_eq`
- `seq\csview_equals`
- `seq\csview_equals_sv`
- `seq\csview_find`
- `seq\csview_find_sv`
- `seq\csview_from`
- `seq\csview_icmp`
- `seq\csview_iends_with`
- `seq\csview_ieq`
- `seq\csview_iequals`
- `seq\csview_iequals_sv`
- `seq\csview_is_empty`
- `seq\csview_istarts_with`
- `seq\csview_next`
- `seq\csview_size`
- `seq\csview_slice`
- `seq\csview_starts_with`
- `seq\csview_subview`
- `seq\csview_subview_pro`
- `seq\csview_tail`
- `seq\csview_token`
- `seq\csview_trim`
- `seq\csview_trim_end`
- `seq\csview_trim_start`
- `seq\csview_u8_at`
- `seq\csview_u8_from`
- `seq\csview_u8_size`
- `seq\csview_u8_subview`
- `seq\csview_u8_tail`
- `seq\csview_u8_valid`
- `seq\csview_with_n`
- `seq\zsview_advance`
- `seq\zsview_begin`
- `seq\zsview_clear`
- `seq\zsview_cmp`
- `seq\zsview_contains`
- `seq\zsview_end`
- `seq\zsview_ends_with`
- `seq\zsview_eq`
- `seq\zsview_equals`
- `seq\zsview_find`
- `seq\zsview_from`
- `seq\zsview_from_pos`
- `seq\zsview_icmp`
- `seq\zsview_iends_with`
- `seq\zsview_ieq`
- `seq\zsview_iequals`
- `seq\zsview_is_empty`
- `seq\zsview_istarts_with`
- `seq\zsview_next`
- `seq\zsview_size`
- `seq\zsview_starts_with`
- `seq\zsview_subview`
- `seq\zsview_sv`
- `seq\zsview_tail`
- `seq\zsview_u8_at`
- `seq\zsview_u8_from_pos`
- `seq\zsview_u8_size`
- `seq\zsview_u8_subview`
- `seq\zsview_u8_tail`
- `seq\zsview_u8_valid`

### Regular expressions

- `seq\cregex_captures`
- `seq\cregex_compile`
- `seq\cregex_compile_pro`
- `seq\cregex_drop`
- `seq\cregex_from`
- `seq\cregex_is_match`
- `seq\cregex_make`
- `seq\cregex_match`
- `seq\cregex_match_aio`
- `seq\cregex_match_next`
- `seq\cregex_match_next_sv`
- `seq\cregex_match_pro`
- `seq\cregex_match_sv`
- `seq\cregex_replace`
- `seq\cregex_replace_aio`
- `seq\cregex_replace_aio_pro`
- `seq\cregex_replace_pro`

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

- `seq\SDL_GetStringProperty` — Get a string property from a group of properties.
- `seq\apr_array_pstrcat` — Generate a new string from the apr_pool_t containing the concatenated sequence of substrings referenced as elements within the array.
- `seq\kgetline`
- `seq\kmemmem`
- `seq\kputc`
- `seq\kputc_`
- `seq\kputl`
- `seq\kputs`
- `seq\kputsn`
- `seq\kputsn_`
- `seq\kputuw`
- `seq\kputw`
- `seq\ks_len`
- `seq\ks_release`
- `seq\ks_resize`
- `seq\ks_str`
- `seq\ksplit`
- `seq\ksplit_core`
- `seq\ksprintf`
- `seq\kstrnstr`
- `seq\kstrstr`
- `seq\kstrtok` — kstrtok() is similar to strtok_r() except that str is not modified and both str and sep can be NULL.
- `seq\kvsprintf`
- `seq\lmx_klib_strdup`
- `seq\ncproplistaddstring`

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
