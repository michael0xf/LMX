# xlsxio:xlsxio — справка по методам

Закреплённая версия исходников: `0.2.37`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_11a525c6caed3e82"></a>
## `xlsxioread_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_close ( xlsxioreader handle )
```

закрыть файл .xlsx

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxioread_open()

**Форма вызова [`xlsxioread_close`](../document.lm2#L106168):**

```lm2
document\sheet\xlsxio\xlsxioread_close(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-646)

Источник: [xlsxio_read.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L120) · [xlsxio_read.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L124)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_2eb5cd088f181547"></a>
## `xlsxioread_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XLSXIOCHAR` | memory, которую нужно освободить |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_free ( XLSXIOCHAR * data )
```

свободная memory, выделенная библиотекой

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxioread_sheet_next_cell()
са: xlsxioread_sheet_next_cell_string()

**Форма вызова [`xlsxioread_free`](../document.lm2#L106094):**

```lm2
document\sheet\xlsxio\xlsxioread_free(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1650)

Источник: [xlsxio_read.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L315) · [xlsxio_read.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L320)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_0e69d1224d59f5f8"></a>
## `xlsxioread_get_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pmajor` | `@int` | pointer на integer, которое получит основной номер версии |
| `pminor` | `@int` | pointer на integer, которое получит дополнительный номер версии |
| `pmicro` | `@int` | pointer на integer, которое получит номер микроверсии |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_get_version ( int * pmajor , int * pminor , int * pmicro )
```

получить версию xlsxio_write

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_get_version_string()

**Форма вызова [`xlsxioread_get_version`](../document.lm2#L106109):**

```lm2
document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-140)

Источник: [xlsxio_read.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L80) · [xlsxio_read.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L86)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1c4ef32bf739d583"></a>
## `xlsxioread_get_version_string`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_get_version_string ( )
```

получить string версии xlsxio_write

**Результат:** string версии

са: xlsxiowrite_get_version()

**Форма вызова `xlsxioread_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [xlsxio_read.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-150)

Источник: [xlsxio_read.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L88) · [xlsxio_read.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L92)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_e87ef7dcf5091c48"></a>
## `xlsxioread_list_sheets`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |
| `callback` | `xlsxioread_list_sheets_callback_fn` | callback, вызываемая для каждого листа |
| `callbackdata` | `@` | пользовательские данные, переданные в quickmail_add_body_custom/quickmail_add_attachment_custom |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_list_sheets ( xlsxioreader handle , xlsxioread_list_sheets_callback_fn callback , void * callbackdata )
```

список листов в файле .xlsx

перечислить все рабочие листы

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxioread_list_sheets_callback_fn

**Форма вызова [`xlsxioread_list_sheets`](../document.lm2#L105930):**

```lm2
document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-804)

Источник: [xlsxio_read.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_read.c#L803) · [xlsxio_read.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L136) · [xlsxio_read.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L142)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_210bdec5f25235a8"></a>
## `xlsxioread_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | путь к файлу .xlsx, который нужно открыть |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open ( const char * filename )
```

открыть файл .xlsx

**Результат:** прочитать handle object .xlsx или NULL при ошибке

са: xlsxioread_close()

**Форма вызова [`xlsxioread_open`](../document.lm2#L105848):**

```lm2
document\sheet\xlsxio\xlsxioread_open(input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-379)

Источник: [xlsxio_read.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L97) · [xlsxio_read.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L102)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c8d6d5641837eaad"></a>
## `xlsxioread_open_filehandle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filehandle` | `int` | file handle .xlsx, открытого с доступом на чтение в двоичном режиме |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_filehandle ( int filehandle )
```

открыть файл .xlsx

**Результат:** прочитать handle object .xlsx или NULL при ошибке

са: xlsxioread_close()

**Форма вызова [`xlsxioread_open_filehandle`](../document.lm2#L105860):**

```lm2
document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-464)

