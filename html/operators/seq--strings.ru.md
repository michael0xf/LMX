# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_klib.lm3) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_stc.lm3) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-strings"></a>
## Строковые последовательности

Строковое представление задаёт диапазон без копирования, а изменяемая строка владеет своим буфером. Операции поиска и разбиения сохраняют эту разницу; cregex отдельно компилирует и применяет шаблон.

### Представления строк без копирования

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

### Регулярные выражения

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
#### Пример: `seq\cregex_captures`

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

[Пример на LMX](../../docs/core_catalog/bindings/base_stc.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/base_stc.help.lmx#L61)

### Изменяемые строки и объединение

- `seq\SDL_GetStringProperty` — Получить строковое свойство из группы.
- `seq\apr_array_pstrcat` — Создать в `apr_pool_t` строку из соединённых подстрок, на которые ссылаются элементы массива.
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
- `seq\kstrtok` — Разбить строку через `kstrtok()` подобно `strtok_r()`, сохраняя `str` неизменной; `str` и `sep` могут быть `NULL`.
- `seq\kvsprintf`
- `seq\lmx_klib_strdup`
- `seq\ncproplistaddstring`

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
