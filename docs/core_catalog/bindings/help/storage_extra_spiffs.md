# storage_extra:spiffs — method reference

Pinned source version: `0.3.7 README version at pinned snapshot`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_987d276ada44983a"></a>
## `SPIFFS_buffer_bytes_for_cache`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | Mounted SPIFFS instance with flash geometry, callbacks, work buffers and open-file state. † |
| `num_pages` | `u32_t` | Number of file pages for which cache storage is requested. † |

**LMX result type:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_cache ( spiffs * fs , u32_t num_pages )
```

Returns number of bytes needed for the cache buffer given amount of cache pages.

**Native result:** `u32_t`.

**Call shape [`SPIFFS_buffer_bytes_for_cache`](../fs.lm2#L4299):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-20)

Source: [spiffs.h:811](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L811) · [spiffs.h:815](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815) · [spiffs.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L811)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_buffer_bytes_for_cache](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815)


<a id="method-capi_cbd45b4bc8c53f12"></a>
## `SPIFFS_buffer_bytes_for_filedescs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | Mounted SPIFFS instance with flash geometry, callbacks, work buffers and open-file state. † |
| `num_descs` | `u32_t` | Number of simultaneously usable file descriptors for which storage is requested. † |

**LMX result type:** `u32_t`.

```c
u32_t SPIFFS_buffer_bytes_for_filedescs ( spiffs * fs , u32_t num_descs )
```

Returns number of bytes needed for the filedescriptor buffer given amount of file descriptors.

**Native result:** `u32_t`.

