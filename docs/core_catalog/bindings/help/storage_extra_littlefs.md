# storage_extra:littlefs — method reference

Pinned source version: `2.11 (LFS_VERSION 0x0002000b; disk 2.1)`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `lfs_crc`

Start the littlefs CRC with all 32 bits set. Process the nine ASCII bytes `123456789`.

```lm2
CrcState:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0xFFFFFFFF
        size_t: count := 9
        return: fs\littlefs\lfs_crc(initial bytes count)
```

The accumulator is 873187033. No final inversion is applied, so it can be passed directly to the next update.

[`lfs_crc`](#method-capi_f288d7d026fe4d39)

## Practical examples

- [Keep a littlefs file across remounting](#scenario-more_data_littlefs_remount)

## Function examples

[`lfs_fs_size`](#worked-capi_2b2c64b0a60be730)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_c67498f5d593b974"></a>
## `lfs_aligndown`

Align to nearest multiple of a size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |
| `alignment` | `uint32_t` | Alignment boundary used to round the integer up or down. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_aligndown ( uint32_t a , uint32_t alignment )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_aligndown`](../fs.lm2#L3242):**

```lm2
fs\littlefs\lfs_aligndown(input_a input_alignment)
```

**Implementation in header:** [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

Source: [lfs_util.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-134) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235) · [lfs_util.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235) · [lfs_util.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-134) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:135 (littlefs: lfs_aligndown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)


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

**Call shape [`lfs_alignup`](../fs.lm2#L3248):**

```lm2
fs\littlefs\lfs_alignup(input_a input_alignment)
```

**Implementation in header:** [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

Source: [lfs_util.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:139 (littlefs: lfs_alignup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139) · [LMX adapter: fs.lm2:3235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)


<a id="method-capi_f288d7d026fe4d39"></a>
## `lfs_crc`

Software CRC implementation with small lookup table

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `crc` | `uint32_t` | Current CRC accumulator to update with the supplied bytes. † |
| `buffer` | `const: @` | Source bytes to write or include in the checksum. † |
| `size` | `size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `uint32_t`.

```c
uint32_t lfs_crc ( uint32_t crc , const void * buffer , size_t size )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_crc`](../fs.lm2#L3084):**

```lm2
fs\littlefs\lfs_crc(input_crc input_buffer input_size)
```

**C implementation:** [lfs_util.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=en#line-17)

**Implementation in header:** [lfs_util.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-234) · [LMX adapter: fs.lm2:3074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3074)

Source: [lfs_util.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=en#line-16) · [lfs_util.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-238) · [LMX adapter: fs.lm2:3074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3074) · [lfs_util.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=en#line-16)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:238 (littlefs: lfs_crc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-238) · [LMX adapter: fs.lm2:3074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3074)


<a id="method-capi_2d0092af553b87ec"></a>
## `lfs_ctz`

Count the number of trailing binary zeros in a lfs_ctz(0) may be undefined

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_ctz ( uint32_t a )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_ctz`](../fs.lm2#L3197):**

```lm2
fs\littlefs\lfs_ctz(input_a)
```

**Implementation in header:** [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

Source: [lfs_util.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-159) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-159) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:161 (littlefs: lfs_ctz)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)


<a id="method-capi_888448bad9b79919"></a>
## `lfs_dir_close`

Close a directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |

**LMX result type:** `int`.

```c
int lfs_dir_close ( lfs_t * lfs , lfs_dir_t * dir )
```

**Native result:** `int`.

**Call shape [`lfs_dir_close`](../fs.lm2#L2843):**

```lm2
fs\littlefs\lfs_dir_close(input_lfs input_dir)
```

<details>
<summary>Details from the library documentation</summary>

Releases any allocated resources.
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6365)

Source: [lfs.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-676) · [LMX adapter: fs.lm2:2835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835) · [lfs.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-680) · [LMX adapter: fs.lm2:2835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:680 (littlefs: lfs_dir_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-680) · [LMX adapter: fs.lm2:2835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)


<a id="method-capi_d228af52ecc9100b"></a>
## `lfs_dir_open`

Open a directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int lfs_dir_open ( lfs_t * lfs , lfs_dir_t * dir , const char * path )
```

**Native result:** `int`.

**Call shape [`lfs_dir_open`](../fs.lm2#L2877):**

```lm2
fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
```

<details>
<summary>Details from the library documentation</summary>

Once open a directory can be used with read to iterate over files.
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6350)

Source: [lfs.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-670) · [LMX adapter: fs.lm2:2867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2867) · [lfs.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-674) · [LMX adapter: fs.lm2:2867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2867)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:674 (littlefs: lfs_dir_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-674) · [LMX adapter: fs.lm2:2867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2867)


<a id="method-capi_45e9f601871c8e69"></a>
## `lfs_dir_read`

Read an entry in the directory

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

**Native result:** `int`.

**Call shape [`lfs_dir_read`](../fs.lm2#L2907):**

```lm2
fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
```

<details>
<summary>Details from the library documentation</summary>

Fills out the info structure, based on the specified file or directory.
Returns a positive value on success, 0 at the end of directory,
or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6379)

Source: [lfs.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-682) · [LMX adapter: fs.lm2:2897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2897) · [lfs.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-687) · [LMX adapter: fs.lm2:2897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2897) · [lfs.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-682) · [LMX adapter: fs.lm2:2897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2897)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:687 (littlefs: lfs_dir_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-687) · [LMX adapter: fs.lm2:2897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2897)


<a id="method-capi_6ee038a45fe40691"></a>
## `lfs_dir_rewind`

Change the position of the directory to the beginning of the directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |

**LMX result type:** `int`.

```c
int lfs_dir_rewind ( lfs_t * lfs , lfs_dir_t * dir )
```

**Native result:** `int`.

**Call shape [`lfs_dir_rewind`](../fs.lm2#L2850):**

```lm2
fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
```

<details>
<summary>Details from the library documentation</summary>

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6423)

Source: [lfs.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-705) · [LMX adapter: fs.lm2:2835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835) · [lfs.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-708) · [LMX adapter: fs.lm2:2835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:708 (littlefs: lfs_dir_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-708) · [LMX adapter: fs.lm2:2835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)


<a id="method-capi_83d833cf91e17ead"></a>
## `lfs_dir_seek`

Change the position of the directory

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

**Native result:** `int`.

**Call shape [`lfs_dir_seek`](../fs.lm2#L2892):**

```lm2
fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
```

<details>
<summary>Details from the library documentation</summary>

The new off must be a value previous returned from tell and specifies
an absolute offset in the directory seek.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6394)

Source: [lfs.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-689) · [LMX adapter: fs.lm2:2882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2882) · [lfs.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-695) · [LMX adapter: fs.lm2:2882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2882) · [lfs.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-689) · [LMX adapter: fs.lm2:2882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2882)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:695 (littlefs: lfs_dir_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-695) · [LMX adapter: fs.lm2:2882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2882)


<a id="method-capi_da313469df66e007"></a>
## `lfs_dir_tell`

Return the position of the directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `dir` | `@lfs_dir_t` | LittleFS directory iterator. † |

**LMX result type:** `lfs_soff_t`.

```c
lfs_soff_t lfs_dir_tell ( lfs_t * lfs , lfs_dir_t * dir )
```

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_dir_tell`](../fs.lm2#L2862):**

```lm2
fs\littlefs\lfs_dir_tell(input_lfs input_dir)
```

<details>
<summary>Details from the library documentation</summary>

The returned offset is only meant to be consumed by seek and may not make
sense, but does indicate the current position in the directory iteration.

Returns the position of the directory, or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6409)

Source: [lfs.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-697) · [LMX adapter: fs.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2854) · [lfs.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-703) · [LMX adapter: fs.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2854)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:703 (littlefs: lfs_dir_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-703) · [LMX adapter: fs.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2854)


<a id="method-capi_fac298f7bfa02e40"></a>
## `lfs_file_close`

Close a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `int`.

```c
int lfs_file_close ( lfs_t * lfs , lfs_file_t * file )
```

**Native result:** `int`.

**Call shape [`lfs_file_close`](../fs.lm2#L2920):**

```lm2
fs\littlefs\lfs_file_close(input_lfs input_file)
```

<details>
<summary>Details from the library documentation</summary>

Any pending writes are written out to storage as though
sync had been called and releases any allocated resources.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6187)

Source: [lfs.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-596) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912) · [lfs.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-602) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:602 (littlefs: lfs_file_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-602) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)


<a id="method-capi_690940a9fd865800"></a>
## `lfs_file_open`

Open a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `int` | File-open mode flags selecting read/write access and creation, truncation or append behaviour. † |

**LMX result type:** `int`.

```c
int lfs_file_open ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags )
```

**Native result:** `int`.

**Call shape [`lfs_file_open`](../fs.lm2#L2970):**

```lm2
fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
```

<details>
<summary>Details from the library documentation</summary>

The mode that the file is opened in is determined by the flags, which
are values from the enum lfs_open_flags that are bitwise-ored together.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6150)

Source: [lfs.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-569) · [LMX adapter: fs.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2958) · [lfs.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-575) · [LMX adapter: fs.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2958) · [lfs.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-569) · [LMX adapter: fs.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2958)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:575 (littlefs: lfs_file_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-575) · [LMX adapter: fs.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2958)


<a id="method-capi_6e8b268b535e49a0"></a>
## `lfs_file_opencfg`

Open a file with extra configuration

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `flags` | `int` | File-open mode flags selecting read/write access and creation, truncation or append behaviour. † |
| `config` | `const: @struct_lfs_file_config` | Per-file configuration containing its cache buffer and custom attributes. † |

**LMX result type:** `int`.

```c
int lfs_file_opencfg ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags , const struct lfs_file_config * config )
```

**Native result:** `int`.

**Call shape [`lfs_file_opencfg`](../fs.lm2#L2990):**

```lm2
fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
```

<details>
<summary>Details from the library documentation</summary>

The mode that the file is opened in is determined by the flags, which
are values from the enum lfs_open_flags that are bitwise-ored together.

The config struct provides additional config options per file as described
above. The config struct must remain allocated while the file is open, and
the config struct must be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6167)

Source: [lfs.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-582) · [LMX adapter: fs.lm2:2975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2975) · [lfs.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-592) · [LMX adapter: fs.lm2:2975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2975) · [lfs.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-582) · [LMX adapter: fs.lm2:2975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2975)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:592 (littlefs: lfs_file_opencfg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-592) · [LMX adapter: fs.lm2:2975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2975)


<a id="method-capi_10fd33f8982a93bb"></a>
## `lfs_file_read`

Read data from file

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

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_file_read`](../fs.lm2#L3056):**

```lm2
fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
```

<details>
<summary>Details from the library documentation</summary>

Takes a buffer and size indicating where to store the read data.
Returns the number of bytes read, or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6219)

Source: [lfs.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-610) · [LMX adapter: fs.lm2:3044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3044) · [lfs.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-614) · [LMX adapter: fs.lm2:3044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3044) · [lfs.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-610) · [LMX adapter: fs.lm2:3044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3044)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:614 (littlefs: lfs_file_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-614) · [LMX adapter: fs.lm2:3044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3044)


<a id="method-capi_1ce652a11d5ec996"></a>
## `lfs_file_rewind`

Change the position of the file to the beginning of the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `int`.

```c
int lfs_file_rewind ( lfs_t * lfs , lfs_file_t * file )
```

**Native result:** `int`.

**Call shape [`lfs_file_rewind`](../fs.lm2#L2927):**

```lm2
fs\littlefs\lfs_file_rewind(input_lfs input_file)
```

<details>
<summary>Details from the library documentation</summary>

Equivalent to lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6305)

Source: [lfs.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-648) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912) · [lfs.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-652) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:652 (littlefs: lfs_file_rewind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-652) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)


<a id="method-capi_fd0262a1d612a677"></a>
## `lfs_file_seek`

Change the position of the file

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

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_file_seek`](../fs.lm2#L3039):**

```lm2
fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
```

<details>
<summary>Details from the library documentation</summary>

The change in position is determined by the offset and whence flag.
Returns the new position of the file, or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6255)

Source: [lfs.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-628) · [LMX adapter: fs.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3027) · [lfs.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-632) · [LMX adapter: fs.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3027) · [lfs.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-628) · [LMX adapter: fs.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3027)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:632 (littlefs: lfs_file_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-632) · [LMX adapter: fs.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3027)


<a id="method-capi_184f71b945ba3346"></a>
## `lfs_file_size`

Return the size of the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_size ( lfs_t * lfs , lfs_file_t * file )
```

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_file_size`](../fs.lm2#L2946):**

```lm2
fs\littlefs\lfs_file_size(input_lfs input_file)
```

<details>
<summary>Details from the library documentation</summary>

Similar to lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
Returns the size of the file, or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6319)

Source: [lfs.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-654) · [LMX adapter: fs.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938) · [lfs.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-658) · [LMX adapter: fs.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:658 (littlefs: lfs_file_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-658) · [LMX adapter: fs.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)


<a id="method-capi_fbd86351756b9f08"></a>
## `lfs_file_sync`

Synchronize a file on storage

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `int`.

```c
int lfs_file_sync ( lfs_t * lfs , lfs_file_t * file )
```

**Native result:** `int`.

**Call shape [`lfs_file_sync`](../fs.lm2#L2934):**

```lm2
fs\littlefs\lfs_file_sync(input_lfs input_file)
```

<details>
<summary>Details from the library documentation</summary>

Any pending writes are written out to storage.
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6203)

Source: [lfs.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-604) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912) · [lfs.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-608) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:608 (littlefs: lfs_file_sync)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-608) · [LMX adapter: fs.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)


<a id="method-capi_695b3e309f358952"></a>
## `lfs_file_tell`

Return the position of the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |

**LMX result type:** `lfs_soff_t`.

```c
lfs_soff_t lfs_file_tell ( lfs_t * lfs , lfs_file_t * file )
```

**Native result:** `lfs_soff_t`.

**Call shape [`lfs_file_tell`](../fs.lm2#L2953):**

```lm2
fs\littlefs\lfs_file_tell(input_lfs input_file)
```

<details>
<summary>Details from the library documentation</summary>

Equivalent to lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
Returns the position of the file, or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6290)

Source: [lfs.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-642) · [LMX adapter: fs.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938) · [lfs.h:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-646) · [LMX adapter: fs.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:646 (littlefs: lfs_file_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-646) · [LMX adapter: fs.lm2:2938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)


<a id="method-capi_aaa6f67f738228e6"></a>
## `lfs_file_truncate`

Truncates the size of the file to the specified size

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

**Native result:** `int`.

**Call shape [`lfs_file_truncate`](../fs.lm2#L3022):**

```lm2
fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
```

<details>
<summary>Details from the library documentation</summary>

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6273)

Source: [lfs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-636) · [LMX adapter: fs.lm2:3012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3012) · [lfs.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-639) · [LMX adapter: fs.lm2:3012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3012) · [lfs.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-636) · [LMX adapter: fs.lm2:3012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3012)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:639 (littlefs: lfs_file_truncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-639) · [LMX adapter: fs.lm2:3012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3012)


<a id="method-capi_9de086690de004a7"></a>
## `lfs_file_write`

Write data to file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `file` | `@lfs_file_t` | LittleFS file handle and its current position. † |
| `buffer` | `const: @` | Source bytes to write or include in the checksum. † |
| `size` | `lfs_size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_file_write ( lfs_t * lfs , lfs_file_t * file , const void * buffer , lfs_size_t size )
```

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_file_write`](../fs.lm2#L3007):**

```lm2
fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
```

<details>
<summary>Details from the library documentation</summary>

Takes a buffer and size indicating the data to write. The file will not
actually be updated on the storage until either sync or close is called.

Returns the number of bytes written, or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6237)

