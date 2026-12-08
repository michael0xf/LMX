# xlsxio:minizip — method reference

Pinned source version: `classic MiniZip 1.1 Zip64 as shipped in zlib 1.4`. License: Zlib AND Info-ZIP.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_543c76eec78cad8d"></a>
## `call_zopen64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pfilefunc` | `@const_zlib_filefunc64_32_def` | File I/O callback table combining 32-bit and 64-bit open, seek and tell operations and their opaque context. † |
| `filename` | `const_void_ptr` | File name passed unchanged to the selected open callback; its representation is defined by that backend. † |
| `mode` | `int` | ZLIB_FILEFUNC_MODE bitmask selecting read/write access and existing/create behaviour. † |

**LMX result type:** `voidpf`.

```c
voidpf call_zopen64 ( const zlib_filefunc64_32_def * pfilefunc , const void * filename , int mode )
```

#define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

In darwin and perhaps other BSD variants off_t is a 64 bit value, hence no need for specific 64 bit functions

**Native result:** `voidpf`.

**Call shape [`call_zopen64`](../archive.lm2#L10940):**

```lm2
archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ioapi.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-31)

Source: [ioapi.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.c#L18) · [ioapi.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L165) · [ioapi.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_ec8ac7575e83e714"></a>
## `call_zseek64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pfilefunc` | `@const_zlib_filefunc64_32_def` | File I/O callback table combining 32-bit and 64-bit open, seek and tell operations and their opaque context. † |
| `filestream` | `voidpf` | Stream handle returned by the configured open callback. † |
| `offset` | `ZPOS64_T` | Byte displacement passed to the seek callback relative to origin. † |
| `origin` | `int` | Seek reference: beginning, current position or end using ZLIB_FILEFUNC_SEEK constants. † |

**LMX result type:** `long`.

```c
long call_zseek64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream , ZPOS64_T offset , int origin )
```

**Native result:** `long`.

**Call shape [`call_zseek64`](../archive.lm2#L10968):**

```lm2
archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ioapi.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-40)