**Call shape [`SPIFFS_buffer_bytes_for_filedescs`](../fs.lm2#L4287):**

```lm2
fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-16)

Source: [spiffs.h:804](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L804) · [spiffs.h:808](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808) · [spiffs.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L804)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_buffer_bytes_for_filedescs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808)


<a id="method-capi_faad740fc7c28d8f"></a>
## `SPIFFS_bytes_to_ix_map_entries`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `bytes` | `u32_t` | number of file data bytes to map |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_bytes_to_ix_map_entries ( spiffs * fs , u32_t bytes )
```

Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes. See function SPIFFS_ix_map and SPIFFS_ix_map_entries_to_bytes.

**Result:** needed number of elements in a spiffs_page_ix array needed to
map given amount of bytes in a file

**Call shape [`SPIFFS_bytes_to_ix_map_entries`](../fs.lm2#L4260):**

```lm2
fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1416)

Source: [spiffs.h:770](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L770) · [spiffs.h:779](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_bytes_to_ix_map_entries](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)


<a id="method-capi_031d6b881f475947"></a>
## `SPIFFS_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_check ( spiffs * fs )
```

Runs a consistency check on given filesystem.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_check`](../fs.lm2#L4325):**

```lm2
fs\spiffs\SPIFFS_check(input_fs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1147)

Source: [spiffs.h:601](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L601) · [spiffs.h:605](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_check](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)


<a id="method-capi_cbb5602700c22c54"></a>
## `SPIFFS_clearerr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

```c
void SPIFFS_clearerr ( spiffs * fs )
```

Clears last error.

**Native result:** `void`.

**Call shape [`SPIFFS_clearerr`](../fs.lm2#L4362):**

```lm2
fs\spiffs\SPIFFS_clearerr(input_fs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-179)

Source: [spiffs.h:570](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L570) · [spiffs.h:574](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_clearerr](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)


<a id="method-capi_173f1b6ea97c8787"></a>
## `SPIFFS_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to close |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_close ( spiffs * fs , spiffs_file fh )
```

Closes a filehandle. If there are pending write operations, these are finalized before closing.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_close`](../fs.lm2#L4022):**

```lm2
fs\spiffs\SPIFFS_close(input_fs input_fh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-894)

Source: [spiffs.h:531](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L531) · [spiffs.h:536](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_close](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)


<a id="method-capi_d1d0605692f34462"></a>
## `SPIFFS_closedir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@spiffs_DIR` | the directory stream to close |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_closedir ( spiffs_DIR * d )
```

Closes a directory stream

**Native result:** `s32_t`.

**Call shape [`SPIFFS_closedir`](../fs.lm2#L4379):**

```lm2
fs\spiffs\SPIFFS_closedir(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1140)

Source: [spiffs.h:587](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L587) · [spiffs.h:591](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_closedir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)


<a id="method-capi_3b805087fd28709b"></a>
## `SPIFFS_creat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const_char_ptr` | the path of the new file |
| `mode` | `spiffs_mode` | ignored, for posix compliance |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_creat ( spiffs * fs , const char * path , spiffs_mode mode )
```

Creates a new file.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_creat`](../fs.lm2#L3942):**

```lm2
fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-184)

Source: [spiffs.h:403](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L403) · [spiffs.h:409](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_creat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)


<a id="method-capi_cb9acf17835425ae"></a>
## `SPIFFS_eof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to check |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_eof ( spiffs * fs , spiffs_file fh )
```

Check if EOF reached.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_eof`](../fs.lm2#L4029):**

```lm2
fs\spiffs\SPIFFS_eof(input_fs input_fh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1238)

Source: [spiffs.h:686](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L686) · [spiffs.h:691](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_eof](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)


<a id="method-capi_064dc8b54420982e"></a>
## `SPIFFS_errno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_errno ( spiffs * fs )
```

Returns last error of last file operation.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_errno`](../fs.lm2#L4331):**

```lm2
fs\spiffs\SPIFFS_errno(input_fs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-175)

Source: [spiffs.h:564](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L564) · [spiffs.h:568](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_errno](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)


<a id="method-capi_cbcbaa717885764c"></a>
## `SPIFFS_fflush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to flush |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_fflush ( spiffs * fs , spiffs_file fh )
```

Flushes all pending write operations from cache for given file

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fflush`](../fs.lm2#L4036):**

```lm2
fs\spiffs\SPIFFS_fflush(input_fs input_fh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-877)

Source: [spiffs.h:524](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L524) · [spiffs.h:529](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fflush](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)


<a id="method-capi_dca7746b18558b3d"></a>
## `SPIFFS_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_format ( spiffs * fs )
```

Formats the entire file system. All data will be lost. The filesystem must not be mounted when calling this.

NB: formatting is awkward. Due to backwards compatibility, SPIFFS_mount
MUST be called prior to formatting in order to configure the filesystem.
If SPIFFS_mount succeeds, SPIFFS_unmount must be called before calling
SPIFFS_format.
If SPIFFS_mount fails, SPIFFS_format can be called directly without calling
SPIFFS_unmount first.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_format`](../fs.lm2#L4337):**

```lm2
fs\spiffs\SPIFFS_format(input_fs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-30)

Source: [spiffs.h:621](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L621) · [spiffs.h:634](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_format](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)


<a id="method-capi_b0f084af325fcfbc"></a>
## `SPIFFS_fremove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to remove |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_fremove ( spiffs * fs , spiffs_file fh )
```

Removes a file by filehandle

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fremove`](../fs.lm2#L4043):**

```lm2
fs\spiffs\SPIFFS_fremove(input_fs input_fh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-694)

Source: [spiffs.h:492](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L492) · [spiffs.h:497](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fremove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)


<a id="method-capi_5234e69ce0b9efd2"></a>
## `SPIFFS_fstat`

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

Gets file status by filehandle

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fstat`](../fs.lm2#L4159):**

```lm2
fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-817)

Source: [spiffs.h:516](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L516) · [spiffs.h:522](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fstat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)


<a id="method-capi_00062190d14f2844"></a>
## `SPIFFS_ftruncate`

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

Truncates a file at given size

**Result:** 0 on success, error code otherwise

**Call shape [`SPIFFS_ftruncate`](../fs.lm2#L4195):**

```lm2
fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-729)

Source: [spiffs.h:499](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L499) · [spiffs.h:506](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ftruncate](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)


<a id="method-capi_460b0907e5239997"></a>
## `SPIFFS_fupdate_meta`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | file handle of the file |
| `meta` | `const_void_ptr` | new metadata. must be SPIFFS_OBJ_META_LEN bytes long. |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_fupdate_meta ( spiffs * fs , spiffs_file fh , const void * meta )
```

Updates file's metadata

**Native result:** `s32_t`.

**Call shape [`SPIFFS_fupdate_meta`](../fs.lm2#L4091):**

```lm2
fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1011)

Source: [spiffs.h:555](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L555) · [spiffs.h:561](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fupdate_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)


<a id="method-capi_0174057ca7a93fa8"></a>
## `SPIFFS_gc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `size` | `u32_t` | amount of bytes that should be freed |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_gc ( spiffs * fs , u32_t size )
```

Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks. If it is physically impossible, err_no will be set to SPIFFS_ERR_FULL. If there already is this amount (or more) of free space, SPIFFS_gc will silently return. It is recommended to call SPIFFS_info before invoking this method in order to determine what amount of bytes to give.

NB: the garbage collector is automatically called when spiffs needs free
pages. The reason for this function is to give possibility to do background
tidying when user knows the system is idle.

Use with care.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_gc`](../fs.lm2#L4314):**

```lm2
fs\spiffs\SPIFFS_gc(input_fs input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1219)

Source: [spiffs.h:667](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L667) · [spiffs.h:684](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_gc](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)


<a id="method-capi_5c1f460d045df2e3"></a>
## `SPIFFS_gc_quick`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `max_free_pages` | `u16_t` | maximum number allowed free pages in block |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_gc_quick ( spiffs * fs , u16_t max_free_pages )
```

Tries to find a block where most or all pages are deleted, and erase that block if found. Does not care for wear levelling. Will not move pages around. If parameter max_free_pages are set to 0, only blocks with only deleted pages will be selected.

NB: the garbage collector is automatically called when spiffs needs free
pages. The reason for this function is to give possibility to do background
tidying when user knows the system is idle.

Use with care.

Setting max_free_pages to anything larger than zero will eventually wear
flash more as a block containing free pages can be erased.

Will set err_no to SPIFFS_OK if a block was found and erased,
SPIFFS_ERR_NO_DELETED_BLOCK if no matching block was found,
or other error.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_gc_quick`](../fs.lm2#L4245):**

```lm2
fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1199)

