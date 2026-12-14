# storage_extra:spiffs — method reference

Pinned source version: `0.3.7 README version at pinned snapshot`. License: MIT.

<a id="example"></a>
## LMX example · `SPIFFS_read`

Open a file containing `LMX` on a mounted SPIFFS filesystem. Supply a three-byte buffer and start at offset 0.

```lm2
ReadThreeBytes:
    filesystem :@fs\spiffs\spiffs
    file :fs\spiffs\spiffs_file
    buffer :@
    return: fs\spiffs\s32_t
    run:
        count :fs\spiffs\s32_t 3
        return: fs\spiffs\SPIFFS_read(filesystem file buffer count)
```

The result is 3, the actual length read. The buffer holds the letters L, M and X.

[`SPIFFS_read`](#method-capi_5066c634cb8c45e1)

## Practical examples

- [Persist a SPIFFS file in a flash model](#scenario-more_data_spiffs_remount)

## Function examples

[`SPIFFS_bytes_to_ix_map_entries`](#worked-capi_faad740fc7c28d8f)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_987d276ada44983a"></a>
## `SPIFFS_buffer_bytes_for_cache`

Returns number of bytes needed for the cache buffer given amount of cache pages.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | Mounted SPIFFS instance with flash geometry, callbacks, work buffers and open-file state. † |
| `num_pages` | `u32_t` | Number of file pages for which cache storage is requested. † |

**LMX result type:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_cache ( spiffs * fs , u32_t num_pages )
```

**Native result:** `u32_t`.

**Call shape [`SPIFFS_buffer_bytes_for_cache`](../fs.lm2#L4230):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
```

**C implementation:** [spiffs_hydrogen.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-20)

Source: [spiffs.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-811) · [LMX adapter: fs.lm2:4222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4222) · [spiffs.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-815) · [LMX adapter: fs.lm2:4222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4222) · [spiffs.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-811) · [LMX adapter: fs.lm2:4222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4222)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:815 (spiffs: SPIFFS_buffer_bytes_for_cache)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-815) · [LMX adapter: fs.lm2:4222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4222)


<a id="method-capi_cbd45b4bc8c53f12"></a>
## `SPIFFS_buffer_bytes_for_filedescs`

Returns number of bytes needed for the filedescriptor buffer given amount of file descriptors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | Mounted SPIFFS instance with flash geometry, callbacks, work buffers and open-file state. † |
| `num_descs` | `u32_t` | Number of simultaneously usable file descriptors for which storage is requested. † |

**LMX result type:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_filedescs ( spiffs * fs , u32_t num_descs )
```

**Native result:** `u32_t`.

**Call shape [`SPIFFS_buffer_bytes_for_filedescs`](../fs.lm2#L4218):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
```

**C implementation:** [spiffs_hydrogen.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-16)

Source: [spiffs.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-804) · [LMX adapter: fs.lm2:4210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4210) · [spiffs.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-808) · [LMX adapter: fs.lm2:4210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4210) · [spiffs.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-804) · [LMX adapter: fs.lm2:4210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4210)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:808 (spiffs: SPIFFS_buffer_bytes_for_filedescs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-808) · [LMX adapter: fs.lm2:4210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4210)


<a id="method-capi_faad740fc7c28d8f"></a>
## `SPIFFS_bytes_to_ix_map_entries`

Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes. See function SPIFFS_ix_map and SPIFFS_ix_map_entries_to_bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `bytes` | `u32_t` | number of file data bytes to map |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_bytes_to_ix_map_entries ( spiffs * fs , u32_t bytes )
```

**Result:** needed number of elements in a spiffs_page_ix array needed to
map given amount of bytes in a file

**Call shape [`SPIFFS_bytes_to_ix_map_entries`](../fs.lm2#L4191):**

```lm2
fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
```

<a id="worked-capi_faad740fc7c28d8f"></a>
**LMX example · `SPIFFS_bytes_to_ix_map_entries`**

A table of 32 page indices is available for a 4,096-byte file region. Check its capacity before filling it.

```lm2
byteCount :fs\spiffs\u32_t 4096
entries :fs\spiffs\s32_t fs\spiffs\SPIFFS_bytes_to_ix_map_entries(volume byteCount)
fits :int (entries > 0 && entries <= 32)
```

The calculation accounts for page size and a possible offset within the first page. If `fits` is 1, the table has enough entries.

**C implementation:** [spiffs_hydrogen.c:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1416)

Source: [spiffs.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-770) · [LMX adapter: fs.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4181) · [spiffs.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-779) · [LMX adapter: fs.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4181)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:779 (spiffs: SPIFFS_bytes_to_ix_map_entries)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-779) · [LMX adapter: fs.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4181)


<a id="method-capi_031d6b881f475947"></a>
## `SPIFFS_check`

Runs a consistency check on given filesystem.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_check ( spiffs * fs )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_check`](../fs.lm2#L4256):**

```lm2
fs\spiffs\SPIFFS_check(input_fs)
```

**C implementation:** [spiffs_hydrogen.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1147)

Source: [spiffs.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-601) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250) · [spiffs.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-605) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:605 (spiffs: SPIFFS_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-605) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)


<a id="method-capi_cbb5602700c22c54"></a>
## `SPIFFS_clearerr`

Clears last error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

```c
void SPIFFS_clearerr ( spiffs * fs )
```

**Native result:** `void`.