Source: [ioapi.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1b1f2f90001348d1"></a>
## `call_ztell64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pfilefunc` | `@const_zlib_filefunc64_32_def` | File I/O callback table combining 32-bit and 64-bit open, seek and tell operations and their opaque context. † |
| `filestream` | `voidpf` | Stream handle returned by the configured open callback. † |

**LMX result type:** `ZPOS64_T`.

```c
ZPOS64_T call_ztell64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream )
```

**Native result:** `ZPOS64_T`.

**Call shape [`call_ztell64`](../archive.lm2#L10952):**

```lm2
archive\minizip\call_ztell64(input_pfilefunc input_filestream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ioapi.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-53)

Source: [ioapi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_f85d4a1843b7361c"></a>
## `fill_fopen64_filefunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Output callback table populated with standard C FILE-based operations. † |

```c
void fill_fopen64_filefunc ( zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `void`.

**Call shape [`fill_fopen64_filefunc`](../archive.lm2#L11617):**

```lm2
archive\minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ioapi.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-222)

Source: [ioapi.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_36a8aa57a3417ebf"></a>
## `fill_fopen_filefunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Output callback table populated with standard C FILE-based operations. † |

```c
void fill_fopen_filefunc ( zlib_filefunc_def * pzlib_filefunc_def )
```

**Native result:** `void`.

**Call shape [`fill_fopen_filefunc`](../archive.lm2#L11626):**

```lm2
archive\minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ioapi.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-211)

Source: [ioapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L150)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_9bd14a0bfea4b759"></a>
## `fill_zlib_filefunc64_32_def_from_filefunc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_filefunc64_32` | `@zlib_filefunc64_32_def` | Output mixed-width callback table initialized from the 32-bit interface. † |
| `p_filefunc32` | `@const_zlib_filefunc_def` | Input 32-bit file I/O callbacks to adapt. † |

```c
void fill_zlib_filefunc64_32_def_from_filefunc32 ( zlib_filefunc64_32_def * p_filefunc64_32 , const zlib_filefunc_def * p_filefunc32 )
```

**Native result:** `void`.

**Call shape [`fill_zlib_filefunc64_32_def_from_filefunc32`](../archive.lm2#L10979):**

```lm2
archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ioapi.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-66)

Source: [ioapi.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e62997b436c6391e"></a>
## `unzClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzClose ( unzFile file )
```

Open a Zip file, like unz64Open, but provide a set of file low level API for read/write the zip file (see ioapi.h)

Close a ZipFile opened with unzOpen.
If there is files inside the .Zip opened with unzOpenCurrentFile (see later),
these files MUST be closed with unzCloseCurrentFile before call unzClose.
return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape [`unzClose`](../archive.lm2#L11699):**

```lm2
archive\minizip\unzClose(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-668)

Source: [unzip.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L663) · [unzip.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L194) · [unzip.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L199)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_060bf366faa7d41b"></a>
## `unzCloseCurrentFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzCloseCurrentFile ( unzFile file )
```

Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

Close the file in zip opened with unzOpenCurrentFile
Return UNZ_CRCERROR if all the file was read but the CRC is not good

**Native result:** `int`.

**Call shape [`unzCloseCurrentFile`](../archive.lm2#L11707):**

```lm2
archive\minizip\unzCloseCurrentFile(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1867)

Source: [unzip.c:1863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1863) · [unzip.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L369) · [unzip.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L379)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_658d1495b170d3e4"></a>
## `unzGetCurrentFileInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pfile_info` | `@unz_file_info` | Optional output metadata for the current member: method, sizes, CRC, timestamps and attributes. † |
| `szFileName` | `@char` | Output buffer receiving the current archive member name. † |
| `fileNameBufferSize` | `uLong` | Capacity in bytes of the member-name output buffer. † |
| `extraField` | `@` | Output buffer receiving the member extra field from the central directory. † |
| `extraFieldBufferSize` | `uLong` | Capacity in bytes of the central-directory extra-field output buffer. † |
| `szComment` | `@char` | Output buffer receiving the comment of the current archive member. † |
| `commentBufferSize` | `uLong` | Capacity in bytes of the member-comment output buffer. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetCurrentFileInfo ( unzFile file , unz_file_info * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

**Native result:** `int`.

**Call shape [`unzGetCurrentFileInfo`](../archive.lm2#L11154):**

```lm2
archive\minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1019)

Source: [unzip.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L298)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e4570cbb5862b97d"></a>
## `unzGetCurrentFileInfo64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pfile_info` | `@unz_file_info64` | Optional output metadata for the current member: method, sizes, CRC, timestamps and attributes. † |
| `szFileName` | `@char` | Output buffer receiving the current archive member name. † |
| `fileNameBufferSize` | `uLong` | Capacity in bytes of the member-name output buffer. † |
| `extraField` | `@` | Output buffer receiving the member extra field from the central directory. † |
| `extraFieldBufferSize` | `uLong` | Capacity in bytes of the central-directory extra-field output buffer. † |
| `szComment` | `@char` | Output buffer receiving the comment of the current archive member. † |
| `commentBufferSize` | `uLong` | Capacity in bytes of the member-comment output buffer. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetCurrentFileInfo64 ( unzFile file , unz_file_info64 * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape [`unzGetCurrentFileInfo64`](../archive.lm2#L11130):**

```lm2
archive\minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1008)

Source: [unzip.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1003) · [unzip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L289)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_fa8be89d24bf47e5"></a>
## `unzGetCurrentFileZStreamPos64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetCurrentFileZStreamPos64 ( unzFile file )
```

Addition for GDAL : START

**Native result:** `ZPOS64_T`.

**Call shape [`unzGetCurrentFileZStreamPos64`](../archive.lm2#L11677):**

```lm2
archive\minizip\unzGetCurrentFileZStreamPos64(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1524)

Source: [unzip.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1522) · [unzip.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L325) · [unzip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L327)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_33db17ed768f4f15"></a>
## `unzGetFilePos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `file_pos` | `@unz_file_pos` | Receives the current central-directory position and member number for later restoration. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape [`unzGetFilePos`](../archive.lm2#L11166):**

```lm2
archive\minizip\unzGetFilePos(input_file input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1201)

Source: [unzip.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L265)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_96ab2e37489b222f"></a>
## `unzGetFilePos64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `file_pos` | `@unz64_file_pos` | Receives the current central-directory position and member number for later restoration. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetFilePos64 ( unzFile file , unz64_file_pos * file_pos )
```

typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset in file ZPOS64_T num_of_file; // # of file } unz_file_pos;

**Native result:** `int`.

**Call shape [`unzGetFilePos64`](../archive.lm2#L11104):**

```lm2
archive\minizip\unzGetFilePos64(input_file input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1186)

Source: [unzip.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1178) · [unzip.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L279)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e1c12f37dd13b9a3"></a>
## `unzGetGlobalComment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `szComment` | `@char` | Output buffer receiving the archive-wide comment. † |
| `uSizeBuf` | `uLong` | Capacity in bytes of the archive-comment output buffer. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetGlobalComment ( unzFile file , char * szComment , uLong uSizeBuf )
```

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

Get the global comment string of the ZipFile, in the szComment buffer.
uSizeBuf is the size of the szComment buffer.
return the number of byte copied or an error code <0

**Native result:** `int`.

**Call shape [`unzGetGlobalComment`](../archive.lm2#L11039):**

```lm2
archive\minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1913)

Source: [unzip.c:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1908) · [unzip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L211) · [unzip.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6d41243e73d8c91"></a>
## `unzGetGlobalInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pglobal_info` | `@unz_global_info` | Receives the number of archive members and the archive-comment length. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo ( unzFile file , unz_global_info * pglobal_info )
```

Close a ZipFile opened with unzOpen. If there is files inside the .Zip opened with unzOpenCurrentFile (see later), these files MUST be closed with unzCloseCurrentFile before call unzClose. return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape [`unzGetGlobalInfo`](../archive.lm2#L11187):**

```lm2
archive\minizip\unzGetGlobalInfo(input_file input_pglobal_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-696)

Source: [unzip.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L200) · [unzip.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L206)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_466001e5c810b993"></a>
## `unzGetGlobalInfo64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pglobal_info` | `@unz_global_info64` | Receives the number of archive members and the archive-comment length. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo64 ( unzFile file , unz_global_info64 * pglobal_info )
```

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape [`unzGetGlobalInfo64`](../archive.lm2#L11201):**

```lm2
archive\minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-687)

Source: [unzip.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L683) · [unzip.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_0b2b96eeee1a3952"></a>
## `unzGetLocalExtrafield`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `buf` | `voidp` | Output buffer for the local-header extra field; NULL requests its size without copying. † |
| `len` | `uint` | Capacity in bytes of the local extra-field output buffer. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetLocalExtrafield ( unzFile file , voidp buf , unsigned len )
```

return 1 if the end of file was reached, 0 elsewhere

Read extra field from the current file (opened by unzOpenCurrentFile)
This is the local-header version of the extra field (sometimes, there is
more info in the local-header version than in the central-header)

if buf==NULL, it return the size of the local extra field that can be read

if buf!=NULL, len is the size of the buffer, the extra header is copied in
buf.
the return value is the number of bytes copied in buf, or (if <0)
the error code

**Native result:** `int`.

**Call shape [`unzGetLocalExtrafield`](../archive.lm2#L11228):**

```lm2
archive\minizip\unzGetLocalExtrafield(input_file input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1820)

Source: [unzip.c:1808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1808) · [unzip.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L407) · [unzip.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L411)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_f620c092b8f55548"></a>
## `unzGetOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `uLong`.

```c
extern uLong ZEXPORT unzGetOffset ( unzFile file )
```

**Native result:** `uLong`.

**Call shape [`unzGetOffset`](../archive.lm2#L11741):**

```lm2
archive\minizip\unzGetOffset(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1954)

Source: [unzip.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L431)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_696813c9ed34092e"></a>
## `unzGetOffset64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetOffset64 ( unzFile file )
```

Get the current file offset

Additions by RX '2004

**Native result:** `ZPOS64_T`.

**Call shape [`unzGetOffset64`](../archive.lm2#L11683):**

```lm2
archive\minizip\unzGetOffset64(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1940)

Source: [unzip.c:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1939) · [unzip.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L429) · [unzip.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L430)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_0032e1989976e501"></a>
## `unzGoToFilePos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `file_pos` | `@unz_file_pos` | Previously saved central-directory position and member number to restore. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGoToFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape [`unzGoToFilePos`](../archive.lm2#L11172):**

```lm2
archive\minizip\unzGoToFilePos(input_file input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1233)

Source: [unzip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L269)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_84bd2d59413cb3ba"></a>
## `unzGoToFilePos64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `file_pos` | `@const_unz64_file_pos` | Previously saved central-directory position and member number to restore. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGoToFilePos64 ( unzFile file , const unz64_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape [`unzGoToFilePos64`](../archive.lm2#L11051):**

```lm2
archive\minizip\unzGoToFilePos64(input_file input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1212)

Source: [unzip.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L283)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_d0f4c7de13fd12e0"></a>
## `unzGoToFirstFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGoToFirstFile ( unzFile file )
```

Unzip package allow you browse the directory of the zipfile

Set the current file of the zipfile to the first file.
return UNZ_OK if there is no problem

**Native result:** `int`.

**Call shape [`unzGoToFirstFile`](../archive.lm2#L11713):**

```lm2
archive\minizip\unzGoToFirstFile(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1060)

Source: [unzip.c:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1056) · [unzip.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L228) · [unzip.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L230)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_a7d25b7166257f0e"></a>
## `unzGoToNextFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGoToNextFile ( unzFile file )
```

Set the current file of the zipfile to the first file. return UNZ_OK if there is no problem

Set the current file of the zipfile to the next file.
return UNZ_OK if there is no problem
return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

**Native result:** `int`.

**Call shape [`unzGoToNextFile`](../archive.lm2#L11719):**

```lm2
archive\minizip\unzGoToNextFile(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1080)

Source: [unzip.c:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1075) · [unzip.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L231) · [unzip.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L236)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_66e0e9bcdded63f0"></a>
## `unzLocateFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `szFileName` | `const_char_ptr` | Archive member name searched in the central directory, not a host filesystem path. † |
| `iCaseSensitivity` | `int` | Name comparison mode: 1 is case-sensitive, 2 ignores case, 0 uses the platform default. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzLocateFile ( unzFile file , const char * szFileName , int iCaseSensitivity )
```

Set the current file of the zipfile to the next file. return UNZ_OK if there is no problem return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

Try locate the file szFileName in the zipfile.
For the iCaseSensitivity signification, see unzStringFileNameCompare

**Result:** UNZ_OK if the file is found. It becomes the current file.
UNZ_END_OF_LIST_OF_FILE if the file is not found

**Call shape [`unzLocateFile`](../archive.lm2#L11023):**

```lm2
archive\minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1112)

Source: [unzip.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1104) · [unzip.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L237) · [unzip.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L243)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7ffb05db4a74ddd6"></a>
## `unzOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen ( const char * path )
```

Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

**Native result:** `unzFile`.

**Call shape [`unzOpen`](../archive.lm2#L10720):**

```lm2
archive\minizip\unzOpen(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-655)

Source: [unzip.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L157) · [unzip.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L167)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_26f05af6945b412b"></a>
## `unzOpen2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2 ( const char * path , zlib_filefunc_def * pzlib_filefunc_def )
```

Open a Zip file. path contain the full pathname (by example, on a Windows XP computer "c:\\zlib\\zlib113.zip" or on an Unix computer "zlib/zlib113.zip". If the zipfile cannot be opened (file don't exist or in not valid), the return value is NULL. Else, the return value is a unzFile Handle, usable with other function of this unzip package. the "64" function take a const void* pointer, because the path is just the value passed to the open64_file_func callback. Under Windows, if UNICODE is defined, using fill_fopen64_filefunc, the path is a pointer to a wide unicode string (LPCTSTR is LPCWSTR), so const char* does not describe the reality

**Native result:** `unzFile`.

**Call shape [`unzOpen2`](../archive.lm2#L10852):**

```lm2
archive\minizip\unzOpen2(input_path input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-628)

Source: [unzip.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L169) · [unzip.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L185)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_0cef6383b6d85974"></a>
## `unzOpen2_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_void_ptr` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2_64 ( const void * path , zlib_filefunc64_def * pzlib_filefunc_def )
```

Open a Zip file, like unzOpen, but provide a set of file low level API for read/write the zip file (see ioapi.h)

**Native result:** `unzFile`.

**Call shape [`unzOpen2_64`](../archive.lm2#L10909):**

```lm2
archive\minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-640)

Source: [unzip.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L187) · [unzip.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L192)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_df6cfdd7f86c6f30"></a>
## `unzOpen64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_void_ptr` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen64 ( const void * path )
```

**Native result:** `unzFile`.

**Call shape [`unzOpen64`](../archive.lm2#L10740):**

```lm2
archive\minizip\unzOpen64(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-659)

Source: [unzip.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L168)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_92019bb2d44087d9"></a>
## `unzOpenCurrentFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile ( unzFile file )
```

for reading the content of the current zipfile, you can open it, read data from it, and close it (you can close it before reading all the file)

**Native result:** `int`.

**Call shape [`unzOpenCurrentFile`](../archive.lm2#L11726):**

```lm2
archive\minizip\unzOpenCurrentFile(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1510)

Source: [unzip.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L333) · [unzip.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L337)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_4bb39c54ace803a6"></a>
## `unzOpenCurrentFile2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `method` | `@int` | Receives the stored compression method of the current member. † |
| `level` | `@int` | Optional output for the compression level inferred from the member flags. † |
| `raw` | `int` | If nonzero, read the compressed member bytes without inflating them. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile2 ( unzFile file , int * method , int * level , int raw )
```

Open for reading data the current file in the zipfile. password is a crypting password If there is no error, the return value is UNZ_OK.

**Native result:** `int`.

**Call shape [`unzOpenCurrentFile2`](../archive.lm2#L11069):**

```lm2
archive\minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1518)

Source: [unzip.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L345) · [unzip.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L351)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_783ed20d27140428"></a>
## `unzOpenCurrentFile3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `method` | `@int` | Receives the stored compression method of the current member. † |
| `level` | `@int` | Optional output for the compression level inferred from the member flags. † |
| `raw` | `int` | If nonzero, read the compressed member bytes without inflating them. † |
| `password` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile3 ( unzFile file , int * method , int * level , int raw , const char * password )
```

Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

Open for reading data the current file in the zipfile.
If there is no error and the file is opened, the return value is UNZ_OK.

**Native result:** `int`.

**Call shape [`unzOpenCurrentFile3`](../archive.lm2#L11090):**

```lm2
archive\minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1340)

Source: [unzip.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1336) · [unzip.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L355) · [unzip.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L364)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_ef97593434351b20"></a>
## `unzOpenCurrentFilePassword`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `password` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFilePassword ( unzFile file , const char * password )
```

Open for reading data the current file in the zipfile. If there is no error, the return value is UNZ_OK.

**Native result:** `int`.

**Call shape [`unzOpenCurrentFilePassword`](../archive.lm2#L11005):**

```lm2
archive\minizip\unzOpenCurrentFilePassword(input_file input_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1514)

Source: [unzip.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L338) · [unzip.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L343)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_09af489c1808d665"></a>
## `unzReadCurrentFile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `buf` | `voidp` | Destination buffer for bytes read from the opened archive member. † |
| `len` | `uint` | Maximum number of member bytes to copy to the output buffer. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzReadCurrentFile ( unzFile file , voidp buf , unsigned len )
```

Close the file in zip opened with unzOpenCurrentFile Return UNZ_CRCERROR if all the file was read but the CRC is not good

Read bytes from the current file.
buf contain buffer where data must be copied
len the size of buf.

return the number of byte copied if some bytes are copied
return 0 if the end of file was reached
return <0 with error code if there is an error
(UNZ_ERRNO for IO error, or zLib error for uncompress error)

**Native result:** `int`.

**Call shape [`unzReadCurrentFile`](../archive.lm2#L11237):**

```lm2
archive\minizip\unzReadCurrentFile(input_file input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1549)

Source: [unzip.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1539) · [unzip.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L380) · [unzip.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L385)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_8eee807b56a7a573"></a>
## `unzRepair`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `const_char_ptr` | file to recover |
| `fileOut` | `const_char_ptr` | output file after recovery |
| `fileOutTmp` | `const_char_ptr` | temporary file name used for recovery |
| `nRecovered` | `@uLong` | Receives the number of archive entries recovered. † |
| `bytesRecovered` | `@uLong` | Receives the number of compressed data bytes recovered from member records. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzRepair ( const char * file , const char * fileOut , const char * fileOutTmp , uLong * nRecovered , uLong * bytesRecovered )
```

Repair a ZIP file (missing central directory)

**Native result:** `int`.

**Call shape [`unzRepair`](../archive.lm2#L10789):**

```lm2
archive\minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mztools.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=en#line-33)

Source: [mztools.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L20) · [mztools.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L25)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7168f26e441cb5a5"></a>
## `unzSetOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pos` | `uLong` | Central-directory byte offset identifying the member to make current. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzSetOffset ( unzFile file , uLong pos )
```

**Native result:** `int`.

**Call shape [`unzSetOffset`](../archive.lm2#L11213):**

```lm2
archive\minizip\unzSetOffset(input_file input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1980)

Source: [unzip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L435)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_97d995308904cca8"></a>
## `unzSetOffset64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pos` | `ZPOS64_T` | Central-directory byte offset identifying the member to make current. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzSetOffset64 ( unzFile file , ZPOS64_T pos )
```

Set the current file offset

**Native result:** `int`.

**Call shape [`unzSetOffset64`](../archive.lm2#L10992):**

```lm2
archive\minizip\unzSetOffset64(input_file input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1963)

Source: [unzip.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L433) · [unzip.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L434)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7663e78276659375"></a>
## `unzStringFileNameCompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fileName1` | `const_char_ptr` | One of the two archive member names being compared. † |
| `fileName2` | `const_char_ptr` | One of the two archive member names being compared. † |
| `iCaseSensitivity` | `int` | Name comparison mode: 1 is case-sensitive, 2 ignores case, 0 uses the platform default. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzStringFileNameCompare ( const char * fileName1 , const char * fileName2 , int iCaseSensitivity )
```

Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

**Native result:** `int`.

**Call shape [`unzStringFileNameCompare`](../archive.lm2#L10806):**

```lm2
archive\minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-301)

Source: [unzip.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L292) · [unzip.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L154)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1ee9a514ffe55428"></a>
## `unzeof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzeof ( unzFile file )
```

Give the current position in uncompressed data

return 1 if the end of file was reached, 0 elsewhere

**Native result:** `int`.

**Call shape [`unzeof`](../archive.lm2#L11732):**

```lm2
archive\minizip\unzeof(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1789)

Source: [unzip.c:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1786) · [unzip.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L402) · [unzip.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L406)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_77e0ca4e49272a13"></a>
## `unztell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `z_off_t`.

```c
extern z_off_t ZEXPORT unztell ( unzFile file )
```

Read bytes from the current file (opened by unzOpenCurrentFile) buf contain buffer where data must be copied len the size of buf.

return the number of byte copied if some bytes are copied
return 0 if the end of file was reached
return <0 with error code if there is an error
(UNZ_ERRNO for IO error, or zLib error for uncompress error)

Give the current position in uncompressed data

**Native result:** `z_off_t`.

**Call shape [`unztell`](../archive.lm2#L11752):**

```lm2
archive\minizip\unztell(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1756)

Source: [unzip.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1753) · [unzip.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L388) · [unzip.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L399)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_3cab8238d2b9846a"></a>
## `unztell64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unztell64 ( unzFile file )
```

**Native result:** `ZPOS64_T`.

**Call shape [`unztell64`](../archive.lm2#L11688):**

```lm2
archive\minizip\unztell64(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [unzip.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1770)

Source: [unzip.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L401)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_117b749d313fa3eb"></a>
## `zipAlreadyThere`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `name` | `const_char_ptr` | Archive member name searched in the central directory, not a host filesystem path. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipAlreadyThere ( zipFile file , char const * name )
```

Return 0 if name is not in the central directory so far, 1 if it is, -1 if the central directory is invalid, -2 if out of memory, or ZIP_PARAMERROR if file is NULL.

**Native result:** `int`.

**Call shape [`zipAlreadyThere`](../archive.lm2#L11278):**

```lm2
archive\minizip\zipAlreadyThere(input_file input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-470)

Source: [zip.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L467) · [zip.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6ce2a1878178583"></a>
## `zipClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `global_comment` | `const_char_ptr` | Archive-wide comment to write when finalizing the ZIP. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipClose ( zipFile file , const char * global_comment )
```

Close the current file in the zipfile, for file opened with parameter raw=1 in zipOpenNewFileInZip2 uncompressed_size and crc32 are value for the uncompressed size

**Native result:** `int`.

**Call shape [`zipClose`](../archive.lm2#L11265):**

```lm2
archive\minizip\zipClose(input_file input_global_comment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2107)

Source: [zip.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L341) · [zip.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L347)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_ba5531c475088d1b"></a>
## `zipCloseFileInZip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipCloseFileInZip ( zipFile file )
```

Write data in the zipfile

**Native result:** `int`.

**Call shape [`zipCloseFileInZip`](../archive.lm2#L11853):**

```lm2
archive\minizip\zipCloseFileInZip(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1979)

Source: [zip.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L318) · [zip.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L322)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_33523d0cb3332d3e"></a>
## `zipCloseFileInZipRaw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `uncompressed_size` | `uLong` | Original uncompressed size in bytes of the member supplied in raw compressed form. † |
| `crc32` | `uLong` | CRC-32 of the original uncompressed member data for the final ZIP metadata. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipCloseFileInZipRaw ( zipFile file , uLong uncompressed_size , uLong crc32 )
```

Close the current file in the zipfile

**Native result:** `int`.

**Call shape [`zipCloseFileInZipRaw`](../archive.lm2#L11608):**

```lm2
archive\minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1729)

Source: [zip.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L323) · [zip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L327)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_cbfb00ff16015f23"></a>
## `zipCloseFileInZipRaw64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `uncompressed_size` | `ZPOS64_T` | Original uncompressed size in bytes of the member supplied in raw compressed form. † |
| `crc32` | `uLong` | CRC-32 of the original uncompressed member data for the final ZIP metadata. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipCloseFileInZipRaw64 ( zipFile file , ZPOS64_T uncompressed_size , uLong crc32 )
```

**Native result:** `int`.

**Call shape [`zipCloseFileInZipRaw64`](../archive.lm2#L11251):**

```lm2
archive\minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1733)

Source: [zip.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L331)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1cd9d54730ac100a"></a>
## `zipOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen ( const char * pathname , int append )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen`](../archive.lm2#L10818):**

```lm2
archive\minizip\zipOpen(input_pathname input_append)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1131)

Source: [zip.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L117)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e6d33797337cf63e"></a>
## `zipOpen2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |
| `globalcomment` | `@zipcharpc` | Optional output pointer to the existing archive comment when opening an archive for append. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2 ( const char * pathname , int append , zipcharpc * globalcomment , zlib_filefunc_def * pzlib_filefunc_def )
```

Note : there is no delete function into a zipfile. If you want delete file into a zipfile, you must open a zipfile, and create another Of course, you can use RAW reading and writing to copy the file you did not want delete

**Native result:** `zipFile`.

**Call shape [`zipOpen2`](../archive.lm2#L10837):**

```lm2
archive\minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1104)

Source: [zip.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L133) · [zip.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_178e1f0e96ece663"></a>
## `zipOpen2_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const_void_ptr` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |
| `globalcomment` | `@zipcharpc` | Optional output pointer to the existing archive comment when opening an archive for append. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2_64 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen2_64`](../archive.lm2#L10896):**

```lm2
archive\minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1115)

Source: [zip.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_f83ead02103c95db"></a>
## `zipOpen3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const_void_ptr` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |
| `globalcomment` | `@zipcharpc` | Optional output pointer to the existing archive comment when opening an archive for append. † |
| `pzlib_filefunc64_32_def` | `@zlib_filefunc64_32_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen3 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_32_def * pzlib_filefunc64_32_def )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen3`](../archive.lm2#L10880):**

```lm2
archive\minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1030)

Source: [zip.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_88278fe620d004fc"></a>
## `zipOpen64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const_void_ptr` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen64 ( const void * pathname , int append )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen64`](../archive.lm2#L10864):**

```lm2
archive\minizip\zipOpen64(input_pathname input_append)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1135)

Source: [zip.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7a03b01b20c55bee"></a>
## `zipOpenNewFileInZip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | Name of the member inside the ZIP archive. † |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip`](../archive.lm2#L11535):**

```lm2
archive\minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1578)

Source: [zip.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L153)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_84de1cc0699c54b6"></a>
## `zipOpenNewFileInZip2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | the filename in zip (if NULL, '-' without quote will be used |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw )
```

Open a file in the ZIP for writing. zipfi contain supplemental information if extrafield_local!=NULL and size_extrafield_local>0, extrafield_local contains the extrafield data for the local header if extrafield_global!=NULL and size_extrafield_global>0, extrafield_global contains the extrafield data for the global header size_extrafield_local and size_extrafield_global are limited to 65535 by the format, or less depending on the presence of Zip64 subfields -- size_extrafield_local needs to leave room for a 20-byte Zip64 subfield if zip64 is true, and size_extrafield_global needs to leave room for a 12 to 28 byte Zip64 subfield in case the offset or length exceeds 2^32-1 if comment != NULL, comment contains the comment string method contains the compression method (0 for store, Z_DEFLATED for deflate) level contains the level of compression (can be Z_DEFAULT_COMPRESSION) zip64 is set to 1 if a zip64 extended information block should be added to the local file header. this MUST be '1' if the uncompressed size is >= 0xffffffff.

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip2`](../archive.lm2#L11430):**

```lm2
archive\minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1542)

Source: [zip.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L176) · [zip.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L198)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_5075e2554c4099b3"></a>
## `zipOpenNewFileInZip2_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | Name of the member inside the ZIP archive. † |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int zip64 )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip2_64`](../archive.lm2#L11396):**

```lm2
archive\minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1554)