Source: [lfs.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-618) · [LMX adapter: fs.lm2:2995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2995) · [lfs.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-624) · [LMX adapter: fs.lm2:2995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2995) · [lfs.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-618) · [LMX adapter: fs.lm2:2995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2995)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:624 (littlefs: lfs_file_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-624) · [LMX adapter: fs.lm2:2995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2995)

<a id="scenario-more_data_littlefs_remount"></a>
**Keep a littlefs file across remounting**

Create littlefs on a flash-memory model backed by a byte array. Read, program and erase callbacks check bounds; programming changes bits only from one to zero.

```lm3
include: "../bindings/fs.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_littlefs.lm2"

LittlefsRemount:
    return: int
    run:
        fs\littlefs\lfs_t: filesystem
        fs\littlefs\lfs_file_t: file
        [7]char: output
        Standard\memset(@output[0], 0, 7)
        LittlefsNative\resetMemoryDevice()
        Standard\assert(fs\lfs_format(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
        Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
        Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_CREAT() | LittlefsNative\LFS_O_WRONLY()) = 0)
        Standard\assert(fs\lfs_file_write(@filesystem, @file, "abc123", 6) = 6)
        Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
        Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
        Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_RDONLY()) = 0)
        Standard\assert(fs\lfs_file_read(@filesystem, @file, @output[0], 6) = 6 && Standard\strcmp(@output[0], "abc123") = 0)
        Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
        Standard\puts("littlefs after remount: abc123")
        return: 0
```