**Call shape [`SPIFFS_clearerr`](../fs.lm2#L4293):**

```lm2
fs\spiffs\SPIFFS_clearerr(input_fs)
```

**C implementation:** [spiffs_hydrogen.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-179)

Source: [spiffs.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-570) · [LMX adapter: fs.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4288) · [spiffs.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-574) · [LMX adapter: fs.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4288)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:574 (spiffs: SPIFFS_clearerr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-574) · [LMX adapter: fs.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4288)


<a id="method-capi_173f1b6ea97c8787"></a>
## `SPIFFS_close`

Closes a filehandle. If there are pending write operations, these are finalized before closing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to close |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_close ( spiffs * fs , spiffs_file fh )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_close`](../fs.lm2#L3954):**

```lm2
fs\spiffs\SPIFFS_close(input_fs input_fh)
```

**C implementation:** [spiffs_hydrogen.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-894)

Source: [spiffs.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-531) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946) · [spiffs.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-536) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:536 (spiffs: SPIFFS_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-536) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)


<a id="method-capi_d1d0605692f34462"></a>
## `SPIFFS_closedir`

Closes a directory stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@spiffs_DIR` | the directory stream to close |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_closedir ( spiffs_DIR * d )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_closedir`](../fs.lm2#L4310):**

```lm2
fs\spiffs\SPIFFS_closedir(input_d)
```

**C implementation:** [spiffs_hydrogen.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1140)

Source: [spiffs.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-587) · [LMX adapter: fs.lm2:4304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4304) · [spiffs.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-591) · [LMX adapter: fs.lm2:4304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4304)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:591 (spiffs: SPIFFS_closedir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-591) · [LMX adapter: fs.lm2:4304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4304)


<a id="method-capi_3b805087fd28709b"></a>
## `SPIFFS_creat`

Creates a new file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const: @char` | the path of the new file |
| `mode` | `spiffs_mode` | ignored, for posix compliance |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_creat ( spiffs * fs , const char * path , spiffs_mode mode )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_creat`](../fs.lm2#L3876):**

```lm2
fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
```

**C implementation:** [spiffs_hydrogen.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-184)

Source: [spiffs.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-403) · [LMX adapter: fs.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3866) · [spiffs.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-409) · [LMX adapter: fs.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3866)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:409 (spiffs: SPIFFS_creat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-409) · [LMX adapter: fs.lm2:3866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3866)


<a id="method-capi_cb9acf17835425ae"></a>
## `SPIFFS_eof`

Check if EOF reached.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to check |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_eof ( spiffs * fs , spiffs_file fh )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_eof`](../fs.lm2#L3961):**

```lm2
fs\spiffs\SPIFFS_eof(input_fs input_fh)
```

**C implementation:** [spiffs_hydrogen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1238)

Source: [spiffs.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-686) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946) · [spiffs.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-691) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:691 (spiffs: SPIFFS_eof)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-691) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)


<a id="method-capi_064dc8b54420982e"></a>
## `SPIFFS_errno`

Returns last error of last file operation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_errno ( spiffs * fs )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_errno`](../fs.lm2#L4262):**

```lm2
fs\spiffs\SPIFFS_errno(input_fs)
```

**C implementation:** [spiffs_hydrogen.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-175)

Source: [spiffs.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-564) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250) · [spiffs.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-568) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:568 (spiffs: SPIFFS_errno)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-568) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)


<a id="method-capi_cbcbaa717885764c"></a>
## `SPIFFS_fflush`

Flushes all pending write operations from cache for given file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to flush |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_fflush ( spiffs * fs , spiffs_file fh )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fflush`](../fs.lm2#L3968):**

```lm2
fs\spiffs\SPIFFS_fflush(input_fs input_fh)
```

**C implementation:** [spiffs_hydrogen.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-877)

Source: [spiffs.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-524) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946) · [spiffs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-529) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:529 (spiffs: SPIFFS_fflush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-529) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)


<a id="method-capi_dca7746b18558b3d"></a>
## `SPIFFS_format`

Formats the entire file system. All data will be lost. The filesystem must not be mounted when calling this.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_format ( spiffs * fs )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_format`](../fs.lm2#L4268):**

```lm2
fs\spiffs\SPIFFS_format(input_fs)
```

<details>
<summary>Details from the library documentation</summary>

NB: formatting is awkward. Due to backwards compatibility, SPIFFS_mount
MUST be called prior to formatting in order to configure the filesystem.
If SPIFFS_mount succeeds, SPIFFS_unmount must be called before calling
SPIFFS_format.
If SPIFFS_mount fails, SPIFFS_format can be called directly without calling
SPIFFS_unmount first.

</details>

**C implementation:** [spiffs_hydrogen.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-30)

Source: [spiffs.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-621) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250) · [spiffs.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-634) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:634 (spiffs: SPIFFS_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-634) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)


<a id="method-capi_b0f084af325fcfbc"></a>
## `SPIFFS_fremove`

Removes a file by filehandle

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to remove |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_fremove ( spiffs * fs , spiffs_file fh )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fremove`](../fs.lm2#L3975):**

```lm2
fs\spiffs\SPIFFS_fremove(input_fs input_fh)
```

**C implementation:** [spiffs_hydrogen.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-694)

Source: [spiffs.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-492) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946) · [spiffs.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-497) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:497 (spiffs: SPIFFS_fremove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-497) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)


