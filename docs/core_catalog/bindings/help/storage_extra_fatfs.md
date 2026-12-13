# storage_extra:fatfs — method reference

Pinned source version: `R0.16 + official patch 1 + patch 2 (2026-07-10) + official compact Unicode source`. License: LicenseRef-FatFs-ChaN.

<a id="example"></a>
## LMX example · `f_read`

A FatFs file contains the three bytes `LMX`. Request four bytes from the start and provide a four-byte buffer and a count field.

```lm2
ReadShortFile:
    @fs\fatfs\FIL: file
    @: buffer
    @fs\fatfs\UINT: bytesRead
    return: fs\fatfs\FRESULT
    run:
        fs\fatfs\UINT: capacity := 4
        return: fs\fatfs\f_read(file buffer capacity bytesRead)
```

Status `FR_OK` (0) means success. The count is 3 because the read reached end of file. Process only those three bytes.

[`f_read`](#method-capi_59fbb6e1ff4223b9)

## Practical examples

- [Store a FAT file on a memory-backed disk](#scenario-more_data_fatfs_memory_disk)

## Function examples

[`f_close`](#worked-capi_40d9de916f340e83)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_294fd1e9db8023cd"></a>
## `disk_initialize`

Prototypes for disk control functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Physical drive nmuber to identify the drive |

**LMX result type:** `DSTATUS`.

```c
DSTATUS disk_initialize ( BYTE pdrv )
```

**Native result:** `DSTATUS`.

**Call form `disk_initialize`:** application/port-owned hook requires an explicit owner implementation

**C implementation:** [diskio.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-65)

Source: [diskio.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-26) · [LMX description: storage_extra_fatfs.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-46) · [diskio.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-29) · [LMX description: storage_extra_fatfs.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-46) · [diskio.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-66)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f3e0a702e5211500"></a>
## `disk_ioctl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Physical drive nmuber (0..) |
| `cmd` | `BYTE` | Control code |
| `buff` | `@` | Buffer to send/receive control data |

**LMX result type:** `DRESULT`.

```c
DRESULT disk_ioctl ( BYTE pdrv , BYTE cmd , void * buff )
```

**Native result:** `DRESULT`.

**Call form `disk_ioctl`:** application/port-owned hook requires an explicit owner implementation

**C implementation:** [diskio.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-202)

Source: [diskio.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-33) · [LMX description: storage_extra_fatfs.lmx:47](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-47) · [diskio.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-205) · [diskio.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-204) · [diskio.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-203)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_53c49a3680375bd3"></a>
## `disk_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Physical drive nmuber to identify the drive |
| `buff` | `@BYTE` | Data buffer to store read data |
| `sector` | `LBA_t` | Start sector in LBA |
| `count` | `UINT` | Number of sectors to read |

**LMX result type:** `DRESULT`.

```c
DRESULT disk_read ( BYTE pdrv , BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Call form `disk_read`:** application/port-owned hook requires an explicit owner implementation

**C implementation:** [diskio.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-103)

Source: [diskio.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-31) · [LMX description: storage_extra_fatfs.lmx:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-48) · [diskio.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-105) · [diskio.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-107) · [diskio.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-104) · [diskio.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-106)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0445fa7edc9e5266"></a>
## `disk_status`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Physical drive nmuber to identify the drive |

**LMX result type:** `DSTATUS`.

```c
DSTATUS disk_status ( BYTE pdrv )
```

**Native result:** `DSTATUS`.

**Call form `disk_status`:** application/port-owned hook requires an explicit owner implementation

**C implementation:** [diskio.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-27)

Source: [diskio.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-30) · [LMX description: storage_extra_fatfs.lmx:49](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-49) · [diskio.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-28)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_7de8397035465e24"></a>
## `disk_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Physical drive nmuber to identify the drive |
| `buff` | `const: @BYTE` | Data to be written |
| `sector` | `LBA_t` | Start sector in LBA |
| `count` | `UINT` | Number of sectors to write |

**LMX result type:** `DRESULT`.

```c
DRESULT disk_write ( BYTE pdrv , const BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Call form `disk_write`:** application/port-owned hook requires an explicit owner implementation

**C implementation:** [diskio.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-153)

Source: [diskio.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-32) · [LMX description: storage_extra_fatfs.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-50) · [diskio.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-155) · [diskio.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-157) · [diskio.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-154) · [diskio.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-156)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f577d9c0633b09c8"></a>
## `f_chdir`

Change current directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer to the directory path |

**LMX result type:** `FRESULT`.

```c
FRESULT f_chdir ( const TCHAR * path )
```

**Native result:** `FRESULT`.

**Call shape [`f_chdir`](../fs.lm2#L1906):**

```lm2
fs\fatfs\f_chdir(input_path)
```

**C implementation:** [ff.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4362)

Source: [ff.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-341) · [LMX adapter: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1900) · [ff.c:4363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4363)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_bd2f150a1217df5d"></a>
## `f_chdrive`

Change current drive

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Drive number to set |

**LMX result type:** `FRESULT`.

```c
FRESULT f_chdrive ( const TCHAR * path )
```

**Native result:** `FRESULT`.

**Call shape [`f_chdrive`](../fs.lm2#L1912):**

```lm2
fs\fatfs\f_chdrive(input_path)
```

**C implementation:** [ff.c:4340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4340)

Source: [ff.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-342) · [LMX adapter: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1900) · [ff.c:4341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4341)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_cede3b1efc930057"></a>
## `f_chmod`

Change attribute of a file/dir

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer to the file path |
| `attr` | `BYTE` | Attribute bits to set/clear |
| `mask` | `BYTE` | Attribute mask to change |

**LMX result type:** `FRESULT`.

```c
FRESULT f_chmod ( const TCHAR * path , BYTE attr , BYTE mask )
```

**Native result:** `FRESULT`.

**Call shape [`f_chmod`](../fs.lm2#L1733):**

```lm2
fs\fatfs\f_chmod(input_path input_attr input_mask)
```

**C implementation:** [ff.c:5390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5390)

Source: [ff.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-339) · [LMX adapter: fs.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1723) · [ff.c:5392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5392) · [ff.c:5393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5393) · [ff.c:5391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5391)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_40d9de916f340e83"></a>
## `f_close`

Close an open file object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Open file to be closed |

**LMX result type:** `FRESULT`.

```c
FRESULT f_close ( FIL * fp )
```

**Native result:** `FRESULT`.

**Call shape [`f_close`](../fs.lm2#L1861):**

```lm2
fs\fatfs\f_close(input_fp)
```

<a id="worked-capi_40d9de916f340e83"></a>
**LMX example · `f_close`**

Collect the inputs of `f_close` in one method description.

```lm2
ReadFClose:
    @fs\fatfs\FIL: fp
    return: fs\fatfs\FRESULT
    run:
        return: fs\fatfs\f_close(fp)
```

Calling `run` yields a `FRESULT` value that another method of the same input type can receive.

**C implementation:** [ff.c:4304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4304)

Source: [ff.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-324) · [LMX adapter: fs.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1855) · [ff.c:4305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4305)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_1ba4f53c16859693"></a>
## `f_closedir`

Close an open directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@DIR` | Pointer to the directory object to be closed |

**LMX result type:** `FRESULT`.

```c
FRESULT f_closedir ( DIR * dp )
```

**Native result:** `FRESULT`.

**Call shape [`f_closedir`](../fs.lm2#L1850):**

```lm2
fs\fatfs\f_closedir(input_dp)
```

**C implementation:** [ff.c:4786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4786)

Source: [ff.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-331) · [LMX adapter: fs.lm2:1844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1844) · [ff.c:4787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4787)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_d54c3636327add94"></a>
## `f_expand`

Allocate a contiguous block to the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Pointer to the file object |
| `fsz` | `FSIZE_t` | File size to be expanded to |
| `opt` | `BYTE` | Operation mode 0:Find and prepare or 1:Find and allocate |

**LMX result type:** `FRESULT`.

```c
FRESULT f_expand ( FIL * fp , FSIZE_t fsz , BYTE opt )
```

**Native result:** `FRESULT`.

**Call shape [`f_expand`](../fs.lm2#L1624):**

```lm2
fs\fatfs\f_expand(input_fp input_fsz input_opt)
```

**C implementation:** [ff.c:5731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5731)

Source: [ff.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-348) · [LMX adapter: fs.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1614) · [ff.c:5732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5732) · [ff.c:5733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5733) · [ff.c:5734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5734)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_ac57f737ccf36558"></a>
## `f_fdisk`

Divide a physical drive into some partitions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Physical drive number |
| `ptbl` | `const: @[]LBA_t` | Pointer to the size table for each partitions |
| `work` | `@` | Pointer to the working buffer (null: use heap memory) |

**LMX result type:** `FRESULT`.

```c
FRESULT f_fdisk ( BYTE pdrv , const LBA_t ptbl [ ] , void * work )
```

**Native result:** `FRESULT`.

**Call shape [`f_fdisk`](../fs.lm2#L1492):**

```lm2
fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
```

**C implementation:** [ff.c:6554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6554)

Source: [ff.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-351) · [LMX adapter: fs.lm2:1482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1482) · [ff.c:6555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6555) · [ff.c:6556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6556) · [ff.c:6557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6557)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_8ec1ca3dd8b399b6"></a>
## `f_findfirst`

Find first file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@DIR` | Pointer to the blank directory object |
| `fno` | `@FILINFO` | Pointer to the file information structure |
| `path` | `const: @TCHAR` | Pointer to the directory to open |
| `pattern` | `const: @TCHAR` | Pointer to the matching pattern |

**LMX result type:** `FRESULT`.

```c
FRESULT f_findfirst ( DIR * dp , FILINFO * fno , const TCHAR * path , const TCHAR * pattern )
```

**Native result:** `FRESULT`.

**Call shape [`f_findfirst`](../fs.lm2#L1568):**

```lm2
fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
```

**C implementation:** [ff.c:4880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4880)

Source: [ff.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-333) · [LMX adapter: fs.lm2:1556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1556) · [ff.c:4881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4881) · [ff.c:4882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4882) · [ff.c:4883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4883) · [ff.c:4884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4884)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_b63876a51434d249"></a>
## `f_findnext`

Find next file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@DIR` | Pointer to the open directory object |
| `fno` | `@FILINFO` | Pointer to the file information structure |

**LMX result type:** `FRESULT`.

```c
FRESULT f_findnext ( DIR * dp , FILINFO * fno )
```

**Native result:** `FRESULT`.

**Call shape [`f_findnext`](../fs.lm2#L1544):**

```lm2
fs\fatfs\f_findnext(input_dp input_fno)
```

**C implementation:** [ff.c:4855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4855)

Source: [ff.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-334) · [LMX adapter: fs.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1536) · [ff.c:4856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4856) · [ff.c:4857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4857)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_b164a46a855ab0ee"></a>
## `f_forward`

Forward data to the stream

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Pointer to the file object |
| `func` | `f_forward_func_callback` | Pointer to the streaming function |
| `btf` | `UINT` | Number of bytes to forward |
| `bf` | `@UINT` | Pointer to number of bytes forwarded |

**LMX result type:** `FRESULT`.

```c
FRESULT f_forward ( FIL * fp , UINT ( * func ) ( const BYTE * , UINT ) , UINT btf , UINT * bf )
```

**Native result:** `FRESULT`.

**Call shape [`f_forward`](../fs.lm2#L1658):**

```lm2
fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
```

**C implementation:** [ff.c:5827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5827)

Source: [ff.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-347) · [LMX adapter: fs.lm2:1646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1646) · [ff.c:5831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5831) · [ff.c:5830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5830) · [ff.c:5828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5828) · [ff.c:5829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5829)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_7191cb83e00d0cab"></a>
## `f_getcwd`

Get current directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buff` | `@TCHAR` | Pointer to the buffer to store the current direcotry path |
| `len` | `UINT` | Size of buff in unit of TCHAR |

**LMX result type:** `FRESULT`.

```c
FRESULT f_getcwd ( TCHAR * buff , UINT len )
```

**Native result:** `FRESULT`.

**Call shape [`f_getcwd`](../fs.lm2#L1703):**

```lm2
fs\fatfs\f_getcwd(input_buff input_len)
```

**C implementation:** [ff.c:4424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4424)

Source: [ff.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-343) · [LMX adapter: fs.lm2:1695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1695) · [ff.c:4425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4425) · [ff.c:4426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4426)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_161f538904957afb"></a>
## `f_getfree`

Get number of free clusters on the drive

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Logical drive number |
| `nclst` | `@DWORD` | Pointer to a variable to return number of free clusters |
| `fatfs` | `@@FATFS` | Pointer to a pointer to return corresponding filesystem object |

**LMX result type:** `FRESULT`.

```c
FRESULT f_getfree ( const TCHAR * path , DWORD * nclst , FATFS * * fatfs )
```

**Native result:** `FRESULT`.

**Call shape [`f_getfree`](../fs.lm2#L1748):**

```lm2
fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
```

**C implementation:** [ff.c:4944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4944)

Source: [ff.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-344) · [LMX adapter: fs.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1738) · [ff.c:4947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4947) · [ff.c:4946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4946) · [ff.c:4945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4945)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_eeab82ac7969cd42"></a>
## `f_getlabel`

Get volume label

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Logical drive number |
| `label` | `@TCHAR` | Buffer to store the volume label |
| `vsn` | `@DWORD` | Variable to store the volume serial number |

**LMX result type:** `FRESULT`.

```c
FRESULT f_getlabel ( const TCHAR * path , TCHAR * label , DWORD * vsn )
```

**Native result:** `FRESULT`.

**Call shape [`f_getlabel`](../fs.lm2#L1789):**

```lm2
fs\fatfs\f_getlabel(input_path input_label input_vsn)
```

**C implementation:** [ff.c:5507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5507)

Source: [ff.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-345) · [LMX adapter: fs.lm2:1779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1779) · [ff.c:5509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5509) · [ff.c:5508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5508) · [ff.c:5510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5510)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0f9485a2f0b0de64"></a>
## `f_gets`

Get a string from the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buff` | `@TCHAR` | Pointer to the buffer to store read string |
| `len` | `int` | Size of string buffer (items) |
| `fp` | `@FIL` | Pointer to the file object |

**LMX result type:** `@TCHAR`.

```c
TCHAR * f_gets ( TCHAR * buff , int len , FIL * fp )
```

**Native result:** `TCHAR *`.

**Call shape [`f_gets`](../fs.lm2#L1718):**

```lm2
fs\fatfs\f_gets(input_buff input_len input_fp)
```

**C implementation:** [ff.c:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6594)

Source: [ff.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-356) · [LMX adapter: fs.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1708) · [ff.c:6595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6595) · [ff.c:6597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6597) · [ff.c:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6596)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_52fdb19ad85e85a2"></a>
## `f_lseek`

Move file pointer of the file object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Pointer to the file object |
| `ofs` | `FSIZE_t` | File pointer from top of file |

**LMX result type:** `FRESULT`.

```c
FRESULT f_lseek ( FIL * fp , FSIZE_t ofs )
```

**Native result:** `FRESULT`.

**Call shape [`f_lseek`](../fs.lm2#L1609):**

```lm2
fs\fatfs\f_lseek(input_fp input_ofs)
```

**C implementation:** [ff.c:4560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4560)

Source: [ff.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-327) · [LMX adapter: fs.lm2:1601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1601) · [ff.c:4561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4561) · [ff.c:4562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4562)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_749028598b9b9a9c"></a>
## `f_mkdir`

Create a sub directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer to the directory path |

**LMX result type:** `FRESULT`.

```c
FRESULT f_mkdir ( const TCHAR * path )
```

**Native result:** `FRESULT`.

**Call shape [`f_mkdir`](../fs.lm2#L1918):**

```lm2
fs\fatfs\f_mkdir(input_path)
```

**C implementation:** [ff.c:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5181)

Source: [ff.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-335) · [LMX adapter: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1900) · [ff.c:5182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5182)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_3ba4962843481532"></a>
## `f_mkfs`

Create a FAT volume

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Logical drive number |
| `opt` | `const: @MKFS_PARM` | Format options |
| `work` | `@` | Pointer to working buffer (null: use len bytes of heap memory) |
| `len` | `UINT` | Size of working buffer [byte] |

**LMX result type:** `FRESULT`.

```c
FRESULT f_mkfs ( const TCHAR * path , const MKFS_PARM * opt , void * work , UINT len )
```

**Native result:** `FRESULT`.

**Call shape [`f_mkfs`](../fs.lm2#L1819):**

```lm2
fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
```

**C implementation:** [ff.c:6048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6048)

Source: [ff.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-350) · [LMX adapter: fs.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1807) · [ff.c:6052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6052) · [ff.c:6050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6050) · [ff.c:6049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6049) · [ff.c:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6051)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_3d0c9226b48a115f"></a>
## `f_mount`

Mount/Unmount a logical drive

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@FATFS` | Pointer to the filesystem object to be registered (NULL:unmount) |
| `path` | `const: @TCHAR` | Logical drive number to be mounted/unmounted |
| `opt` | `BYTE` | Mount option: 0=Do not mount (delayed mount), 1=Mount immediately |

**LMX result type:** `FRESULT`.

```c
FRESULT f_mount ( FATFS * fs , const TCHAR * path , BYTE opt )
```

**Native result:** `FRESULT`.

**Call shape [`f_mount`](../fs.lm2#L1596):**

```lm2
fs\fatfs\f_mount(input_fs input_path input_opt)
```

**C implementation:** [ff.c:3744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3744)

Source: [ff.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-349) · [LMX adapter: fs.lm2:1586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1586) · [ff.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3745) · [ff.c:3747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3747) · [ff.c:3746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3746)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_9e5d0e73fde725df"></a>
## `f_open`

Open or create a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Pointer to the blank file object |
| `path` | `const: @TCHAR` | Pointer to the file name |
| `mode` | `BYTE` | Access mode and open mode flags |

**LMX result type:** `FRESULT`.

```c
FRESULT f_open ( FIL * fp , const TCHAR * path , BYTE mode )
```

**Native result:** `FRESULT`.

**Call shape [`f_open`](../fs.lm2#L1690):**

```lm2
fs\fatfs\f_open(input_fp input_path input_mode)
```

**C implementation:** [ff.c:3804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3804)

Source: [ff.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-323) · [LMX adapter: fs.lm2:1680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1680) · [ff.c:3805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3805) · [ff.c:3807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3807) · [ff.c:3806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3806)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_8f202c6ecdab47c7"></a>
## `f_opendir`

Open a directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@DIR` | Pointer to directory object to create |
| `path` | `const: @TCHAR` | Pointer to the directory path |

**LMX result type:** `FRESULT`.

```c
FRESULT f_opendir ( DIR * dp , const TCHAR * path )
```

**Native result:** `FRESULT`.

**Call shape [`f_opendir`](../fs.lm2#L1581):**

```lm2
fs\fatfs\f_opendir(input_dp input_path)
```

**C implementation:** [ff.c:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4724)

Source: [ff.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-330) · [LMX adapter: fs.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1573) · [ff.c:4725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4725) · [ff.c:4726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4726)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_2dd15c3e258451ba"></a>
## `f_printf`

Put a formatted string to the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Pointer to the file object |
| `str` | `const: @TCHAR` | Pointer to the format string |
| `varargs` | `[]lmx` | Optional arguments... |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int f_printf ( FIL * fp , const TCHAR * str , ... )
```

**Native result:** `int`.

**Call form `f_printf`:** variadic arguments require a finite typed specialization

**C implementation:** [ff.c:7063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7063)

Source: [ff.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-355) · [LMX description: storage_extra_fatfs.lmx:73](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-73) · [ff.c:7064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7064) · [ff.c:7065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7065) · [ff.c:7066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7066)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_0a164f301bf89b8c"></a>
## `f_putc`

Put a character to the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `TCHAR` | A character to be output |
| `fp` | `@FIL` | Pointer to the file object |

**LMX result type:** `int`.

```c
int f_putc ( TCHAR c , FIL * fp )
```

**Native result:** `int`.

**Call shape [`f_putc`](../fs.lm2#L1518):**

```lm2
fs\fatfs\f_putc(input_c input_fp)
```

**C implementation:** [ff.c:6900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6900)

Source: [ff.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-353) · [LMX adapter: fs.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1510) · [ff.c:6901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6901) · [ff.c:6902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6902)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_d1566d0689001688"></a>
## `f_puts`

Put a string to the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @TCHAR` | Pointer to the string to be output |
| `cp` | `@FIL` | Pointer to the file object |

**LMX result type:** `int`.

```c
int f_puts ( const TCHAR * str , FIL * cp )
```

**Native result:** `int`.

**Call shape [`f_puts`](../fs.lm2#L1761):**

```lm2
fs\fatfs\f_puts(input_str input_cp)
```

**C implementation:** [ff.c:6920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6920)

Source: [ff.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-354) · [LMX adapter: fs.lm2:1753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1753) · [ff.c:6922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6922) · [ff.c:6921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6921)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_59fbb6e1ff4223b9"></a>
## `f_read`

Read data from the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Open file to be read |
| `buff` | `@` | Data buffer to store the read data |
| `btr` | `UINT` | Number of bytes to read |
| `br` | `@UINT` | Number of bytes read |

**LMX result type:** `FRESULT`.

```c
FRESULT f_read ( FIL * fp , void * buff , UINT btr , UINT * br )
```

**Native result:** `FRESULT`.

**Call shape [`f_read`](../fs.lm2#L1675):**

```lm2
fs\fatfs\f_read(input_fp input_buff input_btr input_br)
```

**C implementation:** [ff.c:4001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4001)

Source: [ff.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-325) · [LMX adapter: fs.lm2:1663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1663) · [ff.c:4005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4005) · [ff.c:4004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4004) · [ff.c:4003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4003) · [ff.c:4002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4002)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_4d5f0efef7654c48"></a>
## `f_readdir`

Read a directory item

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@DIR` | Pointer to the open directory object |
| `fno` | `@FILINFO` | Pointer to file information to return |

**LMX result type:** `FRESULT`.

```c
FRESULT f_readdir ( DIR * dp , FILINFO * fno )
```

**Native result:** `FRESULT`.

**Call shape [`f_readdir`](../fs.lm2#L1551):**

```lm2
fs\fatfs\f_readdir(input_dp input_fno)
```

**C implementation:** [ff.c:4816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4816)

Source: [ff.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-332) · [LMX adapter: fs.lm2:1536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1536) · [ff.c:4817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4817) · [ff.c:4818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4818)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_88250c5e2d917287"></a>
## `f_rename`

Rename/Move a file or directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path_old` | `const: @TCHAR` | Pointer to the object name to be renamed |
| `path_new` | `const: @TCHAR` | Pointer to the new name |

**LMX result type:** `FRESULT`.

```c
FRESULT f_rename ( const TCHAR * path_old , const TCHAR * path_new )
```

**Native result:** `FRESULT`.

**Call shape [`f_rename`](../fs.lm2#L1896):**

```lm2
fs\fatfs\f_rename(input_path_old input_path_new)
```

**C implementation:** [ff.c:5266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5266)

Source: [ff.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-337) · [LMX adapter: fs.lm2:1888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1888) · [ff.c:5268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5268) · [ff.c:5267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5267)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_162b2d1a5b8bec64"></a>
## `f_setcp`

Set current code page

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `WORD` | Value to be set as active code page |

**LMX result type:** `FRESULT`.

```c
FRESULT f_setcp ( WORD cp )
```

**Native result:** `FRESULT`.

**Call shape [`f_setcp`](../fs.lm2#L1435):**

```lm2
fs\fatfs\f_setcp(input_cp)
```

**C implementation:** [ff.c:7232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7232)

Source: [ff.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-352) · [LMX adapter: fs.lm2:1429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1429) · [ff.c:7233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7233)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_f44ffb14ab3399f1"></a>
## `f_setlabel`

Set volume label

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `const: @TCHAR` | Volume label to set with heading logical drive number |

**LMX result type:** `FRESULT`.

```c
FRESULT f_setlabel ( const TCHAR * label )
```

**Native result:** `FRESULT`.

**Call shape [`f_setlabel`](../fs.lm2#L1884):**

```lm2
fs\fatfs\f_setlabel(input_label)
```

**C implementation:** [ff.c:5608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5608)

Source: [ff.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-346) · [LMX adapter: fs.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1878) · [ff.c:5609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5609)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_04909a77c6946780"></a>
## `f_stat`

Get file status

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer to the file path |
| `fno` | `@FILINFO` | Pointer to file information to return |

**LMX result type:** `FRESULT`.

```c
FRESULT f_stat ( const TCHAR * path , FILINFO * fno )
```

**Native result:** `FRESULT`.

**Call shape [`f_stat`](../fs.lm2#L1774):**

```lm2
fs\fatfs\f_stat(input_path input_fno)
```

**C implementation:** [ff.c:4907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4907)

Source: [ff.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-338) · [LMX adapter: fs.lm2:1766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1766) · [ff.c:4909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4909) · [ff.c:4908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4908)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_70c715ab40f8b4d8"></a>
## `f_sync`

Flush cached data of the writing file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Open file to be synced |

**LMX result type:** `FRESULT`.

```c
FRESULT f_sync ( FIL * fp )
```

**Native result:** `FRESULT`.

**Call shape [`f_sync`](../fs.lm2#L1867):**

```lm2
fs\fatfs\f_sync(input_fp)
```

**C implementation:** [ff.c:4223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4223)

Source: [ff.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-329) · [LMX adapter: fs.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1855) · [ff.c:4224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4224)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_414c58f1bb7b512d"></a>
## `f_truncate`

Truncate the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Pointer to the file object |

**LMX result type:** `FRESULT`.

```c
FRESULT f_truncate ( FIL * fp )
```

**Native result:** `FRESULT`.

**Call shape [`f_truncate`](../fs.lm2#L1873):**

```lm2
fs\fatfs\f_truncate(input_fp)
```

**C implementation:** [ff.c:5041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5041)

Source: [ff.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-328) · [LMX adapter: fs.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1855) · [ff.c:5042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5042)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_cb32b6184aa1540f"></a>
## `f_unlink`

Delete an existing file or directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer to the file or directory path |

**LMX result type:** `FRESULT`.

```c
FRESULT f_unlink ( const TCHAR * path )
```

**Native result:** `FRESULT`.

**Call shape [`f_unlink`](../fs.lm2#L1924):**

```lm2
fs\fatfs\f_unlink(input_path)
```

**C implementation:** [ff.c:5092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5092)

Source: [ff.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-336) · [LMX adapter: fs.lm2:1900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1900) · [ff.c:5093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5093)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_423a51211db1ed86"></a>
## `f_utime`

Change timestamp of a file/dir

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @TCHAR` | Pointer to the file/directory name |
| `fno` | `const: @FILINFO` | Timestamp to be set |

**LMX result type:** `FRESULT`.

```c
FRESULT f_utime ( const TCHAR * path , const FILINFO * fno )
```

**Native result:** `FRESULT`.

**Call shape [`f_utime`](../fs.lm2#L1802):**

```lm2
fs\fatfs\f_utime(input_path input_fno)
```

**C implementation:** [ff.c:5439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5439)

Source: [ff.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-340) · [LMX adapter: fs.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1794) · [ff.c:5441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5441) · [ff.c:5440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5440)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_39ebf2fc77beda30"></a>
## `f_write`

Write data to the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FIL` | Open file to be written |
| `buff` | `const: @` | Data to be written |
| `btw` | `UINT` | Number of bytes to write |
| `bw` | `@UINT` | Number of bytes written |

**LMX result type:** `FRESULT`.

```c
FRESULT f_write ( FIL * fp , const void * buff , UINT btw , UINT * bw )
```

**Native result:** `FRESULT`.

**Call shape [`f_write`](../fs.lm2#L1641):**

```lm2
fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
```

**C implementation:** [ff.c:4102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4102)

Source: [ff.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-326) · [LMX adapter: fs.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1629) · [ff.c:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4105) · [ff.c:4104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4104) · [ff.c:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4106) · [ff.c:4103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4103)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

<a id="scenario-more_data_fatfs_memory_disk"></a>
**Store a FAT file on a memory-backed disk**

Format an array as a FAT volume and attach it through sector callbacks. Each sector contains 512 bytes and bounds checks keep access within the allocated disk.

```lm3
include: "../bindings/fs.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_fatfs.lm2"

FatfsMemoryDisk:
    return: int
    run:
        fs\fatfs\FATFS: filesystem
        fs\fatfs\FIL: file
        FatfsNative\FormatOptions: options
        Standard\memset(@options, 0, sizeof(options))
        [4096]uint8_t: work
        [6]char: output
        Standard\memset(@output[0], 0, 6)
        uint: transferred := 0
        options\fmt := FatfsNative\FM_FAT() | FatfsNative\FM_SFD()
        FatfsNative\resetMemoryDisk()
        Standard\assert(fs\f_mkfs("0:", @options, @work[0], 4096) = FatfsNative\FR_OK())
        Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
        Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_CREATE_ALWAYS() | FatfsNative\FA_WRITE()) = FatfsNative\FR_OK())
        Standard\assert(fs\f_write(@file, "hello", 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
        Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
        Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
        Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_READ()) = FatfsNative\FR_OK())
        Standard\assert(fs\f_read(@file, @output[0], 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
        Standard\assert(Standard\strcmp(@output[0], "hello") = 0)
        Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
        Standard\puts("FAT memory disk VALUE.TXT: hello")
        return: 0
```

Write hello to VALUE.TXT, remount the volume and read back five bytes. Verify transferred byte counts separately from each operation’s success code.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.lm3&lang=en&ref=main#line-1)


<a id="method-capi_16f5f86e9828ccbc"></a>
## `ff_memalloc`

Allocate memory block

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msize` | `UINT` | Number of bytes to allocate |

**LMX result type:** `@`.

```c
void * ff_memalloc ( UINT msize )
```

**Native result:** `void *`.

**Call shape [`ff_memalloc`](../fs.lm2#L1404):**

```lm2
fs\fatfs\ff_memalloc(input_msize)
```

**C implementation:** [ffsystem.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-17)

Source: [ff.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-394) · [LMX adapter: fs.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1398) · [ffsystem.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-18)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_db041e9eb754e70b"></a>
## `ff_memfree`

Free memory block

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mblock` | `@` | Pointer to the memory block to free (no effect if null) |

```c
void ff_memfree ( void * mblock )
```

**Native result:** `void`.

**Call shape [`ff_memfree`](../fs.lm2#L1839):**

```lm2
fs\fatfs\ff_memfree(input_mblock)
```

**C implementation:** [ffsystem.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-25)

Source: [ff.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-395) · [LMX adapter: fs.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1834) · [ffsystem.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-26)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_70763e2c8a569165"></a>
## `ff_mutex_create`

Create a sync object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

**LMX result type:** `int`.

```c
int ff_mutex_create ( int vol )
```

**Native result:** `int`.

**Call shape [`ff_mutex_create`](../fs.lm2#L1456):**

```lm2
fs\fatfs\ff_mutex_create(input_vol)
```

**C implementation:** [ffsystem.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-79)

Source: [ff.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-398) · [LMX adapter: fs.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1450) · [ffsystem.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-80)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_20112cada1e07768"></a>
## `ff_mutex_delete`

Delete a sync object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

```c
void ff_mutex_delete ( int vol )
```

**Native result:** `void`.

**Call shape [`ff_mutex_delete`](../fs.lm2#L1471):**

```lm2
fs\fatfs\ff_mutex_delete(input_vol)
```

**C implementation:** [ffsystem.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-120)

Source: [ff.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-399) · [LMX adapter: fs.lm2:1466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1466) · [ffsystem.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-121)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_c9bc79d5ae9498a9"></a>
## `ff_mutex_give`

Unlock sync object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

```c
void ff_mutex_give ( int vol )
```

**Native result:** `void`.

**Call shape [`ff_mutex_give`](../fs.lm2#L1477):**

```lm2
fs\fatfs\ff_mutex_give(input_vol)
```

**C implementation:** [ffsystem.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-185)

Source: [ff.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-401) · [LMX adapter: fs.lm2:1466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1466) · [ffsystem.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-186)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_399423854342c596"></a>
## `ff_mutex_take`

Lock sync object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

**LMX result type:** `int`.

```c
int ff_mutex_take ( int vol )
```

**Native result:** `int`.

**Call shape [`ff_mutex_take`](../fs.lm2#L1462):**

```lm2
fs\fatfs\ff_mutex_take(input_vol)
```

**C implementation:** [ffsystem.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-152)

Source: [ff.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-400) · [LMX adapter: fs.lm2:1450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1450) · [ffsystem.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-153)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_a0eb8380a2094c06"></a>
## `ff_oem2uni`

LFN support functions (defined in ffunicode.c)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oem` | `WCHAR` | OEM code to be converted (DBC if >=0x100) |
| `cp` | `WORD` | Code page for the conversion |

**LMX result type:** `WCHAR`.

```c
WCHAR ff_oem2uni ( WCHAR oem , WORD cp )
```

**Native result:** `WCHAR`.

**Call shape [`ff_oem2uni`](../fs.lm2#L1531):**

```lm2
fs\fatfs\ff_oem2uni(input_oem input_cp)
```

**C implementation:** [ffunicode.c:10758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10758)

Source: [ff.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-382) · [LMX adapter: fs.lm2:1523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1523) · [ff.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-385) · [LMX adapter: fs.lm2:1523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1523) · [ffunicode.c:10760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10760) · [ffunicode.c:10759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10759)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_97db878b74e3c424"></a>
## `ff_uni2oem`

Unicode to OEM code conversion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uni` | `DWORD` | UTF-16 encoded character to be converted |
| `cp` | `WORD` | Code page for the conversion |

**LMX result type:** `WCHAR`.

```c
WCHAR ff_uni2oem ( DWORD uni , WORD cp )
```

**Native result:** `WCHAR`.

**Call shape [`ff_uni2oem`](../fs.lm2#L1505):**

```lm2
fs\fatfs\ff_uni2oem(input_uni input_cp)
```

**C implementation:** [ffunicode.c:10735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10735)

Source: [ff.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-386) · [LMX adapter: fs.lm2:1497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1497) · [ffunicode.c:10737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10737) · [ffunicode.c:10736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10736)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_234f37c346faef77"></a>
## `ff_wtoupper`

Unicode upper-case conversion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uni` | `DWORD` | Unicode code point to be up-converted |

**LMX result type:** `DWORD`.

```c
DWORD ff_wtoupper ( DWORD uni )
```

**Native result:** `DWORD`.

**Call shape [`ff_wtoupper`](../fs.lm2#L1303):**

```lm2
fs\fatfs\ff_wtoupper(input_uni)
```

**C implementation:** [ffunicode.c:10780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10780)

Source: [ff.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-387) · [LMX adapter: fs.lm2:1297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1297) · [ffunicode.c:10781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10781)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)


<a id="method-capi_6ece739b2b358b5c"></a>
## `get_fattime`

RTC function (provided by user)

### Arguments

No arguments.

**LMX result type:** `DWORD`.

```c
DWORD get_fattime ( void )
```

**Native result:** `DWORD`.

**Call shape [`get_fattime`](../fs.lm2#L1829):**

```lm2
fs\fatfs\get_fattime()
```

Source: [ff.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-376) · [LMX adapter: fs.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1823) · [ff.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-378) · [LMX adapter: fs.lm2:1823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1823)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)
