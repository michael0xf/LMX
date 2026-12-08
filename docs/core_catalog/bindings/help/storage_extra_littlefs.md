# storage_extra:littlefs — method reference

Pinned source version: `2.11 (LFS_VERSION 0x0002000b; disk 2.1)`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_c67498f5d593b974"></a>
## `lfs_aligndown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |
| `alignment` | `uint32_t` | Alignment boundary used to round the integer up or down. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_aligndown ( uint32_t a , uint32_t alignment )
```

Align to nearest multiple of a size

**Native result:** `uint32_t`.

**Call shape [`lfs_aligndown`](../fs.lm2#L3183):**

```lm2
fs\littlefs\lfs_aligndown(input_a input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135)

Source: [lfs_util.h:134](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L134) · [lfs_util.h:135](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135) · [lfs_util.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L134)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_aligndown](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135)


<a id="method-capi_736ce293ff8efd3e"></a>
## `lfs_alignup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |
| `alignment` | `uint32_t` | Alignment boundary used to round the integer up or down. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_alignup ( uint32_t a , uint32_t alignment )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_alignup`](../fs.lm2#L3189):**

```lm2
fs\littlefs\lfs_alignup(input_a input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139)

Source: [lfs_util.h:139](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_alignup](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)


<a id="method-capi_f288d7d026fe4d39"></a>
## `lfs_crc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `uint32_t` | Current CRC accumulator to update with the supplied bytes. † |
| `buffer` | `const_void_ptr` | Source bytes to write or include in the checksum. † |
| `size` | `size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `uint32_t`.

```c
uint32_t lfs_crc ( uint32_t crc , const void * buffer , size_t size )
```

Software CRC implementation with small lookup table

**Native result:** `uint32_t`.

**Call shape [`lfs_crc`](../fs.lm2#L3052):**

```lm2
fs\littlefs\lfs_crc(input_crc input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs_util.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=en#line-17)

**Implementation in header:** [lfs_util.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-234)

Source: [lfs_util.c:16](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.c#L16) · [lfs_util.h:238](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238) · [lfs_util.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.c#L16)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_crc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238)


<a id="method-capi_2d0092af553b87ec"></a>
## `lfs_ctz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_ctz ( uint32_t a )
```

Count the number of trailing binary zeros in a lfs_ctz(0) may be undefined

**Native result:** `uint32_t`.

**Call shape [`lfs_ctz`](../fs.lm2#L3137):**

```lm2
fs\littlefs\lfs_ctz(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161)

Source: [lfs_util.h:159](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L159) · [lfs_util.h:161](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161) · [lfs_util.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L159)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_ctz](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161)


<a id="method-capi_888448bad9b79919"></a>
## `lfs_dir_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |

**LMX result type:** `int`.

```c
int lfs_dir_close ( lfs_t * lfs , lfs_dir_t * dir )
```

Close a directory

Releases any allocated resources.
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_dir_close`](../fs.lm2#L2812):**

```lm2
fs\littlefs\lfs_dir_close(input_lfs input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6365)

Source: [lfs.h:676](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L676) · [lfs.h:680](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)


<a id="method-capi_d228af52ecc9100b"></a>
## `lfs_dir_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int lfs_dir_open ( lfs_t * lfs , lfs_dir_t * dir , const char * path )
```

Open a directory

Once open a directory can be used with read to iterate over files.
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_dir_open`](../fs.lm2#L2846):**

```lm2
fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6350)

Source: [lfs.h:670](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L670) · [lfs.h:674](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)


<a id="method-capi_45e9f601871c8e69"></a>
## `lfs_dir_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |
| `info` | `@struct_lfs_info` | Receives file or directory-entry metadata: name, kind and file size. † |

**LMX result type:** `int`.

```c
int lfs_dir_read ( lfs_t * lfs , lfs_dir_t * dir , struct lfs_info * info )
```

Read an entry in the directory

Fills out the info structure, based on the specified file or directory.
Returns a positive value on success, 0 at the end of directory,
or a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_dir_read`](../fs.lm2#L2876):**

```lm2
fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6379)

Source: [lfs.h:682](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L682) · [lfs.h:687](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687) · [lfs.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L682)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687)


<a id="method-capi_6ee038a45fe40691"></a>
## `lfs_dir_rewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |

**LMX result type:** `int`.