<a id="method-capi_5234e69ce0b9efd2"></a>
## `SPIFFS_fstat`

Gets file status by filehandle

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to stat |
| `s` | `@spiffs_stat` | the stat struct to populate |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_fstat ( spiffs * fs , spiffs_file fh , spiffs_stat * s )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fstat`](../fs.lm2#L4090):**

```lm2
fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
```

**C implementation:** [spiffs_hydrogen.c:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-817)

Source: [spiffs.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-516) · [LMX adapter: fs.lm2:4080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4080) · [spiffs.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-522) · [LMX adapter: fs.lm2:4080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4080)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:522 (spiffs: SPIFFS_fstat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-522) · [LMX adapter: fs.lm2:4080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4080)


<a id="method-capi_00062190d14f2844"></a>
## `SPIFFS_ftruncate`

Truncates a file at given size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to truncate |
| `new_size` | `u32_t` | the new size, must be less than existing file size |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_ftruncate ( spiffs * fs , spiffs_file fh , u32_t new_size )
```

**Result:** 0 on success, error code otherwise

**Call shape [`SPIFFS_ftruncate`](../fs.lm2#L4126):**

```lm2
fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
```

**C implementation:** [spiffs_hydrogen.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-729)

Source: [spiffs.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-499) · [LMX adapter: fs.lm2:4115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4115) · [spiffs.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-506) · [LMX adapter: fs.lm2:4115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4115)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:506 (spiffs: SPIFFS_ftruncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-506) · [LMX adapter: fs.lm2:4115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4115)


<a id="method-capi_460b0907e5239997"></a>
## `SPIFFS_fupdate_meta`

Updates file's metadata

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | file handle of the file |
| `meta` | `const: @` | new metadata. must be SPIFFS_OBJ_META_LEN bytes long. |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_fupdate_meta ( spiffs * fs , spiffs_file fh , const void * meta )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fupdate_meta`](../fs.lm2#L4023):**

```lm2
fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
```

**C implementation:** [spiffs_hydrogen.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1011)

Source: [spiffs.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-555) · [LMX adapter: fs.lm2:4013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4013) · [spiffs.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-561) · [LMX adapter: fs.lm2:4013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4013)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:561 (spiffs: SPIFFS_fupdate_meta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-561) · [LMX adapter: fs.lm2:4013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4013)


<a id="method-capi_0174057ca7a93fa8"></a>
## `SPIFFS_gc`

Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks. If it is physically impossible, err_no will be set to SPIFFS_ERR_FULL. If there already is this amount (or more) of free space, SPIFFS_gc will silently return. It is recommended to call SPIFFS_info before invoking this method in order to determine what amount of bytes to give.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `size` | `u32_t` | amount of bytes that should be freed |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_gc ( spiffs * fs , u32_t size )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_gc`](../fs.lm2#L4245):**

```lm2
fs\spiffs\SPIFFS_gc(input_fs input_size)
```

<details>
<summary>Details from the library documentation</summary>

NB: the garbage collector is automatically called when spiffs needs free
pages. The reason for this function is to give possibility to do background
tidying when user knows the system is idle.

Use with care.

</details>

**C implementation:** [spiffs_hydrogen.c:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1219)

Source: [spiffs.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-667) · [LMX adapter: fs.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4234) · [spiffs.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-684) · [LMX adapter: fs.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4234)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:684 (spiffs: SPIFFS_gc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-684) · [LMX adapter: fs.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4234)


<a id="method-capi_5c1f460d045df2e3"></a>
## `SPIFFS_gc_quick`

Tries to find a block where most or all pages are deleted, and erase that block if found. Does not care for wear levelling. Will not move pages around. If parameter max_free_pages are set to 0, only blocks with only deleted pages will be selected.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `max_free_pages` | `u16_t` | maximum number allowed free pages in block |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_gc_quick ( spiffs * fs , u16_t max_free_pages )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_gc_quick`](../fs.lm2#L4176):**

```lm2
fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
```

<details>
<summary>Details from the library documentation</summary>

NB: the garbage collector is automatically called when spiffs needs free
pages. The reason for this function is to give possibility to do background
tidying when user knows the system is idle.

Use with care.

Setting max_free_pages to anything larger than zero will eventually wear
flash more as a block containing free pages can be erased.

Will set err_no to SPIFFS_OK if a block was found and erased,
SPIFFS_ERR_NO_DELETED_BLOCK if no matching block was found,
or other error.

</details>

**C implementation:** [spiffs_hydrogen.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1199)

Source: [spiffs.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-642) · [LMX adapter: fs.lm2:4166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4166) · [spiffs.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-665) · [LMX adapter: fs.lm2:4166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4166)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:665 (spiffs: SPIFFS_gc_quick)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-665) · [LMX adapter: fs.lm2:4166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4166)


<a id="method-capi_2736da3112d6b159"></a>
## `SPIFFS_info`

Returns number of total bytes available and number of used bytes. This is an estimation, and depends on if there a many files with little data or few files with much data. NB: If used number of bytes exceeds total bytes, a SPIFFS_check should run. This indicates a power loss in midst of things. In worst case (repeated powerlosses in mending or gc) you might have to delete some files.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `total` | `@u32_t` | total number of bytes in filesystem |
| `used` | `@u32_t` | used number of bytes in filesystem |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_info ( spiffs * fs , u32_t * total , u32_t * used )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_info`](../fs.lm2#L3941):**

```lm2
fs\spiffs\SPIFFS_info(input_fs input_total input_used)
```

**C implementation:** [spiffs_hydrogen.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1174)

Source: [spiffs.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-607) · [LMX adapter: fs.lm2:3929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3929) · [spiffs.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-619) · [LMX adapter: fs.lm2:3929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3929)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:619 (spiffs: SPIFFS_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-619) · [LMX adapter: fs.lm2:3929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3929)


<a id="method-capi_e299f66c1cbf6e30"></a>
## `SPIFFS_ix_map`

Maps the first level index lookup to a given memory map. This will make reading big files faster, as the memory map will be used for looking up data pages instead of searching for the indices on the physical medium. When mapping, all affected indicies are found and the information is copied to the array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the file handle of the file to map |
| `map` | `@spiffs_ix_map` | a spiffs_ix_map struct, describing the index map |
| `offset` | `u32_t` | absolute file offset where to start the index map |
| `len` | `u32_t` | length of the mapping in actual file bytes |
| `map_buf` | `@spiffs_page_ix` | the array buffer for the look up data - number of required elements in the array can be derived from function SPIFFS_bytes_to_ix_map_entries given the length |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_ix_map ( spiffs * fs , spiffs_file fh , spiffs_ix_map * map , u32_t offset , u32_t len , spiffs_page_ix * map_buf )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_ix_map`](../fs.lm2#L4075):**

```lm2
fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
```

<details>
<summary>Details from the library documentation</summary>

Maps the first level index lookup to a given memory map. This will make reading big files faster, as the memory map will be used for looking up data pages instead of searching for the indices on the physical medium. When mapping, all affected indicies are found and the information is copied to the array.

Whole file or only parts of it may be mapped. The index map will cover file contents from argument offset until and including arguments (offset+len). It is valid to map a longer range than the current file size.

The map will then be populated when the file grows. On garbage collections and file data page movements, the map array will be automatically updated. Do not tamper with the map array, as this contains the references to the data pages.

Modifying it from outside will corrupt any future readings using this file descriptor. The map will no longer be used when the file descriptor closed or the file is unmapped. This can be useful to get faster and more deterministic timing when reading large files, or when seeking and reading a lot within a file.

</details>

**C implementation:** [spiffs_hydrogen.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1296)

Source: [spiffs.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-718) · [LMX adapter: fs.lm2:4056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4056) · [spiffs.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-745) · [LMX adapter: fs.lm2:4056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4056)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:745 (spiffs: SPIFFS_ix_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-745) · [LMX adapter: fs.lm2:4056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4056)


<a id="method-capi_fd36db41e0b707f7"></a>
## `SPIFFS_ix_map_entries_to_bytes`

Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries. See function SPIFFS_ix_map and SPIFFS_bytes_to_ix_map_entries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `map_page_ix_entries` | `u32_t` | number of entries in a spiffs_page_ix array |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_ix_map_entries_to_bytes ( spiffs * fs , u32_t map_page_ix_entries )
```

**Result:** amount of file data in bytes that can be mapped given a map
buffer having given amount of spiffs_page_ix entries

**Call shape [`SPIFFS_ix_map_entries_to_bytes`](../fs.lm2#L4206):**

```lm2
fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
```

**C implementation:** [spiffs_hydrogen.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1422)

Source: [spiffs.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-781) · [LMX adapter: fs.lm2:4195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4195) · [spiffs.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-790) · [LMX adapter: fs.lm2:4195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4195)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:790 (spiffs: SPIFFS_ix_map_entries_to_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-790) · [LMX adapter: fs.lm2:4195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4195)


<a id="method-capi_9164d3b0c2a61b3a"></a>
## `SPIFFS_ix_remap`

Moves the offset for the index map given in function SPIFFS_ix_map. Parts or all of the map buffer will repopulated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the mapped file handle of the file to remap |
| `offs` | `u32_t` | File byte offset at which the remapped index-map window begins. † |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_ix_remap ( spiffs * fs , spiffs_file fh , u32_t offs )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_ix_remap`](../fs.lm2#L4141):**

```lm2
fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
```

**C implementation:** [spiffs_hydrogen.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1353)

Source: [spiffs.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-761) · [LMX adapter: fs.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4130) · [spiffs.h:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-768) · [LMX adapter: fs.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4130) · [spiffs.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-761) · [LMX adapter: fs.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4130)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:768 (spiffs: SPIFFS_ix_remap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-768) · [LMX adapter: fs.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4130)


<a id="method-capi_0a84ba82c555a96d"></a>
## `SPIFFS_ix_unmap`

Unmaps the index lookup from this filehandle. All future readings will proceed as normal, requiring reading of the first level indices from physical media. The map and map buffer given in function SPIFFS_ix_map will no longer be referenced by spiffs. It is not strictly necessary to unmap a file before closing it, as closing a file will automatically unmap it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the file handle of the file to unmap |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_ix_unmap ( spiffs * fs , spiffs_file fh )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_ix_unmap`](../fs.lm2#L3985):**

```lm2
fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
```

**C implementation:** [spiffs_hydrogen.c:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1330)

Source: [spiffs.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-748) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946) · [spiffs.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-759) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:759 (spiffs: SPIFFS_ix_unmap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-759) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)