After writing abc123, unmount and remount the filesystem. Reading recovers the same six bytes, confirming persistence in the device model.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d121f19bace7d4eb"></a>
## `lfs_format`

Format a block device with the littlefs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `config` | `const: @struct_lfs_config` | Filesystem/block-device configuration with read/program/erase/sync callbacks, geometry and cache settings. † |

**LMX result type:** `int`.

```c
int lfs_format ( lfs_t * lfs , const struct lfs_config * config )
```

**Native result:** `int`.

**Call shape [`lfs_format`](../fs.lm2#L2822):**

```lm2
fs\littlefs\lfs_format(input_lfs input_config)
```

<details>
<summary>Details from the library documentation</summary>

Requires a littlefs object and config struct. This clobbers the littlefs
object, and does not leave the filesystem mounted. The config struct must
be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

Public API

</details>

**C implementation:** [lfs.c:5980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-5980)

Source: [lfs.c:5978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-5978) · [lfs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-477) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813) · [lfs.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-484) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813) · [lfs.c:5978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-5978) · [lfs.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-477) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:484 (littlefs: lfs_format)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-484) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)


<a id="method-capi_9cca701c6004bf99"></a>
## `lfs_free`

Deallocate memory, only used if buffers are not provided to littlefs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Allocated memory block to release. † |