Source: [zip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L211)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_0a60ca66d565f827"></a>
## `zipOpenNewFileInZip3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | Name of the member inside the ZIP archive. † |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |
| `crcForCrypting` | `uLong` | CRC-32 of the uncompressed member, used to construct the traditional ZIP encryption header. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting )
```

Same than zipOpenNewFileInZip, except if raw=1, we write raw file

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip3`](../archive.lm2#L11319):**

```lm2
archive\minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1514)

Source: [zip.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L223) · [zip.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L227)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7534e31f1393b419"></a>
## `zipOpenNewFileInZip3_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | Name of the member inside the ZIP archive. † |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |
| `crcForCrypting` | `uLong` | CRC-32 of the uncompressed member, used to construct the traditional ZIP encryption header. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , int zip64 )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip3_64`](../archive.lm2#L11577):**

```lm2
archive\minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1528)

Source: [zip.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L244)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1a19b90f198dc304"></a>
## `zipOpenNewFileInZip4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | Name of the member inside the ZIP archive. † |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const_char_ptr` | crypting password (NULL for no crypting) |
| `crcForCrypting` | `uLong` | crc of file to compress (needed for crypting) |
| `versionMadeBy` | `uLong` | Value stored in the ZIP central-directory Version made by field. † |
| `flagBase` | `uLong` | Base general-purpose ZIP flags, combined with flags derived from compression and encryption. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase )
```

Same than zipOpenNewFileInZip2, except windowBits,memLevel,,strategy : see parameter strategy in deflateInit2

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip4`](../archive.lm2#L11364):**

```lm2
archive\minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1499)

Source: [zip.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L262) · [zip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L269)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_3ef6beb11dd92c2a"></a>
## `zipOpenNewFileInZip4_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | Name of the member inside the ZIP archive. † |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const_char_ptr` | Password supplied to the authentication or key-derivation operation. † |
| `crcForCrypting` | `uLong` | CRC-32 of the uncompressed member, used to construct the traditional ZIP encryption header. † |
| `versionMadeBy` | `uLong` | Value stored in the ZIP central-directory Version made by field. † |
| `flagBase` | `uLong` | Base general-purpose ZIP flags, combined with flags derived from compression and encryption. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase , int zip64 )
```

NOTE. When writing RAW the ZIP64 extended information in extrafield_local and extrafield_global needs to be stripped before calling this function it can be done with zipRemoveExtraInfoBlock

It is not done here because then we need to realloc a new buffer since parameters are 'const' and I want to minimize
unnecessary allocations.

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip4_64`](../archive.lm2#L11507):**

```lm2
archive\minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1275)

