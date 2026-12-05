# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | Строковые views, строка/подстрока поиска и разделитель. View ссылается на исходные байты; их сохраняют на время использования представления. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Позиция/длина среза. U8pos/u8len измеряют кодовые точки UTF-8, обычные позиции views — байтовые участки; p1/p2 задают границы. |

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

### Регулярные выражения

| Аргументы | Назначение и использование |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | Скомпилированный regex, шаблон/вход, массив совпадений и замена. Cflags/mflags/rflags разделяют настройки компиляции, поиска и замены; transform обрабатывает заменяемый фрагмент. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `arr`, `plist`, `props` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | Изменяемая строка/её источник с длиной, разделитель объединения или формат. Для чтения передают поток и функцию чтения; offsets хранит найденные позиции. |

- [`seq\SDL_GetStringProperty`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49851) — Получить строковое свойство из группы.
- [`seq\apr_array_pstrcat`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5262) — Создать в `apr_pool_t` строку из соединённых подстрок, на которые ссылаются элементы массива.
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
- [`seq\kstrtok`](../../docs/core_catalog/bindings/base_klib.lm3#L2979) — Разбить строку через `kstrtok()` подобно `strtok_r()`, сохраняя `str` неизменной; `str` и `sep` могут быть `NULL`.
- [`seq\kvsprintf`](../../docs/core_catalog/bindings/base_klib.lm3#L3188)
- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/base_klib.lm3#L3202)
- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3#L11630)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
