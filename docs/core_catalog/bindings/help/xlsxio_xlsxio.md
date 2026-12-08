# xlsxio:xlsxio — method reference

Pinned source version: `0.2.37`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_11a525c6caed3e82"></a>
## `xlsxioread_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_close ( xlsxioreader handle )
```

close .xlsx file

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxioread_open()

**Call shape [`xlsxioread_close`](../document.lm2#L106168):**

```lm2
document\sheet\xlsxio\xlsxioread_close(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-646)

Source: [xlsxio_read.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L120) · [xlsxio_read.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L124)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_2eb5cd088f181547"></a>
## `xlsxioread_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XLSXIOCHAR` | memory to be freed |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_free ( XLSXIOCHAR * data )
```

free memory allocated by the library

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxioread_sheet_next_cell()
sa: xlsxioread_sheet_next_cell_string()

**Call shape [`xlsxioread_free`](../document.lm2#L106094):**

```lm2
document\sheet\xlsxio\xlsxioread_free(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1650)

Source: [xlsxio_read.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L315) · [xlsxio_read.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L320)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_0e69d1224d59f5f8"></a>
## `xlsxioread_get_version`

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

get xlsxio_write version

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_get_version_string()

**Call shape [`xlsxioread_get_version`](../document.lm2#L106109):**

```lm2
document\sheet\xlsxio\xlsxioread_get_version(input_pmajor input_pminor input_pmicro)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-140)

Source: [xlsxio_read.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L80) · [xlsxio_read.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1c4ef32bf739d583"></a>
## `xlsxioread_get_version_string`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_get_version_string ( )
```

get xlsxio_write version string

**Result:** version string

sa: xlsxiowrite_get_version()

**Call form `xlsxioread_get_version_string`:** C99 f() does not establish the argument contract

**C implementation:** [xlsxio_read.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-150)

Source: [xlsxio_read.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L88) · [xlsxio_read.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L92)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_e87ef7dcf5091c48"></a>
## `xlsxioread_list_sheets`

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

list worksheets in .xlsx file

list all worksheets

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxioread_list_sheets_callback_fn

**Call shape [`xlsxioread_list_sheets`](../document.lm2#L105930):**

```lm2
document\sheet\xlsxio\xlsxioread_list_sheets(input_handle input_callback input_callbackdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-804)

Source: [xlsxio_read.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_read.c#L803) · [xlsxio_read.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L136) · [xlsxio_read.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L142)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_210bdec5f25235a8"></a>
## `xlsxioread_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | path of .xlsx file to open |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open ( const char * filename )
```

open .xlsx file

**Result:** read handle for .xlsx object or NULL on error

sa: xlsxioread_close()

**Call shape [`xlsxioread_open`](../document.lm2#L105848):**

```lm2
document\sheet\xlsxio\xlsxioread_open(input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-379)

Source: [xlsxio_read.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L97) · [xlsxio_read.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L102)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c8d6d5641837eaad"></a>
## `xlsxioread_open_filehandle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filehandle` | `int` | file handle of .xlsx file opened with read access in binary mode |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreader`.

```c
DLL_EXPORT_XLSXIO xlsxioreader xlsxioread_open_filehandle ( int filehandle )
```

open .xlsx file

**Result:** read handle for .xlsx object or NULL on error

sa: xlsxioread_close()

**Call shape [`xlsxioread_open_filehandle`](../document.lm2#L105860):**

```lm2
document\sheet\xlsxio\xlsxioread_open_filehandle(input_filehandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-464)

Source: [xlsxio_read.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L104) · [xlsxio_read.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L109)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_107dec41e596c56e"></a>
## `xlsxioread_open_memory`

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

open .xlsx from memory buffer

**Result:** read handle for .xlsx object or NULL on error

sa: xlsxioread_close()

**Call shape [`xlsxioread_open_memory`](../document.lm2#L105877):**

```lm2
document\sheet\xlsxio\xlsxioread_open_memory(input_data input_datalen input_freedata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-605)

Source: [xlsxio_read.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L111) · [xlsxio_read.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L118)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_849fdb384d78db55"></a>
## `xlsxioread_process`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |
| `sheetname` | `@const_XLSXIOCHAR` | worksheet name (NULL for first sheet) |
| `flags` | `uint` | XLSXIOREAD_SKIP_ flag(s) to determine how data is processed |
| `cell_callback` | `xlsxioread_process_cell_callback_fn` | callback function called for each cell |
| `row_callback` | `xlsxioread_process_row_callback_fn` | callback function called after each row |
| `callbackdata` | `@` | callback data passed to xlsxioread_process |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_process ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags , xlsxioread_process_cell_callback_fn cell_callback , xlsxioread_process_row_callback_fn row_callback , void * callbackdata )
```

process all rows and columns of a worksheet in an .xlsx file

**Result:** zero on success, non-zero on error

sa: xlsxioread_process_row_callback_fn
sa: xlsxioread_process_cell_callback_fn

**Call shape [`xlsxioread_process`](../document.lm2#L105915):**

```lm2
document\sheet\xlsxio\xlsxioread_process(input_handle input_sheetname input_flags input_cell_callback input_row_callback input_callbackdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1321)

Source: [xlsxio_read.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L186) · [xlsxio_read.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L197)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_d8589d412f9b74a6"></a>
## `xlsxioread_sheet_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheet_close ( xlsxioreadersheet sheethandle )
```

close worksheet

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxioread_sheet_open()

**Call shape [`xlsxioread_sheet_close`](../document.lm2#L106236):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_close(input_sheethandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1486)

Source: [xlsxio_read.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L257) · [xlsxio_read.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L261)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_df3a4842457b8333"></a>
## `xlsxioread_sheet_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_unsigned_int`.

```c
DLL_EXPORT_XLSXIO unsigned int xlsxioread_sheet_flags ( xlsxioreadersheet sheethandle )
```

get flags used to open worksheet

**Native result:** `DLL_EXPORT_XLSXIO unsigned int`.

sa: xlsxioread_sheet_open()

**Call shape [`xlsxioread_sheet_flags`](../document.lm2#L106226):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_flags(input_sheethandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1316)

Source: [xlsxio_read.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L241) · [xlsxio_read.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_85ce5360743d7f46"></a>
## `xlsxioread_sheet_last_column_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_column_index ( xlsxioreadersheet sheethandle )
```

get index of last column read from current row in worksheet (returns 0 if no column was read yet)

**Native result:** `DLL_EXPORT_XLSXIO size_t`.

sa: xlsxioread_sheet_open()

**Call shape [`xlsxioread_sheet_last_column_index`](../document.lm2#L106210):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_column_index(input_sheethandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1311)

Source: [xlsxio_read.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L235) · [xlsxio_read.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L239)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_cf1e0de7a69dedbd"></a>
## `xlsxioread_sheet_last_row_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_size_t`.

```c
DLL_EXPORT_XLSXIO size_t xlsxioread_sheet_last_row_index ( xlsxioreadersheet sheethandle )
```

get index of last row read from worksheet (returns 0 if no row was read yet)

**Native result:** `DLL_EXPORT_XLSXIO size_t`.

sa: xlsxioread_sheet_open()

**Call shape [`xlsxioread_sheet_last_row_index`](../document.lm2#L106216):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_last_row_index(input_sheethandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1306)

Source: [xlsxio_read.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L229) · [xlsxio_read.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L233)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c33f072b8320031d"></a>
## `xlsxioread_sheet_next_cell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `@DLL_EXPORT_XLSXIO_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO XLSXIOCHAR * xlsxioread_sheet_next_cell ( xlsxioreadersheet sheethandle )
```

get next cell from worksheet

**Result:** value (caller must free the result using xlsxioread_free()) or NULL if no more cells are available in the current row

sa: xlsxioread_sheet_open()
sa: xlsxioread_free()

**Call shape [`xlsxioread_sheet_next_cell`](../document.lm2#L106248):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell(input_sheethandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1525)

Source: [xlsxio_read.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L270) · [xlsxio_read.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L276)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_78083f17b8e27f2e"></a>
## `xlsxioread_sheet_next_cell_datetime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@time_t` | pointer where date and time data will be stored if data is available |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_datetime ( xlsxioreadersheet sheethandle , time_t * pvalue )
```

get next cell from worksheet as date and time data

**Result:** non-zero if a new cell was available in the current row

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()

**Call shape [`xlsxioread_sheet_next_cell_datetime`](../document.lm2#L105987):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_datetime(input_sheethandle input_pvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1634)

Source: [xlsxio_read.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L306) · [xlsxio_read.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L313)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_f6720120dacee81d"></a>
## `xlsxioread_sheet_next_cell_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@double` | pointer where floating point value will be stored if data is available |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_float ( xlsxioreadersheet sheethandle , double * pvalue )
```

get next cell from worksheet as a floating point value

**Result:** non-zero if a new cell was available in the current row

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()

**Call shape [`xlsxioread_sheet_next_cell_float`](../document.lm2#L105944):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_float(input_sheethandle input_pvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1623)

Source: [xlsxio_read.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L297) · [xlsxio_read.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L304)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c91a313c73523c8a"></a>
## `xlsxioread_sheet_next_cell_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@int64_t` | pointer where integer will be stored if data is available |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_int ( xlsxioreadersheet sheethandle , int64_t * pvalue )
```

get next cell from worksheet as an integer

**Result:** non-zero if a new cell was available in the current row

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()

**Call shape [`xlsxioread_sheet_next_cell_int`](../document.lm2#L105958):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_int(input_sheethandle input_pvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1607)

Source: [xlsxio_read.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L288) · [xlsxio_read.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L295)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_47be77d0787c74b8"></a>
## `xlsxioread_sheet_next_cell_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |
| `pvalue` | `@@XLSXIOCHAR` | pointer where string will be stored if data is available (caller must free the result using xlsxioread_free()) |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_cell_string ( xlsxioreadersheet sheethandle , XLSXIOCHAR * * pvalue )
```

get next cell from worksheet as a string

**Result:** non-zero if a new cell was available in the current row

sa: xlsxioread_sheet_open()
sa: xlsxioread_sheet_next_cell()
sa: xlsxioread_free()

**Call shape [`xlsxioread_sheet_next_cell_string`](../document.lm2#L105973):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_cell_string(input_sheethandle input_pvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1595)

Source: [xlsxio_read.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L278) · [xlsxio_read.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L286)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_93109e54cdf2bc27"></a>
## `xlsxioread_sheet_next_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheethandle` | `xlsxioreadersheet` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxioread_sheet_next_row ( xlsxioreadersheet sheethandle )
```

get next row from worksheet (to be called before each row)

**Result:** non-zero if a new row is available

sa: xlsxioread_sheet_open()

**Call shape [`xlsxioread_sheet_next_row`](../document.lm2#L106200):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_next_row(input_sheethandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1502)

Source: [xlsxio_read.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L263) · [xlsxio_read.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L268)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_dba8273eb57c1e31"></a>
## `xlsxioread_sheet_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |
| `sheetname` | `@const_XLSXIOCHAR` | worksheet name (NULL for first sheet) |
| `flags` | `uint` | XLSXIOREAD_SKIP_ flag(s) to determine how data is processed |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreadersheet`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheet xlsxioread_sheet_open ( xlsxioreader handle , const XLSXIOCHAR * sheetname , unsigned int flags )
```

open worksheet

**Result:** read handle for worksheet object or NULL in case of error

sa: xlsxioread_sheet_close()
sa: xlsxioread_open()

**Call shape [`xlsxioread_sheet_open`](../document.lm2#L105893):**

```lm2
document\sheet\xlsxio\xlsxioread_sheet_open(input_handle input_sheetname input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1471)

Source: [xlsxio_read.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L247) · [xlsxio_read.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L255)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9d6dda828b04ad51"></a>
## `xlsxioread_sheetlist_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | read handle for worksheet object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxioread_sheetlist_close ( xlsxioreadersheetlist sheetlisthandle )
```

close worksheet

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxioread_sheetlist_open()

**Call shape [`xlsxioread_sheetlist_close`](../document.lm2#L106269):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_close(input_sheetlisthandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1439)

Source: [xlsxio_read.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L211) · [xlsxio_read.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L215)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a10b1e417d45444b"></a>
## `xlsxioread_sheetlist_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sheetlisthandle` | `xlsxioreadersheetlist` | read handle for worksheet object |

**LMX result type:** `@DLL_EXPORT_XLSXIO_const_XLSXIOCHAR`.

```c
DLL_EXPORT_XLSXIO const XLSXIOCHAR * xlsxioread_sheetlist_next ( xlsxioreadersheetlist sheetlisthandle )
```

get next worksheet name

**Result:** name of worksheet or NULL if no more worksheets are available

sa: xlsxioread_sheetlist_open()

**Call shape [`xlsxioread_sheetlist_next`](../document.lm2#L106280):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_next(input_sheetlisthandle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1456)

Source: [xlsxio_read.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L217) · [xlsxio_read.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L222)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_18754a1dc848a110"></a>
## `xlsxioread_sheetlist_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxioreader` | read handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxioreadersheetlist`.

```c
DLL_EXPORT_XLSXIO xlsxioreadersheetlist xlsxioread_sheetlist_open ( xlsxioreader handle )
```

open list of worksheet names

**Native result:** `DLL_EXPORT_XLSXIO xlsxioreadersheetlist`.

sa: xlsxioread_sheetlist_close()
sa: xlsxioread_open()

**Call shape [`xlsxioread_sheetlist_open`](../document.lm2#L106178):**

```lm2
document\sheet\xlsxio\xlsxioread_sheetlist_open(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_read.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_read.c&lang=en#line-1408)

Source: [xlsxio_read.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L204) · [xlsxio_read.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_read.h#L209)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a4b155b0a97fc12b"></a>
## `xlsxiowrite_add_cell_datetime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `time_t` | date and time value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_datetime ( xlsxiowriter handle , time_t value )
```

add a cell with date and time data

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_next_row()

**Call shape [`xlsxiowrite_add_cell_datetime`](../document.lm2#L106083):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_datetime(input_handle input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1054)

Source: [xlsxio_write.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L147) · [xlsxio_write.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L152)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_a01ed746aff697cb"></a>
## `xlsxiowrite_add_cell_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `double` | floating point value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_float ( xlsxiowriter handle , double value )
```

add a cell with floating point data

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_next_row()

**Call shape [`xlsxiowrite_add_cell_float`](../document.lm2#L106030):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_float(input_handle input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1049)

Source: [xlsxio_write.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L140) · [xlsxio_write.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_941cc99e6c74759c"></a>
## `xlsxiowrite_add_cell_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `int64_t` | integer value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_int ( xlsxiowriter handle , int64_t value )
```

add a cell with integer data

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_next_row()

**Call shape [`xlsxiowrite_add_cell_int`](../document.lm2#L106043):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_int(input_handle input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1044)

Source: [xlsxio_write.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L133) · [xlsxio_write.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_b8cc93078719cbc4"></a>
## `xlsxiowrite_add_cell_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `value` | `const_char_ptr` | string value |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_cell_string ( xlsxiowriter handle , const char * value )
```

add a cell with string data

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_next_row()

**Call shape [`xlsxiowrite_add_cell_string`](../document.lm2#L106000):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_cell_string(input_handle input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1032)

Source: [xlsxio_write.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L126) · [xlsxio_write.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L131)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_ab90d0aeee5f2d07"></a>
## `xlsxiowrite_add_column`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `name` | `const_char_ptr` | column name |
| `width` | `int` | column width (in characters) Only one row of column names is supported or none. Call for each column, and finish column row by calling xlsxiowrite_next_row(). Must be called before any xlsxiowrite_next_row() or the xlsxiowrite_add_cell_ functions. |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_add_column ( xlsxiowriter handle , const char * name , int width )
```

add a column cell

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_next_row()
sa: xlsxiowrite_set_detection_rows()

**Call shape [`xlsxiowrite_add_column`](../document.lm2#L106017):**

```lm2
document\sheet\xlsxio\xlsxiowrite_add_column(input_handle input_name input_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1015)

Source: [xlsxio_write.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L114) · [xlsxio_write.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L124)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_c7dab37e1f0e013c"></a>
## `xlsxiowrite_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_int`.

```c
DLL_EXPORT_XLSXIO int xlsxiowrite_close ( xlsxiowriter handle )
```

close .xlsx file

**Result:** zero on success, non-zero on error

sa: xlsxiowrite_open()

**Call shape [`xlsxiowrite_close`](../document.lm2#L106302):**

```lm2
document\sheet\xlsxio\xlsxiowrite_close(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-790)

Source: [xlsxio_write.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L90) · [xlsxio_write.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L95)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_7532dd7e7737976d"></a>
## `xlsxiowrite_get_version`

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

get xlsxio_write version

#define CALCULATE_COLUMN_WIDTH(characters) ((double)characters + .75)

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_get_version_string()

**Call shape [`xlsxiowrite_get_version`](../document.lm2#L106117):**

```lm2
document\sheet\xlsxio\xlsxiowrite_get_version(input_pmajor input_pminor input_pmicro)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-74)

Source: [xlsxio_write.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L70) · [xlsxio_write.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L65) · [xlsxio_write.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L71)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_17dde5691e77b755"></a>
## `xlsxiowrite_get_version_string`

### Arguments

The C declaration does not specify an argument prototype.

**LMX result type:** `@DLL_EXPORT_XLSXIO_const_char`.

```c
DLL_EXPORT_XLSXIO const char * xlsxiowrite_get_version_string ( )
```

get xlsxio_write version string

**Result:** version string

sa: xlsxiowrite_get_version()

**Call form `xlsxiowrite_get_version_string`:** C99 f() does not establish the argument contract

**C implementation:** [xlsxio_write.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-84)

Source: [xlsxio_write.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L73) · [xlsxio_write.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L77)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_08dda6b982f5c8e4"></a>
## `xlsxiowrite_next_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_next_row ( xlsxiowriter handle )
```

mark the end of a row (next cell will start on a new row)

Windows (And Mac Office 2011+):

Unix Timestamp = (Excel Timestamp - 25569) * 86400
Excel Timestamp = (Unix Timestamp / 86400) + 25569

MAC OS X (pre Office 2011):

Unix Timestamp = (Excel Timestamp - 24107) * 86400
Excel Timestamp = (Unix Timestamp / 86400) + 24107

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_add_cell_string()

**Call shape [`xlsxiowrite_next_row`](../document.lm2#L106312):**

```lm2
document\sheet\xlsxio\xlsxiowrite_next_row(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1071)

Source: [xlsxio_write.c:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/lib/xlsxio_write.c#L1059) · [xlsxio_write.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L154) · [xlsxio_write.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L158)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_1dadf87a7cf6a4cc"></a>
## `xlsxiowrite_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | path of .xlsx file to open |
| `sheetname` | `const_char_ptr` | name of worksheet |

**LMX result type:** `DLL_EXPORT_XLSXIO_xlsxiowriter`.

```c
DLL_EXPORT_XLSXIO xlsxiowriter xlsxiowrite_open ( const char * filename , const char * sheetname )
```

create and open .xlsx file

**Result:** write handle for .xlsx object or NULL on error

sa: xlsxiowrite_close()

**Call shape [`xlsxiowrite_open`](../document.lm2#L105837):**

```lm2
document\sheet\xlsxio\xlsxiowrite_open(input_filename input_sheetname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-713)

Source: [xlsxio_write.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L82) · [xlsxio_write.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L88)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_9607109599d02be9"></a>
## `xlsxiowrite_set_detection_rows`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `rows` | `size_t` | number of rows to buffer in memory, zero for none Must be called before the first call to xlsxiowrite_next_row() |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_detection_rows ( xlsxiowriter handle , size_t rows )
```

specify how many initial rows will be buffered in memory to determine column widths

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_add_column()
sa: xlsxiowrite_next_row()

**Call shape [`xlsxiowrite_set_detection_rows`](../document.lm2#L106070):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_detection_rows(input_handle input_rows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-998)

Source: [xlsxio_write.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L97) · [xlsxio_write.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)


<a id="method-capi_4157a6593ace0f67"></a>
## `xlsxiowrite_set_row_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `xlsxiowriter` | write handle for .xlsx object |
| `height` | `size_t` | row height (in text lines), zero for unspecified Must be called before the first call to any xlsxiowrite_add_ function of the current row |

**LMX result type:** `DLL_EXPORT_XLSXIO_void`.

```c
DLL_EXPORT_XLSXIO void xlsxiowrite_set_row_height ( xlsxiowriter handle , size_t height )
```

specify the row height to use for the current and next rows

**Native result:** `DLL_EXPORT_XLSXIO void`.

sa: xlsxiowrite_next_row()

**Call shape [`xlsxiowrite_set_row_height`](../document.lm2#L106057):**

```lm2
document\sheet\xlsxio\xlsxiowrite_set_row_height(input_handle input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [xlsxio_write.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxlsxio%2Flib%2Fxlsxio_write.c&lang=en#line-1010)

Source: [xlsxio_write.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L106) · [xlsxio_write.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xlsxio/include/xlsxio_write.h#L112)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Office Open XML](https://en.wikipedia.org/wiki/Office_Open_XML) · [Repository: xlsxio](https://github.com/brechtsanders/xlsxio)