Source: [zip.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L1267) · [zip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L289)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_780c5fa16b887faa"></a>
## `zipOpenNewFileInZip64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const_char_ptr` | Name of the member inside the ZIP archive. † |
| `zipfi` | `@const_zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const_void_ptr` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const_void_ptr` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const_char_ptr` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int zip64 )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip64`](../archive.lm2#L11459):**

```lm2
archive\minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1566)

Source: [zip.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L164)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_23b4d34b529f338e"></a>
## `zipRemoveExtraInfoBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pData` | `@char` | Extra-field buffer edited in place to remove blocks with the requested header identifier. † |
| `dataLen` | `@int` | Extra-field byte length on entry, updated after matching blocks are removed. † |
| `sHeader` | `short` | Extra-field header identifier to remove, such as 0x0001 for ZIP64. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipRemoveExtraInfoBlock ( char * pData , int * dataLen , short sHeader )
```

Close the zipfile

**Native result:** `int`.

**Call shape [`zipRemoveExtraInfoBlock`](../archive.lm2#L10924):**

```lm2
archive\minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2177)

Source: [zip.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L349) · [zip.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_47af86519d9a5e47"></a>
## `zipWriteInFileInZip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `buf` | `const_void_ptr` | Input member data to write; already compressed when the member was opened in raw mode. † |
| `len` | `uint` | Number of input bytes to write to the current member. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipWriteInFileInZip ( zipFile file , const void * buf , unsigned len )
```

Same than zipOpenNewFileInZip4, except versionMadeBy : value for Version made by field flag : value for flag field (compression level info will be added)

**Native result:** `int`.

**Call shape [`zipWriteInFileInZip`](../archive.lm2#L11593):**

```lm2
archive\minizip\zipWriteInFileInZip(input_file input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zip.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1628)

Source: [zip.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L308) · [zip.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L315)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)