```c
int lfs_dir_rewind ( lfs_t * lfs , lfs_dir_t * dir )
```

Change the position of the directory to the beginning of the directory

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_dir_rewind`](../fs.lm2#L2819):**

```lm2
fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6423)

Source: [lfs.h:705](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L705) · [lfs.h:708](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)


<a id="method-capi_83d833cf91e17ead"></a>
## `lfs_dir_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |
| `off` | `lfs_off_t` | Directory position previously obtained from the directory cursor. † |

**LMX result type:** `int`.

```c
int lfs_dir_seek ( lfs_t * lfs , lfs_dir_t * dir , lfs_off_t off )
```

Change the position of the directory

The new off must be a value previous returned from tell and specifies
an absolute offset in the directory seek.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_dir_seek`](../fs.lm2#L2861):**

```lm2
fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6394)

Source: [lfs.h:689](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L689) · [lfs.h:695](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695) · [lfs.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L689)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695)


<a id="method-capi_da313469df66e007"></a>
## `lfs_dir_tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |

**LMX result type:** `lfs_soff_t`.

```c
lfs_soff_t lfs_dir_tell ( lfs_t * lfs , lfs_dir_t * dir )
```

Return the position of the directory

The returned offset is only meant to be consumed by seek and may not make
sense, but does indicate the current position in the directory iteration.

Returns the position of the directory, or a negative error code on failure.

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_dir_tell`](../fs.lm2#L2831):**

```lm2
fs\littlefs\lfs_dir_tell(input_lfs input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6409)

Source: [lfs.h:697](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L697) · [lfs.h:703](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)


<a id="method-capi_fac298f7bfa02e40"></a>
## `lfs_file_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `int`.

```c
int lfs_file_close ( lfs_t * lfs , lfs_file_t * file )
```

Close a file

Any pending writes are written out to storage as though
sync had been called and releases any allocated resources.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_file_close`](../fs.lm2#L2889):**

```lm2
fs\littlefs\lfs_file_close(input_lfs input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6187)

Source: [lfs.h:596](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L596) · [lfs.h:602](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)


<a id="method-capi_690940a9fd865800"></a>
## `lfs_file_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `int` | File-open mode flags selecting read/write access and creation, truncation or append behaviour. † |

**LMX result type:** `int`.

```c
int lfs_file_open ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags )
```

Open a file

The mode that the file is opened in is determined by the flags, which
are values from the enum lfs_open_flags that are bitwise-ored together.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_file_open`](../fs.lm2#L2939):**

```lm2
fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6150)

Source: [lfs.h:569](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L569) · [lfs.h:575](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575) · [lfs.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L569)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575)


<a id="method-capi_6e8b268b535e49a0"></a>
## `lfs_file_opencfg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `int` | File-open mode flags selecting read/write access and creation, truncation or append behaviour. † |
| `config` | `@const_struct_lfs_file_config` | Per-file configuration containing its cache buffer and custom attributes. † |

**LMX result type:** `int`.

```c
int lfs_file_opencfg ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags , const struct lfs_file_config * config )
```

Open a file with extra configuration

The mode that the file is opened in is determined by the flags, which
are values from the enum lfs_open_flags that are bitwise-ored together.

The config struct provides additional config options per file as described
above. The config struct must remain allocated while the file is open, and
the config struct must be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_file_opencfg`](../fs.lm2#L2958):**

```lm2
fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6167)

Source: [lfs.h:582](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L582) · [lfs.h:592](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592) · [lfs.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L582)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_opencfg](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592)


<a id="method-capi_10fd33f8982a93bb"></a>
## `lfs_file_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `buffer` | `@` | Destination for bytes read from the file or its attribute. † |
| `size` | `lfs_size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_file_read ( lfs_t * lfs , lfs_file_t * file , void * buffer , lfs_size_t size )
```

Read data from file

Takes a buffer and size indicating where to store the read data.
Returns the number of bytes read, or a negative error code on failure.

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_file_read`](../fs.lm2#L3024):**

```lm2
fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6219)

Source: [lfs.h:610](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L610) · [lfs.h:614](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614) · [lfs.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L610)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614)


<a id="method-capi_1ce652a11d5ec996"></a>
## `lfs_file_rewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `int`.

```c
int lfs_file_rewind ( lfs_t * lfs , lfs_file_t * file )
```