Source: [spiffs.h:642](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L642) · [spiffs.h:665](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_gc_quick](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)


<a id="method-capi_2736da3112d6b159"></a>
## `SPIFFS_info`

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

Returns number of total bytes available and number of used bytes. This is an estimation, and depends on if there a many files with little data or few files with much data. NB: If used number of bytes exceeds total bytes, a SPIFFS_check should run. This indicates a power loss in midst of things. In worst case (repeated powerlosses in mending or gc) you might have to delete some files.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_info`](../fs.lm2#L4009):**

```lm2
fs\spiffs\SPIFFS_info(input_fs input_total input_used)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1174)

Source: [spiffs.h:607](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L607) · [spiffs.h:619](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_info](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)


<a id="method-capi_e299f66c1cbf6e30"></a>
## `SPIFFS_ix_map`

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

Maps the first level index lookup to a given memory map. This will make reading big files faster, as the memory map will be used for looking up data pages instead of searching for the indices on the physical medium. When mapping, all affected indicies are found and the information is copied to the array. Whole file or only parts of it may be mapped. The index map will cover file contents from argument offset until and including arguments (offset+len). It is valid to map a longer range than the current file size. The map will then be populated when the file grows. On garbage collections and file data page movements, the map array will be automatically updated. Do not tamper with the map array, as this contains the references to the data pages. Modifying it from outside will corrupt any future readings using this file descriptor. The map will no longer be used when the file descriptor closed or the file is unmapped. This can be useful to get faster and more deterministic timing when reading large files, or when seeking and reading a lot within a file.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_ix_map`](../fs.lm2#L4144):**

```lm2
fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1296)

Source: [spiffs.h:718](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L718) · [spiffs.h:745](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_map](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)


<a id="method-capi_fd36db41e0b707f7"></a>
## `SPIFFS_ix_map_entries_to_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `map_page_ix_entries` | `u32_t` | number of entries in a spiffs_page_ix array |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_ix_map_entries_to_bytes ( spiffs * fs , u32_t map_page_ix_entries )
```

Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries. See function SPIFFS_ix_map and SPIFFS_bytes_to_ix_map_entries.

**Result:** amount of file data in bytes that can be mapped given a map
buffer having given amount of spiffs_page_ix entries

**Call shape [`SPIFFS_ix_map_entries_to_bytes`](../fs.lm2#L4275):**

```lm2
fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1422)

