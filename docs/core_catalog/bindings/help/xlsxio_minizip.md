# xlsxio:minizip — method reference

Pinned source version: `classic MiniZip 1.1 Zip64 as shipped in zlib 1.4`. License: Zlib AND Info-ZIP.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_543c76eec78cad8d"></a>
## `call_zopen64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pfilefunc` | `const zlib_filefunc64_32_def *` | Parameter of the source C declaration. |
| `filename` | `const void *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
voidpf call_zopen64 ( const zlib_filefunc64_32_def * pfilefunc , const void * filename , int mode )
```

#define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

In darwin and perhaps other BSD variants off_t is a 64 bit value, hence no need for specific 64 bit functions

**Native result:** `voidpf`.

**Call shape:**

```lm2
archive\minizip\call_zopen64(pfilefunc := input_pfilefunc; filename := input_filename; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ioapi.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.c#L18) · [ioapi.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L165) · [ioapi.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L169)


<a id="method-capi_ec8ac7575e83e714"></a>
## `call_zseek64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pfilefunc` | `const zlib_filefunc64_32_def *` | Parameter of the source C declaration. |
| `filestream` | `voidpf` | Parameter of the source C declaration. |
| `offset` | `ZPOS64_T` | Parameter of the source C declaration. |
| `origin` | `int` | Parameter of the source C declaration. |

```c
long call_zseek64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream , ZPOS64_T offset , int origin )
```

**Native result:** `long`.

**Call shape:**

```lm2
archive\minizip\call_zseek64(pfilefunc := input_pfilefunc; filestream := input_filestream; offset := input_offset; origin := input_origin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ioapi.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b1f2f90001348d1"></a>
## `call_ztell64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pfilefunc` | `const zlib_filefunc64_32_def *` | Parameter of the source C declaration. |
| `filestream` | `voidpf` | Parameter of the source C declaration. |

```c
ZPOS64_T call_ztell64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream )
```

**Native result:** `ZPOS64_T`.

**Call shape:**

```lm2
archive\minizip\call_ztell64(pfilefunc := input_pfilefunc; filestream := input_filestream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ioapi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f85d4a1843b7361c"></a>
## `fill_fopen64_filefunc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pzlib_filefunc_def` | `zlib_filefunc64_def *` | Parameter of the source C declaration. |

```c
void fill_fopen64_filefunc ( zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\minizip\fill_fopen64_filefunc(pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ioapi.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_36a8aa57a3417ebf"></a>
## `fill_fopen_filefunc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pzlib_filefunc_def` | `zlib_filefunc_def *` | Parameter of the source C declaration. |

```c
void fill_fopen_filefunc ( zlib_filefunc_def * pzlib_filefunc_def )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\minizip\fill_fopen_filefunc(pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ioapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L150)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bd14a0bfea4b759"></a>
## `fill_zlib_filefunc64_32_def_from_filefunc32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `p_filefunc64_32` | `zlib_filefunc64_32_def *` | Parameter of the source C declaration. |
| `p_filefunc32` | `const zlib_filefunc_def *` | Parameter of the source C declaration. |

```c
void fill_zlib_filefunc64_32_def_from_filefunc32 ( zlib_filefunc64_32_def * p_filefunc64_32 , const zlib_filefunc_def * p_filefunc32 )
```

**Native result:** `void`.

**Call shape:**

```lm2
archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(p_filefunc64_32 := input_p_filefunc64_32; p_filefunc32 := input_p_filefunc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ioapi.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L173)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e62997b436c6391e"></a>
## `unzClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzClose ( unzFile file )
```

Open a Zip file, like unz64Open, but provide a set of file low level API for read/write the zip file (see ioapi.h)

Close a ZipFile opened with unzOpen.
If there is files inside the .Zip opened with unzOpenCurrentFile (see later),
these files MUST be closed with unzCloseCurrentFile before call unzClose.
return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzClose(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L663) · [unzip.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L194) · [unzip.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L199)


<a id="method-capi_060bf366faa7d41b"></a>
## `unzCloseCurrentFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzCloseCurrentFile ( unzFile file )
```

Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

Close the file in zip opened with unzOpenCurrentFile
Return UNZ_CRCERROR if all the file was read but the CRC is not good

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzCloseCurrentFile(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1863) · [unzip.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L369) · [unzip.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L379)


<a id="method-capi_658d1495b170d3e4"></a>
## `unzGetCurrentFileInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `pfile_info` | `unz_file_info *` | Parameter of the source C declaration. |
| `szFileName` | `char *` | Parameter of the source C declaration. |
| `fileNameBufferSize` | `uLong` | Parameter of the source C declaration. |
| `extraField` | `void *` | Parameter of the source C declaration. |
| `extraFieldBufferSize` | `uLong` | Parameter of the source C declaration. |
| `szComment` | `char *` | Parameter of the source C declaration. |
| `commentBufferSize` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGetCurrentFileInfo ( unzFile file , unz_file_info * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGetCurrentFileInfo(file := input_file; pfile_info := input_pfile_info; szFileName := input_szFileName; fileNameBufferSize := input_fileNameBufferSize; extraField := input_extraField; extraFieldBufferSize := input_extraFieldBufferSize; szComment := input_szComment; commentBufferSize := input_commentBufferSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L298)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4570cbb5862b97d"></a>
## `unzGetCurrentFileInfo64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `pfile_info` | `unz_file_info64 *` | Parameter of the source C declaration. |
| `szFileName` | `char *` | Parameter of the source C declaration. |
| `fileNameBufferSize` | `uLong` | Parameter of the source C declaration. |
| `extraField` | `void *` | Parameter of the source C declaration. |
| `extraFieldBufferSize` | `uLong` | Parameter of the source C declaration. |
| `szComment` | `char *` | Parameter of the source C declaration. |
| `commentBufferSize` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGetCurrentFileInfo64 ( unzFile file , unz_file_info64 * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )
```

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGetCurrentFileInfo64(file := input_file; pfile_info := input_pfile_info; szFileName := input_szFileName; fileNameBufferSize := input_fileNameBufferSize; extraField := input_extraField; extraFieldBufferSize := input_extraFieldBufferSize; szComment := input_szComment; commentBufferSize := input_commentBufferSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1003) · [unzip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L289)


<a id="method-capi_fa8be89d24bf47e5"></a>
## `unzGetCurrentFileZStreamPos64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern ZPOS64_T ZEXPORT unzGetCurrentFileZStreamPos64 ( unzFile file )
```

Addition for GDAL : START

**Native result:** `ZPOS64_T`.

**Call shape:**

```lm2
archive\minizip\unzGetCurrentFileZStreamPos64(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1522) · [unzip.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L325) · [unzip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L327)


<a id="method-capi_33db17ed768f4f15"></a>
## `unzGetFilePos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `file_pos` | `unz_file_pos *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGetFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGetFilePos(file := input_file; file_pos := input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L265)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96ab2e37489b222f"></a>
## `unzGetFilePos64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `file_pos` | `unz64_file_pos *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGetFilePos64 ( unzFile file , unz64_file_pos * file_pos )
```

typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset in file ZPOS64_T num_of_file; // # of file } unz_file_pos;

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGetFilePos64(file := input_file; file_pos := input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1178) · [unzip.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L279)


<a id="method-capi_e1c12f37dd13b9a3"></a>
## `unzGetGlobalComment`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `szComment` | `char *` | Parameter of the source C declaration. |
| `uSizeBuf` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGetGlobalComment ( unzFile file , char * szComment , uLong uSizeBuf )
```

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

Get the global comment string of the ZipFile, in the szComment buffer.
uSizeBuf is the size of the szComment buffer.
return the number of byte copied or an error code <0

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGetGlobalComment(file := input_file; szComment := input_szComment; uSizeBuf := input_uSizeBuf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1908) · [unzip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L211) · [unzip.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L217)


<a id="method-capi_b6d41243e73d8c91"></a>
## `unzGetGlobalInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `pglobal_info` | `unz_global_info *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGetGlobalInfo ( unzFile file , unz_global_info * pglobal_info )
```

Close a ZipFile opened with unzOpen. If there is files inside the .Zip opened with unzOpenCurrentFile (see later), these files MUST be closed with unzCloseCurrentFile before call unzClose. return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGetGlobalInfo(file := input_file; pglobal_info := input_pglobal_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L200) · [unzip.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L206)


<a id="method-capi_466001e5c810b993"></a>
## `unzGetGlobalInfo64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `pglobal_info` | `unz_global_info64 *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGetGlobalInfo64 ( unzFile file , unz_global_info64 * pglobal_info )
```

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGetGlobalInfo64(file := input_file; pglobal_info := input_pglobal_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L683) · [unzip.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L209)


<a id="method-capi_0b2b96eeee1a3952"></a>
## `unzGetLocalExtrafield`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `buf` | `voidp` | Parameter of the source C declaration. |
| `len` | `unsigned` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\minizip\unzGetLocalExtrafield(file := input_file; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1808) · [unzip.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L407) · [unzip.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L411)


<a id="method-capi_f620c092b8f55548"></a>
## `unzGetOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern uLong ZEXPORT unzGetOffset ( unzFile file )
```

**Native result:** `uLong`.

**Call shape:**

```lm2
archive\minizip\unzGetOffset(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L431)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_696813c9ed34092e"></a>
## `unzGetOffset64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern ZPOS64_T ZEXPORT unzGetOffset64 ( unzFile file )
```

Get the current file offset

Additions by RX '2004

**Native result:** `ZPOS64_T`.

**Call shape:**

```lm2
archive\minizip\unzGetOffset64(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1939) · [unzip.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L429) · [unzip.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L430)


<a id="method-capi_0032e1989976e501"></a>
## `unzGoToFilePos`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `file_pos` | `unz_file_pos *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGoToFilePos ( unzFile file , unz_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGoToFilePos(file := input_file; file_pos := input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L269)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84bd2d59413cb3ba"></a>
## `unzGoToFilePos64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `file_pos` | `const unz64_file_pos *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGoToFilePos64 ( unzFile file , const unz64_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGoToFilePos64(file := input_file; file_pos := input_file_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0f4c7de13fd12e0"></a>
## `unzGoToFirstFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGoToFirstFile ( unzFile file )
```

Unzip package allow you browse the directory of the zipfile

Set the current file of the zipfile to the first file.
return UNZ_OK if there is no problem

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGoToFirstFile(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1056) · [unzip.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L228) · [unzip.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L230)


<a id="method-capi_a7d25b7166257f0e"></a>
## `unzGoToNextFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzGoToNextFile ( unzFile file )
```

Set the current file of the zipfile to the first file. return UNZ_OK if there is no problem

Set the current file of the zipfile to the next file.
return UNZ_OK if there is no problem
return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzGoToNextFile(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1075) · [unzip.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L231) · [unzip.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L236)


<a id="method-capi_66e0e9bcdded63f0"></a>
## `unzLocateFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `szFileName` | `const char *` | Parameter of the source C declaration. |
| `iCaseSensitivity` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzLocateFile ( unzFile file , const char * szFileName , int iCaseSensitivity )
```

Set the current file of the zipfile to the next file. return UNZ_OK if there is no problem return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

Try locate the file szFileName in the zipfile.
For the iCaseSensitivity signification, see unzStringFileNameCompare

**Result:** UNZ_OK if the file is found. It becomes the current file.
UNZ_END_OF_LIST_OF_FILE if the file is not found

**Call shape:**

```lm2
archive\minizip\unzLocateFile(file := input_file; szFileName := input_szFileName; iCaseSensitivity := input_iCaseSensitivity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1104) · [unzip.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L237) · [unzip.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L243)


<a id="method-capi_7ffb05db4a74ddd6"></a>
## `unzOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |

```c
extern unzFile ZEXPORT unzOpen ( const char * path )
```

Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

**Native result:** `unzFile`.

**Call shape:**

```lm2
archive\minizip\unzOpen(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L157) · [unzip.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L167)


<a id="method-capi_26f05af6945b412b"></a>
## `unzOpen2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const char *` | Parameter of the source C declaration. |
| `pzlib_filefunc_def` | `zlib_filefunc_def *` | Parameter of the source C declaration. |

```c
extern unzFile ZEXPORT unzOpen2 ( const char * path , zlib_filefunc_def * pzlib_filefunc_def )
```

Open a Zip file. path contain the full pathname (by example, on a Windows XP computer "c:\\zlib\\zlib113.zip" or on an Unix computer "zlib/zlib113.zip". If the zipfile cannot be opened (file don't exist or in not valid), the return value is NULL. Else, the return value is a unzFile Handle, usable with other function of this unzip package. the "64" function take a const void* pointer, because the path is just the value passed to the open64_file_func callback. Under Windows, if UNICODE is defined, using fill_fopen64_filefunc, the path is a pointer to a wide unicode string (LPCTSTR is LPCWSTR), so const char* does not describe the reality

**Native result:** `unzFile`.

**Call shape:**

```lm2
archive\minizip\unzOpen2(path := input_path; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L169) · [unzip.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L185)


<a id="method-capi_0cef6383b6d85974"></a>
## `unzOpen2_64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const void *` | Parameter of the source C declaration. |
| `pzlib_filefunc_def` | `zlib_filefunc64_def *` | Parameter of the source C declaration. |

```c
extern unzFile ZEXPORT unzOpen2_64 ( const void * path , zlib_filefunc64_def * pzlib_filefunc_def )
```

Open a Zip file, like unzOpen, but provide a set of file low level API for read/write the zip file (see ioapi.h)

**Native result:** `unzFile`.

**Call shape:**

```lm2
archive\minizip\unzOpen2_64(path := input_path; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L187) · [unzip.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L192)


<a id="method-capi_df6cfdd7f86c6f30"></a>
## `unzOpen64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const void *` | Parameter of the source C declaration. |

```c
extern unzFile ZEXPORT unzOpen64 ( const void * path )
```

**Native result:** `unzFile`.

**Call shape:**

```lm2
archive\minizip\unzOpen64(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_92019bb2d44087d9"></a>
## `unzOpenCurrentFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzOpenCurrentFile ( unzFile file )
```

for reading the content of the current zipfile, you can open it, read data from it, and close it (you can close it before reading all the file)

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzOpenCurrentFile(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L333) · [unzip.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L337)


<a id="method-capi_4bb39c54ace803a6"></a>
## `unzOpenCurrentFile2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `method` | `int *` | Parameter of the source C declaration. |
| `level` | `int *` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzOpenCurrentFile2 ( unzFile file , int * method , int * level , int raw )
```

Open for reading data the current file in the zipfile. password is a crypting password If there is no error, the return value is UNZ_OK.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzOpenCurrentFile2(file := input_file; method := input_method; level := input_level; raw := input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L345) · [unzip.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L351)


<a id="method-capi_783ed20d27140428"></a>
## `unzOpenCurrentFile3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `method` | `int *` | Parameter of the source C declaration. |
| `level` | `int *` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |
| `password` | `const char *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzOpenCurrentFile3 ( unzFile file , int * method , int * level , int raw , const char * password )
```

Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

Open for reading data the current file in the zipfile.
If there is no error and the file is opened, the return value is UNZ_OK.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzOpenCurrentFile3(file := input_file; method := input_method; level := input_level; raw := input_raw; password := input_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1336) · [unzip.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L355) · [unzip.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L364)


<a id="method-capi_ef97593434351b20"></a>
## `unzOpenCurrentFilePassword`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `password` | `const char *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzOpenCurrentFilePassword ( unzFile file , const char * password )
```

Open for reading data the current file in the zipfile. If there is no error, the return value is UNZ_OK.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzOpenCurrentFilePassword(file := input_file; password := input_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L338) · [unzip.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L343)


<a id="method-capi_09af489c1808d665"></a>
## `unzReadCurrentFile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `buf` | `voidp` | Parameter of the source C declaration. |
| `len` | `unsigned` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\minizip\unzReadCurrentFile(file := input_file; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1539) · [unzip.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L380) · [unzip.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L385)


<a id="method-capi_8eee807b56a7a573"></a>
## `unzRepair`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `const char *` | file to recover |
| `fileOut` | `const char *` | output file after recovery |
| `fileOutTmp` | `const char *` | temporary file name used for recovery |
| `nRecovered` | `uLong *` | Parameter of the source C declaration. |
| `bytesRecovered` | `uLong *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzRepair ( const char * file , const char * fileOut , const char * fileOutTmp , uLong * nRecovered , uLong * bytesRecovered )
```

Repair a ZIP file (missing central directory)

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzRepair(file := input_file; fileOut := input_fileOut; fileOutTmp := input_fileOutTmp; nRecovered := input_nRecovered; bytesRecovered := input_bytesRecovered)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mztools.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L20) · [mztools.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L25)


<a id="method-capi_7168f26e441cb5a5"></a>
## `unzSetOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `pos` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzSetOffset ( unzFile file , uLong pos )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzSetOffset(file := input_file; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L435)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97d995308904cca8"></a>
## `unzSetOffset64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |
| `pos` | `ZPOS64_T` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzSetOffset64 ( unzFile file , ZPOS64_T pos )
```

Set the current file offset

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzSetOffset64(file := input_file; pos := input_pos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L433) · [unzip.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L434)


<a id="method-capi_7663e78276659375"></a>
## `unzStringFileNameCompare`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fileName1` | `const char *` | Parameter of the source C declaration. |
| `fileName2` | `const char *` | Parameter of the source C declaration. |
| `iCaseSensitivity` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzStringFileNameCompare ( const char * fileName1 , const char * fileName2 , int iCaseSensitivity )
```

Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzStringFileNameCompare(fileName1 := input_fileName1; fileName2 := input_fileName2; iCaseSensitivity := input_iCaseSensitivity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L292) · [unzip.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L154)


<a id="method-capi_1ee9a514ffe55428"></a>
## `unzeof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern int ZEXPORT unzeof ( unzFile file )
```

Give the current position in uncompressed data

return 1 if the end of file was reached, 0 elsewhere

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\unzeof(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1786) · [unzip.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L402) · [unzip.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L406)


<a id="method-capi_77e0ca4e49272a13"></a>
## `unztell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\minizip\unztell(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.c#L1753) · [unzip.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L388) · [unzip.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L399)


<a id="method-capi_3cab8238d2b9846a"></a>
## `unztell64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `unzFile` | Parameter of the source C declaration. |

```c
extern ZPOS64_T ZEXPORT unztell64 ( unzFile file )
```

**Native result:** `ZPOS64_T`.

**Call shape:**

```lm2
archive\minizip\unztell64(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [unzip.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L401)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_117b749d313fa3eb"></a>
## `zipAlreadyThere`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `name` | `char const *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipAlreadyThere ( zipFile file , char const * name )
```

Return 0 if name is not in the central directory so far, 1 if it is, -1 if the central directory is invalid, -2 if out of memory, or ZIP_PARAMERROR if file is NULL.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipAlreadyThere(file := input_file; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.c:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L467) · [zip.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L335)


<a id="method-capi_b6ce2a1878178583"></a>
## `zipClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `global_comment` | `const char *` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipClose ( zipFile file , const char * global_comment )
```

Close the current file in the zipfile, for file opened with parameter raw=1 in zipOpenNewFileInZip2 uncompressed_size and crc32 are value for the uncompressed size

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipClose(file := input_file; global_comment := input_global_comment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L341) · [zip.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L347)


<a id="method-capi_ba5531c475088d1b"></a>
## `zipCloseFileInZip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipCloseFileInZip ( zipFile file )
```

Write data in the zipfile

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipCloseFileInZip(file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L318) · [zip.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L322)


<a id="method-capi_33523d0cb3332d3e"></a>
## `zipCloseFileInZipRaw`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `uncompressed_size` | `uLong` | Parameter of the source C declaration. |
| `crc32` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipCloseFileInZipRaw ( zipFile file , uLong uncompressed_size , uLong crc32 )
```

Close the current file in the zipfile

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipCloseFileInZipRaw(file := input_file; uncompressed_size := input_uncompressed_size; crc32 := input_crc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L323) · [zip.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L327)


<a id="method-capi_cbfb00ff16015f23"></a>
## `zipCloseFileInZipRaw64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `uncompressed_size` | `ZPOS64_T` | Parameter of the source C declaration. |
| `crc32` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipCloseFileInZipRaw64 ( zipFile file , ZPOS64_T uncompressed_size , uLong crc32 )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipCloseFileInZipRaw64(file := input_file; uncompressed_size := input_uncompressed_size; crc32 := input_crc32)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L331)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1cd9d54730ac100a"></a>
## `zipOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pathname` | `const char *` | Parameter of the source C declaration. |
| `append` | `int` | Parameter of the source C declaration. |

```c
extern zipFile ZEXPORT zipOpen ( const char * pathname , int append )
```

**Native result:** `zipFile`.

**Call shape:**

```lm2
archive\minizip\zipOpen(pathname := input_pathname; append := input_append)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6d33797337cf63e"></a>
## `zipOpen2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pathname` | `const char *` | Parameter of the source C declaration. |
| `append` | `int` | Parameter of the source C declaration. |
| `globalcomment` | `zipcharpc *` | Parameter of the source C declaration. |
| `pzlib_filefunc_def` | `zlib_filefunc_def *` | Parameter of the source C declaration. |

```c
extern zipFile ZEXPORT zipOpen2 ( const char * pathname , int append , zipcharpc * globalcomment , zlib_filefunc_def * pzlib_filefunc_def )
```

Note : there is no delete function into a zipfile. If you want delete file into a zipfile, you must open a zipfile, and create another Of course, you can use RAW reading and writing to copy the file you did not want delete

**Native result:** `zipFile`.

**Call shape:**

```lm2
archive\minizip\zipOpen2(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L133) · [zip.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L138)


<a id="method-capi_178e1f0e96ece663"></a>
## `zipOpen2_64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pathname` | `const void *` | Parameter of the source C declaration. |
| `append` | `int` | Parameter of the source C declaration. |
| `globalcomment` | `zipcharpc *` | Parameter of the source C declaration. |
| `pzlib_filefunc_def` | `zlib_filefunc64_def *` | Parameter of the source C declaration. |

```c
extern zipFile ZEXPORT zipOpen2_64 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `zipFile`.

**Call shape:**

```lm2
archive\minizip\zipOpen2_64(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc_def := input_pzlib_filefunc_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L143)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f83ead02103c95db"></a>
## `zipOpen3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pathname` | `const void *` | Parameter of the source C declaration. |
| `append` | `int` | Parameter of the source C declaration. |
| `globalcomment` | `zipcharpc *` | Parameter of the source C declaration. |
| `pzlib_filefunc64_32_def` | `zlib_filefunc64_32_def *` | Parameter of the source C declaration. |

```c
extern zipFile ZEXPORT zipOpen3 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_32_def * pzlib_filefunc64_32_def )
```

**Native result:** `zipFile`.

**Call shape:**

```lm2
archive\minizip\zipOpen3(pathname := input_pathname; append := input_append; globalcomment := input_globalcomment; pzlib_filefunc64_32_def := input_pzlib_filefunc64_32_def)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L148)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88278fe620d004fc"></a>
## `zipOpen64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pathname` | `const void *` | Parameter of the source C declaration. |
| `append` | `int` | Parameter of the source C declaration. |

```c
extern zipFile ZEXPORT zipOpen64 ( const void * pathname , int append )
```

**Native result:** `zipFile`.

**Call shape:**

```lm2
archive\minizip\zipOpen64(pathname := input_pathname; append := input_append)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a03b01b20c55bee"></a>
## `zipOpenNewFileInZip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84de1cc0699c54b6"></a>
## `zipOpenNewFileInZip2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | the filename in zip (if NULL, '-' without quote will be used |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip2 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw )
```

Open a file in the ZIP for writing. zipfi contain supplemental information if extrafield_local!=NULL and size_extrafield_local>0, extrafield_local contains the extrafield data for the local header if extrafield_global!=NULL and size_extrafield_global>0, extrafield_global contains the extrafield data for the global header size_extrafield_local and size_extrafield_global are limited to 65535 by the format, or less depending on the presence of Zip64 subfields -- size_extrafield_local needs to leave room for a 20-byte Zip64 subfield if zip64 is true, and size_extrafield_global needs to leave room for a 12 to 28 byte Zip64 subfield in case the offset or length exceeds 2^32-1 if comment != NULL, comment contains the comment string method contains the compression method (0 for store, Z_DEFLATED for deflate) level contains the level of compression (can be Z_DEFAULT_COMPRESSION) zip64 is set to 1 if a zip64 extended information block should be added to the local file header. this MUST be '1' if the uncompressed size is >= 0xffffffff.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip2(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L176) · [zip.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L198)


<a id="method-capi_5075e2554c4099b3"></a>
## `zipOpenNewFileInZip2_64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |
| `zip64` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip2_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int zip64 )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip2_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; zip64 := input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L211)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a60ca66d565f827"></a>
## `zipOpenNewFileInZip3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |
| `windowBits` | `int` | Parameter of the source C declaration. |
| `memLevel` | `int` | Parameter of the source C declaration. |
| `strategy` | `int` | Parameter of the source C declaration. |
| `password` | `const char *` | Parameter of the source C declaration. |
| `crcForCrypting` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip3 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting )
```

Same than zipOpenNewFileInZip, except if raw=1, we write raw file

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip3(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L223) · [zip.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L227)


<a id="method-capi_7534e31f1393b419"></a>
## `zipOpenNewFileInZip3_64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |
| `windowBits` | `int` | Parameter of the source C declaration. |
| `memLevel` | `int` | Parameter of the source C declaration. |
| `strategy` | `int` | Parameter of the source C declaration. |
| `password` | `const char *` | Parameter of the source C declaration. |
| `crcForCrypting` | `uLong` | Parameter of the source C declaration. |
| `zip64` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip3_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , int zip64 )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip3_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; zip64 := input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L244)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a19b90f198dc304"></a>
## `zipOpenNewFileInZip4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |
| `windowBits` | `int` | Parameter of the source C declaration. |
| `memLevel` | `int` | Parameter of the source C declaration. |
| `strategy` | `int` | Parameter of the source C declaration. |
| `password` | `const char *` | crypting password (NULL for no crypting) |
| `crcForCrypting` | `uLong` | crc of file to compress (needed for crypting) |
| `versionMadeBy` | `uLong` | Parameter of the source C declaration. |
| `flagBase` | `uLong` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip4 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase )
```

Same than zipOpenNewFileInZip2, except windowBits,memLevel,,strategy : see parameter strategy in deflateInit2

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip4(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; versionMadeBy := input_versionMadeBy; flagBase := input_flagBase)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L262) · [zip.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L269)


<a id="method-capi_3ef6beb11dd92c2a"></a>
## `zipOpenNewFileInZip4_64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `raw` | `int` | Parameter of the source C declaration. |
| `windowBits` | `int` | Parameter of the source C declaration. |
| `memLevel` | `int` | Parameter of the source C declaration. |
| `strategy` | `int` | Parameter of the source C declaration. |
| `password` | `const char *` | Parameter of the source C declaration. |
| `crcForCrypting` | `uLong` | Parameter of the source C declaration. |
| `versionMadeBy` | `uLong` | Parameter of the source C declaration. |
| `flagBase` | `uLong` | Parameter of the source C declaration. |
| `zip64` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip4_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase , int zip64 )
```

NOTE. When writing RAW the ZIP64 extended information in extrafield_local and extrafield_global needs to be stripped before calling this function it can be done with zipRemoveExtraInfoBlock

It is not done here because then we need to realloc a new buffer since parameters are 'const' and I want to minimize
unnecessary allocations.

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip4_64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; raw := input_raw; windowBits := input_windowBits; memLevel := input_memLevel; strategy := input_strategy; password := input_password; crcForCrypting := input_crcForCrypting; versionMadeBy := input_versionMadeBy; flagBase := input_flagBase; zip64 := input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.c#L1267) · [zip.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L289)


<a id="method-capi_780c5fa16b887faa"></a>
## `zipOpenNewFileInZip64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `zipfi` | `const zip_fileinfo *` | Parameter of the source C declaration. |
| `extrafield_local` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_local` | `uInt` | Parameter of the source C declaration. |
| `extrafield_global` | `const void *` | Parameter of the source C declaration. |
| `size_extrafield_global` | `uInt` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `method` | `int` | Parameter of the source C declaration. |
| `level` | `int` | Parameter of the source C declaration. |
| `zip64` | `int` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipOpenNewFileInZip64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int zip64 )
```

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipOpenNewFileInZip64(file := input_file; filename := input_filename; zipfi := input_zipfi; extrafield_local := input_extrafield_local; size_extrafield_local := input_size_extrafield_local; extrafield_global := input_extrafield_global; size_extrafield_global := input_size_extrafield_global; comment := input_comment; method := input_method; level := input_level; zip64 := input_zip64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L164)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23b4d34b529f338e"></a>
## `zipRemoveExtraInfoBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pData` | `char *` | Parameter of the source C declaration. |
| `dataLen` | `int *` | Parameter of the source C declaration. |
| `sHeader` | `short` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipRemoveExtraInfoBlock ( char * pData , int * dataLen , short sHeader )
```

Close the zipfile

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipRemoveExtraInfoBlock(pData := input_pData; dataLen := input_dataLen; sHeader := input_sHeader)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L349) · [zip.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L354)


<a id="method-capi_47af86519d9a5e47"></a>
## `zipWriteInFileInZip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `zipFile` | Parameter of the source C declaration. |
| `buf` | `const void *` | Parameter of the source C declaration. |
| `len` | `unsigned` | Parameter of the source C declaration. |

```c
extern int ZEXPORT zipWriteInFileInZip ( zipFile file , const void * buf , unsigned len )
```

Same than zipOpenNewFileInZip4, except versionMadeBy : value for Version made by field flag : value for flag field (compression level info will be added)

**Native result:** `int`.

**Call shape:**

```lm2
archive\minizip\zipWriteInFileInZip(file := input_file; buf := input_buf; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zip.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L308) · [zip.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L315)