Change the position of the file to the beginning of the file

Equivalent to lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_file_rewind`](../fs.lm2#L2896):**

```lm2
fs\littlefs\lfs_file_rewind(input_lfs input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6305)

Source: [lfs.h:648](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L648) · [lfs.h:652](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)


<a id="method-capi_fd0262a1d612a677"></a>
## `lfs_file_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `off` | `lfs_soff_t` | Byte displacement relative to the origin selected by whence. † |
| `whence` | `int` | Seek origin: beginning of file, current position or end. † |

**LMX result type:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_seek ( lfs_t * lfs , lfs_file_t * file , lfs_soff_t off , int whence )
```

Change the position of the file

The change in position is determined by the offset and whence flag.
Returns the new position of the file, or a negative error code on failure.

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_file_seek`](../fs.lm2#L3007):**

```lm2
fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6255)

Source: [lfs.h:628](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L628) · [lfs.h:632](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632) · [lfs.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L628)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632)


<a id="method-capi_184f71b945ba3346"></a>
## `lfs_file_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_size ( lfs_t * lfs , lfs_file_t * file )
```

Return the size of the file

Similar to lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
Returns the size of the file, or a negative error code on failure.

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_file_size`](../fs.lm2#L2915):**

```lm2
fs\littlefs\lfs_file_size(input_lfs input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6319)

Source: [lfs.h:654](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L654) · [lfs.h:658](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)


<a id="method-capi_fbd86351756b9f08"></a>
## `lfs_file_sync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `int`.

```c
int lfs_file_sync ( lfs_t * lfs , lfs_file_t * file )
```

Synchronize a file on storage

Any pending writes are written out to storage.
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_file_sync`](../fs.lm2#L2903):**

```lm2
fs\littlefs\lfs_file_sync(input_lfs input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6203)

Source: [lfs.h:604](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L604) · [lfs.h:608](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_sync](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)


<a id="method-capi_695b3e309f358952"></a>
## `lfs_file_tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_tell ( lfs_t * lfs , lfs_file_t * file )
```

Return the position of the file

Equivalent to lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
Returns the position of the file, or a negative error code on failure.

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_file_tell`](../fs.lm2#L2922):**

```lm2
fs\littlefs\lfs_file_tell(input_lfs input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6290)

Source: [lfs.h:642](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L642) · [lfs.h:646](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)


<a id="method-capi_aaa6f67f738228e6"></a>
## `lfs_file_truncate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `size` | `lfs_off_t` | New file length in bytes. † |

**LMX result type:** `int`.

```c
int lfs_file_truncate ( lfs_t * lfs , lfs_file_t * file , lfs_off_t size )
```

Truncates the size of the file to the specified size

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_file_truncate`](../fs.lm2#L2990):**

```lm2
fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6273)

Source: [lfs.h:636](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L636) · [lfs.h:639](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639) · [lfs.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L636)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_truncate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639)


<a id="method-capi_9de086690de004a7"></a>
## `lfs_file_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `buffer` | `const_void_ptr` | Source bytes to write or include in the checksum. † |
| `size` | `lfs_size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_file_write ( lfs_t * lfs , lfs_file_t * file , const void * buffer , lfs_size_t size )
```

Write data to file

Takes a buffer and size indicating the data to write. The file will not
actually be updated on the storage until either sync or close is called.

Returns the number of bytes written, or a negative error code on failure.

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_file_write`](../fs.lm2#L2975):**

```lm2
fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6237)

Source: [lfs.h:618](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L618) · [lfs.h:624](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624) · [lfs.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L618)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_write](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624)


<a id="method-capi_d121f19bace7d4eb"></a>
## `lfs_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `config` | `@const_struct_lfs_config` | Filesystem/block-device configuration with read/program/erase/sync callbacks, geometry and cache settings. † |

**LMX result type:** `int`.

```c
int lfs_format ( lfs_t * lfs , const struct lfs_config * config )
```

Format a block device with the littlefs

Requires a littlefs object and config struct. This clobbers the littlefs
object, and does not leave the filesystem mounted. The config struct must
be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

Public API

**Native result:** `int`.