```c
static inline void lfs_free ( void * p )
```

**Native result:** `void`.

**Call shape [`lfs_free`](../fs.lm2#L3094):**

```lm2
fs\littlefs\lfs_free(input_p)
```

**Implementation in header:** [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257) · [LMX adapter: fs.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089)

Source: [lfs_util.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-256) · [LMX adapter: fs.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089) · [lfs_util.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257) · [LMX adapter: fs.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089) · [lfs_util.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-256) · [LMX adapter: fs.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:257 (littlefs: lfs_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257) · [LMX adapter: fs.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089)


<a id="method-capi_bd152e8b78fa2fcd"></a>
## `lfs_frombe32`

Convert between 32-bit big-endian and native order

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | 32-bit value converted between host order and the specified little/big-endian representation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_frombe32 ( uint32_t a )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_frombe32`](../fs.lm2#L3203):**

```lm2
fs\littlefs\lfs_frombe32(input_a)
```

**Implementation in header:** [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

Source: [lfs_util.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-209) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-209) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:210 (littlefs: lfs_frombe32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)


<a id="method-capi_58291d026c5bef02"></a>
## `lfs_fromle32`

Convert between 32-bit little-endian and native order

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | 32-bit value converted between host order and the specified little/big-endian representation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_fromle32 ( uint32_t a )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_fromle32`](../fs.lm2#L3209):**

```lm2
fs\littlefs\lfs_fromle32(input_a)
```

**Implementation in header:** [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

Source: [lfs_util.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-186) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-186) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:187 (littlefs: lfs_fromle32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)


<a id="method-capi_44fe64437205c7fa"></a>
## `lfs_fs_gc`

Attempt any janitorial work

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `int`.

```c
int lfs_fs_gc ( lfs_t * lfs )
```

**Native result:** `int`.

**Call shape [`lfs_fs_gc`](../fs.lm2#L3105):**

```lm2
fs\littlefs\lfs_fs_gc(input_lfs)
```

<details>
<summary>Details from the library documentation</summary>

This currently:
1. Calls mkconsistent if not already consistent
2. Compacts metadata > compact_thresh
3. Populates the block allocator

Though additional janitorial work may be added in the future.

Calling this function is not required, but may allow the offloading of
expensive janitorial work to a less time-critical code path.

Returns a negative error code on failure. Accomplishing nothing is not
an error.

</details>

**C implementation:** [lfs.c:6497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6497)

Source: [lfs.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-749) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099) · [lfs.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-763) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:763 (littlefs: lfs_fs_gc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-763) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)


<a id="method-capi_a00f8b023b4041c8"></a>
## `lfs_fs_grow`

Grows the filesystem to a new size, updating the superblock with the new block count.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `block_count` | `lfs_size_t` | New total number of filesystem blocks exposed by the underlying device. † |

**LMX result type:** `int`.

```c
int lfs_fs_grow ( lfs_t * lfs , lfs_size_t block_count )
```

**Native result:** `int`.

**Call shape [`lfs_fs_grow`](../fs.lm2#L2795):**

```lm2
fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
```

<details>
<summary>Details from the library documentation</summary>

If LFS_SHRINKNONRELOCATING is defined, this function will also accept
block_counts smaller than the current configuration, after checking
that none of the blocks that are being removed are in use.
Note that littlefs's pseudorandom block allocation means that
this is very unlikely to work in the general case.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6513)

Source: [lfs.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-767) · [LMX adapter: fs.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2787) · [lfs.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-777) · [LMX adapter: fs.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2787) · [lfs.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-767) · [LMX adapter: fs.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2787)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:777 (littlefs: lfs_fs_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-777) · [LMX adapter: fs.lm2:2787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2787)


<a id="method-capi_a1e4e1d35ef5a281"></a>
## `lfs_fs_mkconsistent`

Attempt to make the filesystem consistent and ready for writing

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `int`.

```c
int lfs_fs_mkconsistent ( lfs_t * lfs )
```

**Native result:** `int`.

**Call shape [`lfs_fs_mkconsistent`](../fs.lm2#L3111):**

```lm2
fs\littlefs\lfs_fs_mkconsistent(input_lfs)
```

<details>
<summary>Details from the library documentation</summary>

Calling this function is not required, consistency will be implicitly
enforced on the first operation that writes to the filesystem, but this
function allows the work to be performed earlier and without other
filesystem changes.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6481)

Source: [lfs.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-737) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099) · [lfs.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-745) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:745 (littlefs: lfs_fs_mkconsistent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-745) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)