Источник: [xlsxio_read.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L104) · [xlsxio_read.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L109)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_107dec41e596c56e"></a>
## `xlsxioread_open_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | buffer memory, содержащий файл .xlsx (данные должны оставаться действительными до тех пор, пока вызываются любые function xlsxioread_) |
| `datalen` | `uint64_t` | размер buffer memory, содержащего файл .xlsx |
| `freedata` | `int` | если ненулевые данные будут освобождены xlsxioread_close() |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_memory ( void * data , uint64_t datalen , int freedata )
```

открыть .xlsx из buffer memory

**Результат:** прочитать handle object .xlsx или NULL при ошибке

са: xlsxioread_close()

**Форма вызова [`xlsxioread_open_memory`](../document.lm2#L105877):**

```lm2
document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-605)

Источник: [xlsxio_read.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L111) · [xlsxio_read.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L118)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_849fdb384d78db55"></a>
## `xlsxioread_process`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |
| `sheetname` | `@const_XLSXIOCHAR` | имя рабочего листа (NULL для первого листа) |
| `flags` | `uint` | flag(и) XLSXIOREAD_SKIP_, определяющий способ обработки данных. |
| `cell_callback` | `xlsxioread_process_cell_callback_fn` | callback, вызываемая для каждой ячейки |
| `row_callback` | `xlsxioread_process_row_callback_fn` | callback, вызываемая после каждой строки |
| `callbackdata` | `@` | данные callback передаются в xlsxioread_process |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_process ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags , xlsxioread_process_cell_callback_fn cell_callback , xlsxioread_process_row_callback_fn row_callback , void * callbackdata )
```

обрабатывать все строки и столбцы листа в файле .xlsx

**Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

са: xlsxioread_process_row_callback_fn
са: xlsxioread_process_cell_callback_fn

**Форма вызова [`xlsxioread_process`](../document.lm2#L105915):**

```lm2
document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1321)

Источник: [xlsxio_read.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L186) · [xlsxio_read.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L197)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_d8589d412f9b74a6"></a>
## `xlsxioread_sheet_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheet_close ( xlsxioreadersheet sheethandle )
```

закрыть лист

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxioread_sheet_open()

**Форма вызова [`xlsxioread_sheet_close`](../document.lm2#L106236):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1486)

Источник: [xlsxio_read.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L257) · [xlsxio_read.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L261)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_df3a4842457b8333"></a>
## `xlsxioread_sheet_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_unsigned_int`.

```c
DLL_EXPORT_XLSXIO unsigned int xlsxioread_sheet_flags ( xlsxioreadersheet sheethandle )
```

получить flag, используемые для открытия рабочего листа

**Нативный результат:** `DLL_EXPORT_XLSXIO unsigned int`.

са: xlsxioread_sheet_open()

**Форма вызова [`xlsxioread_sheet_flags`](../document.lm2#L106226):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1316)

Источник: [xlsxio_read.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L241) · [xlsxio_read.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L245)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_85ce5360743d7f46"></a>
## `xlsxioread_sheet_last_column_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_column_index ( xlsxioreadersheet sheethandle )
```

получить index последнего прочитанного столбца из текущей строки на листе (возвращает 0, если столбец еще не был прочитан)

**Нативный результат:** `DLL_EXPORT_XLSXIO size_t`.

са: xlsxioread_sheet_open()

**Форма вызова [`xlsxioread_sheet_last_column_index`](../document.lm2#L106210):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1311)

Источник: [xlsxio_read.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L235) · [xlsxio_read.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L239)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_cf1e0de7a69dedbd"></a>
## `xlsxioread_sheet_last_row_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_row_index ( xlsxioreadersheet sheethandle )
```

получить index последней строки, прочитанной из листа (возвращает 0, если строка еще не была прочитана)

**Нативный результат:** `DLL_EXPORT_XLSXIO size_t`.

са: xlsxioread_sheet_open()

**Форма вызова [`xlsxioread_sheet_last_row_index`](../document.lm2#L106216):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1306)

Источник: [xlsxio_read.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L229) · [xlsxio_read.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L233)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c33f072b8320031d"></a>
## `xlsxioread_sheet_next_cell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO XLSXIOCHAR * xlsxioread_sheet_next_cell ( xlsxioreadersheet sheethandle )
```

получить следующую ячейку из листа

**Результат:** значение (вызывающий должен освободить результат с помощью xlsxioread_free()) или NULL, если в текущей строке больше нет доступных ячеек

са: xlsxioread_sheet_open()
са: xlsxioread_free()

**Форма вызова [`xlsxioread_sheet_next_cell`](../document.lm2#L106248):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1525)

Источник: [xlsxio_read.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L270) · [xlsxio_read.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L276)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_78083f17b8e27f2e"></a>
## `xlsxioread_sheet_next_cell_datetime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@time_t` | pointer, в котором будут храниться данные даты и времени, если данные доступны |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_datetime ( xlsxioreadersheet sheethandle , time_t * pvalue )
```

