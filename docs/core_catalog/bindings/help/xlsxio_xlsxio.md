# xlsxio:xlsxio — method reference

Pinned source version: `0.2.37`. License: MIT.

<a id="example"></a>
## LMX example · `xlsxioread_sheet_last_column_index`

Open an XLSX worksheet and read the first two populated cells, A1 and B1. Query the position before moving to the next row.

```lm2
CurrentColumn:
    document\sheet\xlsxio\xlsxioreadersheet: sheet
    return: document\sheet\xlsxio\DLL_EXPORT_XLSXIO_size_t
    run:
        return: document\sheet\xlsxio\xlsxioread_sheet_last_column_index(sheet)
```

Columns start at one. For B1 the function returns 2.

[`xlsxioread_sheet_last_column_index`](#method-capi_85ce5360743d7f46)

## Practical examples

- [Write and read a numeric XLSX row](#scenario-more_data_xlsxio_cells)

## Function examples

[`xlsxioread_sheetlist_next`](#worked-capi_a10b1e417d45444b) · [`xlsxiowrite_set_row_height`](#worked-capi_4157a6593ace0f67)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_11a525c6caed3e82"></a>
## `xlsxioread_close`

close .xlsx file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_close ( xlsxioreader handle )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxioread_close`](../document.lm2#L106124):**

```lm2
document\sheet\xlsxio\xlsxioread_close(input_handle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_open()

</details>

**C implementation:** [xlsxio_read.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-646)

Source: [xlsxio_read.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-120) · [LMX adapter: document.lm2:106118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106118) · [xlsxio_read.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-124) · [LMX adapter: document.lm2:106118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106118)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_2eb5cd088f181547"></a>
## `xlsxioread_free`

free memory allocated by the library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XLSXIOCHAR` | memory to be freed |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_free ( XLSXIOCHAR * data )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxioread_free`](../document.lm2#L106050):**

```lm2
document\sheet\xlsxio\xlsxioread_free(input_data)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_next_cell()
sa: xlsxioread_sheet_next_cell_string()

</details>

**C implementation:** [xlsxio_read.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1650)

Source: [xlsxio_read.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-315) · [LMX adapter: document.lm2:106044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106044) · [xlsxio_read.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-320) · [LMX adapter: document.lm2:106044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106044)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_0e69d1224d59f5f8"></a>
## `xlsxioread_get_version`

get xlsxio_write version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pmajor` | `@int` | pointer to integer that will receive major version number |
| `pminor` | `@int` | pointer to integer that will receive minor version number |
| `pmicro` | `@int` | pointer to integer that will receive micro version number |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_get_version ( int * pmajor , int * pminor , int * pmicro )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxioread_get_version`](../document.lm2#L106065):**

```lm2
document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_get_version_string()

</details>

**C implementation:** [xlsxio_read.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-140)

Source: [xlsxio_read.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-80) · [LMX adapter: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106055) · [xlsxio_read.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-86) · [LMX adapter: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106055)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1c4ef32bf739d583"></a>
## `xlsxioread_get_version_string`

get xlsxio_write version string

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_get_version_string ( )
```

**Result:** version string

**Call form `xlsxioread_get_version_string`:** C99 f() does not establish the argument contract

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_get_version()

</details>

**C implementation:** [xlsxio_read.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-150)

Source: [xlsxio_read.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-88) · [LMX description: xlsxio_xlsxio.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-50) · [xlsxio_read.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-92) · [LMX description: xlsxio_xlsxio.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-50)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_e87ef7dcf5091c48"></a>
## `xlsxioread_list_sheets`

list worksheets in .xlsx file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |
| `callback` | `xlsxioread_list_sheets_callback_fn` | callback function called for each worksheet |
| `callbackdata` | `@` | custom data as passed to quickmail_add_body_custom/quickmail_add_attachment_custom |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_list_sheets ( xlsxioreader handle , xlsxioread_list_sheets_callback_fn callback , void * callbackdata )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxioread_list_sheets`](../document.lm2#L105886):**

```lm2
document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
```

<details>
<summary>Details from the library documentation</summary>

list all worksheets

sa: xlsxioread_list_sheets_callback_fn

</details>

**C implementation:** [xlsxio_read.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-804)

Source: [xlsxio_read.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-803) · [xlsxio_read.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-136) · [LMX adapter: document.lm2:105876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105876) · [xlsxio_read.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-142) · [LMX adapter: document.lm2:105876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105876)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_210bdec5f25235a8"></a>
## `xlsxioread_open`

open .xlsx file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | path of .xlsx file to open |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open ( const char * filename )
```

**Result:** read handle for .xlsx object or NULL on error

**Call shape [`xlsxioread_open`](../document.lm2#L105804):**

```lm2
document\sheet\xlsxio\xlsxioread_open(input_filename)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_close()

</details>

**C implementation:** [xlsxio_read.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-379)

Source: [xlsxio_read.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-97) · [LMX adapter: document.lm2:105797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105797) · [xlsxio_read.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-102) · [LMX adapter: document.lm2:105797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105797)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c8d6d5641837eaad"></a>
## `xlsxioread_open_filehandle`

open .xlsx file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filehandle` | `int` | file handle of .xlsx file opened with read access in binary mode |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_filehandle ( int filehandle )
```

**Result:** read handle for .xlsx object or NULL on error

**Call shape [`xlsxioread_open_filehandle`](../document.lm2#L105816):**

```lm2
document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_close()

</details>

**C implementation:** [xlsxio_read.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-464)

Source: [xlsxio_read.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-104) · [LMX adapter: document.lm2:105809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105809) · [xlsxio_read.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-109) · [LMX adapter: document.lm2:105809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105809)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_107dec41e596c56e"></a>
## `xlsxioread_open_memory`

open .xlsx from memory buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | memory buffer containing .xlsx file (data must remain valid as long as any xlsxioread_ functions are called) |
| `datalen` | `uint64_t` | size of memory buffer containing .xlsx file |
| `freedata` | `int` | if non-zero data will be freed by xlsxioread_close() |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_memory ( void * data , uint64_t datalen , int freedata )
```

**Result:** read handle for .xlsx object or NULL on error

**Call shape [`xlsxioread_open_memory`](../document.lm2#L105833):**

```lm2
document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_close()

</details>

**C implementation:** [xlsxio_read.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-605)

Source: [xlsxio_read.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-111) · [LMX adapter: document.lm2:105821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105821) · [xlsxio_read.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-118) · [LMX adapter: document.lm2:105821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105821)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_849fdb384d78db55"></a>
## `xlsxioread_process`

process all rows and columns of a worksheet in an .xlsx file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |
| `sheetname` | `const: @XLSXIOCHAR` | worksheet name (NULL for first sheet) |
| `flags` | `uint` | XLSXIOREAD_SKIP_ flag(s) to determine how data is processed |
| `cell_callback` | `xlsxioread_process_cell_callback_fn` | callback function called for each cell |
| `row_callback` | `xlsxioread_process_row_callback_fn` | callback function called after each row |
| `callbackdata` | `@` | callback data passed to xlsxioread_process |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_process ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags , xlsxioread_process_cell_callback_fn cell_callback , xlsxioread_process_row_callback_fn row_callback , void * callbackdata )
```

**Result:** zero on success, non-zero on error

**Call shape [`xlsxioread_process`](../document.lm2#L105871):**

```lm2
document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_process_row_callback_fn
sa: xlsxioread_process_cell_callback_fn

</details>

**C implementation:** [xlsxio_read.c:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1321)

Source: [xlsxio_read.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-186) · [LMX adapter: document.lm2:105854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105854) · [xlsxio_read.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-197) · [LMX adapter: document.lm2:105854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105854)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_d8589d412f9b74a6"></a>
## `xlsxioread_sheet_close`

close worksheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheet_close ( xlsxioreadersheet sheethandle )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxioread_sheet_close`](../document.lm2#L106192):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()

</details>

**C implementation:** [xlsxio_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1486)

Source: [xlsxio_read.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-257) · [LMX adapter: document.lm2:106186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106186) · [xlsxio_read.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-261) · [LMX adapter: document.lm2:106186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106186)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_df3a4842457b8333"></a>
## `xlsxioread_sheet_flags`

get flags used to open worksheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_unsigned_int`.

```c
DLL_EXPORT_XLSXIO unsigned int xlsxioread_sheet_flags ( xlsxioreadersheet sheethandle )
```

**Native result:** `DLL_EXPORT_XLSXIO unsigned int`.

**Call shape [`xlsxioread_sheet_flags`](../document.lm2#L106182):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()

</details>

**C implementation:** [xlsxio_read.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1316)

Source: [xlsxio_read.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-241) · [LMX adapter: document.lm2:106176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106176) · [xlsxio_read.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-245) · [LMX adapter: document.lm2:106176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106176)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_85ce5360743d7f46"></a>
## `xlsxioread_sheet_last_column_index`

get index of last column read from current row in worksheet (returns 0 if no column was read yet)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_column_index ( xlsxioreadersheet sheethandle )
```

**Native result:** `DLL_EXPORT_XLSXIO size_t`.

**Call shape [`xlsxioread_sheet_last_column_index`](../document.lm2#L106166):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()

</details>

**C implementation:** [xlsxio_read.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1311)

Source: [xlsxio_read.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-235) · [LMX adapter: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160) · [xlsxio_read.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-239) · [LMX adapter: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_cf1e0de7a69dedbd"></a>
## `xlsxioread_sheet_last_row_index`

get index of last row read from worksheet (returns 0 if no row was read yet)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_row_index ( xlsxioreadersheet sheethandle )
```

**Native result:** `DLL_EXPORT_XLSXIO size_t`.

**Call shape [`xlsxioread_sheet_last_row_index`](../document.lm2#L106172):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()

</details>

**C implementation:** [xlsxio_read.c:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1306)

Source: [xlsxio_read.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-229) · [LMX adapter: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160) · [xlsxio_read.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-233) · [LMX adapter: document.lm2:106160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106160)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c33f072b8320031d"></a>
## `xlsxioread_sheet_next_cell`

get next cell from worksheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `@DLL_EXPORT_XLSXIO_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO XLSXIOCHAR * xlsxioread_sheet_next_cell ( xlsxioreadersheet sheethandle )
```

**Result:** value (caller must free the result using xlsxioread_free()) or NULL if no more cells are available in the current row

**Call shape [`xlsxioread_sheet_next_cell`](../document.lm2#L106204):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()
sa: xlsxioread_free()

</details>

**C implementation:** [xlsxio_read.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1525)

Source: [xlsxio_read.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-270) · [LMX adapter: document.lm2:106196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106196) · [xlsxio_read.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-276) · [LMX adapter: document.lm2:106196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_78083f17b8e27f2e"></a>
## `xlsxioread_sheet_next_cell_datetime`

get next cell from worksheet as date and time data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@time_t` | pointer where date and time data will be stored if data is available |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_datetime ( xlsxioreadersheet sheethandle , time_t * pvalue )
```

**Result:** non-zero if a new cell was available in the current row

**Call shape [`xlsxioread_sheet_next_cell_datetime`](../document.lm2#L105943):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()

</details>

**C implementation:** [xlsxio_read.c:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1634)

Source: [xlsxio_read.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-306) · [LMX adapter: document.lm2:105934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105934) · [xlsxio_read.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-313) · [LMX adapter: document.lm2:105934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105934)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_f6720120dacee81d"></a>
## `xlsxioread_sheet_next_cell_float`

get next cell from worksheet as a floating point value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@double` | pointer where floating point value will be stored if data is available |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_float ( xlsxioreadersheet sheethandle , double * pvalue )
```

**Result:** non-zero if a new cell was available in the current row

**Call shape [`xlsxioread_sheet_next_cell_float`](../document.lm2#L105900):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()

</details>

**C implementation:** [xlsxio_read.c:1623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1623)

Source: [xlsxio_read.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-297) · [LMX adapter: document.lm2:105891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105891) · [xlsxio_read.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-304) · [LMX adapter: document.lm2:105891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105891)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c91a313c73523c8a"></a>
## `xlsxioread_sheet_next_cell_int`

get next cell from worksheet as an integer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@int64_t` | pointer where integer will be stored if data is available |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_int ( xlsxioreadersheet sheethandle , int64_t * pvalue )
```

**Result:** non-zero if a new cell was available in the current row

**Call shape [`xlsxioread_sheet_next_cell_int`](../document.lm2#L105914):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()

</details>

**C implementation:** [xlsxio_read.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1607)

Source: [xlsxio_read.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-288) · [LMX adapter: document.lm2:105905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105905) · [xlsxio_read.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-295) · [LMX adapter: document.lm2:105905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105905)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_47be77d0787c74b8"></a>
## `xlsxioread_sheet_next_cell_string`

get next cell from worksheet as a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@@XLSXIOCHAR` | pointer where string will be stored if data is available (caller must free the result using xlsxioread_free()) |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_string ( xlsxioreadersheet sheethandle , XLSXIOCHAR * * pvalue )
```

**Result:** non-zero if a new cell was available in the current row

**Call shape [`xlsxioread_sheet_next_cell_string`](../document.lm2#L105929):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()
sa: xlsxioread_free()

</details>

**C implementation:** [xlsxio_read.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1595)

Source: [xlsxio_read.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-278) · [LMX adapter: document.lm2:105919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105919) · [xlsxio_read.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-286) · [LMX adapter: document.lm2:105919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105919)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_93109e54cdf2bc27"></a>
## `xlsxioread_sheet_next_row`

get next row from worksheet (to be called before each row)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_row ( xlsxioreadersheet sheethandle )
```

**Result:** non-zero if a new row is available

**Call shape [`xlsxioread_sheet_next_row`](../document.lm2#L106156):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_open()

</details>

**C implementation:** [xlsxio_read.c:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1502)

Source: [xlsxio_read.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-263) · [LMX adapter: document.lm2:106149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106149) · [xlsxio_read.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-268) · [LMX adapter: document.lm2:106149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_dba8273eb57c1e31"></a>
## `xlsxioread_sheet_open`

open worksheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |
| `sheetname` | `const: @XLSXIOCHAR` | worksheet name (NULL for first sheet) |
| `flags` | `uint` | XLSXIOREAD_SKIP_ flag(s) to determine how data is processed |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreadersheet`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheet xlsxioread_sheet_open ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags )
```

**Result:** read handle for worksheet object or NULL in case of error

**Call shape [`xlsxioread_sheet_open`](../document.lm2#L105849):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheet_close()
sa: xlsxioread_open()

</details>

**C implementation:** [xlsxio_read.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1471)

Source: [xlsxio_read.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-247) · [LMX adapter: document.lm2:105838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105838) · [xlsxio_read.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-255) · [LMX adapter: document.lm2:105838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105838)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9d6dda828b04ad51"></a>
## `xlsxioread_sheetlist_close`

close worksheet

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheetlist_close ( xlsxioreadersheetlist sheetlisthandle )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxioread_sheetlist_close`](../document.lm2#L106225):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheetlist_open()

</details>

**C implementation:** [xlsxio_read.c:1439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1439)

Source: [xlsxio_read.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-211) · [LMX adapter: document.lm2:106219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106219) · [xlsxio_read.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-215) · [LMX adapter: document.lm2:106219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106219)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a10b1e417d45444b"></a>
## `xlsxioread_sheetlist_next`

get next worksheet name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | read handle for worksheet object |

**LMX result type:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_sheetlist_next ( xlsxioreadersheetlist sheetlisthandle )
```

**Result:** name of worksheet or NULL if no more worksheets are available

**Call shape [`xlsxioread_sheetlist_next`](../document.lm2#L106236):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
```

<a id="worked-capi_a10b1e417d45444b"></a>
**LMX example · `xlsxioread_sheetlist_next`**

Save the address returned by `xlsxioread_sheetlist_next` and check it before accessing the data.

```lm2
@document\sheet\xlsxio\DLL_EXPORT_XLSXIO_const_XLSXIOCHAR: address := document\sheet\xlsxio\xlsxioread_sheetlist_next(sheetlisthandle)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheetlist_open()

</details>

**C implementation:** [xlsxio_read.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1456)

Source: [xlsxio_read.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-217) · [LMX adapter: document.lm2:106229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106229) · [xlsxio_read.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-222) · [LMX adapter: document.lm2:106229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106229)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_18754a1dc848a110"></a>
## `xlsxioread_sheetlist_open`

open list of worksheet names

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreadersheetlist`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheetlist xlsxioread_sheetlist_open ( xlsxioreader handle )
```

**Native result:** `DLL_EXPORT_XLSXIO xlsxioreadersheetlist`.

**Call shape [`xlsxioread_sheetlist_open`](../document.lm2#L106134):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxioread_sheetlist_close()
sa: xlsxioread_open()

</details>

**C implementation:** [xlsxio_read.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1408)

Source: [xlsxio_read.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-204) · [LMX adapter: document.lm2:106128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106128) · [xlsxio_read.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_read.h&lang=en#line-209) · [LMX adapter: document.lm2:106128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106128)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a4b155b0a97fc12b"></a>
## `xlsxiowrite_add_cell_datetime`

add a cell with date and time data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `time_t` | date and time value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_datetime ( xlsxiowriter handle , time_t value )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_add_cell_datetime`](../document.lm2#L106039):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_next_row()

</details>

**C implementation:** [xlsxio_write.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1054)

Source: [xlsxio_write.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-147) · [LMX adapter: document.lm2:106031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106031) · [xlsxio_write.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-152) · [LMX adapter: document.lm2:106031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106031)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a01ed746aff697cb"></a>
## `xlsxiowrite_add_cell_float`

add a cell with floating point data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `double` | floating point value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_float ( xlsxiowriter handle , double value )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_add_cell_float`](../document.lm2#L105986):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_next_row()

</details>

**C implementation:** [xlsxio_write.c:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1049)

Source: [xlsxio_write.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-140) · [LMX adapter: document.lm2:105978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105978) · [xlsxio_write.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-145) · [LMX adapter: document.lm2:105978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105978)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_941cc99e6c74759c"></a>
## `xlsxiowrite_add_cell_int`

add a cell with integer data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `int64_t` | integer value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_int ( xlsxiowriter handle , int64_t value )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_add_cell_int`](../document.lm2#L105999):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_next_row()

</details>

**C implementation:** [xlsxio_write.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1044)

Source: [xlsxio_write.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-133) · [LMX adapter: document.lm2:105991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105991) · [xlsxio_write.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-138) · [LMX adapter: document.lm2:105991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105991)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)

<a id="scenario-more_data_xlsxio_cells"></a>
**Write and read a numeric XLSX row**

Create a Measures worksheet with two integers in its first row. Ending the row and closing the writer finishes the workbook before it is read.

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

The sequential reader returns 12 and 30, summing to 42. Close the worksheet and workbook and remove the temporary XLSX.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xlsxio_cells.lm3&lang=en&ref=main#line-1)


<a id="method-capi_b8cc93078719cbc4"></a>
## `xlsxiowrite_add_cell_string`

add a cell with string data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `const: @char` | string value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_string ( xlsxiowriter handle , const char * value )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_add_cell_string`](../document.lm2#L105956):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_next_row()

</details>

**C implementation:** [xlsxio_write.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1032)

Source: [xlsxio_write.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-126) · [LMX adapter: document.lm2:105948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105948) · [xlsxio_write.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-131) · [LMX adapter: document.lm2:105948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105948)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_ab90d0aeee5f2d07"></a>
## `xlsxiowrite_add_column`

add a column cell

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `name` | `const: @char` | column name |
| `width` | `int` | column width (in characters) Only one row of column names is supported or none. Call for each column, and finish column row by calling xlsxiowrite_next_row(). Must be called before any xlsxiowrite_next_row() or the xlsxiowrite_add_cell_ functions. |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_column ( xlsxiowriter handle , const char * name , int width )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_add_column`](../document.lm2#L105973):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_next_row()
sa: xlsxiowrite_set_detection_rows()

</details>

**C implementation:** [xlsxio_write.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1015)

Source: [xlsxio_write.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-114) · [LMX adapter: document.lm2:105961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105961) · [xlsxio_write.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-124) · [LMX adapter: document.lm2:105961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105961)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c7dab37e1f0e013c"></a>
## `xlsxiowrite_close`

close .xlsx file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxiowrite_close ( xlsxiowriter handle )
```

**Result:** zero on success, non-zero on error

**Call shape [`xlsxiowrite_close`](../document.lm2#L106258):**

```lm2
document\sheet\xlsxio\xlsxiowrite_close(input_handle)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_open()

</details>

**C implementation:** [xlsxio_write.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-790)

Source: [xlsxio_write.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-90) · [LMX adapter: document.lm2:106251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106251) · [xlsxio_write.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-95) · [LMX adapter: document.lm2:106251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106251)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_7532dd7e7737976d"></a>
## `xlsxiowrite_get_version`

get xlsxio_write version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pmajor` | `@int` | pointer to integer that will receive major version number |
| `pminor` | `@int` | pointer to integer that will receive minor version number |
| `pmicro` | `@int` | pointer to integer that will receive micro version number |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_get_version ( int * pmajor , int * pminor , int * pmicro )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_get_version`](../document.lm2#L106073):**

```lm2
document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
```

<details>
<summary>Details from the library documentation</summary>

#define CALCULATE_COLUMN_WIDTH(characters) ((double)characters + .75)

sa: xlsxiowrite_get_version_string()

</details>

**C implementation:** [xlsxio_write.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-74)

Source: [xlsxio_write.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-70) · [xlsxio_write.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-65) · [LMX adapter: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106055) · [xlsxio_write.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-71) · [LMX adapter: document.lm2:106055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106055)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_17dde5691e77b755"></a>
## `xlsxiowrite_get_version_string`

get xlsxio_write version string

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@DLL_EXPORT_XLSXIO_const_char`.

```c
DLL_EXPORT_XLSXIO const char * xlsxiowrite_get_version_string ( )
```

**Result:** version string

**Call form `xlsxiowrite_get_version_string`:** C99 f() does not establish the argument contract

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_get_version()

</details>

**C implementation:** [xlsxio_write.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-84)

Source: [xlsxio_write.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-73) · [LMX description: xlsxio_xlsxio.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-80) · [xlsxio_write.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-77) · [LMX description: xlsxio_xlsxio.lmx:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fxlsxio_xlsxio.lmx&lang=en#line-80)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_08dda6b982f5c8e4"></a>
## `xlsxiowrite_next_row`

mark the end of a row (next cell will start on a new row)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_next_row ( xlsxiowriter handle )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_next_row`](../document.lm2#L106268):**

```lm2
document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
```

<details>
<summary>Details from the library documentation</summary>

Windows (And Mac Office 2011+):

Unix Timestamp = (Excel Timestamp - 25569) * 86400
Excel Timestamp = (Unix Timestamp / 86400) + 25569

MAC OS X (pre Office 2011):

Unix Timestamp = (Excel Timestamp - 24107) * 86400
Excel Timestamp = (Unix Timestamp / 86400) + 24107

sa: xlsxiowrite_add_cell_string()

</details>

**C implementation:** [xlsxio_write.c:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1071)

Source: [xlsxio_write.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1059) · [xlsxio_write.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-154) · [LMX adapter: document.lm2:106262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106262) · [xlsxio_write.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-158) · [LMX adapter: document.lm2:106262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106262)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1dadf87a7cf6a4cc"></a>
## `xlsxiowrite_open`

create and open .xlsx file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | path of .xlsx file to open |
| `sheetname` | `const: @char` | name of worksheet |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxiowriter`.

```c
DLL_EXPORT_XLSXIO xlsxiowriter xlsxiowrite_open ( const char * filename , const char * sheetname )
```

**Result:** write handle for .xlsx object or NULL on error

**Call shape [`xlsxiowrite_open`](../document.lm2#L105793):**

```lm2
document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_close()

</details>

**C implementation:** [xlsxio_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-713)

Source: [xlsxio_write.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-82) · [LMX adapter: document.lm2:105784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105784) · [xlsxio_write.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-88) · [LMX adapter: document.lm2:105784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-105784)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9607109599d02be9"></a>
## `xlsxiowrite_set_detection_rows`

specify how many initial rows will be buffered in memory to determine column widths

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `rows` | `size_t` | number of rows to buffer in memory, zero for none Must be called before the first call to xlsxiowrite_next_row() |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_detection_rows ( xlsxiowriter handle , size_t rows )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_set_detection_rows`](../document.lm2#L106026):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
```

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_add_column()
sa: xlsxiowrite_next_row()

</details>

**C implementation:** [xlsxio_write.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-998)

Source: [xlsxio_write.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-97) · [LMX adapter: document.lm2:106017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106017) · [xlsxio_write.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-104) · [LMX adapter: document.lm2:106017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106017)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_4157a6593ace0f67"></a>
## `xlsxiowrite_set_row_height`

specify the row height to use for the current and next rows

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `height` | `size_t` | row height (in text lines), zero for unspecified Must be called before the first call to any xlsxiowrite_add_ function of the current row |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_row_height ( xlsxiowriter handle , size_t height )
```

**Native result:** `DLL_EXPORT_XLSXIO void`.

**Call shape [`xlsxiowrite_set_row_height`](../document.lm2#L106013):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
```

<a id="worked-capi_4157a6593ace0f67"></a>
**LMX example · `xlsxiowrite_set_row_height`**

Call `xlsxiowrite_set_row_height` only after a settings change.

```lm2
if: settingsChanged
    document\sheet\xlsxio\xlsxiowrite_set_row_height(handle height)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

<details>
<summary>Details from the library documentation</summary>

sa: xlsxiowrite_next_row()

</details>

**C implementation:** [xlsxio_write.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1010)

Source: [xlsxio_write.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-106) · [LMX adapter: document.lm2:106004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106004) · [xlsxio_write.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Finclude%2Fxlsxio_write.h&lang=en#line-112) · [LMX adapter: document.lm2:106004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-106004)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)
