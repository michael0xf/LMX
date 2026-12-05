# Строковые последовательности

Строковые последовательности — библиотеки Apache APR, klib, netCDF, SDL 3 и STC.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2782) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| STC | [Справка](../../docs/core_catalog/bindings/base_stc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6913) | Типизированные контейнеры, строки, представления и регулярные выражения. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L9) | Массивы, таблицы и хеш-таблицы, связанные с пулами памяти APR. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L6017) | Таблицы типизированных свойств, сортировка и поиск элементов. |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L5798) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |

<a id="purpose-strings"></a>
## Строковые последовательности

Строковое представление задаёт диапазон без копирования, а изменяемая строка владеет своим буфером. Операции поиска и разбиения сохраняют эту разницу; cregex отдельно компилирует и применяет шаблон.

### Представления строк без копирования

| Аргументы | Назначение и использование |
| --- | --- |
| `self` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `sv`, `zs`, `str`, `x`, `y`, `self`, `it`, `sv1` | Строковые views, строка/подстрока поиска и разделитель. View ссылается на исходные байты; их сохраняют на время использования представления. |
| `u8pos`, `pos`, `u8len`, `len`, `n`, `p1`, `p2` | Позиция/длина среза. U8pos/u8len измеряют кодовые точки UTF-8, обычные позиции views — байтовые участки; p1/p2 задают границы. |

