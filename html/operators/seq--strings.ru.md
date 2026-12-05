# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2513) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6253) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5439) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5238) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-strings"></a>
## Строковые последовательности

Строковое представление задаёт диапазон без копирования, а изменяемая строка владеет своим буфером. Операции поиска и разбиения сохраняют эту разницу; cregex отдельно компилирует и применяет шаблон.

### Представления строк без копирования

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | Строковые views, строка/подстрока поиска и разделитель. View ссылается на исходные байты; их сохраняют на время использования представления. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Позиция/длина среза. U8pos/u8len измеряют кодовые точки UTF-8, обычные позиции views — байтовые участки; p1/p2 задают границы. |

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

### Регулярные выражения

| Аргументы | Назначение и использование |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | Скомпилированный regex, шаблон/вход, массив совпадений и замена. Cflags/mflags/rflags разделяют настройки компиляции, поиска и замены; transform обрабатывает заменяемый фрагмент. |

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
#### Пример: `seq\cregex_captures`

Подсчёт явных захватывающих групп в (a)(b).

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `re` | Объект `cregex`, успешно скомпилированный из точного шаблона `(a)(b)` с флагами по умолчанию. |

Условия примера:

- Проверьте успешность компиляции, сохраняйте программу регулярного выражения до завершения запроса и затем освободите её через `cregex_drop`.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/base_stc.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/base_stc.help.lmx#L62)

### Изменяемые строки и объединение

| Аргументы | Назначение и использование |
| --- | --- |
| `arr`, `plist`, `props` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `s`, `c`, `str`, `p`, `n`, `sep`, `delimiter`, `fmt` | Изменяемая строка/её источник с длиной, разделитель объединения или формат. Для чтения передают поток и функцию чтения; offsets хранит найденные позиции. |

- [`seq\GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L5577) — Получить строковое свойство из группы.
- [`seq\array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L92) — Создать в `apr_pool_t` строку из соединённых подстрок, на которые ссылаются элементы массива.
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
- [`seq\kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L3882) — Разбить строку через `kstrtok()` подобно `strtok_r()`, сохраняя `str` неизменной; `str` и `sep` могут быть `NULL`.
- [`seq\kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L3162)
- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L3858)
- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L5337)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