получить следующую ячейку из листа как данные даты и времени

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()

**Форма вызова [`xlsxioread_sheet_next_cell_datetime`](../document.lm2#L105987):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1634)

Источник: [xlsxio_read.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L306) · [xlsxio_read.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L313)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_f6720120dacee81d"></a>
## `xlsxioread_sheet_next_cell_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@double` | pointer, в котором будет храниться значение с плавающей запятой, если данные доступны |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_float ( xlsxioreadersheet sheethandle , double * pvalue )
```

получить следующую ячейку из листа как значение с плавающей запятой

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()

**Форма вызова [`xlsxioread_sheet_next_cell_float`](../document.lm2#L105944):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1623)

Источник: [xlsxio_read.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L297) · [xlsxio_read.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L304)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c91a313c73523c8a"></a>
## `xlsxioread_sheet_next_cell_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@int64_t` | pointer, в котором будет храниться integer, если данные доступны |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_int ( xlsxioreadersheet sheethandle , int64_t * pvalue )
```

получить следующую ячейку из листа как integer

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()

**Форма вызова [`xlsxioread_sheet_next_cell_int`](../document.lm2#L105958):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1607)

Источник: [xlsxio_read.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L288) · [xlsxio_read.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L295)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_47be77d0787c74b8"></a>
## `xlsxioread_sheet_next_cell_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@@XLSXIOCHAR` | pointer, в котором будет храниться string, если данные доступны (вызывающий должен освободить результат с помощью xlsxioread_free()) |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_string ( xlsxioreadersheet sheethandle , XLSXIOCHAR * * pvalue )
```

получить следующую ячейку из листа в виде string

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()
са: xlsxioread_free()

**Форма вызова [`xlsxioread_sheet_next_cell_string`](../document.lm2#L105973):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1595)

Источник: [xlsxio_read.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L278) · [xlsxio_read.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L286)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_93109e54cdf2bc27"></a>
## `xlsxioread_sheet_next_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_row ( xlsxioreadersheet sheethandle )
```

получить следующую строку из листа (будет вызываться перед каждой строкой)

**Результат:** ненулевое значение, если доступна новая строка

са: xlsxioread_sheet_open()

**Форма вызова [`xlsxioread_sheet_next_row`](../document.lm2#L106200):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1502)

Источник: [xlsxio_read.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L263) · [xlsxio_read.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L268)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_dba8273eb57c1e31"></a>
## `xlsxioread_sheet_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |
| `sheetname` | `@const_XLSXIOCHAR` | имя рабочего листа (NULL для первого листа) |
| `flags` | `uint` | flag(и) XLSXIOREAD_SKIP_, определяющий способ обработки данных. |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreadersheet`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheet xlsxioread_sheet_open ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags )
```

открыть рабочий лист

**Результат:** прочитать handle object рабочего листа или NULL в случае ошибки

са: xlsxioread_sheet_close()
са: xlsxioread_open()

**Форма вызова [`xlsxioread_sheet_open`](../document.lm2#L105893):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1471)

Источник: [xlsxio_read.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L247) · [xlsxio_read.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L255)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9d6dda828b04ad51"></a>
## `xlsxioread_sheetlist_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheetlist_close ( xlsxioreadersheetlist sheetlisthandle )
```

закрыть лист

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxioread_sheetlist_open()

**Форма вызова [`xlsxioread_sheetlist_close`](../document.lm2#L106269):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1439)

Источник: [xlsxio_read.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L211) · [xlsxio_read.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L215)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a10b1e417d45444b"></a>
## `xlsxioread_sheetlist_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | прочитать handle object рабочего листа |

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_sheetlist_next ( xlsxioreadersheetlist sheetlisthandle )
```

получить имя следующего листа

**Результат:** имя рабочего листа или NULL, если рабочих листов больше нет

са: xlsxioread_sheetlist_open()

**Форма вызова [`xlsxioread_sheetlist_next`](../document.lm2#L106280):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1456)

Источник: [xlsxio_read.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L217) · [xlsxio_read.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L222)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_18754a1dc848a110"></a>
## `xlsxioread_sheetlist_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreadersheetlist`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheetlist xlsxioread_sheetlist_open ( xlsxioreader handle )
```

открыть список имен рабочих листов

**Нативный результат:** `DLL_EXPORT_XLSXIO xlsxioreadersheetlist`.

са: xlsxioread_sheetlist_close()
са: xlsxioread_open()

**Форма вызова [`xlsxioread_sheetlist_open`](../document.lm2#L106178):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_read.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1408)

Источник: [xlsxio_read.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L204) · [xlsxio_read.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L209)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a4b155b0a97fc12b"></a>
## `xlsxiowrite_add_cell_datetime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `time_t` | значение даты и времени |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_datetime ( xlsxiowriter handle , time_t value )
```

добавить ячейку с данными даты и времени

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_next_row()

**Форма вызова [`xlsxiowrite_add_cell_datetime`](../document.lm2#L106083):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1054)

Источник: [xlsxio_write.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L147) · [xlsxio_write.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L152)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a01ed746aff697cb"></a>
## `xlsxiowrite_add_cell_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `double` | значение с плавающей запятой |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_float ( xlsxiowriter handle , double value )
```

добавить ячейку с данными с плавающей запятой

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_next_row()

**Форма вызова [`xlsxiowrite_add_cell_float`](../document.lm2#L106030):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1049)

Источник: [xlsxio_write.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L140) · [xlsxio_write.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_941cc99e6c74759c"></a>
## `xlsxiowrite_add_cell_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `int64_t` | целое значение |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_int ( xlsxiowriter handle , int64_t value )
```

добавить ячейку с integer данными

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_next_row()

**Форма вызова [`xlsxiowrite_add_cell_int`](../document.lm2#L106043):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1044)

Источник: [xlsxio_write.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L133) · [xlsxio_write.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L138)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_b8cc93078719cbc4"></a>
## `xlsxiowrite_add_cell_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `const_char_ptr` | строковое значение |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_string ( xlsxiowriter handle , const char * value )
```

добавить ячейку со строковыми данными

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_next_row()

**Форма вызова [`xlsxiowrite_add_cell_string`](../document.lm2#L106000):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1032)

Источник: [xlsxio_write.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L126) · [xlsxio_write.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L131)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_ab90d0aeee5f2d07"></a>
## `xlsxiowrite_add_column`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `name` | `const_char_ptr` | имя столбца |
| `width` | `int` | ширина столбца (в символах). Поддерживается только одна строка имен столбцов или нет. Вызовите для каждого столбца и завершите строку столбца, вызвав xlsxiowrite_next_row(). Должен вызываться перед любой function xlsxiowrite_next_row() или xlsxiowrite_add_cell_. |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_column ( xlsxiowriter handle , const char * name , int width )
```

добавить ячейку столбца

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_next_row()
са: xlsxiowrite_set_detection_rows()

**Форма вызова [`xlsxiowrite_add_column`](../document.lm2#L106017):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1015)

Источник: [xlsxio_write.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L114) · [xlsxio_write.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L124)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c7dab37e1f0e013c"></a>
## `xlsxiowrite_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxiowrite_close ( xlsxiowriter handle )
```

закрыть файл .xlsx

**Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

са: xlsxiowrite_open()

**Форма вызова [`xlsxiowrite_close`](../document.lm2#L106302):**

```lm2
document\sheet\xlsxio\xlsxiowrite_close(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-790)

Источник: [xlsxio_write.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L90) · [xlsxio_write.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L95)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_7532dd7e7737976d"></a>
## `xlsxiowrite_get_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pmajor` | `@int` | pointer на integer, которое получит основной номер версии |
| `pminor` | `@int` | pointer на integer, которое получит дополнительный номер версии |
| `pmicro` | `@int` | pointer на integer, которое получит номер микроверсии |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_get_version ( int * pmajor , int * pminor , int * pmicro )
```

получить версию xlsxio_write

#define CALCULATE_COLUMN_WIDTH(characters) ((double)characters + .75)

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_get_version_string()

**Форма вызова [`xlsxiowrite_get_version`](../document.lm2#L106117):**

```lm2
document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-74)

Источник: [xlsxio_write.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L70) · [xlsxio_write.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L65) · [xlsxio_write.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_17dde5691e77b755"></a>
## `xlsxiowrite_get_version_string`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_const_char`.

```c
DLL_EXPORT_XLSXIO const char * xlsxiowrite_get_version_string ( )
```

получить string версии xlsxio_write

**Результат:** string версии

са: xlsxiowrite_get_version()

**Форма вызова `xlsxiowrite_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [xlsxio_write.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-84)

Источник: [xlsxio_write.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L73) · [xlsxio_write.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L77)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_08dda6b982f5c8e4"></a>
## `xlsxiowrite_next_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_next_row ( xlsxiowriter handle )
```

отметить конец строки (следующая ячейка начнется с новой строки)

Windows (и Mac Office 2011+):

timestamp Unix = (timestamp Excel — 25569) * 86400
timestamp Excel = (timestamp Unix / 86400) + 25569

MAC OS X (до Office 2011):

timestamp Unix = (timestamp Excel - 24107) * 86400
timestamp Excel = (timestamp Unix / 86400) + 24107

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_add_cell_string()

**Форма вызова [`xlsxiowrite_next_row`](../document.lm2#L106312):**

```lm2
document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1071)

Источник: [xlsxio_write.c:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L1059) · [xlsxio_write.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L154) · [xlsxio_write.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L158)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1dadf87a7cf6a4cc"></a>
## `xlsxiowrite_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | путь к файлу .xlsx, который нужно открыть |
| `sheetname` | `const_char_ptr` | имя рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxiowriter`.

```c
DLL_EXPORT_XLSXIO xlsxiowriter xlsxiowrite_open ( const char * filename , const char * sheetname )
```

создать и открыть файл .xlsx

**Результат:** записать handle object .xlsx или NULL в случае ошибки

са: xlsxiowrite_close()

**Форма вызова [`xlsxiowrite_open`](../document.lm2#L105837):**

```lm2
document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-713)

Источник: [xlsxio_write.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L82) · [xlsxio_write.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L88)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9607109599d02be9"></a>
## `xlsxiowrite_set_detection_rows`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `rows` | `size_t` | количество строк для буферизации в memory, ноль при отсутствии. Должен вызываться перед первым вызовом xlsxiowrite_next_row(). |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_detection_rows ( xlsxiowriter handle , size_t rows )
```

укажите, сколько начальных строк будет буферизовано в memory, чтобы определить ширину столбцов

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_add_column()
са: xlsxiowrite_next_row()

**Форма вызова [`xlsxiowrite_set_detection_rows`](../document.lm2#L106070):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-998)

Источник: [xlsxio_write.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L97) · [xlsxio_write.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_4157a6593ace0f67"></a>
## `xlsxiowrite_set_row_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `height` | `size_t` | высота строки (в текстовых строках), ноль, если не указано. Должен вызываться перед первым вызовом любой function xlsxiowrite_add_ текущей строки. |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_row_height ( xlsxiowriter handle , size_t height )
```

укажите высоту строки, которая будет использоваться для текущей и следующей строк

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

са: xlsxiowrite_next_row()

**Форма вызова [`xlsxiowrite_set_row_height`](../document.lm2#L106057):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlsxio_write.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1010)

Источник: [xlsxio_write.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L106) · [xlsxio_write.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L112)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)