- [`seq\csview_advance`](../../docs/core_catalog/bindings/seq.lm2#L9742)
- [`seq\csview_begin`](../../docs/core_catalog/bindings/seq.lm2#L9743)
- [`seq\csview_clear`](../../docs/core_catalog/bindings/seq.lm2#L9744)
- [`seq\csview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L9745)
- [`seq\csview_contains`](../../docs/core_catalog/bindings/seq.lm2#L9746)
- [`seq\csview_end`](../../docs/core_catalog/bindings/seq.lm2#L9747)
- [`seq\csview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L9748)
- [`seq\csview_eq`](../../docs/core_catalog/bindings/seq.lm2#L9749)
- [`seq\csview_equals`](../../docs/core_catalog/bindings/seq.lm2#L9750)
- [`seq\csview_equals_sv`](../../docs/core_catalog/bindings/seq.lm2#L9751)
- [`seq\csview_find`](../../docs/core_catalog/bindings/seq.lm2#L9752)
- [`seq\csview_find_sv`](../../docs/core_catalog/bindings/seq.lm2#L9753)
- [`seq\csview_from`](../../docs/core_catalog/bindings/seq.lm2#L9754)
- [`seq\csview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L9756)
- [`seq\csview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L9757)
- [`seq\csview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L9758)
- [`seq\csview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L9759)
- [`seq\csview_iequals_sv`](../../docs/core_catalog/bindings/seq.lm2#L9760)
- [`seq\csview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L9761)
- [`seq\csview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L9762)
- [`seq\csview_next`](../../docs/core_catalog/bindings/seq.lm2#L9763)
- [`seq\csview_size`](../../docs/core_catalog/bindings/seq.lm2#L9764)
- [`seq\csview_slice`](../../docs/core_catalog/bindings/seq.lm2#L9765)
- [`seq\csview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L9766)
- [`seq\csview_subview`](../../docs/core_catalog/bindings/seq.lm2#L9767)
- [`seq\csview_subview_pro`](../../docs/core_catalog/bindings/seq.lm2#L9768)
- [`seq\csview_tail`](../../docs/core_catalog/bindings/seq.lm2#L9769)
- [`seq\csview_token`](../../docs/core_catalog/bindings/seq.lm2#L9770)
- [`seq\csview_trim`](../../docs/core_catalog/bindings/seq.lm2#L9771)
- [`seq\csview_trim_end`](../../docs/core_catalog/bindings/seq.lm2#L9772)
- [`seq\csview_trim_start`](../../docs/core_catalog/bindings/seq.lm2#L9773)
- [`seq\csview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L9774)
- [`seq\csview_u8_from`](../../docs/core_catalog/bindings/seq.lm2#L9775)
- [`seq\csview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L9776)
- [`seq\csview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L9777)
- [`seq\csview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L9778)
- [`seq\csview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L9779)
- [`seq\csview_with_n`](../../docs/core_catalog/bindings/seq.lm2#L9780)
- [`seq\zsview_advance`](../../docs/core_catalog/bindings/seq.lm2#L10007)
- [`seq\zsview_begin`](../../docs/core_catalog/bindings/seq.lm2#L10008)
- [`seq\zsview_clear`](../../docs/core_catalog/bindings/seq.lm2#L10009)
- [`seq\zsview_cmp`](../../docs/core_catalog/bindings/seq.lm2#L10010)
- [`seq\zsview_contains`](../../docs/core_catalog/bindings/seq.lm2#L10011)
- [`seq\zsview_end`](../../docs/core_catalog/bindings/seq.lm2#L10012)
- [`seq\zsview_ends_with`](../../docs/core_catalog/bindings/seq.lm2#L10013)
- [`seq\zsview_eq`](../../docs/core_catalog/bindings/seq.lm2#L10014)
- [`seq\zsview_equals`](../../docs/core_catalog/bindings/seq.lm2#L10015)
- [`seq\zsview_find`](../../docs/core_catalog/bindings/seq.lm2#L10016)
- [`seq\zsview_from`](../../docs/core_catalog/bindings/seq.lm2#L10017)
- [`seq\zsview_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L10018)
- [`seq\zsview_icmp`](../../docs/core_catalog/bindings/seq.lm2#L10020)
- [`seq\zsview_iends_with`](../../docs/core_catalog/bindings/seq.lm2#L10021)
- [`seq\zsview_ieq`](../../docs/core_catalog/bindings/seq.lm2#L10022)
- [`seq\zsview_iequals`](../../docs/core_catalog/bindings/seq.lm2#L10023)
- [`seq\zsview_is_empty`](../../docs/core_catalog/bindings/seq.lm2#L10024)
- [`seq\zsview_istarts_with`](../../docs/core_catalog/bindings/seq.lm2#L10025)
- [`seq\zsview_next`](../../docs/core_catalog/bindings/seq.lm2#L10026)
- [`seq\zsview_size`](../../docs/core_catalog/bindings/seq.lm2#L10027)
- [`seq\zsview_starts_with`](../../docs/core_catalog/bindings/seq.lm2#L10028)
- [`seq\zsview_subview`](../../docs/core_catalog/bindings/seq.lm2#L10029)
- [`seq\zsview_sv`](../../docs/core_catalog/bindings/seq.lm2#L10030)
- [`seq\zsview_tail`](../../docs/core_catalog/bindings/seq.lm2#L10031)
- [`seq\zsview_u8_at`](../../docs/core_catalog/bindings/seq.lm2#L10032)
- [`seq\zsview_u8_from_pos`](../../docs/core_catalog/bindings/seq.lm2#L10033)
- [`seq\zsview_u8_size`](../../docs/core_catalog/bindings/seq.lm2#L10034)
- [`seq\zsview_u8_subview`](../../docs/core_catalog/bindings/seq.lm2#L10035)
- [`seq\zsview_u8_tail`](../../docs/core_catalog/bindings/seq.lm2#L10036)
- [`seq\zsview_u8_valid`](../../docs/core_catalog/bindings/seq.lm2#L10037)

### Регулярные выражения

| Аргументы | Назначение и использование |
| --- | --- |
| `re`, `input`, `pattern`, `match`, `replace`, `count`, `transform`, `cflags` | Скомпилированный regex, шаблон/вход, массив совпадений и замена. Cflags/mflags/rflags разделяют настройки компиляции, поиска и замены; transform обрабатывает заменяемый фрагмент. |

- [`seq\cregex_captures`](../../docs/core_catalog/bindings/seq.lm2#L9725)
- [`seq\cregex_compile`](../../docs/core_catalog/bindings/seq.lm2#L9726)
- [`seq\cregex_compile_pro`](../../docs/core_catalog/bindings/seq.lm2#L9727)
- [`seq\cregex_drop`](../../docs/core_catalog/bindings/seq.lm2#L9728)
- [`seq\cregex_from`](../../docs/core_catalog/bindings/seq.lm2#L9729)
- [`seq\cregex_is_match`](../../docs/core_catalog/bindings/seq.lm2#L9730)
- [`seq\cregex_make`](../../docs/core_catalog/bindings/seq.lm2#L9731)
- [`seq\cregex_match`](../../docs/core_catalog/bindings/seq.lm2#L9732)
- [`seq\cregex_match_aio`](../../docs/core_catalog/bindings/seq.lm2#L9733)
- [`seq\cregex_match_next`](../../docs/core_catalog/bindings/seq.lm2#L9734)
- [`seq\cregex_match_next_sv`](../../docs/core_catalog/bindings/seq.lm2#L9735)
- [`seq\cregex_match_pro`](../../docs/core_catalog/bindings/seq.lm2#L9736)
- [`seq\cregex_match_sv`](../../docs/core_catalog/bindings/seq.lm2#L9737)
- [`seq\cregex_replace`](../../docs/core_catalog/bindings/seq.lm2#L9738)
- [`seq\cregex_replace_aio`](../../docs/core_catalog/bindings/seq.lm2#L9739)
- [`seq\cregex_replace_aio_pro`](../../docs/core_catalog/bindings/seq.lm2#L9740)
- [`seq\cregex_replace_pro`](../../docs/core_catalog/bindings/seq.lm2#L9741)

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

- [`seq\GetStringProperty`](../../docs/core_catalog/bindings/seq.lm2#L9577) — Получить строковое свойство из группы.
- [`seq\array_pstrcat`](../../docs/core_catalog/bindings/seq.lm2#L9596) — Создать в `apr_pool_t` строку из соединённых подстрок, на которые ссылаются элементы массива.
- [`seq\kgetline`](../../docs/core_catalog/bindings/seq.lm2#L9852)
- [`seq\kmemmem`](../../docs/core_catalog/bindings/seq.lm2#L9863)
- [`seq\kputc`](../../docs/core_catalog/bindings/seq.lm2#L9880)
- [`seq\kputc_`](../../docs/core_catalog/bindings/seq.lm2#L9881)
- [`seq\kputl`](../../docs/core_catalog/bindings/seq.lm2#L9882)
- [`seq\kputs`](../../docs/core_catalog/bindings/seq.lm2#L9883)
- [`seq\kputsn`](../../docs/core_catalog/bindings/seq.lm2#L9884)
- [`seq\kputsn_`](../../docs/core_catalog/bindings/seq.lm2#L9885)
- [`seq\kputuw`](../../docs/core_catalog/bindings/seq.lm2#L9886)
- [`seq\kputw`](../../docs/core_catalog/bindings/seq.lm2#L9887)
- [`seq\ks_len`](../../docs/core_catalog/bindings/seq.lm2#L9895)
- [`seq\ks_release`](../../docs/core_catalog/bindings/seq.lm2#L9896)
- [`seq\ks_resize`](../../docs/core_catalog/bindings/seq.lm2#L9897)
- [`seq\ks_str`](../../docs/core_catalog/bindings/seq.lm2#L9898)
- [`seq\ksplit`](../../docs/core_catalog/bindings/seq.lm2#L9909)
- [`seq\ksplit_core`](../../docs/core_catalog/bindings/seq.lm2#L9910)
- [`seq\ksprintf`](../../docs/core_catalog/bindings/seq.lm2#L9911)
- [`seq\kstrnstr`](../../docs/core_catalog/bindings/seq.lm2#L9912)
- [`seq\kstrstr`](../../docs/core_catalog/bindings/seq.lm2#L9913)
- [`seq\kstrtok`](../../docs/core_catalog/bindings/seq.lm2#L9914) — Разбить строку через `kstrtok()` подобно `strtok_r()`, сохраняя `str` неизменной; `str` и `sep` могут быть `NULL`.
- [`seq\kvsprintf`](../../docs/core_catalog/bindings/seq.lm2#L9932)
- [`seq\lmx_klib_strdup`](../../docs/core_catalog/bindings/seq.lm2#L9938)
- [`seq\ncproplistaddstring`](../../docs/core_catalog/bindings/seq.lm2#L9941)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