<a id="method-capi_5cc8653fdc3557d3"></a>
## `SPIFFS_lseek`

Moves the read/write file offset. Resulting offset is returned or negative if error. lseek(fs, fd, 0, SPIFFS_SEEK_CUR) will thus return current offset.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle |
| `offs` | `s32_t` | how much/where to move the offset |
| `whence` | `int` | if SPIFFS_SEEK_SET, the file offset shall be set to offset bytes if SPIFFS_SEEK_CUR, the file offset shall be set to its current location plus offset if SPIFFS_SEEK_END, the file offset shall be set to the size of the file plus offse, which should be negative |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_lseek ( spiffs * fs , spiffs_file fh , s32_t offs , int whence )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_lseek`](../fs.lm2#L4110):**

```lm2
fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
```

**C implementation:** [spiffs_hydrogen.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-599)

Source: [spiffs.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-473) · [LMX adapter: fs.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4095) · [spiffs.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-483) · [LMX adapter: fs.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4095)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:483 (spiffs: SPIFFS_lseek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-483) · [LMX adapter: fs.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4095)


<a id="method-capi_ba9e4ef8efb9bb83"></a>
## `SPIFFS_mount`

Initializes the file system dynamic parameters and mounts the filesystem. If SPIFFS_USE_MAGIC is enabled the mounting may fail with SPIFFS_ERR_NOT_A_FS if the flash does not contain a recognizable file system. In this case, SPIFFS_format must be called prior to remounting.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `config` | `@spiffs_config` | the physical and logical configuration of the file system |
| `work` | `@u8_t` | a memory work buffer comprising 2*config->log_page_size bytes used throughout all file system operations |
| `fd_space` | `@u8_t` | memory for file descriptors |
| `fd_space_size` | `u32_t` | memory size of file descriptors |
| `cache` | `@` | memory for cache, may be null |
| `cache_size` | `u32_t` | memory size of cache |
| `check_cb_f` | `spiffs_check_callback` | callback function for reporting during consistency checks |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_mount ( spiffs * fs , spiffs_config * config , u8_t * work , u8_t * fd_space , u32_t fd_space_size , void * cache , u32_t cache_size , spiffs_check_callback check_cb_f )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_mount`](../fs.lm2#L3903):**

```lm2
fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
```

**C implementation:** [spiffs_hydrogen.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-71)

Source: [spiffs.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-376) · [LMX adapter: fs.lm2:3881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3881) · [spiffs.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-391) · [LMX adapter: fs.lm2:3881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3881)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:391 (spiffs: SPIFFS_mount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-391) · [LMX adapter: fs.lm2:3881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3881)


<a id="method-capi_9f858b4a3277e95d"></a>
## `SPIFFS_mounted`

Returns nonzero if spiffs is mounted, or zero if unmounted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `u8_t`.

```c
u8_t SPIFFS_mounted ( spiffs * fs )
```

**Native result:** `u8_t`.

**Call shape [`SPIFFS_mounted`](../fs.lm2#L4284):**

```lm2
fs\spiffs\SPIFFS_mounted(input_fs)
```

**C implementation:** [spiffs_hydrogen.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-26)

Source: [spiffs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-636) · [LMX adapter: fs.lm2:4278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4278) · [spiffs.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-640) · [LMX adapter: fs.lm2:4278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4278)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:640 (spiffs: SPIFFS_mounted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-640) · [LMX adapter: fs.lm2:4278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4278)


<a id="method-capi_7828c9983e54fee1"></a>
## `SPIFFS_open`

Opens/creates a file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const: @char` | the path of the new file |
| `flags` | `spiffs_flags` | the flags for the open command, can be combinations of SPIFFS_O_APPEND, SPIFFS_O_TRUNC, SPIFFS_O_CREAT, SPIFFS_O_RDONLY, SPIFFS_O_WRONLY, SPIFFS_O_RDWR, SPIFFS_O_DIRECT, SPIFFS_O_EXCL |
| `mode` | `spiffs_mode` | ignored, for posix compliance |

**LMX result type:** `spiffs_file`.

```c
spiffs_file SPIFFS_open ( spiffs * fs , const char * path , spiffs_flags flags , spiffs_mode mode )
```

**Native result:** `spiffs_file`.

**Call shape [`SPIFFS_open`](../fs.lm2#L3861):**

```lm2
fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
```

**C implementation:** [spiffs_hydrogen.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-209)

Source: [spiffs.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-411) · [LMX adapter: fs.lm2:3848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3848) · [spiffs.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-420) · [LMX adapter: fs.lm2:3848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3848)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:420 (spiffs: SPIFFS_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-420) · [LMX adapter: fs.lm2:3848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3848)


<a id="method-capi_e73c615f884b2035"></a>
## `SPIFFS_open_by_dirent`

Opens a file by given dir entry. Optimization purposes, when traversing a file system with SPIFFS_readdir a normal SPIFFS_open would need to traverse the filesystem again to find the file, whilst SPIFFS_open_by_dirent already knows where the file resides.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `e` | `@struct_spiffs_dirent` | the dir entry to the file |
| `flags` | `spiffs_flags` | the flags for the open command, can be combinations of SPIFFS_APPEND, SPIFFS_TRUNC, SPIFFS_CREAT, SPIFFS_RD_ONLY, SPIFFS_WR_ONLY, SPIFFS_RDWR, SPIFFS_DIRECT. SPIFFS_CREAT will have no effect in this case. |
| `mode` | `spiffs_mode` | ignored, for posix compliance |

**LMX result type:** `spiffs_file`.

```c
spiffs_file SPIFFS_open_by_dirent ( spiffs * fs , struct spiffs_dirent * e , spiffs_flags flags , spiffs_mode mode )
```

**Native result:** `spiffs_file`.

**Call shape [`SPIFFS_open_by_dirent`](../fs.lm2#L3924):**

```lm2
fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
```

**C implementation:** [spiffs_hydrogen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-290)

Source: [spiffs.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-422) · [LMX adapter: fs.lm2:3908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3908) · [spiffs.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-435) · [LMX adapter: fs.lm2:3908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3908)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:435 (spiffs: SPIFFS_open_by_dirent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-435) · [LMX adapter: fs.lm2:3908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3908)


<a id="method-capi_6b5a3d4c7e487728"></a>
## `SPIFFS_open_by_page`

Opens a file by given page index. Optimization purposes, opens a file by directly pointing to the page index in the spi flash. If the page index does not point to a file header SPIFFS_ERR_NOT_A_FILE is returned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `page_ix` | `spiffs_page_ix` | the page index |
| `flags` | `spiffs_flags` | the flags for the open command, can be combinations of SPIFFS_APPEND, SPIFFS_TRUNC, SPIFFS_CREAT, SPIFFS_RD_ONLY, SPIFFS_WR_ONLY, SPIFFS_RDWR, SPIFFS_DIRECT. SPIFFS_CREAT will have no effect in this case. |
| `mode` | `spiffs_mode` | ignored, for posix compliance |

**LMX result type:** `spiffs_file`.

```c
spiffs_file SPIFFS_open_by_page ( spiffs * fs , spiffs_page_ix page_ix , spiffs_flags flags , spiffs_mode mode )
```

**Native result:** `spiffs_file`.

**Call shape [`SPIFFS_open_by_page`](../fs.lm2#L4161):**

```lm2
fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
```

**C implementation:** [spiffs_hydrogen.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-323)

Source: [spiffs.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-437) · [LMX adapter: fs.lm2:4146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4146) · [spiffs.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-451) · [LMX adapter: fs.lm2:4146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4146)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:451 (spiffs: SPIFFS_open_by_page)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-451) · [LMX adapter: fs.lm2:4146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4146)


<a id="method-capi_9455808d5c3552c4"></a>
## `SPIFFS_opendir`

Opens a directory stream corresponding to the given name. The stream is positioned at the first entry in the directory. On hydrogen builds the name argument is ignored as hydrogen builds always correspond to a flat file structure - no directories.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `name` | `const: @char` | the name of the directory |
| `d` | `@spiffs_DIR` | pointer the directory stream to be populated |

**LMX result type:** `@spiffs_DIR`.

```c
spiffs_DIR * SPIFFS_opendir ( spiffs * fs , const char * name , spiffs_DIR * d )
```

**Native result:** `spiffs_DIR *`.

**Call shape [`SPIFFS_opendir`](../fs.lm2#L3828):**

```lm2
fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
```

**C implementation:** [spiffs_hydrogen.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1045)

Source: [spiffs.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-576) · [LMX adapter: fs.lm2:3816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3816) · [spiffs.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-585) · [LMX adapter: fs.lm2:3816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3816)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:585 (spiffs: SPIFFS_opendir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-585) · [LMX adapter: fs.lm2:3816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3816)


<a id="method-capi_d2d4d784d9a22385"></a>
## `SPIFFS_probe_fs`

Special function. This takes a spiffs config struct and returns the number of blocks this file system was formatted with. This function relies on that following info is set correctly in given config struct:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@spiffs_config` | essential parts of the physical and logical configuration of the file system. |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_probe_fs ( spiffs_config * config )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_probe_fs`](../fs.lm2#L4322):**

```lm2
fs\spiffs\SPIFFS_probe_fs(input_config)
```

<details>
<summary>Details from the library documentation</summary>

phys_addr, log_page_size, and log_block_size.

Also, hal_read_f must be set in the config struct.

One must be sure of the correct page size and that the physical address is
correct in the probed file system when calling this function. It is not
checked if the phys_addr actually points to the start of the file system,
so one might get a false positive if entering a phys_addr somewhere in the
middle of the file system at block boundary. In addition, it is not checked
if the page size is actually correct. If it is not, weird file system sizes
will be returned.

If this function detects a file system it returns the assumed file system
size, which can be used to set the phys_size.

Otherwise, it returns an error indicating why it is not regarded as a file
system.

Note: this function is not protected with SPIFFS_LOCK and SPIFFS_UNLOCK
macros. It returns the error code directly, instead of as read by
SPIFFS_errno.

</details>

**C implementation:** [spiffs_hydrogen.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-63)

Source: [spiffs.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-343) · [LMX adapter: fs.lm2:4315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4315) · [spiffs.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-373) · [LMX adapter: fs.lm2:4315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4315)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:373 (spiffs: SPIFFS_probe_fs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-373) · [LMX adapter: fs.lm2:4315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4315)


<a id="method-capi_5066c634cb8c45e1"></a>
## `SPIFFS_read`

Reads from given filehandle.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle |
| `buf` | `@` | where to put read data |
| `len` | `s32_t` | how much to read |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_read ( spiffs * fs , spiffs_file fh , void * buf , s32_t len )
```

**Result:** number of bytes read, or -1 if error

**Call shape [`SPIFFS_read`](../fs.lm2#L4041):**

```lm2
fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
```

**C implementation:** [spiffs_hydrogen.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-424)

Source: [spiffs.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-453) · [LMX adapter: fs.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4028) · [spiffs.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-461) · [LMX adapter: fs.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4028)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:461 (spiffs: SPIFFS_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-461) · [LMX adapter: fs.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4028)


<a id="method-capi_b4ad350957b1335f"></a>
## `SPIFFS_readdir`

Reads a directory into given spifs_dirent struct.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@spiffs_DIR` | pointer to the directory stream |
| `e` | `@struct_spiffs_dirent` | the dirent struct to be populated |

**LMX result type:** `@struct_spiffs_dirent`.

```c
struct spiffs_dirent * SPIFFS_readdir ( spiffs_DIR * d , struct spiffs_dirent * e )
```

**Result:** null if error or end of stream, else given dirent is returned

**Call shape [`SPIFFS_readdir`](../fs.lm2#L3769):**

```lm2
fs\spiffs\SPIFFS_readdir(input_d input_e)
```

**C implementation:** [spiffs_hydrogen.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1103)

Source: [spiffs.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-593) · [LMX adapter: fs.lm2:3760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3760) · [spiffs.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-599) · [LMX adapter: fs.lm2:3760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3760)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:599 (spiffs: SPIFFS_readdir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-599) · [LMX adapter: fs.lm2:3760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3760)


<a id="method-capi_d73c4f68368b6d7d"></a>
## `SPIFFS_remove`

Removes a file by path

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const: @char` | the path of the file to remove |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_remove ( spiffs * fs , const char * path )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_remove`](../fs.lm2#L3782):**

```lm2
fs\spiffs\SPIFFS_remove(input_fs input_path)
```

**C implementation:** [spiffs_hydrogen.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-651)

Source: [spiffs.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-485) · [LMX adapter: fs.lm2:3774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3774) · [spiffs.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-490) · [LMX adapter: fs.lm2:3774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3774)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:490 (spiffs: SPIFFS_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-490) · [LMX adapter: fs.lm2:3774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3774)


<a id="method-capi_4fdf5f03beb3949b"></a>
## `SPIFFS_rename`

Renames a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `old` | `const: @char` | path of file to rename |
| `newPath` | `const: @char` | new path of file |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_rename ( spiffs * fs , const char * old , const char * newPath )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_rename`](../fs.lm2#L3796):**

```lm2
fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
```

**C implementation:** [spiffs_hydrogen.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-915)

Source: [spiffs.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-538) · [LMX adapter: fs.lm2:3787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3787) · [spiffs.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-544) · [LMX adapter: fs.lm2:3787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3787)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:544 (spiffs: SPIFFS_rename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-544) · [LMX adapter: fs.lm2:3787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3787)


<a id="method-capi_f1174040a3d05cbb"></a>
## `SPIFFS_set_file_callback_func`

Registers a callback function that keeps track on operations on file headers. Do note, that this callback is called from within internal spiffs mechanisms. Any operations on the actual file system being callbacked from in this callback will mess things up for sure - do not do this. This can be used to track where files are and move around during garbage collection, which in turn can be used to build location tables in ram. Used in conjuction with SPIFFS_open_by_page this may improve performance when opening a lot of files. Must be invoked after mount.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `cb_func` | `spiffs_file_callback` | the callback on file operations |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_set_file_callback_func ( spiffs * fs , spiffs_file_callback cb_func )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_set_file_callback_func`](../fs.lm2#L4008):**

```lm2
fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
```

**C implementation:** [spiffs_hydrogen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1286)

Source: [spiffs.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-700) · [LMX adapter: fs.lm2:3997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3997) · [spiffs.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-714) · [LMX adapter: fs.lm2:3997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3997)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:714 (spiffs: SPIFFS_set_file_callback_func)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-714) · [LMX adapter: fs.lm2:3997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3997)


<a id="method-capi_3e398e7ee15d5ca2"></a>
## `SPIFFS_stat`

Gets file status by path

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const: @char` | the path of the file to stat |
| `s` | `@spiffs_stat` | the stat struct to populate |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_stat ( spiffs * fs , const char * path , spiffs_stat * s )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_stat`](../fs.lm2#L3843):**

```lm2
fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
```

**C implementation:** [spiffs_hydrogen.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-795)

Source: [spiffs.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-508) · [LMX adapter: fs.lm2:3833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3833) · [spiffs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-514) · [LMX adapter: fs.lm2:3833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3833)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:514 (spiffs: SPIFFS_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-514) · [LMX adapter: fs.lm2:3833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3833)


<a id="method-capi_fd1061728c57b3a0"></a>
## `SPIFFS_tell`

Get position in file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to check |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_tell ( spiffs * fs , spiffs_file fh )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_tell`](../fs.lm2#L3992):**

```lm2
fs\spiffs\SPIFFS_tell(input_fs input_fh)
```

**C implementation:** [spiffs_hydrogen.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1262)

Source: [spiffs.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-693) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946) · [spiffs.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-698) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:698 (spiffs: SPIFFS_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-698) · [LMX adapter: fs.lm2:3946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3946)


<a id="method-capi_bc3e2686f725ce0d"></a>
## `SPIFFS_unmount`

Unmounts the file system. All file handles will be flushed of any cached writes and closed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

```c
void SPIFFS_unmount ( spiffs * fs )
```

**Native result:** `void`.

**Call shape [`SPIFFS_unmount`](../fs.lm2#L4299):**

```lm2
fs\spiffs\SPIFFS_unmount(input_fs)
```

**C implementation:** [spiffs_hydrogen.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-155)

Source: [spiffs.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-396) · [LMX adapter: fs.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4288) · [spiffs.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-401) · [LMX adapter: fs.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4288)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:401 (spiffs: SPIFFS_unmount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-401) · [LMX adapter: fs.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4288)


<a id="method-capi_ecabda1cb65f9601"></a>
## `SPIFFS_update_meta`

Updates file's metadata

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `name` | `const: @char` | SPIFFS file name identifying the object whose user metadata is changed. † |
| `meta` | `const: @` | new metadata. must be SPIFFS_OBJ_META_LEN bytes long. |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_update_meta ( spiffs * fs , const char * name , const void * meta )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_update_meta`](../fs.lm2#L3811):**

```lm2
fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
```

**C implementation:** [spiffs_hydrogen.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-971)

Source: [spiffs.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-547) · [LMX adapter: fs.lm2:3801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3801) · [spiffs.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-553) · [LMX adapter: fs.lm2:3801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3801) · [spiffs.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-547) · [LMX adapter: fs.lm2:3801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3801)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:553 (spiffs: SPIFFS_update_meta)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-553) · [LMX adapter: fs.lm2:3801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3801)


<a id="method-capi_9c3719bb0e0fe071"></a>
## `SPIFFS_vis`

Prints out a visualization of the filesystem.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_vis ( spiffs * fs )
```

**Native result:** `s32_t`.

**Call shape [`SPIFFS_vis`](../fs.lm2#L4274):**

```lm2
fs\spiffs\SPIFFS_vis(input_fs)
```

**C implementation:** [spiffs_hydrogen.c:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1430)

Source: [spiffs.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-796) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250) · [spiffs.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-800) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:800 (spiffs: SPIFFS_vis)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-800) · [LMX adapter: fs.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4250)


<a id="method-capi_9d3ee9e9dc17d877"></a>
## `SPIFFS_write`

Writes to given filehandle.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle |
| `buf` | `@` | the data to write |
| `len` | `s32_t` | how much to write |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_write ( spiffs * fs , spiffs_file fh , void * buf , s32_t len )
```

**Result:** number of bytes written, or -1 if error

**Call shape [`SPIFFS_write`](../fs.lm2#L4051):**

```lm2
fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
```

**C implementation:** [spiffs_hydrogen.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-458)

Source: [spiffs.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-463) · [LMX adapter: fs.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4028) · [spiffs.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-471) · [LMX adapter: fs.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4028)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:471 (spiffs: SPIFFS_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-471) · [LMX adapter: fs.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4028)

<a id="scenario-more_data_spiffs_remount"></a>
**Persist a SPIFFS file in a flash model**

Connect SPIFFS to a memory array through read, program and erase callbacks. The first mount reports an unformatted device, which can then be formatted.

```lm3
include: "../bindings/fs.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_spiffs.lm2"

SpiffsRemount:
    return: int
    run:
        filesystem :fs\spiffs\spiffs
        options :fs\spiffs\spiffs_config
        file :fs\spiffs\spiffs_file
        work :[512]uint8_t
        output :[6]char
        Standard\memset(@output[0], 0, 6)
        @:
            descriptors := Standard\malloc(4096)
            cache := Standard\malloc(4096)
        Standard\assert(descriptors != 0 && cache != 0)
        Standard\memset(@filesystem, 0, sizeof(filesystem))
        Standard\memset(@options, 0, sizeof(options))
        SpiffsNative\resetMemoryDevice()
        options\phys_size := SpiffsNative\memoryDeviceSize()
        options\phys_erase_block := 4096
        options\log_block_size := 4096
        options\log_page_size := 256
        options\hal_read_f := SpiffsNative\readCallback()
        options\hal_write_f := SpiffsNative\writeCallback()
        options\hal_erase_f := SpiffsNative\eraseCallback()
        Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_ERR_NOT_A_FS())
        Standard\assert(fs\SPIFFS_format(@filesystem) = SpiffsNative\SPIFFS_OK())
        Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
        file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_CREAT() | SpiffsNative\SPIFFS_RDWR(), 0)
        Standard\assert(file >= 0)
        Standard\assert(fs\SPIFFS_write(@filesystem, file, "flash", 5) = 5)
        Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
        fs\SPIFFS_unmount(@filesystem)
        Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
        file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_RDONLY(), 0)
        Standard\assert(file >= 0)
        Standard\assert(fs\SPIFFS_read(@filesystem, file, @output[0], 5) = 5 && Standard\strcmp(@output[0], "flash") = 0)
        Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
        fs\SPIFFS_unmount(@filesystem)
        Standard\free(cache)
        Standard\free(descriptors)
        Standard\puts("SPIFFS after remount: flash")
        return: 0
```

Write flash, unmount and recover the value after mounting again. Allocate descriptor and cache buffers with malloc for suitable alignment and release them after unmounting.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.lm3&lang=en&ref=main#line-1)