Source: [spiffs.h:781](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L781) · [spiffs.h:790](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_map_entries_to_bytes](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)


<a id="method-capi_9164d3b0c2a61b3a"></a>
## `SPIFFS_ix_remap`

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

Moves the offset for the index map given in function SPIFFS_ix_map. Parts or all of the map buffer will repopulated.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_ix_remap`](../fs.lm2#L4210):**

```lm2
fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1353)

Source: [spiffs.h:761](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L761) · [spiffs.h:768](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768) · [spiffs.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L761)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_remap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768)


<a id="method-capi_0a84ba82c555a96d"></a>
## `SPIFFS_ix_unmap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the file handle of the file to unmap |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_ix_unmap ( spiffs * fs , spiffs_file fh )
```

Unmaps the index lookup from this filehandle. All future readings will proceed as normal, requiring reading of the first level indices from physical media. The map and map buffer given in function SPIFFS_ix_map will no longer be referenced by spiffs. It is not strictly necessary to unmap a file before closing it, as closing a file will automatically unmap it.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_ix_unmap`](../fs.lm2#L4053):**

```lm2
fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1330)

Source: [spiffs.h:748](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L748) · [spiffs.h:759](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_unmap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)


<a id="method-capi_5cc8653fdc3557d3"></a>
## `SPIFFS_lseek`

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

Moves the read/write file offset. Resulting offset is returned or negative if error. lseek(fs, fd, 0, SPIFFS_SEEK_CUR) will thus return current offset.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_lseek`](../fs.lm2#L4179):**

```lm2
fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-599)

Source: [spiffs.h:473](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L473) · [spiffs.h:483](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_lseek](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)


<a id="method-capi_ba9e4ef8efb9bb83"></a>
## `SPIFFS_mount`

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

Initializes the file system dynamic parameters and mounts the filesystem. If SPIFFS_USE_MAGIC is enabled the mounting may fail with SPIFFS_ERR_NOT_A_FS if the flash does not contain a recognizable file system. In this case, SPIFFS_format must be called prior to remounting.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_mount`](../fs.lm2#L3970):**

```lm2
fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-71)

Source: [spiffs.h:376](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L376) · [spiffs.h:391](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_mount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)


<a id="method-capi_9f858b4a3277e95d"></a>
## `SPIFFS_mounted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `u8_t`.

```c
u8_t SPIFFS_mounted ( spiffs * fs )
```

Returns nonzero if spiffs is mounted, or zero if unmounted.

**Native result:** `u8_t`.

**Call shape [`SPIFFS_mounted`](../fs.lm2#L4353):**

```lm2
fs\spiffs\SPIFFS_mounted(input_fs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-26)

Source: [spiffs.h:636](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L636) · [spiffs.h:640](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_mounted](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)


<a id="method-capi_7828c9983e54fee1"></a>
## `SPIFFS_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const_char_ptr` | the path of the new file |
| `flags` | `spiffs_flags` | the flags for the open command, can be combinations of SPIFFS_O_APPEND, SPIFFS_O_TRUNC, SPIFFS_O_CREAT, SPIFFS_O_RDONLY, SPIFFS_O_WRONLY, SPIFFS_O_RDWR, SPIFFS_O_DIRECT, SPIFFS_O_EXCL |
| `mode` | `spiffs_mode` | ignored, for posix compliance |

**LMX result type:** `spiffs_file`.

```c
spiffs_file SPIFFS_open ( spiffs * fs , const char * path , spiffs_flags flags , spiffs_mode mode )
```

Opens/creates a file.

**Native result:** `spiffs_file`.

**Call shape [`SPIFFS_open`](../fs.lm2#L3927):**

```lm2
fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-209)

Source: [spiffs.h:411](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L411) · [spiffs.h:420](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_open](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)


<a id="method-capi_e73c615f884b2035"></a>
## `SPIFFS_open_by_dirent`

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

Opens a file by given dir entry. Optimization purposes, when traversing a file system with SPIFFS_readdir a normal SPIFFS_open would need to traverse the filesystem again to find the file, whilst SPIFFS_open_by_dirent already knows where the file resides.

**Native result:** `spiffs_file`.

**Call shape [`SPIFFS_open_by_dirent`](../fs.lm2#L3991):**

```lm2
fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-290)

Source: [spiffs.h:422](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L422) · [spiffs.h:435](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_open_by_dirent](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)


<a id="method-capi_6b5a3d4c7e487728"></a>
## `SPIFFS_open_by_page`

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

Opens a file by given page index. Optimization purposes, opens a file by directly pointing to the page index in the spi flash. If the page index does not point to a file header SPIFFS_ERR_NOT_A_FILE is returned.

**Native result:** `spiffs_file`.

**Call shape [`SPIFFS_open_by_page`](../fs.lm2#L4230):**

```lm2
fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-323)

Source: [spiffs.h:437](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L437) · [spiffs.h:451](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_open_by_page](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)


<a id="method-capi_9455808d5c3552c4"></a>
## `SPIFFS_opendir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `name` | `const_char_ptr` | the name of the directory |
| `d` | `@spiffs_DIR` | pointer the directory stream to be populated |

**LMX result type:** `@spiffs_DIR`.

```c
spiffs_DIR * SPIFFS_opendir ( spiffs * fs , const char * name , spiffs_DIR * d )
```

Opens a directory stream corresponding to the given name. The stream is positioned at the first entry in the directory. On hydrogen builds the name argument is ignored as hydrogen builds always correspond to a flat file structure - no directories.

**Native result:** `spiffs_DIR *`.

**Call shape [`SPIFFS_opendir`](../fs.lm2#L3894):**

```lm2
fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1045)

Source: [spiffs.h:576](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L576) · [spiffs.h:585](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_opendir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)


<a id="method-capi_d2d4d784d9a22385"></a>
## `SPIFFS_probe_fs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@spiffs_config` | essential parts of the physical and logical configuration of the file system. |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_probe_fs ( spiffs_config * config )
```

Special function. This takes a spiffs config struct and returns the number of blocks this file system was formatted with. This function relies on that following info is set correctly in given config struct:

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

**Native result:** `s32_t`.

**Call shape [`SPIFFS_probe_fs`](../fs.lm2#L4391):**

```lm2
fs\spiffs\SPIFFS_probe_fs(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-63)

Source: [spiffs.h:343](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L343) · [spiffs.h:373](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_probe_fs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)


<a id="method-capi_5066c634cb8c45e1"></a>
## `SPIFFS_read`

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

Reads from given filehandle.

**Result:** number of bytes read, or -1 if error

**Call shape [`SPIFFS_read`](../fs.lm2#L4109):**

```lm2
fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-424)

Source: [spiffs.h:453](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L453) · [spiffs.h:461](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_read](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)


<a id="method-capi_b4ad350957b1335f"></a>
## `SPIFFS_readdir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `@spiffs_DIR` | pointer to the directory stream |
| `e` | `@struct_spiffs_dirent` | the dirent struct to be populated |

**LMX result type:** `@struct_spiffs_dirent`.

```c
struct spiffs_dirent * SPIFFS_readdir ( spiffs_DIR * d , struct spiffs_dirent * e )
```

Reads a directory into given spifs_dirent struct.

**Result:** null if error or end of stream, else given dirent is returned

**Call shape [`SPIFFS_readdir`](../fs.lm2#L3834):**

```lm2
fs\spiffs\SPIFFS_readdir(input_d input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1103)

Source: [spiffs.h:593](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L593) · [spiffs.h:599](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_readdir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)


<a id="method-capi_d73c4f68368b6d7d"></a>
## `SPIFFS_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const_char_ptr` | the path of the file to remove |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_remove ( spiffs * fs , const char * path )
```

Removes a file by path

**Native result:** `s32_t`.

**Call shape [`SPIFFS_remove`](../fs.lm2#L3847):**

```lm2
fs\spiffs\SPIFFS_remove(input_fs input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-651)

Source: [spiffs.h:485](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L485) · [spiffs.h:490](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_remove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)


<a id="method-capi_4fdf5f03beb3949b"></a>
## `SPIFFS_rename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `old` | `const_char_ptr` | path of file to rename |
| `newPath` | `const_char_ptr` | new path of file |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_rename ( spiffs * fs , const char * old , const char * newPath )
```

Renames a file

**Native result:** `s32_t`.

**Call shape [`SPIFFS_rename`](../fs.lm2#L3862):**

```lm2
fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-915)

Source: [spiffs.h:538](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L538) · [spiffs.h:544](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_rename](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)


<a id="method-capi_f1174040a3d05cbb"></a>
## `SPIFFS_set_file_callback_func`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `cb_func` | `spiffs_file_callback` | the callback on file operations |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_set_file_callback_func ( spiffs * fs , spiffs_file_callback cb_func )
```

Registers a callback function that keeps track on operations on file headers. Do note, that this callback is called from within internal spiffs mechanisms. Any operations on the actual file system being callbacked from in this callback will mess things up for sure - do not do this. This can be used to track where files are and move around during garbage collection, which in turn can be used to build location tables in ram. Used in conjuction with SPIFFS_open_by_page this may improve performance when opening a lot of files. Must be invoked after mount.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_set_file_callback_func`](../fs.lm2#L4076):**

```lm2
fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1286)

Source: [spiffs.h:700](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L700) · [spiffs.h:714](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_set_file_callback_func](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)


<a id="method-capi_3e398e7ee15d5ca2"></a>
## `SPIFFS_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `path` | `const_char_ptr` | the path of the file to stat |
| `s` | `@spiffs_stat` | the stat struct to populate |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_stat ( spiffs * fs , const char * path , spiffs_stat * s )
```

Gets file status by path

**Native result:** `s32_t`.

**Call shape [`SPIFFS_stat`](../fs.lm2#L3909):**

```lm2
fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-795)

Source: [spiffs.h:508](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L508) · [spiffs.h:514](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_stat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)


<a id="method-capi_fd1061728c57b3a0"></a>
## `SPIFFS_tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `fh` | `spiffs_file` | the filehandle of the file to check |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_tell ( spiffs * fs , spiffs_file fh )
```

Get position in file.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_tell`](../fs.lm2#L4060):**

```lm2
fs\spiffs\SPIFFS_tell(input_fs input_fh)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1262)

Source: [spiffs.h:693](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L693) · [spiffs.h:698](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_tell](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)


<a id="method-capi_bc3e2686f725ce0d"></a>
## `SPIFFS_unmount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

```c
void SPIFFS_unmount ( spiffs * fs )
```

Unmounts the file system. All file handles will be flushed of any cached writes and closed.

**Native result:** `void`.

**Call shape [`SPIFFS_unmount`](../fs.lm2#L4368):**

```lm2
fs\spiffs\SPIFFS_unmount(input_fs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-155)

Source: [spiffs.h:396](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L396) · [spiffs.h:401](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_unmount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)


<a id="method-capi_ecabda1cb65f9601"></a>
## `SPIFFS_update_meta`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |
| `name` | `const_char_ptr` | SPIFFS file name identifying the object whose user metadata is changed. † |
| `meta` | `const_void_ptr` | new metadata. must be SPIFFS_OBJ_META_LEN bytes long. |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_update_meta ( spiffs * fs , const char * name , const void * meta )
```

Updates file's metadata

**Native result:** `s32_t`.

**Call shape [`SPIFFS_update_meta`](../fs.lm2#L3877):**

```lm2
fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-971)

Source: [spiffs.h:547](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L547) · [spiffs.h:553](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553) · [spiffs.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/spiffs/src/spiffs.h#L547)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_update_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553)


<a id="method-capi_9c3719bb0e0fe071"></a>
## `SPIFFS_vis`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@spiffs` | the file system struct |

**LMX result type:** `s32_t`.

```c
s32_t SPIFFS_vis ( spiffs * fs )
```

Prints out a visualization of the filesystem.

**Native result:** `s32_t`.

**Call shape [`SPIFFS_vis`](../fs.lm2#L4343):**

```lm2
fs\spiffs\SPIFFS_vis(input_fs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1430)

Source: [spiffs.h:796](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L796) · [spiffs.h:800](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_vis](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)


<a id="method-capi_9d3ee9e9dc17d877"></a>
## `SPIFFS_write`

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

Writes to given filehandle.

**Result:** number of bytes written, or -1 if error

**Call shape [`SPIFFS_write`](../fs.lm2#L4119):**

```lm2
fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spiffs_hydrogen.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-458)

Source: [spiffs.h:463](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L463) · [spiffs.h:471](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_write](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)