**Call shape [`lfs_format`](../fs.lm2#L2792):**

```lm2
fs\littlefs\lfs_format(input_lfs input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:5980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-5980)

Source: [lfs.c:5978](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.c#L5978) · [lfs.h:477](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L477) · [lfs.h:484](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L484) · [lfs.c:5978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.c#L5978) · [lfs.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L477)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_format](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L484)


<a id="method-capi_9cca701c6004bf99"></a>
## `lfs_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Allocated memory block to release. † |

```c
static inline void lfs_free ( void * p )
```

Deallocate memory, only used if buffers are not provided to littlefs

**Native result:** `void`.

**Call shape [`lfs_free`](../fs.lm2#L3062):**

```lm2
fs\littlefs\lfs_free(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257)

Source: [lfs_util.h:256](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L256) · [lfs_util.h:257](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257) · [lfs_util.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L256)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_free](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257)


<a id="method-capi_bd152e8b78fa2fcd"></a>
## `lfs_frombe32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | 32-bit value converted between host order and the specified little/big-endian representation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_frombe32 ( uint32_t a )
```

Convert between 32-bit big-endian and native order

**Native result:** `uint32_t`.

**Call shape [`lfs_frombe32`](../fs.lm2#L3143):**

```lm2
fs\littlefs\lfs_frombe32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210)

Source: [lfs_util.h:209](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L209) · [lfs_util.h:210](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210) · [lfs_util.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L209)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_frombe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210)


<a id="method-capi_58291d026c5bef02"></a>
## `lfs_fromle32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | 32-bit value converted between host order and the specified little/big-endian representation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_fromle32 ( uint32_t a )
```

Convert between 32-bit little-endian and native order

**Native result:** `uint32_t`.

**Call shape [`lfs_fromle32`](../fs.lm2#L3149):**

```lm2
fs\littlefs\lfs_fromle32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187)

Source: [lfs_util.h:186](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L186) · [lfs_util.h:187](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187) · [lfs_util.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L186)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fromle32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187)


<a id="method-capi_44fe64437205c7fa"></a>
## `lfs_fs_gc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `int`.

```c
int lfs_fs_gc ( lfs_t * lfs )
```

Attempt any janitorial work

This currently:
1. Calls mkconsistent if not already consistent
2. Compacts metadata > compact_thresh
3. Populates the block allocator

Though additional janitorial work may be added in the future.

Calling this function is not required, but may allow the offloading of
expensive janitorial work to a less time-critical code path.

Returns a negative error code on failure. Accomplishing nothing is not
an error.

**Native result:** `int`.

**Call shape [`lfs_fs_gc`](../fs.lm2#L3073):**

```lm2
fs\littlefs\lfs_fs_gc(input_lfs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6497)

Source: [lfs.h:749](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L749) · [lfs.h:763](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_gc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)


<a id="method-capi_a00f8b023b4041c8"></a>
## `lfs_fs_grow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `block_count` | `lfs_size_t` | New total number of filesystem blocks exposed by the underlying device. † |

**LMX result type:** `int`.

```c
int lfs_fs_grow ( lfs_t * lfs , lfs_size_t block_count )
```

Grows the filesystem to a new size, updating the superblock with the new block count.

If LFS_SHRINKNONRELOCATING is defined, this function will also accept
block_counts smaller than the current configuration, after checking
that none of the blocks that are being removed are in use.
Note that littlefs's pseudorandom block allocation means that
this is very unlikely to work in the general case.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_fs_grow`](../fs.lm2#L2767):**

```lm2
fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6513)

Source: [lfs.h:767](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L767) · [lfs.h:777](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777) · [lfs.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L767)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_grow](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777)


<a id="method-capi_a1e4e1d35ef5a281"></a>
## `lfs_fs_mkconsistent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `int`.

```c
int lfs_fs_mkconsistent ( lfs_t * lfs )
```

Attempt to make the filesystem consistent and ready for writing

Calling this function is not required, consistency will be implicitly
enforced on the first operation that writes to the filesystem, but this
function allows the work to be performed earlier and without other
filesystem changes.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_fs_mkconsistent`](../fs.lm2#L3079):**

```lm2
fs\littlefs\lfs_fs_mkconsistent(input_lfs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6481)

Source: [lfs.h:737](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L737) · [lfs.h:745](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_mkconsistent](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)