<a id="method-capi_2b2c64b0a60be730"></a>
## `lfs_fs_size`

Finds the current size of the filesystem

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_fs_size ( lfs_t * lfs )
```

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_fs_size`](../fs.lm2#L3127):**

```lm2
fs\littlefs\lfs_fs_size(input_lfs)
```

<a id="worked-capi_2b2c64b0a60be730"></a>
**LMX example · `lfs_fs_size`**

Collect the inputs of `lfs_fs_size` in one method description.

```lm2
ReadLfsFsSize:
    @fs\littlefs\lfs_t: lfs
    return: fs\littlefs\lfs_ssize_t
    run:
        return: fs\littlefs\lfs_fs_size(lfs)
```

Calling `run` yields a `lfs_ssize_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Note: Result is best effort. If files share COW structures, the returned
size may be larger than the filesystem actually is.

Returns the number of allocated blocks, or a negative error code on failure.

</details>

**C implementation:** [lfs.c:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6451)

Source: [lfs.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-719) · [LMX adapter: fs.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3121) · [lfs.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-725) · [LMX adapter: fs.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:725 (littlefs: lfs_fs_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-725) · [LMX adapter: fs.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3121)


<a id="method-capi_d3841decb195e8a7"></a>
## `lfs_fs_stat`

Filesystem-level filesystem operations

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `fsinfo` | `@struct_lfs_fsinfo` | Receives filesystem format/version and block geometry information. † |

**LMX result type:** `int`.

```c
int lfs_fs_stat ( lfs_t * lfs , struct lfs_fsinfo * fsinfo )
```

**Native result:** `int`.

**Call shape [`lfs_fs_stat`](../fs.lm2#L3069):**

```lm2
fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
```

<details>
<summary>Details from the library documentation</summary>

Find on-disk info about the filesystem

Fills out the fsinfo structure based on the filesystem found on-disk.
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6437)

Source: [lfs.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-711) · [LMX adapter: fs.lm2:3061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3061) · [lfs.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-717) · [LMX adapter: fs.lm2:3061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3061) · [lfs.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-711) · [LMX adapter: fs.lm2:3061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3061)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:717 (littlefs: lfs_fs_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-717) · [LMX adapter: fs.lm2:3061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3061)


<a id="method-capi_d281d61542ee7c6e"></a>
## `lfs_fs_traverse`

Traverse through all blocks in use by the filesystem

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

**Native result:** `int`.

**Call shape [`lfs_fs_traverse`](../fs.lm2#L2782):**

```lm2
fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
```

<details>
<summary>Details from the library documentation</summary>

The provided callback will be called with each block address that is
currently in use by the filesystem. This can be used to determine which
blocks are in use or how much of the storage is available.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6465)

Source: [lfs.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-727) · [LMX adapter: fs.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2772) · [lfs.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-734) · [LMX adapter: fs.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2772) · [lfs.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-727) · [LMX adapter: fs.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2772)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:734 (littlefs: lfs_fs_traverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-734) · [LMX adapter: fs.lm2:2772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2772)


<a id="method-capi_980354c31342d150"></a>
## `lfs_getattr`

Get a custom attribute

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `uint8_t` | Application-defined attribute type identifier attached to the file/directory. † |
| `buffer` | `@` | Destination for bytes read from the file or its attribute. † |
| `size` | `lfs_size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `lfs_ssize_t`.

```c
lfs_ssize_t lfs_getattr ( lfs_t * lfs , const char * path , uint8_t type , void * buffer , lfs_size_t size )
```

**Native result:** `lfs_ssize_t`.

**Call shape [`lfs_getattr`](../fs.lm2#L2767):**

```lm2
fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
```

<details>
<summary>Details from the library documentation</summary>

Custom attributes are uniquely identified by an 8-bit type and limited
to LFS_ATTR_MAX bytes. When read, if the stored attribute is smaller than
the buffer, it will be padded with zeros. If the stored attribute is larger,
then it will be silently truncated. If no attribute is found, the error
LFS_ERR_NOATTR is returned and the buffer is filled with zeros.

Returns the size of the attribute, or a negative error code on failure.
Note, the returned size is the size of the attribute on disk, irrespective
of the size of the buffer. This can be used to dynamically allocate a buffer
or check for existence.

</details>

**C implementation:** [lfs.c:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6099)

Source: [lfs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-529) · [LMX adapter: fs.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2753) · [lfs.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-541) · [LMX adapter: fs.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2753) · [lfs.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-529) · [LMX adapter: fs.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2753)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:541 (littlefs: lfs_getattr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-541) · [LMX adapter: fs.lm2:2753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2753)


<a id="method-capi_e625f27624dd60c8"></a>
## `lfs_malloc`

Allocate memory, only used if buffers are not provided to littlefs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Requested allocation size in bytes. † |

**LMX result type:** `@`.

```c
static inline void * lfs_malloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`lfs_malloc`](../fs.lm2#L3138):**

```lm2
fs\littlefs\lfs_malloc(input_size)
```

<details>
<summary>Details from the library documentation</summary>

littlefs current has no alignment requirements, as it only allocates
byte-level buffers.

</details>

**Implementation in header:** [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245) · [LMX adapter: fs.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132)

Source: [lfs_util.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-241) · [LMX adapter: fs.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132) · [lfs_util.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245) · [LMX adapter: fs.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132) · [lfs_util.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-241) · [LMX adapter: fs.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:245 (littlefs: lfs_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245) · [LMX adapter: fs.lm2:3132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132)


<a id="method-capi_685b4aac2078dfa0"></a>
## `lfs_max`

Builtin functions, these may be replaced by more efficient toolchain-specific implementations. LFS_NO_INTRINSICS falls back to a more expensive basic C implementation for debugging purposes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | One of the two integer values being compared. † |
| `b` | `uint32_t` | One of the two integer values being compared. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_max ( uint32_t a , uint32_t b )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_max`](../fs.lm2#L3260):**

```lm2
fs\littlefs\lfs_max(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

Min/max functions for unsigned 32-bit numbers

</details>

**Implementation in header:** [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

Source: [lfs_util.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-121) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252) · [lfs_util.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252) · [lfs_util.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-121) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:126 (littlefs: lfs_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)


<a id="method-capi_be348c9b5fab59dc"></a>
## `lfs_migrate`

Attempts to migrate a previous version of littlefs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `cfg` | `const: @struct_lfs_config` | Filesystem/block-device configuration with read/program/erase/sync callbacks, geometry and cache settings. † |

**LMX result type:** `int`.

```c
int lfs_migrate ( lfs_t * lfs , const struct lfs_config * cfg )
```

**Native result:** `int`.

**Call shape [`lfs_migrate`](../fs.lm2#L2809):**

```lm2
fs\littlefs\lfs_migrate(input_lfs input_cfg)
```

<details>
<summary>Details from the library documentation</summary>

Behaves similarly to the lfs_format function. Attempts to mount
the previous version of littlefs and update the filesystem so it can be
mounted with the current version of littlefs.

Requires a littlefs object and config struct. This clobbers the littlefs
object, and does not leave the filesystem mounted. The config struct must
be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6529)

Source: [lfs.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-782) · [LMX adapter: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2800) · [lfs.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-793) · [LMX adapter: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2800) · [lfs.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-782) · [LMX adapter: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2800)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:793 (littlefs: lfs_migrate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-793) · [LMX adapter: fs.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2800)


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

**Call shape [`lfs_min`](../fs.lm2#L3266):**

```lm2
fs\littlefs\lfs_min(input_a input_b)
```

**Implementation in header:** [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

Source: [lfs_util.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:130 (littlefs: lfs_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130) · [LMX adapter: fs.lm2:3252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)


<a id="method-capi_6236ae4923d8b151"></a>
## `lfs_mkdir`

Create a directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int lfs_mkdir ( lfs_t * lfs , const char * path )
```

**Native result:** `int`.

**Call shape [`lfs_mkdir`](../fs.lm2#L2678):**

```lm2
fs\littlefs\lfs_mkdir(input_lfs input_path)
```

<details>
<summary>Details from the library documentation</summary>

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6335)

Source: [lfs.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-664) · [LMX adapter: fs.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670) · [lfs.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-667) · [LMX adapter: fs.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:667 (littlefs: lfs_mkdir)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-667) · [LMX adapter: fs.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)


<a id="method-capi_aced235de146b953"></a>
## `lfs_mount`

Mounts a littlefs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `config` | `const: @struct_lfs_config` | Filesystem/block-device configuration with read/program/erase/sync callbacks, geometry and cache settings. † |

**LMX result type:** `int`.

```c
int lfs_mount ( lfs_t * lfs , const struct lfs_config * config )
```

**Native result:** `int`.

**Call shape [`lfs_mount`](../fs.lm2#L2830):**

```lm2
fs\littlefs\lfs_mount(input_lfs input_config)
```

<details>
<summary>Details from the library documentation</summary>

Requires a littlefs object and config struct. Multiple filesystems
may be mounted simultaneously with multiple littlefs objects. Both
lfs and config must be allocated while mounted. The config struct must
be zeroed for defaults and backwards compatibility.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6010)

Source: [lfs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-487) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813) · [lfs.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-495) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813) · [lfs.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-487) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:495 (littlefs: lfs_mount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-495) · [LMX adapter: fs.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)


