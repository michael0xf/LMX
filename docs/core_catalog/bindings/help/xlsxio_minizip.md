# xlsxio:minizip — method reference

Pinned source version: `classic MiniZip 1.1 Zip64 as shipped in zlib 1.4`. License: Zlib AND Info-ZIP.

<a id="example"></a>
## LMX example · `unzStringFileNameCompare`

Supply C strings `Report.xml` and `report.XML`. Choose mode 2 for case-insensitive comparison.

```lm2
SameEntryName:
    const: @char: first
    const: @char: second
    return: int
    run:
        int:
            mode := 2
            order := archive\minizip\unzStringFileNameCompare(first second mode)
        return: order = 0
```

The comparison returns 0. The method treats the names as equal independently of platform defaults.

[`unzStringFileNameCompare`](#method-capi_7663e78276659375)

## Practical examples

- [Write ZIP with classic MiniZip](#scenario-more_data_minizip_entry)

## Function examples

[`unzClose`](#worked-capi_e62997b436c6391e)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_543c76eec78cad8d"></a>
## `call_zopen64`

#define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pfilefunc` | `const: @zlib_filefunc64_32_def` | File I/O callback table combining 32-bit and 64-bit open, seek and tell operations and their opaque context. † |
| `filename` | `const: @` | File name passed unchanged to the selected open callback; its representation is defined by that backend. † |
| `mode` | `int` | ZLIB_FILEFUNC_MODE bitmask selecting read/write access and existing/create behaviour. † |

**LMX result type:** `voidpf`.

```c
voidpf call_zopen64 ( const zlib_filefunc64_32_def * pfilefunc , const void * filename , int mode )
```

**Native result:** `voidpf`.

**Call shape [`call_zopen64`](../archive.lm2#L11189):**

```lm2
archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
```

<details>
<summary>Details from the library documentation</summary>

In darwin and perhaps other BSD variants off_t is a 64 bit value, hence no need for specific 64 bit functions

</details>

**C implementation:** [ioapi.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-31)

Source: [ioapi.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-18) · [ioapi.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-165) · [LMX adapter: archive.lm2:11176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11176) · [ioapi.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-169) · [LMX adapter: archive.lm2:11176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11176)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_ec8ac7575e83e714"></a>
## `call_zseek64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pfilefunc` | `const: @zlib_filefunc64_32_def` | File I/O callback table combining 32-bit and 64-bit open, seek and tell operations and their opaque context. † |
| `filestream` | `voidpf` | Stream handle returned by the configured open callback. † |
| `offset` | `ZPOS64_T` | Byte displacement passed to the seek callback relative to origin. † |
| `origin` | `int` | Seek reference: beginning, current position or end using ZLIB_FILEFUNC_SEEK constants. † |

**LMX result type:** `long`.

```c
long call_zseek64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream , ZPOS64_T offset , int origin )
```

**Native result:** `long`.

**Call shape [`call_zseek64`](../archive.lm2#L11219):**

```lm2
archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
```

**C implementation:** [ioapi.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-40)

Source: [ioapi.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-170) · [LMX adapter: archive.lm2:11207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1b1f2f90001348d1"></a>
## `call_ztell64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pfilefunc` | `const: @zlib_filefunc64_32_def` | File I/O callback table combining 32-bit and 64-bit open, seek and tell operations and their opaque context. † |
| `filestream` | `voidpf` | Stream handle returned by the configured open callback. † |

**LMX result type:** `ZPOS64_T`.

```c
ZPOS64_T call_ztell64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream )
```

**Native result:** `ZPOS64_T`.

**Call shape [`call_ztell64`](../archive.lm2#L11202):**

```lm2
archive\minizip\call_ztell64(input_pfilefunc input_filestream)
```

**C implementation:** [ioapi.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-53)

Source: [ioapi.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-171) · [LMX adapter: archive.lm2:11194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11194)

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

**Call shape [`fill_fopen64_filefunc`](../archive.lm2#L11852):**

```lm2
archive\minizip\fill_fopen64_filefunc(input_pzlib_filefunc_def)
```

**C implementation:** [ioapi.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-222)

Source: [ioapi.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-149) · [LMX adapter: archive.lm2:11847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11847)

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

**Call shape [`fill_fopen_filefunc`](../archive.lm2#L11862):**

```lm2
archive\minizip\fill_fopen_filefunc(input_pzlib_filefunc_def)
```

**C implementation:** [ioapi.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-211)

Source: [ioapi.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-150) · [LMX adapter: archive.lm2:11857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11857)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_9bd14a0bfea4b759"></a>
## `fill_zlib_filefunc64_32_def_from_filefunc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_filefunc64_32` | `@zlib_filefunc64_32_def` | Output mixed-width callback table initialized from the 32-bit interface. † |
| `p_filefunc32` | `const: @zlib_filefunc_def` | Input 32-bit file I/O callbacks to adapt. † |

```c
void fill_zlib_filefunc64_32_def_from_filefunc32 ( zlib_filefunc64_32_def * p_filefunc64_32 , const zlib_filefunc_def * p_filefunc32 )
```

**Native result:** `void`.

**Call shape [`fill_zlib_filefunc64_32_def_from_filefunc32`](../archive.lm2#L11231):**

```lm2
archive\minizip\fill_zlib_filefunc64_32_def_from_filefunc32(input_p_filefunc64_32 input_p_filefunc32)
```

**C implementation:** [ioapi.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=en#line-66)

Source: [ioapi.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=en#line-173) · [LMX adapter: archive.lm2:11224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11224)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e62997b436c6391e"></a>
## `unzClose`

Open a Zip file, like unz64Open, but provide a set of file low level API for read/write the zip file (see ioapi.h)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzClose ( unzFile file )
```

**Native result:** `int`.

**Call shape [`unzClose`](../archive.lm2#L11943):**

```lm2
archive\minizip\unzClose(input_file)
```

<a id="worked-capi_e62997b436c6391e"></a>
**LMX example · `unzClose`**

Compare the result of `unzClose` with a reference value `expected` of the same type.

```lm2
int: observed := archive\minizip\unzClose(file), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Close a ZipFile opened with unzOpen.
If there is files inside the .Zip opened with unzOpenCurrentFile (see later),
these files MUST be closed with unzCloseCurrentFile before call unzClose.
return UNZ_OK if there is no problem.

</details>

**C implementation:** [unzip.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-668)

Source: [unzip.c:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-663) · [unzip.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-194) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936) · [unzip.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-199) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_060bf366faa7d41b"></a>
## `unzCloseCurrentFile`

Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzCloseCurrentFile ( unzFile file )
```

**Native result:** `int`.

**Call shape [`unzCloseCurrentFile`](../archive.lm2#L11951):**

```lm2
archive\minizip\unzCloseCurrentFile(input_file)
```

<details>
<summary>Details from the library documentation</summary>

Close the file in zip opened with unzOpenCurrentFile
Return UNZ_CRCERROR if all the file was read but the CRC is not good

</details>

**C implementation:** [unzip.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1867)

Source: [unzip.c:1863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1863) · [unzip.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-369) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936) · [unzip.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-379) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936)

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

**Call shape [`unzGetCurrentFileInfo`](../archive.lm2#L11408):**

```lm2
archive\minizip\unzGetCurrentFileInfo(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

**C implementation:** [unzip.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1019)

Source: [unzip.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-298) · [LMX adapter: archive.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11388)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e4570cbb5862b97d"></a>
## `unzGetCurrentFileInfo64`

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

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

**Native result:** `int`.

**Call shape [`unzGetCurrentFileInfo64`](../archive.lm2#L11383):**

```lm2
archive\minizip\unzGetCurrentFileInfo64(input_file input_pfile_info input_szFileName input_fileNameBufferSize input_extraField input_extraFieldBufferSize input_szComment input_commentBufferSize)
```

**C implementation:** [unzip.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1008)

Source: [unzip.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1003) · [unzip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-289) · [LMX adapter: archive.lm2:11361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11361)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_fa8be89d24bf47e5"></a>
## `unzGetCurrentFileZStreamPos64`

Addition for GDAL : START

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetCurrentFileZStreamPos64 ( unzFile file )
```

**Native result:** `ZPOS64_T`.

**Call shape [`unzGetCurrentFileZStreamPos64`](../archive.lm2#L11921):**

```lm2
archive\minizip\unzGetCurrentFileZStreamPos64(input_file)
```

**C implementation:** [unzip.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1524)

Source: [unzip.c:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1522) · [unzip.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-325) · [LMX adapter: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11915) · [unzip.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-327) · [LMX adapter: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11915)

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

**Call shape [`unzGetFilePos`](../archive.lm2#L11421):**

```lm2
archive\minizip\unzGetFilePos(input_file input_file_pos)
```

**C implementation:** [unzip.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1201)

Source: [unzip.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-265) · [LMX adapter: archive.lm2:11413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11413)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_96ab2e37489b222f"></a>
## `unzGetFilePos64`

typedef struct unz_file_pos_s { ZPOS64_T pos_in_zip_directory; // offset in file ZPOS64_T num_of_file; // # of file } unz_file_pos;

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `file_pos` | `@unz64_file_pos` | Receives the current central-directory position and member number for later restoration. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetFilePos64 ( unzFile file , unz64_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape [`unzGetFilePos64`](../archive.lm2#L11356):**

```lm2
archive\minizip\unzGetFilePos64(input_file input_file_pos)
```

**C implementation:** [unzip.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1186)

Source: [unzip.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1178) · [unzip.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-279) · [LMX adapter: archive.lm2:11346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11346)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e1c12f37dd13b9a3"></a>
## `unzGetGlobalComment`

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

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

**Native result:** `int`.

**Call shape [`unzGetGlobalComment`](../archive.lm2#L11292):**

```lm2
archive\minizip\unzGetGlobalComment(input_file input_szComment input_uSizeBuf)
```

<details>
<summary>Details from the library documentation</summary>

Get the global comment string of the ZipFile, in the szComment buffer.
uSizeBuf is the size of the szComment buffer.
return the number of byte copied or an error code <0

</details>

**C implementation:** [unzip.c:1913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1913)

Source: [unzip.c:1908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1908) · [unzip.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-211) · [LMX adapter: archive.lm2:11281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11281) · [unzip.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-217) · [LMX adapter: archive.lm2:11281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11281)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6d41243e73d8c91"></a>
## `unzGetGlobalInfo`

Close a ZipFile opened with unzOpen. If there is files inside the .Zip opened with unzOpenCurrentFile (see later), these files MUST be closed with unzCloseCurrentFile before call unzClose. return UNZ_OK if there is no problem.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pglobal_info` | `@unz_global_info` | Receives the number of archive members and the archive-comment length. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo ( unzFile file , unz_global_info * pglobal_info )
```

**Native result:** `int`.

**Call shape [`unzGetGlobalInfo`](../archive.lm2#L11442):**

```lm2
archive\minizip\unzGetGlobalInfo(input_file input_pglobal_info)
```

**C implementation:** [unzip.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-696)

Source: [unzip.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-200) · [LMX adapter: archive.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11432) · [unzip.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-206) · [LMX adapter: archive.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_466001e5c810b993"></a>
## `unzGetGlobalInfo64`

Write info about the ZipFile in the *pglobal_info structure. No preparation of the structure is needed return UNZ_OK if there is no problem.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pglobal_info` | `@unz_global_info64` | Receives the number of archive members and the archive-comment length. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGetGlobalInfo64 ( unzFile file , unz_global_info64 * pglobal_info )
```

**Native result:** `int`.

**Call shape [`unzGetGlobalInfo64`](../archive.lm2#L11456):**

```lm2
archive\minizip\unzGetGlobalInfo64(input_file input_pglobal_info)
```

**C implementation:** [unzip.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-687)

Source: [unzip.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-683) · [unzip.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-209) · [LMX adapter: archive.lm2:11447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11447)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_0b2b96eeee1a3952"></a>
## `unzGetLocalExtrafield`

return 1 if the end of file was reached, 0 elsewhere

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

**Native result:** `int`.

**Call shape [`unzGetLocalExtrafield`](../archive.lm2#L11483):**

```lm2
archive\minizip\unzGetLocalExtrafield(input_file input_buf input_len)
```

<details>
<summary>Details from the library documentation</summary>

Read extra field from the current file (opened by unzOpenCurrentFile)
This is the local-header version of the extra field (sometimes, there is
more info in the local-header version than in the central-header)

if buf==NULL, it return the size of the local extra field that can be read

if buf!=NULL, len is the size of the buffer, the extra header is copied in
buf.
the return value is the number of bytes copied in buf, or (if <0)
the error code

</details>

**C implementation:** [unzip.c:1820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1820)

Source: [unzip.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1808) · [unzip.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-407) · [LMX adapter: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11473) · [unzip.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-411) · [LMX adapter: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11473)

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

**Call shape [`unzGetOffset`](../archive.lm2#L11985):**

```lm2
archive\minizip\unzGetOffset(input_file)
```

**C implementation:** [unzip.c:1954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1954)

Source: [unzip.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-431) · [LMX adapter: archive.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11980)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_696813c9ed34092e"></a>
## `unzGetOffset64`

Get the current file offset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `ZPOS64_T`.

```c
extern ZPOS64_T ZEXPORT unzGetOffset64 ( unzFile file )
```

**Native result:** `ZPOS64_T`.

**Call shape [`unzGetOffset64`](../archive.lm2#L11927):**

```lm2
archive\minizip\unzGetOffset64(input_file)
```

<details>
<summary>Details from the library documentation</summary>

Additions by RX '2004

</details>

**C implementation:** [unzip.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1940)

Source: [unzip.c:1939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1939) · [unzip.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-429) · [LMX adapter: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11915) · [unzip.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-430) · [LMX adapter: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11915)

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

**Call shape [`unzGoToFilePos`](../archive.lm2#L11427):**

```lm2
archive\minizip\unzGoToFilePos(input_file input_file_pos)
```

**C implementation:** [unzip.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1233)

Source: [unzip.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-269) · [LMX adapter: archive.lm2:11413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11413)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_84bd2d59413cb3ba"></a>
## `unzGoToFilePos64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `file_pos` | `const: @unz64_file_pos` | Previously saved central-directory position and member number to restore. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGoToFilePos64 ( unzFile file , const unz64_file_pos * file_pos )
```

**Native result:** `int`.

**Call shape [`unzGoToFilePos64`](../archive.lm2#L11304):**

```lm2
archive\minizip\unzGoToFilePos64(input_file input_file_pos)
```

**C implementation:** [unzip.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1212)

Source: [unzip.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-283) · [LMX adapter: archive.lm2:11297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11297)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_d0f4c7de13fd12e0"></a>
## `unzGoToFirstFile`

Unzip package allow you browse the directory of the zipfile

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGoToFirstFile ( unzFile file )
```

**Native result:** `int`.

**Call shape [`unzGoToFirstFile`](../archive.lm2#L11957):**

```lm2
archive\minizip\unzGoToFirstFile(input_file)
```

<details>
<summary>Details from the library documentation</summary>

Set the current file of the zipfile to the first file.
return UNZ_OK if there is no problem

</details>

**C implementation:** [unzip.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1060)

Source: [unzip.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1056) · [unzip.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-228) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936) · [unzip.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-230) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_a7d25b7166257f0e"></a>
## `unzGoToNextFile`

Set the current file of the zipfile to the first file. return UNZ_OK if there is no problem

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzGoToNextFile ( unzFile file )
```

**Native result:** `int`.

**Call shape [`unzGoToNextFile`](../archive.lm2#L11963):**

```lm2
archive\minizip\unzGoToNextFile(input_file)
```

<details>
<summary>Details from the library documentation</summary>

Set the current file of the zipfile to the next file.
return UNZ_OK if there is no problem
return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

</details>

**C implementation:** [unzip.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1080)

Source: [unzip.c:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1075) · [unzip.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-231) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936) · [unzip.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-236) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_66e0e9bcdded63f0"></a>
## `unzLocateFile`

Set the current file of the zipfile to the next file. return UNZ_OK if there is no problem return UNZ_END_OF_LIST_OF_FILE if the actual file was the latest.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `szFileName` | `const: @char` | Archive member name searched in the central directory, not a host filesystem path. † |
| `iCaseSensitivity` | `int` | Name comparison mode: 1 is case-sensitive, 2 ignores case, 0 uses the platform default. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzLocateFile ( unzFile file , const char * szFileName , int iCaseSensitivity )
```

**Result:** UNZ_OK if the file is found. It becomes the current file.
UNZ_END_OF_LIST_OF_FILE if the file is not found

**Call shape [`unzLocateFile`](../archive.lm2#L11276):**

```lm2
archive\minizip\unzLocateFile(input_file input_szFileName input_iCaseSensitivity)
```

<details>
<summary>Details from the library documentation</summary>

Try locate the file szFileName in the zipfile.
For the iCaseSensitivity signification, see unzStringFileNameCompare

</details>

**C implementation:** [unzip.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1112)

Source: [unzip.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1104) · [unzip.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-237) · [LMX adapter: archive.lm2:11262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11262) · [unzip.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-243) · [LMX adapter: archive.lm2:11262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11262)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7ffb05db4a74ddd6"></a>
## `unzOpen`

Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen ( const char * path )
```

**Native result:** `unzFile`.

**Call shape [`unzOpen`](../archive.lm2#L10994):**

```lm2
archive\minizip\unzOpen(input_path)
```

**C implementation:** [unzip.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-655)

Source: [unzip.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-157) · [LMX adapter: archive.lm2:10986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10986) · [unzip.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-167) · [LMX adapter: archive.lm2:10986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10986)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_26f05af6945b412b"></a>
## `unzOpen2`

Open a Zip file. path contain the full pathname (by example, on a Windows XP computer "c:\\zlib\\zlib113.zip" or on an Unix computer "zlib/zlib113.zip".

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2 ( const char * path , zlib_filefunc_def * pzlib_filefunc_def )
```

**Native result:** `unzFile`.

**Call shape [`unzOpen2`](../archive.lm2#L11087):**

```lm2
archive\minizip\unzOpen2(input_path input_pzlib_filefunc_def)
```

<details>
<summary>Details from the library documentation</summary>

Open a Zip file. path contain the full pathname (by example, on a Windows XP computer "c:\\zlib\\zlib113.zip" or on an Unix computer "zlib/zlib113.zip". If the zipfile cannot be opened (file don't exist or in not valid), the return value is NULL. Else, the return value is a unzFile Handle, usable with other function of this unzip package. the "64" function take a const void* pointer, because the path is just the value passed to the open64_file_func callback. Under Windows, if UNICODE is defined, using fill_fopen64_filefunc, the path is a pointer to a wide unicode string (LPCTSTR is LPCWSTR), so const char* does not describe the reality

</details>

**C implementation:** [unzip.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-628)

Source: [unzip.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-169) · [LMX adapter: archive.lm2:11077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11077) · [unzip.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-185) · [LMX adapter: archive.lm2:11077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11077)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_0cef6383b6d85974"></a>
## `unzOpen2_64`

Open a Zip file, like unzOpen, but provide a set of file low level API for read/write the zip file (see ioapi.h)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen2_64 ( const void * path , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `unzFile`.

**Call shape [`unzOpen2_64`](../archive.lm2#L11156):**

```lm2
archive\minizip\unzOpen2_64(input_path input_pzlib_filefunc_def)
```

**C implementation:** [unzip.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-640)

Source: [unzip.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-187) · [LMX adapter: archive.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11146) · [unzip.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-192) · [LMX adapter: archive.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_df6cfdd7f86c6f30"></a>
## `unzOpen64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |

**LMX result type:** `unzFile`.

```c
extern unzFile ZEXPORT unzOpen64 ( const void * path )
```

**Native result:** `unzFile`.

**Call shape [`unzOpen64`](../archive.lm2#L11005):**

```lm2
archive\minizip\unzOpen64(input_path)
```

**C implementation:** [unzip.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-659)

Source: [unzip.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-168) · [LMX adapter: archive.lm2:10999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-10999)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_92019bb2d44087d9"></a>
## `unzOpenCurrentFile`

for reading the content of the current zipfile, you can open it, read data from it, and close it (you can close it before reading all the file)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile ( unzFile file )
```

**Native result:** `int`.

**Call shape [`unzOpenCurrentFile`](../archive.lm2#L11970):**

```lm2
archive\minizip\unzOpenCurrentFile(input_file)
```

**C implementation:** [unzip.c:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1510)

Source: [unzip.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-333) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936) · [unzip.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-337) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_4bb39c54ace803a6"></a>
## `unzOpenCurrentFile2`

Open for reading data the current file in the zipfile. password is a crypting password If there is no error, the return value is UNZ_OK.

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

**Native result:** `int`.

**Call shape [`unzOpenCurrentFile2`](../archive.lm2#L11321):**

```lm2
archive\minizip\unzOpenCurrentFile2(input_file input_method input_level input_raw)
```

**C implementation:** [unzip.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1518)

Source: [unzip.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-345) · [LMX adapter: archive.lm2:11309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11309) · [unzip.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-351) · [LMX adapter: archive.lm2:11309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11309)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_783ed20d27140428"></a>
## `unzOpenCurrentFile3`

Same than unzOpenCurrentFile, but open for read raw the file (not uncompress) if raw==1 method will receive method of compression, *level will receive level of compression note : you can set level parameter as NULL (if you did not want known level, but you CANNOT set method parameter as NULL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `method` | `@int` | Receives the stored compression method of the current member. † |
| `level` | `@int` | Optional output for the compression level inferred from the member flags. † |
| `raw` | `int` | If nonzero, read the compressed member bytes without inflating them. † |
| `password` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFile3 ( unzFile file , int * method , int * level , int raw , const char * password )
```

**Native result:** `int`.

**Call shape [`unzOpenCurrentFile3`](../archive.lm2#L11341):**

```lm2
archive\minizip\unzOpenCurrentFile3(input_file input_method input_level input_raw input_password)
```

<details>
<summary>Details from the library documentation</summary>

Open for reading data the current file in the zipfile.
If there is no error and the file is opened, the return value is UNZ_OK.

</details>

**C implementation:** [unzip.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1340)

Source: [unzip.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1336) · [unzip.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-355) · [LMX adapter: archive.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11326) · [unzip.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-364) · [LMX adapter: archive.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11326)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_ef97593434351b20"></a>
## `unzOpenCurrentFilePassword`

Open for reading data the current file in the zipfile. If there is no error, the return value is UNZ_OK.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `password` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzOpenCurrentFilePassword ( unzFile file , const char * password )
```

**Native result:** `int`.

**Call shape [`unzOpenCurrentFilePassword`](../archive.lm2#L11257):**

```lm2
archive\minizip\unzOpenCurrentFilePassword(input_file input_password)
```

**C implementation:** [unzip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1514)

Source: [unzip.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-338) · [LMX adapter: archive.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11249) · [unzip.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-343) · [LMX adapter: archive.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11249)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_09af489c1808d665"></a>
## `unzReadCurrentFile`

Close the file in zip opened with unzOpenCurrentFile Return UNZ_CRCERROR if all the file was read but the CRC is not good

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

**Native result:** `int`.

**Call shape [`unzReadCurrentFile`](../archive.lm2#L11492):**

```lm2
archive\minizip\unzReadCurrentFile(input_file input_buf input_len)
```

<details>
<summary>Details from the library documentation</summary>

Read bytes from the current file.
buf contain buffer where data must be copied
len the size of buf.

return the number of byte copied if some bytes are copied
return 0 if the end of file was reached
return <0 with error code if there is an error
(UNZ_ERRNO for IO error, or zLib error for uncompress error)

</details>

**C implementation:** [unzip.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1549)

Source: [unzip.c:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1539) · [unzip.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-380) · [LMX adapter: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11473) · [unzip.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-385) · [LMX adapter: archive.lm2:11473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11473)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_8eee807b56a7a573"></a>
## `unzRepair`

Repair a ZIP file (missing central directory)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `const: @char` | file to recover |
| `fileOut` | `const: @char` | output file after recovery |
| `fileOutTmp` | `const: @char` | temporary file name used for recovery |
| `nRecovered` | `@uLong` | Receives the number of archive entries recovered. † |
| `bytesRecovered` | `@uLong` | Receives the number of compressed data bytes recovered from member records. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzRepair ( const char * file , const char * fileOut , const char * fileOutTmp , uLong * nRecovered , uLong * bytesRecovered )
```

**Native result:** `int`.

**Call shape [`unzRepair`](../archive.lm2#L11021):**

```lm2
archive\minizip\unzRepair(input_file input_fileOut input_fileOutTmp input_nRecovered input_bytesRecovered)
```

**C implementation:** [mztools.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.c&lang=en#line-33)

Source: [mztools.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=en#line-20) · [LMX adapter: archive.lm2:11010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11010) · [mztools.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fmztools.h&lang=en#line-25) · [LMX adapter: archive.lm2:11010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11010)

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

**Call shape [`unzSetOffset`](../archive.lm2#L11468):**

```lm2
archive\minizip\unzSetOffset(input_file input_pos)
```

**C implementation:** [unzip.c:1980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1980)

Source: [unzip.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-435) · [LMX adapter: archive.lm2:11461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11461)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_97d995308904cca8"></a>
## `unzSetOffset64`

Set the current file offset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |
| `pos` | `ZPOS64_T` | Central-directory byte offset identifying the member to make current. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzSetOffset64 ( unzFile file , ZPOS64_T pos )
```

**Native result:** `int`.

**Call shape [`unzSetOffset64`](../archive.lm2#L11244):**

```lm2
archive\minizip\unzSetOffset64(input_file input_pos)
```

**C implementation:** [unzip.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1963)

Source: [unzip.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-433) · [LMX adapter: archive.lm2:11236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11236) · [unzip.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-434) · [LMX adapter: archive.lm2:11236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7663e78276659375"></a>
## `unzStringFileNameCompare`

Compare two filenames (fileName1,fileName2). If iCaseSensitivity = 1, comparison is case sensitive (like strcmp) If iCaseSensitivity = 2, comparison is not case sensitive (like strcmpi or strcasecmp) If iCaseSensitivity = 0, case sensitivity is default of your operating system (like 1 on Unix, 2 on Windows)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fileName1` | `const: @char` | One of the two archive member names being compared. † |
| `fileName2` | `const: @char` | One of the two archive member names being compared. † |
| `iCaseSensitivity` | `int` | Name comparison mode: 1 is case-sensitive, 2 ignores case, 0 uses the platform default. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzStringFileNameCompare ( const char * fileName1 , const char * fileName2 , int iCaseSensitivity )
```

**Native result:** `int`.

**Call shape [`unzStringFileNameCompare`](../archive.lm2#L11038):**

```lm2
archive\minizip\unzStringFileNameCompare(input_fileName1 input_fileName2 input_iCaseSensitivity)
```

**C implementation:** [unzip.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-301)

Source: [unzip.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-292) · [unzip.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-154) · [LMX adapter: archive.lm2:11026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11026)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1ee9a514ffe55428"></a>
## `unzeof`

Give the current position in uncompressed data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT unzeof ( unzFile file )
```

**Native result:** `int`.

**Call shape [`unzeof`](../archive.lm2#L11976):**

```lm2
archive\minizip\unzeof(input_file)
```

<details>
<summary>Details from the library documentation</summary>

return 1 if the end of file was reached, 0 elsewhere

</details>

**C implementation:** [unzip.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1789)

Source: [unzip.c:1786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1786) · [unzip.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-402) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936) · [unzip.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-406) · [LMX adapter: archive.lm2:11936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11936)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_77e0ca4e49272a13"></a>
## `unztell`

Read bytes from the current file (opened by unzOpenCurrentFile) buf contain buffer where data must be copied len the size of buf.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `unzFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `z_off_t`.

```c
extern z_off_t ZEXPORT unztell ( unzFile file )
```

**Native result:** `z_off_t`.

**Call shape [`unztell`](../archive.lm2#L11996):**

```lm2
archive\minizip\unztell(input_file)
```

<details>
<summary>Details from the library documentation</summary>

return the number of byte copied if some bytes are copied
return 0 if the end of file was reached
return <0 with error code if there is an error
(UNZ_ERRNO for IO error, or zLib error for uncompress error)

Give the current position in uncompressed data

</details>

**C implementation:** [unzip.c:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1756)

Source: [unzip.c:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1753) · [unzip.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-388) · [LMX adapter: archive.lm2:11989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11989) · [unzip.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-399) · [LMX adapter: archive.lm2:11989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11989)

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

**Call shape [`unztell64`](../archive.lm2#L11932):**

```lm2
archive\minizip\unztell64(input_file)
```

**C implementation:** [unzip.c:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.c&lang=en#line-1770)

Source: [unzip.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Funzip.h&lang=en#line-401) · [LMX adapter: archive.lm2:11915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11915)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_117b749d313fa3eb"></a>
## `zipAlreadyThere`

Return 0 if name is not in the central directory so far, 1 if it is, -1 if the central directory is invalid, -2 if out of memory, or ZIP_PARAMERROR if file is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `name` | `const: @char` | Archive member name searched in the central directory, not a host filesystem path. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipAlreadyThere ( zipFile file , char const * name )
```

**Native result:** `int`.

**Call shape [`zipAlreadyThere`](../archive.lm2#L11534):**

```lm2
archive\minizip\zipAlreadyThere(input_file input_name)
```

**C implementation:** [zip.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-470)

Source: [zip.c:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-467) · [zip.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-335) · [LMX adapter: archive.lm2:11525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11525)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_b6ce2a1878178583"></a>
## `zipClose`

Close the current file in the zipfile, for file opened with parameter raw=1 in zipOpenNewFileInZip2 uncompressed_size and crc32 are value for the uncompressed size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `global_comment` | `const: @char` | Archive-wide comment to write when finalizing the ZIP. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipClose ( zipFile file , const char * global_comment )
```

**Native result:** `int`.

**Call shape [`zipClose`](../archive.lm2#L11521):**

```lm2
archive\minizip\zipClose(input_file input_global_comment)
```

**C implementation:** [zip.c:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2107)

Source: [zip.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-341) · [LMX adapter: archive.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11512) · [zip.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-347) · [LMX adapter: archive.lm2:11512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11512)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_ba5531c475088d1b"></a>
## `zipCloseFileInZip`

Write data in the zipfile

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipCloseFileInZip ( zipFile file )
```

**Native result:** `int`.

**Call shape [`zipCloseFileInZip`](../archive.lm2#L12115):**

```lm2
archive\minizip\zipCloseFileInZip(input_file)
```

**C implementation:** [zip.c:1979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1979)

Source: [zip.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-318) · [LMX adapter: archive.lm2:12109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12109) · [zip.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-322) · [LMX adapter: archive.lm2:12109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12109)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_33523d0cb3332d3e"></a>
## `zipCloseFileInZipRaw`

Close the current file in the zipfile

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

**Native result:** `int`.

**Call shape [`zipCloseFileInZipRaw`](../archive.lm2#L11842):**

```lm2
archive\minizip\zipCloseFileInZipRaw(input_file input_uncompressed_size input_crc32)
```

**C implementation:** [zip.c:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1729)

Source: [zip.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-323) · [LMX adapter: archive.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11833) · [zip.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-327) · [LMX adapter: archive.lm2:11833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11833)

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

**Call shape [`zipCloseFileInZipRaw64`](../archive.lm2#L11507):**

```lm2
archive\minizip\zipCloseFileInZipRaw64(input_file input_uncompressed_size input_crc32)
```

**C implementation:** [zip.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1733)

Source: [zip.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-331) · [LMX adapter: archive.lm2:11497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11497)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1cd9d54730ac100a"></a>
## `zipOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen ( const char * pathname , int append )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen`](../archive.lm2#L11051):**

```lm2
archive\minizip\zipOpen(input_pathname input_append)
```

**C implementation:** [zip.c:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1131)

Source: [zip.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-117) · [LMX adapter: archive.lm2:11043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11043)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_e6d33797337cf63e"></a>
## `zipOpen2`

Note : there is no delete function into a zipfile. If you want delete file into a zipfile, you must open a zipfile, and create another Of course, you can use RAW reading and writing to copy the file you did not want delete

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |
| `globalcomment` | `@zipcharpc` | Optional output pointer to the existing archive comment when opening an archive for append. † |
| `pzlib_filefunc_def` | `@zlib_filefunc_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2 ( const char * pathname , int append , zipcharpc * globalcomment , zlib_filefunc_def * pzlib_filefunc_def )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen2`](../archive.lm2#L11072):**

```lm2
archive\minizip\zipOpen2(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

**C implementation:** [zip.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1104)

Source: [zip.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-133) · [LMX adapter: archive.lm2:11056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11056) · [zip.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-138) · [LMX adapter: archive.lm2:11056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11056)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_178e1f0e96ece663"></a>
## `zipOpen2_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const: @` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |
| `globalcomment` | `@zipcharpc` | Optional output pointer to the existing archive comment when opening an archive for append. † |
| `pzlib_filefunc_def` | `@zlib_filefunc64_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen2_64 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_def * pzlib_filefunc_def )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen2_64`](../archive.lm2#L11141):**

```lm2
archive\minizip\zipOpen2_64(input_pathname input_append input_globalcomment input_pzlib_filefunc_def)
```

**C implementation:** [zip.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1115)

Source: [zip.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-143) · [LMX adapter: archive.lm2:11126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11126)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_f83ead02103c95db"></a>
## `zipOpen3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const: @` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |
| `globalcomment` | `@zipcharpc` | Optional output pointer to the existing archive comment when opening an archive for append. † |
| `pzlib_filefunc64_32_def` | `@zlib_filefunc64_32_def` | Optional file I/O callbacks and context used to access the archive. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen3 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_32_def * pzlib_filefunc64_32_def )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen3`](../archive.lm2#L11121):**

```lm2
archive\minizip\zipOpen3(input_pathname input_append input_globalcomment input_pzlib_filefunc64_32_def)
```

**C implementation:** [zip.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1030)

Source: [zip.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-148) · [LMX adapter: archive.lm2:11106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_88278fe620d004fc"></a>
## `zipOpen64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const: @` | Archive name passed to the configured file backend; the void-pointer form permits backend-specific path representations. † |
| `append` | `int` | Archive opening mode: 0 creates a new archive, 1 appends a new archive after existing bytes, 2 adds members to an existing ZIP. † |

**LMX result type:** `zipFile`.

```c
extern zipFile ZEXPORT zipOpen64 ( const void * pathname , int append )
```

**Native result:** `zipFile`.

**Call shape [`zipOpen64`](../archive.lm2#L11101):**

```lm2
archive\minizip\zipOpen64(input_pathname input_append)
```

**C implementation:** [zip.c:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1135)

Source: [zip.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-118) · [LMX adapter: archive.lm2:11092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11092)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7a03b01b20c55bee"></a>
## `zipOpenNewFileInZip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | Name of the member inside the ZIP archive. † |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip`](../archive.lm2#L11772):**

```lm2
archive\minizip\zipOpenNewFileInZip(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level)
```

**C implementation:** [zip.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1578)

Source: [zip.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-153) · [LMX adapter: archive.lm2:11750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11750)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)

<a id="scenario-more_data_minizip_entry"></a>
**Write ZIP with classic MiniZip**

Create a compressed value.txt entry containing 42 and read it through the unz interface. Archive writing and current-entry reading use distinct handle types.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/xlsxio_minizip.lm2"

MinizipEntry:
    return: int
    run:
        archive\minizip\zipFile: writer := archive\zipOpen("value.zip", MinizipNative\APPEND_STATUS_CREATE())
        [3]char: text
        Standard\memset(@text[0], 0, 3)
        Standard\assert(writer != 0)
        Standard\assert(archive\zipOpenNewFileInZip(writer, "value.txt", 0, 0, 0, 0, 0, 0, MinizipNative\Z_DEFLATED(), 6) = MinizipNative\ZIP_OK())
        Standard\assert(archive\zipWriteInFileInZip(writer, "42", 2) = MinizipNative\ZIP_OK())
        Standard\assert(archive\zipCloseFileInZip(writer) = MinizipNative\ZIP_OK() && archive\zipClose(writer, 0) = MinizipNative\ZIP_OK())
        archive\minizip\unzFile: reader := archive\unzOpen("value.zip")
        Standard\assert(reader != 0)
        Standard\assert(archive\unzLocateFile(reader, "value.txt", 1) = MinizipNative\UNZ_OK() && archive\unzOpenCurrentFile(reader) = MinizipNative\UNZ_OK())
        Standard\assert(archive\unzReadCurrentFile(reader, @text[0], 2) = 2 && Standard\strcmp(@text[0], "42") = 0)
        Standard\assert(archive\unzReadCurrentFile(reader, @text[2], 1) = 0)
        Standard\assert(archive\unzCloseCurrentFile(reader) = MinizipNative\UNZ_OK() && archive\unzClose(reader) = MinizipNative\UNZ_OK())
        Standard\assert(Standard\remove("value.zip") = 0)
        Standard\puts("MiniZip value.txt: 42; checksum valid")
        return: 0
```

Verify the two bytes 42 and the entry’s end of data. Closing the current entry also checks its checksum; then close the archive and delete the file.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_minizip_entry.lm3&lang=en&ref=main#line-1)


<a id="method-capi_84de1cc0699c54b6"></a>
## `zipOpenNewFileInZip2`

Open a file in the ZIP for writing. zipfi contain supplemental information if extrafield_local!=NULL and size_extrafield_local>0, extrafield_local contains the extrafield data for the local header if extrafield_global!=NULL and size_extrafield_global>0, extrafield_global contains the extrafield data for the global header size_extrafield_local and size_extrafield_global are limited to 65535 by the format, or less depending on the presence of Zip64 subfields -- size_extrafield_local needs to leave room for a 20-byte Zip64 subfield if zip64 is true, and size_extrafield_global needs to leave room for a 12 to 28 byte Zip64 subfield in case the offset or length exceeds 2^32-1 if comment != NULL, comment contains the comment string method contains the compression method (0 for store, Z_DEFLATED for deflate) level contains the level of compression (can be Z_DEFAULT_COMPRESSION) zip64 is set to 1 if a zip64 extended information block should be added to the local file header. this MUST be '1' if the uncompressed size is >= 0xffffffff.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | the filename in zip (if NULL, '-' without quote will be used |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip2`](../archive.lm2#L11673):**

```lm2
archive\minizip\zipOpenNewFileInZip2(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw)
```

<details>
<summary>Details from the library documentation</summary>

Open a file in the ZIP for writing. zipfi contain supplemental information if extrafield_local!=NULL and size_extrafield_local>0, extrafield_local contains the extrafield data for the local header if extrafield_global!=NULL and size_extrafield_global>0, extrafield_global contains the extrafield data for the global header size_extrafield_local and size_extrafield_global are limited to 65535 by the format, or less depending on the presence of Zip64 subfields -- size_extrafield_local needs to leave room for a 20-byte Zip64 subfield if zip64 is true, and size_extrafield_global needs to leave room for a 12 to 28 byte Zip64 subfield in case the offset or length exceeds 2^32-1 if comment != NULL, comment contains the comment string method contains the compression method (0 for store, Z_DEFLATED for deflate) level contains the level of compression (can be Z_DEFAULT_COMPRESSION) zip64 is set to 1 if a zip64 extended information block should be added to the local file header. this MUST be '1' if the uncompressed size is >= 0xffffffff.

</details>

**C implementation:** [zip.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1542)

Source: [zip.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-176) · [LMX adapter: archive.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11646) · [zip.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-198) · [LMX adapter: archive.lm2:11646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11646)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_5075e2554c4099b3"></a>
## `zipOpenNewFileInZip2_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | Name of the member inside the ZIP archive. † |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip2_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int zip64 )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip2_64`](../archive.lm2#L11641):**

```lm2
archive\minizip\zipOpenNewFileInZip2_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_zip64)
```

**C implementation:** [zip.c:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1554)

Source: [zip.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-211) · [LMX adapter: archive.lm2:11616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11616)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_0a60ca66d565f827"></a>
## `zipOpenNewFileInZip3`

Same than zipOpenNewFileInZip, except if raw=1, we write raw file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | Name of the member inside the ZIP archive. † |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |
| `crcForCrypting` | `uLong` | CRC-32 of the uncompressed member, used to construct the traditional ZIP encryption header. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip3`](../archive.lm2#L11572):**

```lm2
archive\minizip\zipOpenNewFileInZip3(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting)
```

**C implementation:** [zip.c:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1514)

Source: [zip.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-223) · [LMX adapter: archive.lm2:11539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11539) · [zip.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-227) · [LMX adapter: archive.lm2:11539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11539)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_7534e31f1393b419"></a>
## `zipOpenNewFileInZip3_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | Name of the member inside the ZIP archive. † |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |
| `crcForCrypting` | `uLong` | CRC-32 of the uncompressed member, used to construct the traditional ZIP encryption header. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip3_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , int zip64 )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip3_64`](../archive.lm2#L11812):**

```lm2
archive\minizip\zipOpenNewFileInZip3_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_zip64)
```

**C implementation:** [zip.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1528)

Source: [zip.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-244) · [LMX adapter: archive.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11777)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_1a19b90f198dc304"></a>
## `zipOpenNewFileInZip4`

Same than zipOpenNewFileInZip2, except windowBits,memLevel,,strategy : see parameter strategy in deflateInit2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | Name of the member inside the ZIP archive. † |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const: @char` | crypting password (NULL for no crypting) |
| `crcForCrypting` | `uLong` | crc of file to compress (needed for crypting) |
| `versionMadeBy` | `uLong` | Value stored in the ZIP central-directory Version made by field. † |
| `flagBase` | `uLong` | Base general-purpose ZIP flags, combined with flags derived from compression and encryption. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip4`](../archive.lm2#L11611):**

```lm2
archive\minizip\zipOpenNewFileInZip4(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase)
```

**C implementation:** [zip.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1499)

Source: [zip.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-262) · [LMX adapter: archive.lm2:11577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11577) · [zip.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-269) · [LMX adapter: archive.lm2:11577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11577)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_3ef6beb11dd92c2a"></a>
## `zipOpenNewFileInZip4_64`

NOTE. When writing RAW the ZIP64 extended information in extrafield_local and extrafield_global needs to be stripped before calling this function it can be done with zipRemoveExtraInfoBlock

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | Name of the member inside the ZIP archive. † |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `raw` | `int` | If nonzero, caller supplies already-compressed bytes and later supplies the original size and CRC. † |
| `windowBits` | `int` | DEFLATE history-window setting passed to deflateInit2; raw ZIP member streams omit zlib framing. † |
| `memLevel` | `int` | Compressor memory level passed to deflateInit2. † |
| `strategy` | `int` | DEFLATE compression strategy passed to deflateInit2. † |
| `password` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |
| `crcForCrypting` | `uLong` | CRC-32 of the uncompressed member, used to construct the traditional ZIP encryption header. † |
| `versionMadeBy` | `uLong` | Value stored in the ZIP central-directory Version made by field. † |
| `flagBase` | `uLong` | Base general-purpose ZIP flags, combined with flags derived from compression and encryption. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip4_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase , int zip64 )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip4_64`](../archive.lm2#L11745):**

```lm2
archive\minizip\zipOpenNewFileInZip4_64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_raw input_windowBits input_memLevel input_strategy input_password input_crcForCrypting input_versionMadeBy input_flagBase input_zip64)
```

<details>
<summary>Details from the library documentation</summary>

It is not done here because then we need to realloc a new buffer since parameters are 'const' and I want to minimize
unnecessary allocations.

</details>

**C implementation:** [zip.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1275)

Source: [zip.c:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1267) · [zip.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-289) · [LMX adapter: archive.lm2:11706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11706)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_780c5fa16b887faa"></a>
## `zipOpenNewFileInZip64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `filename` | `const: @char` | Name of the member inside the ZIP archive. † |
| `zipfi` | `const: @zip_fileinfo` | Optional member timestamp and internal/external file attributes. † |
| `extrafield_local` | `const: @` | Extra-field bytes written in the member local header. † |
| `size_extrafield_local` | `uInt` | Byte length of the local-header extra field. † |
| `extrafield_global` | `const: @` | Extra-field bytes written in the central-directory entry. † |
| `size_extrafield_global` | `uInt` | Byte length of the central-directory extra field. † |
| `comment` | `const: @char` | Optional comment stored for this archive member. † |
| `method` | `int` | Compression method: 0 stores bytes unchanged; Z_DEFLATED uses DEFLATE. † |
| `level` | `int` | Compression level passed to the member compressor, including Z_DEFAULT_COMPRESSION. † |
| `zip64` | `int` | Requests a ZIP64 extended local-header field; required when the uncompressed size reaches 0xffffffff bytes. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipOpenNewFileInZip64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int zip64 )
```

**Native result:** `int`.

**Call shape [`zipOpenNewFileInZip64`](../archive.lm2#L11701):**

```lm2
archive\minizip\zipOpenNewFileInZip64(input_file input_filename input_zipfi input_extrafield_local input_size_extrafield_local input_extrafield_global input_size_extrafield_global input_comment input_method input_level input_zip64)
```

**C implementation:** [zip.c:1566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1566)

Source: [zip.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-164) · [LMX adapter: archive.lm2:11677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11677)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_23b4d34b529f338e"></a>
## `zipRemoveExtraInfoBlock`

Close the zipfile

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

**Native result:** `int`.

**Call shape [`zipRemoveExtraInfoBlock`](../archive.lm2#L11171):**

```lm2
archive\minizip\zipRemoveExtraInfoBlock(input_pData input_dataLen input_sHeader)
```

**C implementation:** [zip.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-2177)

Source: [zip.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-349) · [LMX adapter: archive.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11161) · [zip.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-354) · [LMX adapter: archive.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)


<a id="method-capi_47af86519d9a5e47"></a>
## `zipWriteInFileInZip`

Same than zipOpenNewFileInZip4, except versionMadeBy : value for Version made by field flag : value for flag field (compression level info will be added)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `zipFile` | Handle of the ZIP archive being accessed. † |
| `buf` | `const: @` | Input member data to write; already compressed when the member was opened in raw mode. † |
| `len` | `uint` | Number of input bytes to write to the current member. † |

**LMX result type:** `int`.

```c
extern int ZEXPORT zipWriteInFileInZip ( zipFile file , const void * buf , unsigned len )
```

**Native result:** `int`.

**Call shape [`zipWriteInFileInZip`](../archive.lm2#L11828):**

```lm2
archive\minizip\zipWriteInFileInZip(input_file input_buf input_len)
```

**C implementation:** [zip.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.c&lang=en#line-1628)

Source: [zip.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-308) · [LMX adapter: archive.lm2:11817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11817) · [zip.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fzip.h&lang=en#line-315) · [LMX adapter: archive.lm2:11817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-11817)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: ZIP (file format)](https://en.wikipedia.org/wiki/ZIP_%28file_format%29) · [Repository: minizip](https://github.com/madler/zlib)