<a id="method-capi_2b2c64b0a60be730"></a>
## `lfs_fs_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_fs_size ( lfs_t * lfs )
```

Finds the current size of the filesystem

Note: Result is best effort. If files share COW structures, the returned
size may be larger than the filesystem actually is.

Returns the number of allocated blocks, or a negative error code on failure.

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_fs_size`](../fs.lm2#L3095):**

```lm2
fs\littlefs\lfs_fs_size(input_lfs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6451)

Source: [lfs.h:719](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L719) · [lfs.h:725](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)


<a id="method-capi_d3841decb195e8a7"></a>
## `lfs_fs_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `fsinfo` | `@struct_lfs_fsinfo` | Receives filesystem format/version and block geometry information. † |

**LMX result type:** `int`.

```c
int lfs_fs_stat ( lfs_t * lfs , struct lfs_fsinfo * fsinfo )
```

Filesystem-level filesystem operations

Find on-disk info about the filesystem

Fills out the fsinfo structure based on the filesystem found on-disk.
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_fs_stat`](../fs.lm2#L3037):**

```lm2
fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6437)

Source: [lfs.h:711](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L711) · [lfs.h:717](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717) · [lfs.h:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L711)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717)


<a id="method-capi_d281d61542ee7c6e"></a>
## `lfs_fs_traverse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `cb` | `lfs_fs_traverse_cb_callback` | Callback invoked for each allocated filesystem block. † |
| `data` | `@` | Application context passed to the allocated-block traversal callback. † |

**LMX result type:** `int`.

```c
int lfs_fs_traverse ( lfs_t * lfs , int ( * cb ) ( void * , lfs_block_t ) , void * data )
```

Traverse through all blocks in use by the filesystem

The provided callback will be called with each block address that is
currently in use by the filesystem. This can be used to determine which
blocks are in use or how much of the storage is available.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_fs_traverse`](../fs.lm2#L2754):**

```lm2
fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6465)

Source: [lfs.h:727](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L727) · [lfs.h:734](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734) · [lfs.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L727)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_traverse](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734)


<a id="method-capi_980354c31342d150"></a>
## `lfs_getattr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `uint8_t` | Application-defined attribute type identifier attached to the file/directory. † |
| `buffer` | `@` | Destination for bytes read from the file or its attribute. † |
| `size` | `lfs_size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_getattr ( lfs_t * lfs , const char * path , uint8_t type , void * buffer , lfs_size_t size )
```

Get a custom attribute

Custom attributes are uniquely identified by an 8-bit type and limited
to LFS_ATTR_MAX bytes. When read, if the stored attribute is smaller than
the buffer, it will be padded with zeros. If the stored attribute is larger,
then it will be silently truncated. If no attribute is found, the error
LFS_ERR_NOATTR is returned and the buffer is filled with zeros.

Returns the size of the attribute, or a negative error code on failure.
Note, the returned size is the size of the attribute on disk, irrespective
of the size of the buffer. This can be used to dynamically allocate a buffer
or check for existence.

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_getattr`](../fs.lm2#L2739):**

```lm2
fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6099)

Source: [lfs.h:529](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L529) · [lfs.h:541](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541) · [lfs.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L529)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_getattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541)


<a id="method-capi_e625f27624dd60c8"></a>
## `lfs_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
static inline void * lfs_malloc ( size_t size )
```

Allocate memory, only used if buffers are not provided to littlefs

littlefs current has no alignment requirements, as it only allocates
byte-level buffers.

**Native result:** `void *`.

**Call shape [`lfs_malloc`](../fs.lm2#L3106):**

```lm2
fs\littlefs\lfs_malloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245)

Source: [lfs_util.h:241](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L241) · [lfs_util.h:245](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245) · [lfs_util.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L241)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_malloc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245)


<a id="method-capi_685b4aac2078dfa0"></a>
## `lfs_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | One of the two integer values being compared. † |
| `b` | `uint32_t` | One of the two integer values being compared. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_max ( uint32_t a , uint32_t b )
```

Builtin functions, these may be replaced by more efficient toolchain-specific implementations. LFS_NO_INTRINSICS falls back to a more expensive basic C implementation for debugging purposes

Min/max functions for unsigned 32-bit numbers

**Native result:** `uint32_t`.

**Call shape [`lfs_max`](../fs.lm2#L3202):**

```lm2
fs\littlefs\lfs_max(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126)

Source: [lfs_util.h:121](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L121) · [lfs_util.h:126](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126) · [lfs_util.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_max](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126)


