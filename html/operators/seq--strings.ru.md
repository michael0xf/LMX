# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_klib.lmx) |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stc.lm3) | [Каталог](../../docs/core_catalog/catalog/base_stc.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx) |

<a id="purpose-strings"></a>
## Строковые последовательности

- [`seq\SDL_GetStringProperty`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5327) — Получить строковое свойство из группы.
- [`seq\apr_array_pstrcat`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L262) — Создать в `apr_pool_t` строку из соединённых подстрок, на которые ссылаются элементы массива.
- [`seq\cregex_captures`](../../docs/core_catalog/catalog/base_stc.lmx#L401)
- [`seq\cregex_compile`](../../docs/core_catalog/catalog/base_stc.lmx#L402)
- [`seq\cregex_compile_pro`](../../docs/core_catalog/catalog/base_stc.lmx#L403)
- [`seq\cregex_drop`](../../docs/core_catalog/catalog/base_stc.lmx#L404)
- [`seq\cregex_from`](../../docs/core_catalog/catalog/base_stc.lmx#L405)
- [`seq\cregex_is_match`](../../docs/core_catalog/catalog/base_stc.lmx#L406)
- [`seq\cregex_make`](../../docs/core_catalog/catalog/base_stc.lmx#L407)
- [`seq\cregex_match`](../../docs/core_catalog/catalog/base_stc.lmx#L408)
- [`seq\cregex_match_aio`](../../docs/core_catalog/catalog/base_stc.lmx#L409)
- [`seq\cregex_match_next`](../../docs/core_catalog/catalog/base_stc.lmx#L410)
- [`seq\cregex_match_next_sv`](../../docs/core_catalog/catalog/base_stc.lmx#L411)
- [`seq\cregex_match_pro`](../../docs/core_catalog/catalog/base_stc.lmx#L412)
- [`seq\cregex_match_sv`](../../docs/core_catalog/catalog/base_stc.lmx#L413)
- [`seq\cregex_replace`](../../docs/core_catalog/catalog/base_stc.lmx#L414)
- [`seq\cregex_replace_aio`](../../docs/core_catalog/catalog/base_stc.lmx#L415)
- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/catalog/base_stc.lmx#L416)
- [`seq\cregex_replace_pro`](../../docs/core_catalog/catalog/base_stc.lmx#L417)
- [`seq\csview_advance`](../../docs/core_catalog/catalog/base_stc.lmx#L567)
- [`seq\csview_begin`](../../docs/core_catalog/catalog/base_stc.lmx#L568)
- [`seq\csview_clear`](../../docs/core_catalog/catalog/base_stc.lmx#L569)
- [`seq\csview_cmp`](../../docs/core_catalog/catalog/base_stc.lmx#L571)
- [`seq\csview_contains`](../../docs/core_catalog/catalog/base_stc.lmx#L572)
- [`seq\csview_end`](../../docs/core_catalog/catalog/base_stc.lmx#L574)
- [`seq\csview_ends_with`](../../docs/core_catalog/catalog/base_stc.lmx#L575)
- [`seq\csview_eq`](../../docs/core_catalog/catalog/base_stc.lmx#L576)
- [`seq\csview_equals`](../../docs/core_catalog/catalog/base_stc.lmx#L577)
- [`seq\csview_equals_sv`](../../docs/core_catalog/catalog/base_stc.lmx#L578)
- [`seq\csview_find`](../../docs/core_catalog/catalog/base_stc.lmx#L579)
- [`seq\csview_find_sv`](../../docs/core_catalog/catalog/base_stc.lmx#L580)
- [`seq\csview_from`](../../docs/core_catalog/catalog/base_stc.lmx#L581)
- [`seq\csview_icmp`](../../docs/core_catalog/catalog/base_stc.lmx#L583)
- [`seq\csview_iends_with`](../../docs/core_catalog/catalog/base_stc.lmx#L584)
- [`seq\csview_ieq`](../../docs/core_catalog/catalog/base_stc.lmx#L585)
- [`seq\csview_iequals`](../../docs/core_catalog/catalog/base_stc.lmx#L586)
- [`seq\csview_iequals_sv`](../../docs/core_catalog/catalog/base_stc.lmx#L587)
- [`seq\csview_is_empty`](../../docs/core_catalog/catalog/base_stc.lmx#L589)
- [`seq\csview_istarts_with`](../../docs/core_catalog/catalog/base_stc.lmx#L590)
- [`seq\csview_next`](../../docs/core_catalog/catalog/base_stc.lmx#L591)
- [`seq\csview_size`](../../docs/core_catalog/catalog/base_stc.lmx#L592)
- [`seq\csview_slice`](../../docs/core_catalog/catalog/base_stc.lmx#L593)
- [`seq\csview_starts_with`](../../docs/core_catalog/catalog/base_stc.lmx#L594)
- [`seq\csview_subview`](../../docs/core_catalog/catalog/base_stc.lmx#L595)
- [`seq\csview_subview_pro`](../../docs/core_catalog/catalog/base_stc.lmx#L596)
- [`seq\csview_tail`](../../docs/core_catalog/catalog/base_stc.lmx#L597)
- [`seq\csview_token`](../../docs/core_catalog/catalog/base_stc.lmx#L598)
- [`seq\csview_trim`](../../docs/core_catalog/catalog/base_stc.lmx#L599)
- [`seq\csview_trim_end`](../../docs/core_catalog/catalog/base_stc.lmx#L600)
- [`seq\csview_trim_start`](../../docs/core_catalog/catalog/base_stc.lmx#L601)
- [`seq\csview_u8_at`](../../docs/core_catalog/catalog/base_stc.lmx#L602)
- [`seq\csview_u8_from`](../../docs/core_catalog/catalog/base_stc.lmx#L603)
- [`seq\csview_u8_size`](../../docs/core_catalog/catalog/base_stc.lmx#L604)
- [`seq\csview_u8_subview`](../../docs/core_catalog/catalog/base_stc.lmx#L605)
- [`seq\csview_u8_tail`](../../docs/core_catalog/catalog/base_stc.lmx#L606)
- [`seq\csview_u8_valid`](../../docs/core_catalog/catalog/base_stc.lmx#L607)
- [`seq\csview_with_n`](../../docs/core_catalog/catalog/base_stc.lmx#L608)
- [`seq\kgetline`](../../docs/core_catalog/catalog/base_klib.lmx#L330)
- [`seq\kmemmem`](../../docs/core_catalog/catalog/base_klib.lmx#L391)
- [`seq\kputc`](../../docs/core_catalog/catalog/base_klib.lmx#L424)
- [`seq\kputc_`](../../docs/core_catalog/catalog/base_klib.lmx#L425)
- [`seq\kputl`](../../docs/core_catalog/catalog/base_klib.lmx#L426)
- [`seq\kputs`](../../docs/core_catalog/catalog/base_klib.lmx#L427)
- [`seq\kputsn`](../../docs/core_catalog/catalog/base_klib.lmx#L428)
- [`seq\kputsn_`](../../docs/core_catalog/catalog/base_klib.lmx#L429)
- [`seq\kputuw`](../../docs/core_catalog/catalog/base_klib.lmx#L430)
- [`seq\kputw`](../../docs/core_catalog/catalog/base_klib.lmx#L431)
- [`seq\ks_len`](../../docs/core_catalog/catalog/base_klib.lmx#L464)
- [`seq\ks_release`](../../docs/core_catalog/catalog/base_klib.lmx#L468)
- [`seq\ks_resize`](../../docs/core_catalog/catalog/base_klib.lmx#L469)
- [`seq\ks_str`](../../docs/core_catalog/catalog/base_klib.lmx#L472)
- [`seq\ksplit`](../../docs/core_catalog/catalog/base_klib.lmx#L485)
- [`seq\ksplit_core`](../../docs/core_catalog/catalog/base_klib.lmx#L486)
- [`seq\ksprintf`](../../docs/core_catalog/catalog/base_klib.lmx#L487)
- [`seq\kstrnstr`](../../docs/core_catalog/catalog/base_klib.lmx#L488)
- [`seq\kstrstr`](../../docs/core_catalog/catalog/base_klib.lmx#L489)
- [`seq\kstrtok`](../../docs/core_catalog/catalog/base_klib.lmx#L490) — Разбить строку через `kstrtok()` подобно `strtok_r()`, сохраняя `str` неизменной; `str` и `sep` могут быть `NULL`.
- [`seq\kvsprintf`](../../docs/core_catalog/catalog/base_klib.lmx#L521)
- [`seq\lmx_klib_strdup`](../../docs/core_catalog/catalog/base_klib.lmx#L522)
- [`seq\ncproplistaddstring`](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx#L640)
- [`seq\zsview_advance`](../../docs/core_catalog/catalog/base_stc.lmx#L657)
- [`seq\zsview_begin`](../../docs/core_catalog/catalog/base_stc.lmx#L658)
- [`seq\zsview_clear`](../../docs/core_catalog/catalog/base_stc.lmx#L659)
- [`seq\zsview_cmp`](../../docs/core_catalog/catalog/base_stc.lmx#L661)
- [`seq\zsview_contains`](../../docs/core_catalog/catalog/base_stc.lmx#L662)
- [`seq\zsview_end`](../../docs/core_catalog/catalog/base_stc.lmx#L664)
- [`seq\zsview_ends_with`](../../docs/core_catalog/catalog/base_stc.lmx#L665)
- [`seq\zsview_eq`](../../docs/core_catalog/catalog/base_stc.lmx#L666)
- [`seq\zsview_equals`](../../docs/core_catalog/catalog/base_stc.lmx#L667)
- [`seq\zsview_find`](../../docs/core_catalog/catalog/base_stc.lmx#L668)
- [`seq\zsview_from`](../../docs/core_catalog/catalog/base_stc.lmx#L669)
- [`seq\zsview_from_pos`](../../docs/core_catalog/catalog/base_stc.lmx#L670)
- [`seq\zsview_icmp`](../../docs/core_catalog/catalog/base_stc.lmx#L672)
- [`seq\zsview_iends_with`](../../docs/core_catalog/catalog/base_stc.lmx#L673)
- [`seq\zsview_ieq`](../../docs/core_catalog/catalog/base_stc.lmx#L674)
- [`seq\zsview_iequals`](../../docs/core_catalog/catalog/base_stc.lmx#L675)
- [`seq\zsview_is_empty`](../../docs/core_catalog/catalog/base_stc.lmx#L677)
- [`seq\zsview_istarts_with`](../../docs/core_catalog/catalog/base_stc.lmx#L678)
- [`seq\zsview_next`](../../docs/core_catalog/catalog/base_stc.lmx#L679)
- [`seq\zsview_size`](../../docs/core_catalog/catalog/base_stc.lmx#L680)
- [`seq\zsview_starts_with`](../../docs/core_catalog/catalog/base_stc.lmx#L681)
- [`seq\zsview_subview`](../../docs/core_catalog/catalog/base_stc.lmx#L682)
- [`seq\zsview_sv`](../../docs/core_catalog/catalog/base_stc.lmx#L683)
- [`seq\zsview_tail`](../../docs/core_catalog/catalog/base_stc.lmx#L684)
- [`seq\zsview_u8_at`](../../docs/core_catalog/catalog/base_stc.lmx#L686)
- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/catalog/base_stc.lmx#L687)
- [`seq\zsview_u8_size`](../../docs/core_catalog/catalog/base_stc.lmx#L688)
- [`seq\zsview_u8_subview`](../../docs/core_catalog/catalog/base_stc.lmx#L689)
- [`seq\zsview_u8_tail`](../../docs/core_catalog/catalog/base_stc.lmx#L690)
- [`seq\zsview_u8_valid`](../../docs/core_catalog/catalog/base_stc.lmx#L691)

<a id="example-capi_db858b3d4647e394"></a>
### Пример: `seq\cregex_captures`

Подсчёт явных захватывающих групп в (a)(b).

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `re` | Объект `cregex`, успешно скомпилированный из точного шаблона `(a)(b)` с флагами по умолчанию. |

Условия примера:

- Проверьте успешность компиляции, сохраняйте программу регулярного выражения до завершения запроса и затем освободите её через `cregex_drop`.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_stc.help.lmx)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