<a id="method-capi_3476f2a76bf94a23"></a>
## `lfs_npw2`

Find the smallest power of 2 greater than or equal to a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_npw2 ( uint32_t a )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_npw2`](../fs.lm2#L3215):**

```lm2
fs\littlefs\lfs_npw2(input_a)
```

**Implementation in header:** [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

Source: [lfs_util.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-143) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-143) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:144 (littlefs: lfs_npw2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)


<a id="method-capi_809c15c037b7bbfc"></a>
## `lfs_popc`

Count the number of binary ones in a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | Integer whose alignment, power-of-two bound or bit properties are computed by this operation. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t lfs_popc ( uint32_t a )
```

**Native result:** `uint32_t`.

**Call shape [`lfs_popc`](../fs.lm2#L3221):**

```lm2
fs\littlefs\lfs_popc(input_a)
```

**Implementation in header:** [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

Source: [lfs_util.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-169) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-169) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:170 (littlefs: lfs_popc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)


<a id="method-capi_7e16810b5cc7fb9c"></a>
## `lfs_remove`

Removes a file or directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
int lfs_remove ( lfs_t * lfs , const char * path )
```

**Native result:** `int`.

**Call shape [`lfs_remove`](../fs.lm2#L2685):**

```lm2
fs\littlefs\lfs_remove(input_lfs input_path)
```

<details>
<summary>Details from the library documentation</summary>

If removing a directory, the directory must be empty.
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6054)

Source: [lfs.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-506) · [LMX adapter: fs.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670) · [lfs.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-510) · [LMX adapter: fs.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:510 (littlefs: lfs_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-510) · [LMX adapter: fs.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)


<a id="method-capi_605604dc0f4d5f20"></a>
## `lfs_removeattr`

Removes a custom attribute

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `uint8_t` | Application-defined attribute type identifier attached to the file/directory. † |

**LMX result type:** `int`.

```c
int lfs_removeattr ( lfs_t * lfs , const char * path , uint8_t type )
```

**Native result:** `int`.

**Call shape [`lfs_removeattr`](../fs.lm2#L2729):**

```lm2
fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
```

<details>
<summary>Details from the library documentation</summary>

If an attribute is not found, nothing happens.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6134)

Source: [lfs.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-557) · [LMX adapter: fs.lm2:2719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2719) · [lfs.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-562) · [LMX adapter: fs.lm2:2719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2719) · [lfs.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-557) · [LMX adapter: fs.lm2:2719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2719)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:562 (littlefs: lfs_removeattr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-562) · [LMX adapter: fs.lm2:2719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2719)


<a id="method-capi_165f07a9105c62e7"></a>
## `lfs_rename`

Rename or move a file or directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `oldpath` | `const: @char` | Existing filesystem path to rename. † |
| `newpath` | `const: @char` | Destination filesystem path after the rename. † |

**LMX result type:** `int`.

```c
int lfs_rename ( lfs_t * lfs , const char * oldpath , const char * newpath )
```

**Native result:** `int`.

**Call shape [`lfs_rename`](../fs.lm2#L2699):**

```lm2
fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
```

<details>
<summary>Details from the library documentation</summary>

If the destination exists, it must match the source in type.
If the destination is a directory, the directory must be empty.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6070)

Source: [lfs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-514) · [LMX adapter: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2690) · [lfs.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-520) · [LMX adapter: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2690) · [lfs.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-514) · [LMX adapter: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2690)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:520 (littlefs: lfs_rename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-520) · [LMX adapter: fs.lm2:2690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2690)


<a id="method-capi_6e6913024e7ed885"></a>
## `lfs_scmp`

Find the sequence comparison of a and b, this is the distance between a and b ignoring overflow

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `uint32_t` | One of the two integer values being compared. † |
| `b` | `uint32_t` | One of the two integer values being compared. † |

**LMX result type:** `int`.

```c
static inline int lfs_scmp ( uint32_t a , uint32_t b )
```

**Native result:** `int`.

**Call shape [`lfs_scmp`](../fs.lm2#L3277):**

```lm2
fs\littlefs\lfs_scmp(input_a input_b)
```

**Implementation in header:** [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182) · [LMX adapter: fs.lm2:3270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270)

Source: [lfs_util.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-180) · [LMX adapter: fs.lm2:3270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270) · [lfs_util.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182) · [LMX adapter: fs.lm2:3270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270) · [lfs_util.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-180) · [LMX adapter: fs.lm2:3270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:182 (littlefs: lfs_scmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182) · [LMX adapter: fs.lm2:3270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270)


<a id="method-capi_9c2b2494b2cf7a90"></a>
## `lfs_setattr`

Set custom attributes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `uint8_t` | Application-defined attribute type identifier attached to the file/directory. † |
| `buffer` | `const: @` | Source bytes to write or include in the checksum. † |
| `size` | `lfs_size_t` | Number of bytes to transfer, or destination capacity for a read. † |

**LMX result type:** `int`.

```c
int lfs_setattr ( lfs_t * lfs , const char * path , uint8_t type , const void * buffer , lfs_size_t size )
```

**Native result:** `int`.

**Call shape [`lfs_setattr`](../fs.lm2#L2748):**

```lm2
fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
```

<details>
<summary>Details from the library documentation</summary>

Custom attributes are uniquely identified by an 8-bit type and limited
to LFS_ATTR_MAX bytes. If an attribute is not found, it will be
implicitly created.

Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6116)

Source: [lfs.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-545) · [LMX adapter: fs.lm2:2734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2734) · [lfs.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-552) · [LMX adapter: fs.lm2:2734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2734) · [lfs.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-545) · [LMX adapter: fs.lm2:2734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2734)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:552 (littlefs: lfs_setattr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-552) · [LMX adapter: fs.lm2:2734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2734)


<a id="method-capi_627816752992aa9c"></a>
## `lfs_stat`

Find info about a file or directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `info` | `@struct_lfs_info` | Receives file or directory-entry metadata: name, kind and file size. † |

**LMX result type:** `int`.

```c
int lfs_stat ( lfs_t * lfs , const char * path , struct lfs_info * info )
```

**Native result:** `int`.

**Call shape [`lfs_stat`](../fs.lm2#L2714):**

```lm2
fs\littlefs\lfs_stat(input_lfs input_path input_info)
```

<details>
<summary>Details from the library documentation</summary>

Fills out the info structure, based on the specified file or directory.
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6085)

Source: [lfs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-523) · [LMX adapter: fs.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2704) · [lfs.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-527) · [LMX adapter: fs.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2704) · [lfs.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-523) · [LMX adapter: fs.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2704)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:527 (littlefs: lfs_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-527) · [LMX adapter: fs.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2704)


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

**Call shape [`lfs_tobe32`](../fs.lm2#L3226):**

```lm2
fs\littlefs\lfs_tobe32(input_a)
```

**Implementation in header:** [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

Source: [lfs_util.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:228 (littlefs: lfs_tobe32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)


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

**Call shape [`lfs_tole32`](../fs.lm2#L3231):**

```lm2
fs\littlefs\lfs_tole32(input_a)
```

**Implementation in header:** [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

Source: [lfs_util.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:205 (littlefs: lfs_tole32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205) · [LMX adapter: fs.lm2:3191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)


<a id="method-capi_d2935483c91c5e03"></a>
## `lfs_unmount`

Unmounts a littlefs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lfs` | `@lfs_t` | LittleFS filesystem instance and its mounted filesystem state. † |

**LMX result type:** `int`.

```c
int lfs_unmount ( lfs_t * lfs )
```

**Native result:** `int`.

**Call shape [`lfs_unmount`](../fs.lm2#L3117):**

```lm2
fs\littlefs\lfs_unmount(input_lfs)
```

<details>
<summary>Details from the library documentation</summary>

Does nothing besides releasing any allocated resources.
Returns a negative error code on failure.

</details>

**C implementation:** [lfs.c:6039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6039)

Source: [lfs.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-497) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099) · [lfs.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-501) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:501 (littlefs: lfs_unmount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-501) · [LMX adapter: fs.lm2:3099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)