<a id="method-capi_be348c9b5fab59dc"></a>
## `lfs_migrate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `cfg` | `@const_struct_lfs_config` | Filesystem/block-device configuration with read/program/erase/sync callbacks, geometry and cache settings. † |

**LMX result type:** `int`.

```c
int lfs_migrate ( lfs_t * lfs , const struct lfs_config * cfg )
```

Attempts to migrate a previous version of littlefs

Behaves similarly to the lfs_format function. Attempts to mount
the previous version of littlefs and update the filesystem so it can be
mounted with the current version of littlefs.

Requires a littlefs object and config struct. This clobbers the littlefs
object, and does not leave the filesystem mounted. The config struct must
be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_migrate`](../fs.lm2#L2780):**

```lm2
fs\littlefs\lfs_migrate(input_lfs input_cfg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6529)

Source: [lfs.h:782](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L782) · [lfs.h:793](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793) · [lfs.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L782)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_migrate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793)


<a id="method-capi_2f4bbe1e1dcf2f49"></a>
## `lfs_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | One of the two integer values being compared. † |
| `b` | `uint32_t` | One of the two integer values being compared. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_min ( uint32_t a , uint32_t b )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_min`](../fs.lm2#L3208):**

```lm2
fs\littlefs\lfs_min(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130)

Source: [lfs_util.h:130](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_min](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)


<a id="method-capi_6236ae4923d8b151"></a>
## `lfs_mkdir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int lfs_mkdir ( lfs_t * lfs , const char * path )
```

Create a directory

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_mkdir`](../fs.lm2#L2649):**

```lm2
fs\littlefs\lfs_mkdir(input_lfs input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6335)

Source: [lfs.h:664](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L664) · [lfs.h:667](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_mkdir](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)


<a id="method-capi_aced235de146b953"></a>
## `lfs_mount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `config` | `@const_struct_lfs_config` | Filesystem/block-device configuration with read/program/erase/sync callbacks, geometry and cache settings. † |

**LMX result type:** `int`.

```c
int lfs_mount ( lfs_t * lfs , const struct lfs_config * config )
```

Mounts a littlefs

Requires a littlefs object and config struct. Multiple filesystems
may be mounted simultaneously with multiple littlefs objects. Both
lfs and config must be allocated while mounted. The config struct must
be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_mount`](../fs.lm2#L2799):**

```lm2
fs\littlefs\lfs_mount(input_lfs input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6010)

Source: [lfs.h:487](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L487) · [lfs.h:495](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495) · [lfs.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L487)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_mount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495)


<a id="method-capi_3476f2a76bf94a23"></a>
## `lfs_npw2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_npw2 ( uint32_t a )
```

Find the smallest power of 2 greater than or equal to a

**Native result:** `uint32_t`.

**Call shape [`lfs_npw2`](../fs.lm2#L3155):**

```lm2
fs\littlefs\lfs_npw2(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144)

Source: [lfs_util.h:143](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L143) · [lfs_util.h:144](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144) · [lfs_util.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L143)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_npw2](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144)


<a id="method-capi_809c15c037b7bbfc"></a>
## `lfs_popc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_popc ( uint32_t a )
```

Count the number of binary ones in a

**Native result:** `uint32_t`.

**Call shape [`lfs_popc`](../fs.lm2#L3161):**

```lm2
fs\littlefs\lfs_popc(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170)

Source: [lfs_util.h:169](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L169) · [lfs_util.h:170](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170) · [lfs_util.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L169)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_popc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170)


<a id="method-capi_7e16810b5cc7fb9c"></a>
## `lfs_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int lfs_remove ( lfs_t * lfs , const char * path )
```

Removes a file or directory

If removing a directory, the directory must be empty.
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_remove`](../fs.lm2#L2656):**

```lm2
fs\littlefs\lfs_remove(input_lfs input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6054)

Source: [lfs.h:506](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L506) · [lfs.h:510](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_remove](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)


<a id="method-capi_605604dc0f4d5f20"></a>
## `lfs_removeattr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `uint8_t` | Application-defined attribute type identifier attached to the file/directory. † |

**LMX result type:** `int`.

```c
int lfs_removeattr ( lfs_t * lfs , const char * path , uint8_t type )
```

Removes a custom attribute

If an attribute is not found, nothing happens.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_removeattr`](../fs.lm2#L2701):**

```lm2
fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6134)

