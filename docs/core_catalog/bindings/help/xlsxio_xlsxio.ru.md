# xlsxio:xlsxio — справка по методам

Закреплённая версия исходников: `0.2.37`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `xlsxioread_sheet_last_column_index`

Откроем лист XLSX и прочитаем первые две заполненные ячейки строки, A1 и B1. Проверим позицию до перехода к следующей строке.

```lm2
CurrentColumn:
    document\sheet\xlsxio\xlsxioreadersheet: sheet
    return: document\sheet\xlsxio\DLL_EXPORT_XLSXIO_size_t
    run:
        return: document\sheet\xlsxio\xlsxioread_sheet_last_column_index(sheet)
```

Нумерация столбцов начинается с единицы. Для B1 функция возвращает 2.

[`xlsxioread_sheet_last_column_index`](#method-capi_85ce5360743d7f46)

## Практические примеры

- [Сохранить и прочитать числовую строку XLSX](#scenario-more_data_xlsxio_cells)

## Примеры вызовов

[`xlsxioread_sheetlist_next`](#worked-capi_a10b1e417d45444b) · [`xlsxiowrite_set_row_height`](#worked-capi_4157a6593ace0f67)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_11a525c6caed3e82"></a>
## `xlsxioread_close`

закрыть файл .xlsx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_close ( xlsxioreader handle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxioread_close`](../document.lm2#L106124):**

```lm2
document\sheet\xlsxio\xlsxioread_close(input_handle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_open()

</details>

**Реализация C:** [xlsxio_read.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-646)

Источник: [xlsxio_read.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-120) · [Адаптер LMX: document.lm2:106118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106118) · [xlsxio_read.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:106118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106118)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_2eb5cd088f181547"></a>
## `xlsxioread_free`

свободная memory, выделенная библиотекой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XLSXIOCHAR` | memory, которую нужно освободить |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_free ( XLSXIOCHAR * data )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxioread_free`](../document.lm2#L106050):**

```lm2
document\sheet\xlsxio\xlsxioread_free(input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_next_cell()
са: xlsxioread_sheet_next_cell_string()

</details>

**Реализация C:** [xlsxio_read.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1650)

Источник: [xlsxio_read.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:106044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106044) · [xlsxio_read.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:106044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106044)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_0e69d1224d59f5f8"></a>
## `xlsxioread_get_version`

получить версию xlsxio_write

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

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxioread_get_version`](../document.lm2#L106065):**

```lm2
document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_get_version_string()

</details>

**Реализация C:** [xlsxio_read.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-140)

Источник: [xlsxio_read.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106055) · [xlsxio_read.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106055)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1c4ef32bf739d583"></a>
## `xlsxioread_get_version_string`

получить string версии xlsxio_write

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_get_version_string ( )
```

**Результат:** string версии

**Форма вызова `xlsxioread_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_get_version()

</details>

**Реализация C:** [xlsxio_read.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-150)

Источник: [xlsxio_read.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-88) · [Описание LMX: xlsxio_xlsxio.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-50) · [xlsxio_read.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-92) · [Описание LMX: xlsxio_xlsxio.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-50)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_e87ef7dcf5091c48"></a>
## `xlsxioread_list_sheets`

список листов в файле .xlsx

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

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxioread_list_sheets`](../document.lm2#L105886):**

```lm2
document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

перечислить все рабочие листы

са: xlsxioread_list_sheets_callback_fn

</details>

**Реализация C:** [xlsxio_read.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-804)

Источник: [xlsxio_read.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-803) · [xlsxio_read.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:105876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105876) · [xlsxio_read.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:105876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105876)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_210bdec5f25235a8"></a>
## `xlsxioread_open`

открыть файл .xlsx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | путь к файлу .xlsx, который нужно открыть |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open ( const char * filename )
```

**Результат:** прочитать handle object .xlsx или NULL при ошибке

**Форма вызова [`xlsxioread_open`](../document.lm2#L105804):**

```lm2
document\sheet\xlsxio\xlsxioread_open(input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_close()

</details>

**Реализация C:** [xlsxio_read.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-379)

Источник: [xlsxio_read.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:105797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105797) · [xlsxio_read.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:105797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105797)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c8d6d5641837eaad"></a>
## `xlsxioread_open_filehandle`

открыть файл .xlsx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filehandle` | `int` | file handle .xlsx, открытого с доступом на чтение в двоичном режиме |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_filehandle ( int filehandle )
```

**Результат:** прочитать handle object .xlsx или NULL при ошибке

**Форма вызова [`xlsxioread_open_filehandle`](../document.lm2#L105816):**

```lm2
document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_close()

</details>

**Реализация C:** [xlsxio_read.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-464)

Источник: [xlsxio_read.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:105809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105809) · [xlsxio_read.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:105809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105809)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_107dec41e596c56e"></a>
## `xlsxioread_open_memory`

открыть .xlsx из buffer memory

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

**Результат:** прочитать handle object .xlsx или NULL при ошибке

**Форма вызова [`xlsxioread_open_memory`](../document.lm2#L105833):**

```lm2
document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_close()

</details>

**Реализация C:** [xlsxio_read.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-605)

Источник: [xlsxio_read.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-111) · [Адаптер LMX: document.lm2:105821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105821) · [xlsxio_read.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-118) · [Адаптер LMX: document.lm2:105821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105821)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_849fdb384d78db55"></a>
## `xlsxioread_process`

обрабатывать все строки и столбцы листа в файле .xlsx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |
| `sheetname` | `const: @XLSXIOCHAR` | имя рабочего листа (NULL для первого листа) |
| `flags` | `uint` | flag(и) XLSXIOREAD_SKIP_, определяющий способ обработки данных. |
| `cell_callback` | `xlsxioread_process_cell_callback_fn` | callback, вызываемая для каждой ячейки |
| `row_callback` | `xlsxioread_process_row_callback_fn` | callback, вызываемая после каждой строки |
| `callbackdata` | `@` | данные callback передаются в xlsxioread_process |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_process ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags , xlsxioread_process_cell_callback_fn cell_callback , xlsxioread_process_row_callback_fn row_callback , void * callbackdata )
```

**Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

**Форма вызова [`xlsxioread_process`](../document.lm2#L105871):**

```lm2
document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_process_row_callback_fn
са: xlsxioread_process_cell_callback_fn

</details>

**Реализация C:** [xlsxio_read.c:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1321)

Источник: [xlsxio_read.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:105854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105854) · [xlsxio_read.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:105854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105854)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_d8589d412f9b74a6"></a>
## `xlsxioread_sheet_close`

закрыть лист

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheet_close ( xlsxioreadersheet sheethandle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxioread_sheet_close`](../document.lm2#L106192):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()

</details>

**Реализация C:** [xlsxio_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1486)

Источник: [xlsxio_read.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-257) · [Адаптер LMX: document.lm2:106186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106186) · [xlsxio_read.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:106186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106186)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_df3a4842457b8333"></a>
## `xlsxioread_sheet_flags`

получить flag, используемые для открытия рабочего листа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_unsigned_int`.

```c
DLL_EXPORT_XLSXIO unsigned int xlsxioread_sheet_flags ( xlsxioreadersheet sheethandle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO unsigned int`.

**Форма вызова [`xlsxioread_sheet_flags`](../document.lm2#L106182):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()

</details>

**Реализация C:** [xlsxio_read.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1316)

Источник: [xlsxio_read.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:106176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106176) · [xlsxio_read.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:106176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_85ce5360743d7f46"></a>
## `xlsxioread_sheet_last_column_index`

получить index последнего прочитанного столбца из текущей строки на листе (возвращает 0, если столбец еще не был прочитан)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_column_index ( xlsxioreadersheet sheethandle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO size_t`.

**Форма вызова [`xlsxioread_sheet_last_column_index`](../document.lm2#L106166):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()

</details>

**Реализация C:** [xlsxio_read.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1311)

Источник: [xlsxio_read.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106160) · [xlsxio_read.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106160)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_cf1e0de7a69dedbd"></a>
## `xlsxioread_sheet_last_row_index`

получить index последней строки, прочитанной из листа (возвращает 0, если строка еще не была прочитана)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_row_index ( xlsxioreadersheet sheethandle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO size_t`.

**Форма вызова [`xlsxioread_sheet_last_row_index`](../document.lm2#L106172):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()

</details>

**Реализация C:** [xlsxio_read.c:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1306)

Источник: [xlsxio_read.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106160) · [xlsxio_read.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106160)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c33f072b8320031d"></a>
## `xlsxioread_sheet_next_cell`

получить следующую ячейку из листа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO XLSXIOCHAR * xlsxioread_sheet_next_cell ( xlsxioreadersheet sheethandle )
```

**Результат:** значение (вызывающий должен освободить результат с помощью xlsxioread_free()) или NULL, если в текущей строке больше нет доступных ячеек

**Форма вызова [`xlsxioread_sheet_next_cell`](../document.lm2#L106204):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()
са: xlsxioread_free()

</details>

**Реализация C:** [xlsxio_read.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1525)

Источник: [xlsxio_read.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:106196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106196) · [xlsxio_read.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:106196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_78083f17b8e27f2e"></a>
## `xlsxioread_sheet_next_cell_datetime`

получить следующую ячейку из листа как данные даты и времени

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@time_t` | pointer, в котором будут храниться данные даты и времени, если данные доступны |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_datetime ( xlsxioreadersheet sheethandle , time_t * pvalue )
```

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

**Форма вызова [`xlsxioread_sheet_next_cell_datetime`](../document.lm2#L105943):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()

</details>

**Реализация C:** [xlsxio_read.c:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1634)

Источник: [xlsxio_read.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:105934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105934) · [xlsxio_read.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:105934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105934)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_f6720120dacee81d"></a>
## `xlsxioread_sheet_next_cell_float`

получить следующую ячейку из листа как значение с плавающей запятой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@double` | pointer, в котором будет храниться значение с плавающей запятой, если данные доступны |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_float ( xlsxioreadersheet sheethandle , double * pvalue )
```

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

**Форма вызова [`xlsxioread_sheet_next_cell_float`](../document.lm2#L105900):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()

</details>

**Реализация C:** [xlsxio_read.c:1623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1623)

Источник: [xlsxio_read.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:105891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105891) · [xlsxio_read.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:105891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105891)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c91a313c73523c8a"></a>
## `xlsxioread_sheet_next_cell_int`

получить следующую ячейку из листа как integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@int64_t` | pointer, в котором будет храниться integer, если данные доступны |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_int ( xlsxioreadersheet sheethandle , int64_t * pvalue )
```

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

**Форма вызова [`xlsxioread_sheet_next_cell_int`](../document.lm2#L105914):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()

</details>

**Реализация C:** [xlsxio_read.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1607)

Источник: [xlsxio_read.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:105905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105905) · [xlsxio_read.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:105905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105905)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_47be77d0787c74b8"></a>
## `xlsxioread_sheet_next_cell_string`

получить следующую ячейку из листа в виде string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |
| `pvalue` | `@@XLSXIOCHAR` | pointer, в котором будет храниться string, если данные доступны (вызывающий должен освободить результат с помощью xlsxioread_free()) |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_string ( xlsxioreadersheet sheethandle , XLSXIOCHAR * * pvalue )
```

**Результат:** ненулевое значение, если в текущей строке была доступна новая ячейка

**Форма вызова [`xlsxioread_sheet_next_cell_string`](../document.lm2#L105929):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()
са: xlsxioread_sheet_next_cell()
са: xlsxioread_free()

</details>

**Реализация C:** [xlsxio_read.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1595)

Источник: [xlsxio_read.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:105919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105919) · [xlsxio_read.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:105919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105919)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_93109e54cdf2bc27"></a>
## `xlsxioread_sheet_next_row`

получить следующую строку из листа (будет вызываться перед каждой строкой)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_row ( xlsxioreadersheet sheethandle )
```

**Результат:** ненулевое значение, если доступна новая строка

**Форма вызова [`xlsxioread_sheet_next_row`](../document.lm2#L106156):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_open()

</details>

**Реализация C:** [xlsxio_read.c:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1502)

Источник: [xlsxio_read.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:106149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106149) · [xlsxio_read.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:106149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_dba8273eb57c1e31"></a>
## `xlsxioread_sheet_open`

открыть рабочий лист

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |
| `sheetname` | `const: @XLSXIOCHAR` | имя рабочего листа (NULL для первого листа) |
| `flags` | `uint` | flag(и) XLSXIOREAD_SKIP_, определяющий способ обработки данных. |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreadersheet`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheet xlsxioread_sheet_open ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags )
```

**Результат:** прочитать handle object рабочего листа или NULL в случае ошибки

**Форма вызова [`xlsxioread_sheet_open`](../document.lm2#L105849):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheet_close()
са: xlsxioread_open()

</details>

**Реализация C:** [xlsxio_read.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1471)

Источник: [xlsxio_read.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:105838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105838) · [xlsxio_read.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:105838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105838)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9d6dda828b04ad51"></a>
## `xlsxioread_sheetlist_close`

закрыть лист

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | прочитать handle object рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheetlist_close ( xlsxioreadersheetlist sheetlisthandle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxioread_sheetlist_close`](../document.lm2#L106225):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheetlist_open()

</details>

**Реализация C:** [xlsxio_read.c:1439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1439)

Источник: [xlsxio_read.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:106219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106219) · [xlsxio_read.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:106219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106219)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a10b1e417d45444b"></a>
## `xlsxioread_sheetlist_next`

получить имя следующего листа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | прочитать handle object рабочего листа |

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_sheetlist_next ( xlsxioreadersheetlist sheetlisthandle )
```

**Результат:** имя рабочего листа или NULL, если рабочих листов больше нет

**Форма вызова [`xlsxioread_sheetlist_next`](../document.lm2#L106236):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
```

<a id="worked-capi_a10b1e417d45444b"></a>
**Пример на LMX · `xlsxioread_sheetlist_next`**

Сохраним адрес, возвращённый `xlsxioread_sheetlist_next`, и проверим его перед обращением к данным.

```lm2
@document\sheet\xlsxio\DLL_EXPORT_XLSXIO_const_XLSXIOCHAR: address := document\sheet\xlsxio\xlsxioread_sheetlist_next(sheetlisthandle)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheetlist_open()

</details>

**Реализация C:** [xlsxio_read.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1456)

Источник: [xlsxio_read.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:106229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106229) · [xlsxio_read.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:106229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106229)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_18754a1dc848a110"></a>
## `xlsxioread_sheetlist_open`

открыть список имен рабочих листов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxioreader` | прочитать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxioreadersheetlist`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheetlist xlsxioread_sheetlist_open ( xlsxioreader handle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO xlsxioreadersheetlist`.

**Форма вызова [`xlsxioread_sheetlist_open`](../document.lm2#L106134):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxioread_sheetlist_close()
са: xlsxioread_open()

</details>

**Реализация C:** [xlsxio_read.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=ru#line-1408)

Источник: [xlsxio_read.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:106128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106128) · [xlsxio_read.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:106128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106128)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a4b155b0a97fc12b"></a>
## `xlsxiowrite_add_cell_datetime`

добавить ячейку с данными даты и времени

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `time_t` | значение даты и времени |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_datetime ( xlsxiowriter handle , time_t value )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_add_cell_datetime`](../document.lm2#L106039):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_next_row()

</details>

**Реализация C:** [xlsxio_write.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1054)

Источник: [xlsxio_write.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:106031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106031) · [xlsxio_write.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:106031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106031)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a01ed746aff697cb"></a>
## `xlsxiowrite_add_cell_float`

добавить ячейку с данными с плавающей запятой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `double` | значение с плавающей запятой |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_float ( xlsxiowriter handle , double value )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_add_cell_float`](../document.lm2#L105986):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_next_row()

</details>

**Реализация C:** [xlsxio_write.c:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1049)

Источник: [xlsxio_write.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:105978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105978) · [xlsxio_write.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:105978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105978)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_941cc99e6c74759c"></a>
## `xlsxiowrite_add_cell_int`

добавить ячейку с integer данными

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `int64_t` | целое значение |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_int ( xlsxiowriter handle , int64_t value )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_add_cell_int`](../document.lm2#L105999):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_next_row()

</details>

**Реализация C:** [xlsxio_write.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1044)

Источник: [xlsxio_write.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:105991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105991) · [xlsxio_write.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:105991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105991)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="scenario-more_data_xlsxio_cells"></a>
**Сохранить и прочитать числовую строку XLSX**

Создадим лист Measures с двумя целыми числами в первой строке. Завершение строки и закрытие писателя дописывают структуру книги перед её чтением.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/xlsxio_xlsxio.lm2"

XlsxioCells:
    return: int
    run:
        document\sheet\xlsxio\xlsxiowriter: writer := document\sheet\xlsxiowrite_open("values.xlsx", "Measures")
        int64_t: first
        int64_t: second
        Standard\assert(writer != 0)
        document\sheet\xlsxiowrite_add_cell_int(writer, 12)
        document\sheet\xlsxiowrite_add_cell_int(writer, 30)
        document\sheet\xlsxiowrite_next_row(writer)
        Standard\assert(document\sheet\xlsxiowrite_close(writer) = 0)
        document\sheet\xlsxio\xlsxioreader: reader := document\sheet\xlsxioread_open("values.xlsx")
        Standard\assert(reader != 0)
        document\sheet\xlsxio\xlsxioreadersheet: worksheet := document\sheet\xlsxioread_sheet_open(reader, "Measures", XlsxioNative\XLSXIOREAD_SKIP_EMPTY_ROWS())
        Standard\assert(worksheet != 0 && document\sheet\xlsxioread_sheet_next_row(worksheet))
        Standard\assert(document\sheet\xlsxioread_sheet_next_cell_int(worksheet, @first) && first = 12)
        Standard\assert(document\sheet\xlsxioread_sheet_next_cell_int(worksheet, @second) && second = 30)
        Standard\assert(first + second = 42)
        document\sheet\xlsxioread_sheet_close(worksheet)
        document\sheet\xlsxioread_close(reader)
        Standard\assert(Standard\remove("values.xlsx") = 0)
        Standard\puts("XLSX Measures: 12 + 30 = 42")
        return: 0
```

Последовательный читатель возвращает числа 12 и 30, сумма равна 42. Закроем лист и книгу и удалим временный XLSX.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_b8cc93078719cbc4"></a>
## `xlsxiowrite_add_cell_string`

добавить ячейку со строковыми данными

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `value` | `const: @char` | строковое значение |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_string ( xlsxiowriter handle , const char * value )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_add_cell_string`](../document.lm2#L105956):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_next_row()

</details>

**Реализация C:** [xlsxio_write.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1032)

Источник: [xlsxio_write.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-126) · [Адаптер LMX: document.lm2:105948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105948) · [xlsxio_write.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:105948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105948)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_ab90d0aeee5f2d07"></a>
## `xlsxiowrite_add_column`

добавить ячейку столбца

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `name` | `const: @char` | имя столбца |
| `width` | `int` | ширина столбца (в символах). Поддерживается только одна строка имен столбцов или нет. Вызовите для каждого столбца и завершите строку столбца, вызвав xlsxiowrite_next_row(). Должен вызываться перед любой function xlsxiowrite_next_row() или xlsxiowrite_add_cell_. |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_column ( xlsxiowriter handle , const char * name , int width )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_add_column`](../document.lm2#L105973):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_next_row()
са: xlsxiowrite_set_detection_rows()

</details>

**Реализация C:** [xlsxio_write.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1015)

Источник: [xlsxio_write.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-114) · [Адаптер LMX: document.lm2:105961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105961) · [xlsxio_write.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:105961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105961)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c7dab37e1f0e013c"></a>
## `xlsxiowrite_close`

закрыть файл .xlsx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxiowrite_close ( xlsxiowriter handle )
```

**Результат:** ноль в случае успеха, ненулевое значение в случае ошибки

**Форма вызова [`xlsxiowrite_close`](../document.lm2#L106258):**

```lm2
document\sheet\xlsxio\xlsxiowrite_close(input_handle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_open()

</details>

**Реализация C:** [xlsxio_write.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-790)

Источник: [xlsxio_write.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:106251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106251) · [xlsxio_write.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:106251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106251)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_7532dd7e7737976d"></a>
## `xlsxiowrite_get_version`

получить версию xlsxio_write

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

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_get_version`](../document.lm2#L106073):**

```lm2
document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
```

<details>
<summary>Подробности из документации библиотеки</summary>

#define CALCULATE_COLUMN_WIDTH(characters) ((double)characters + .75)

са: xlsxiowrite_get_version_string()

</details>

**Реализация C:** [xlsxio_write.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-74)

Источник: [xlsxio_write.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-70) · [xlsxio_write.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106055) · [xlsxio_write.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106055)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_17dde5691e77b755"></a>
## `xlsxiowrite_get_version_string`

получить string версии xlsxio_write

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `@DLL_EXPORT_XLSXIO_const_char`.

```c
DLL_EXPORT_XLSXIO const char * xlsxiowrite_get_version_string ( )
```

**Результат:** string версии

**Форма вызова `xlsxiowrite_get_version_string`:** Объявление f() в C99 не задаёт требования к argument

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_get_version()

</details>

**Реализация C:** [xlsxio_write.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-84)

Источник: [xlsxio_write.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-73) · [Описание LMX: xlsxio_xlsxio.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-80) · [xlsxio_write.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-77) · [Описание LMX: xlsxio_xlsxio.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=ru#line-80)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_08dda6b982f5c8e4"></a>
## `xlsxiowrite_next_row`

отметить конец строки (следующая ячейка начнется с новой строки)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_next_row ( xlsxiowriter handle )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_next_row`](../document.lm2#L106268):**

```lm2
document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Windows (и Mac Office 2011+):

timestamp Unix = (timestamp Excel — 25569) * 86400
timestamp Excel = (timestamp Unix / 86400) + 25569

MAC OS X (до Office 2011):

timestamp Unix = (timestamp Excel - 24107) * 86400
timestamp Excel = (timestamp Unix / 86400) + 24107

са: xlsxiowrite_add_cell_string()

</details>

**Реализация C:** [xlsxio_write.c:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1071)

Источник: [xlsxio_write.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1059) · [xlsxio_write.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-154) · [Адаптер LMX: document.lm2:106262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106262) · [xlsxio_write.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:106262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106262)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1dadf87a7cf6a4cc"></a>
## `xlsxiowrite_open`

создать и открыть файл .xlsx

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const: @char` | путь к файлу .xlsx, который нужно открыть |
| `sheetname` | `const: @char` | имя рабочего листа |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_xlsxiowriter`.

```c
DLL_EXPORT_XLSXIO xlsxiowriter xlsxiowrite_open ( const char * filename , const char * sheetname )
```

**Результат:** записать handle object .xlsx или NULL в случае ошибки

**Форма вызова [`xlsxiowrite_open`](../document.lm2#L105793):**

```lm2
document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_close()

</details>

**Реализация C:** [xlsxio_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-713)

Источник: [xlsxio_write.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:105784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105784) · [xlsxio_write.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-88) · [Адаптер LMX: document.lm2:105784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105784)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9607109599d02be9"></a>
## `xlsxiowrite_set_detection_rows`

укажите, сколько начальных строк будет буферизовано в memory, чтобы определить ширину столбцов

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `rows` | `size_t` | количество строк для буферизации в memory, ноль при отсутствии. Должен вызываться перед первым вызовом xlsxiowrite_next_row(). |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_detection_rows ( xlsxiowriter handle , size_t rows )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_set_detection_rows`](../document.lm2#L106026):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
```

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_add_column()
са: xlsxiowrite_next_row()

</details>

**Реализация C:** [xlsxio_write.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-998)

Источник: [xlsxio_write.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:106017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106017) · [xlsxio_write.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:106017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106017)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_4157a6593ace0f67"></a>
## `xlsxiowrite_set_row_height`

укажите высоту строки, которая будет использоваться для текущей и следующей строк

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `xlsxiowriter` | записать handle object .xlsx |
| `height` | `size_t` | высота строки (в текстовых строках), ноль, если не указано. Должен вызываться перед первым вызовом любой function xlsxiowrite_add_ текущей строки. |

**Тип результата LMX:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_row_height ( xlsxiowriter handle , size_t height )
```

**Нативный результат:** `DLL_EXPORT_XLSXIO void`.

**Форма вызова [`xlsxiowrite_set_row_height`](../document.lm2#L106013):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
```

<a id="worked-capi_4157a6593ace0f67"></a>
**Пример на LMX · `xlsxiowrite_set_row_height`**

Вызовем `xlsxiowrite_set_row_height` только при изменении настроек.

```lm2
if: settingsChanged
    document\sheet\xlsxio\xlsxiowrite_set_row_height(handle height)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

<details>
<summary>Подробности из документации библиотеки</summary>

са: xlsxiowrite_next_row()

</details>

**Реализация C:** [xlsxio_write.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=ru#line-1010)

Источник: [xlsxio_write.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-106) · [Адаптер LMX: document.lm2:106004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106004) · [xlsxio_write.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=ru#line-112) · [Адаптер LMX: document.lm2:106004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-106004)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML) · [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)