Source: [lfs.h:557](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L557) · [lfs.h:562](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562) · [lfs.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L557)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_removeattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562)


<a id="method-capi_165f07a9105c62e7"></a>
## `lfs_rename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `oldpath` | `const_char_ptr` | Existing filesystem path to rename. † |
| `newpath` | `const_char_ptr` | Destination filesystem path after the rename. † |

**LMX result type:** `int`.

```c
int lfs_rename ( lfs_t * lfs , const char * oldpath , const char * newpath )
```

Rename or move a file or directory

If the destination exists, it must match the source in type.
If the destination is a directory, the directory must be empty.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_rename`](../fs.lm2#L2671):**

```lm2
fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6070)

Source: [lfs.h:514](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L514) · [lfs.h:520](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520) · [lfs.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L514)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_rename](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520)


<a id="method-capi_6e6913024e7ed885"></a>
## `lfs_scmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | One of the two integer values being compared. † |
| `b` | `uint32_t` | One of the two integer values being compared. † |

**LMX result type:** `int`.

```c
static inline int lfs_scmp ( uint32_t a , uint32_t b )
```

Find the sequence comparison of a and b, this is the distance between a and b ignoring overflow

**Native result:** `int`.

**Call shape [`lfs_scmp`](../fs.lm2#L3220):**

```lm2
fs\littlefs\lfs_scmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182)

Source: [lfs_util.h:180](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L180) · [lfs_util.h:182](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182) · [lfs_util.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs_util.h#L180)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_scmp](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182)


<a id="method-capi_9c2b2494b2cf7a90"></a>
## `lfs_setattr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `uint8_t` | Application-defined attribute type identifier attached to the file/directory. † |
| `buffer` | `const_void_ptr` | Source bytes to write or include in the checksum. † |
| `size` | `lfs_size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `int`.

```c
int lfs_setattr ( lfs_t * lfs , const char * path , uint8_t type , const void * buffer , lfs_size_t size )
```

Set custom attributes

Custom attributes are uniquely identified by an 8-bit type and limited
to LFS_ATTR_MAX bytes. If an attribute is not found, it will be
implicitly created.

Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_setattr`](../fs.lm2#L2720):**

```lm2
fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6116)

Source: [lfs.h:545](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L545) · [lfs.h:552](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552) · [lfs.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L545)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_setattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552)


<a id="method-capi_627816752992aa9c"></a>
## `lfs_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `info` | `@struct_lfs_info` | Receives file or directory-entry metadata: name, kind and file size. † |

**LMX result type:** `int`.

```c
int lfs_stat ( lfs_t * lfs , const char * path , struct lfs_info * info )
```

Find info about a file or directory

Fills out the info structure, based on the specified file or directory.
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_stat`](../fs.lm2#L2686):**

```lm2
fs\littlefs\lfs_stat(input_lfs input_path input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6085)

Source: [lfs.h:523](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L523) · [lfs.h:527](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527) · [lfs.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/littlefs/lfs.h#L523)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527)


<a id="method-capi_c2e9f788e7390168"></a>
## `lfs_tobe32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | 32-bit value converted between host order and the specified little/big-endian representation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_tobe32 ( uint32_t a )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_tobe32`](../fs.lm2#L3166):**

```lm2
fs\littlefs\lfs_tobe32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228)

Source: [lfs_util.h:228](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_tobe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)


<a id="method-capi_df9ba43deda98c35"></a>
## `lfs_tole32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | 32-bit value converted between host order and the specified little/big-endian representation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_tole32 ( uint32_t a )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_tole32`](../fs.lm2#L3171):**

```lm2
fs\littlefs\lfs_tole32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205)

Source: [lfs_util.h:205](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_tole32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)


<a id="method-capi_d2935483c91c5e03"></a>
## `lfs_unmount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `int`.

```c
int lfs_unmount ( lfs_t * lfs )
```

Unmounts a littlefs

Does nothing besides releasing any allocated resources.
Returns a negative error code on failure.

**Native result:** `int`.

**Call shape [`lfs_unmount`](../fs.lm2#L3085):**

```lm2
fs\littlefs\lfs_unmount(input_lfs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [lfs.c:6039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6039)

Source: [lfs.h:497](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L497) · [lfs.h:501](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_unmount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)
