# storage_extra:fatfs — method reference

Pinned source version: `R0.16 + official patch 1 + patch 2 (2026-07-10) + official compact Unicode source`. License: LicenseRef-FatFs-ChaN.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_294fd1e9db8023cd"></a>
## `disk_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `c.BYTE` | Physical drive nmuber to identify the drive |

```c
DSTATUS disk_initialize ( BYTE pdrv )
```

Prototypes for disk control functions

**Native result:** `DSTATUS`.

**Call form `disk_initialize`:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L26) · [diskio.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L29) · [diskio.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L66)


<a id="method-capi_f3e0a702e5211500"></a>
## `disk_ioctl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `c.BYTE` | Physical drive nmuber (0..) |
| `cmd` | `c.BYTE` | Control code |
| `buff` | `@` | Buffer to send/receive control data |

```c
DRESULT disk_ioctl ( BYTE pdrv , BYTE cmd , void * buff )
```

**Native result:** `DRESULT`.

**Call form `disk_ioctl`:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L33) · [diskio.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L205) · [diskio.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L204) · [diskio.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L203)


<a id="method-capi_53c49a3680375bd3"></a>
## `disk_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `c.BYTE` | Physical drive nmuber to identify the drive |
| `buff` | `@c.BYTE` | Data buffer to store read data |
| `sector` | `c.LBA_t` | Start sector in LBA |
| `count` | `c.UINT` | Number of sectors to read |

```c
DRESULT disk_read ( BYTE pdrv , BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Call form `disk_read`:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L31) · [diskio.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L105) · [diskio.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L107) · [diskio.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L104) · [diskio.c:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L106)


<a id="method-capi_0445fa7edc9e5266"></a>
## `disk_status`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `c.BYTE` | Physical drive nmuber to identify the drive |

```c
DSTATUS disk_status ( BYTE pdrv )
```

**Native result:** `DSTATUS`.

**Call form `disk_status`:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L30) · [diskio.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L28)


<a id="method-capi_7de8397035465e24"></a>
## `disk_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `c.BYTE` | Physical drive nmuber to identify the drive |
| `buff` | `c.lmx_storage_extra_fatfs_readonly_BYTE_b5e32778ff` | Data to be written |
| `sector` | `c.LBA_t` | Start sector in LBA |
| `count` | `c.UINT` | Number of sectors to write |

```c
DRESULT disk_write ( BYTE pdrv , const BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Call form `disk_write`:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L32) · [diskio.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L155) · [diskio.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L157) · [diskio.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L154) · [diskio.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L156)


<a id="method-capi_f577d9c0633b09c8"></a>
## `f_chdir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the directory path |

```c
FRESULT f_chdir ( const TCHAR * path )
```

Change current directory

**Native result:** `FRESULT`.

**Call shape [`f_chdir`](../fs.lm2#L1147):**

```lm2
fs\fatfs\f_chdir(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) · [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) · [ff.c:4363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4363)


<a id="method-capi_bd2f150a1217df5d"></a>
## `f_chdrive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Drive number to set |

```c
FRESULT f_chdrive ( const TCHAR * path )
```

Change current drive

**Native result:** `FRESULT`.

**Call shape [`f_chdrive`](../fs.lm2#L1153):**

```lm2
fs\fatfs\f_chdrive(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) · [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) · [ff.c:4341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4341)


<a id="method-capi_cede3b1efc930057"></a>
## `f_chmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the file path |
| `attr` | `c.BYTE` | Attribute bits to set/clear |
| `mask` | `c.BYTE` | Attribute mask to change |

```c
FRESULT f_chmod ( const TCHAR * path , BYTE attr , BYTE mask )
```

Change attribute of a file/dir

**Native result:** `FRESULT`.

**Call shape [`f_chmod`](../fs.lm2#L1266):**

```lm2
fs\fatfs\f_chmod(input_path input_attr input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) · [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) · [ff.c:5392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5392) · [ff.c:5393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5393) · [ff.c:5391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5391)


<a id="method-capi_40d9de916f340e83"></a>
## `f_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Open file to be closed |

```c
FRESULT f_close ( FIL * fp )
```

Close an open file object

**Native result:** `FRESULT`.

**Call shape [`f_close`](../fs.lm2#L1581):**

```lm2
fs\fatfs\f_close(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) · [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) · [ff.c:4305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4305)


<a id="method-capi_1ba4f53c16859693"></a>
## `f_closedir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@c.DIR` | Pointer to the directory object to be closed |

```c
FRESULT f_closedir ( DIR * dp )
```

Close an open directory

**Native result:** `FRESULT`.

**Call shape [`f_closedir`](../fs.lm2#L1570):**

```lm2
fs\fatfs\f_closedir(input_dp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) · [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) · [ff.c:4787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4787)


<a id="method-capi_d54c3636327add94"></a>
## `f_expand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Pointer to the file object |
| `fsz` | `c.FSIZE_t` | File size to be expanded to |
| `opt` | `c.BYTE` | Operation mode 0:Find and prepare or 1:Find and allocate |

```c
FRESULT f_expand ( FIL * fp , FSIZE_t fsz , BYTE opt )
```

Allocate a contiguous block to the file

**Native result:** `FRESULT`.

**Call shape [`f_expand`](../fs.lm2#L1445):**

```lm2
fs\fatfs\f_expand(input_fp input_fsz input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) · [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) · [ff.c:5732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5732) · [ff.c:5733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5733) · [ff.c:5734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5734)


<a id="method-capi_ac57f737ccf36558"></a>
## `f_fdisk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pdrv` | `c.BYTE` | Physical drive number |
| `ptbl` | `c.lmx_storage_extra_fatfs_readonly_LBA_t_25fcf6a087` | Pointer to the size table for each partitions |
| `work` | `@` | Pointer to the working buffer (null: use heap memory) |

```c
FRESULT f_fdisk ( BYTE pdrv , const LBA_t ptbl [ ] , void * work )
```

Divide a physical drive into some partitions

**Native result:** `FRESULT`.

**Call shape [`f_fdisk`](../fs.lm2#L1212):**

```lm2
fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) · [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) · [ff.c:6555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6555) · [ff.c:6556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6556) · [ff.c:6557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6557)


<a id="method-capi_8ec1ca3dd8b399b6"></a>
## `f_findfirst`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@c.DIR` | Pointer to the blank directory object |
| `fno` | `@c.FILINFO` | Pointer to the file information structure |
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the directory to open |
| `pattern` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the matching pattern |

```c
FRESULT f_findfirst ( DIR * dp , FILINFO * fno , const TCHAR * path , const TCHAR * pattern )
```

Find first file

**Native result:** `FRESULT`.

**Call shape [`f_findfirst`](../fs.lm2#L1402):**

```lm2
fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) · [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) · [ff.c:4881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4881) · [ff.c:4882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4882) · [ff.c:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4883) · [ff.c:4884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4884)


<a id="method-capi_b63876a51434d249"></a>
## `f_findnext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@c.DIR` | Pointer to the open directory object |
| `fno` | `@c.FILINFO` | Pointer to the file information structure |

```c
FRESULT f_findnext ( DIR * dp , FILINFO * fno )
```

Find next file

**Native result:** `FRESULT`.

**Call shape [`f_findnext`](../fs.lm2#L1378):**

```lm2
fs\fatfs\f_findnext(input_dp input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) · [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) · [ff.c:4856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4856) · [ff.c:4857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4857)


<a id="method-capi_b164a46a855ab0ee"></a>
## `f_forward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Pointer to the file object |
| `func` | `c.lmx_storage_extra_fatfs_UINT_readonly_BYTE_UINT_2883af52a6` | Pointer to the streaming function |
| `btf` | `c.UINT` | Number of bytes to forward |
| `bf` | `@c.UINT` | Pointer to number of bytes forwarded |

```c
FRESULT f_forward ( FIL * fp , UINT ( * func ) ( const BYTE * , UINT ) , UINT btf , UINT * bf )
```

Forward data to the stream

**Native result:** `FRESULT`.

**Call shape [`f_forward`](../fs.lm2#L1462):**

```lm2
fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) · [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) · [ff.c:5831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5831) · [ff.c:5830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5830) · [ff.c:5828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5828) · [ff.c:5829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5829)


<a id="method-capi_7191cb83e00d0cab"></a>
## `f_getcwd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buff` | `@c.TCHAR` | Pointer to the buffer to store the current direcotry path |
| `len` | `c.UINT` | Size of buff in unit of TCHAR |

```c
FRESULT f_getcwd ( TCHAR * buff , UINT len )
```

Get current directory

**Native result:** `FRESULT`.

**Call shape [`f_getcwd`](../fs.lm2#L1524):**

```lm2
fs\fatfs\f_getcwd(input_buff input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) · [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) · [ff.c:4425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4425) · [ff.c:4426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4426)


<a id="method-capi_161f538904957afb"></a>
## `f_getfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Logical drive number |
| `nclst` | `@c.DWORD` | Pointer to a variable to return number of free clusters |
| `fatfs` | `@@c.FATFS` | Pointer to a pointer to return corresponding filesystem object |

```c
FRESULT f_getfree ( const TCHAR * path , DWORD * nclst , FATFS * * fatfs )
```

Get number of free clusters on the drive

**Native result:** `FRESULT`.

**Call shape [`f_getfree`](../fs.lm2#L1311):**

```lm2
fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) · [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) · [ff.c:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4947) · [ff.c:4946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4946) · [ff.c:4945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4945)


<a id="method-capi_eeab82ac7969cd42"></a>
## `f_getlabel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Logical drive number |
| `label` | `@c.TCHAR` | Buffer to store the volume label |
| `vsn` | `@c.DWORD` | Variable to store the volume serial number |

```c
FRESULT f_getlabel ( const TCHAR * path , TCHAR * label , DWORD * vsn )
```

Get volume label

**Native result:** `FRESULT`.

**Call shape [`f_getlabel`](../fs.lm2#L1352):**

```lm2
fs\fatfs\f_getlabel(input_path input_label input_vsn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) · [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) · [ff.c:5509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5509) · [ff.c:5508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5508) · [ff.c:5510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5510)


<a id="method-capi_0f9485a2f0b0de64"></a>
## `f_gets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buff` | `@c.TCHAR` | Pointer to the buffer to store read string |
| `len` | `int` | Size of string buffer (items) |
| `fp` | `@c.FIL` | Pointer to the file object |

```c
TCHAR * f_gets ( TCHAR * buff , int len , FIL * fp )
```

Get a string from the file

**Native result:** `TCHAR *`.

**Call shape [`f_gets`](../fs.lm2#L1539):**

```lm2
fs\fatfs\f_gets(input_buff input_len input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) · [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) · [ff.c:6595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6595) · [ff.c:6597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6597) · [ff.c:6596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6596)


<a id="method-capi_52fdb19ad85e85a2"></a>
## `f_lseek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Pointer to the file object |
| `ofs` | `c.FSIZE_t` | File pointer from top of file |

```c
FRESULT f_lseek ( FIL * fp , FSIZE_t ofs )
```

Move file pointer of the file object

**Native result:** `FRESULT`.

**Call shape [`f_lseek`](../fs.lm2#L1430):**

```lm2
fs\fatfs\f_lseek(input_fp input_ofs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) · [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) · [ff.c:4561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4561) · [ff.c:4562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4562)


<a id="method-capi_749028598b9b9a9c"></a>
## `f_mkdir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the directory path |

```c
FRESULT f_mkdir ( const TCHAR * path )
```

Create a sub directory

**Native result:** `FRESULT`.

**Call shape [`f_mkdir`](../fs.lm2#L1159):**

```lm2
fs\fatfs\f_mkdir(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) · [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) · [ff.c:5182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5182)


<a id="method-capi_3ba4962843481532"></a>
## `f_mkfs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Logical drive number |
| `opt` | `c.lmx_storage_extra_fatfs_readonly_MKFS_PARM_449708625a` | Format options |
| `work` | `@` | Pointer to working buffer (null: use len bytes of heap memory) |
| `len` | `c.UINT` | Size of working buffer [byte] |

```c
FRESULT f_mkfs ( const TCHAR * path , const MKFS_PARM * opt , void * work , UINT len )
```

Create a FAT volume

**Native result:** `FRESULT`.

**Call shape [`f_mkfs`](../fs.lm2#L1283):**

```lm2
fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) · [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) · [ff.c:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6052) · [ff.c:6050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6050) · [ff.c:6049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6049) · [ff.c:6051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6051)


<a id="method-capi_3d0c9226b48a115f"></a>
## `f_mount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fs` | `@c.FATFS` | Pointer to the filesystem object to be registered (NULL:unmount) |
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Logical drive number to be mounted/unmounted |
| `opt` | `c.BYTE` | Mount option: 0=Do not mount (delayed mount), 1=Mount immediately |

```c
FRESULT f_mount ( FATFS * fs , const TCHAR * path , BYTE opt )
```

Mount/Unmount a logical drive

**Native result:** `FRESULT`.

**Call shape [`f_mount`](../fs.lm2#L1417):**

```lm2
fs\fatfs\f_mount(input_fs input_path input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) · [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) · [ff.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3745) · [ff.c:3747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3747) · [ff.c:3746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3746)


<a id="method-capi_9e5d0e73fde725df"></a>
## `f_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Pointer to the blank file object |
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the file name |
| `mode` | `c.BYTE` | Access mode and open mode flags |

```c
FRESULT f_open ( FIL * fp , const TCHAR * path , BYTE mode )
```

Open or create a file

**Native result:** `FRESULT`.

**Call shape [`f_open`](../fs.lm2#L1477):**

```lm2
fs\fatfs\f_open(input_fp input_path input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) · [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) · [ff.c:3805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3805) · [ff.c:3807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3807) · [ff.c:3806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3806)


<a id="method-capi_8f202c6ecdab47c7"></a>
## `f_opendir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@c.DIR` | Pointer to directory object to create |
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the directory path |

```c
FRESULT f_opendir ( DIR * dp , const TCHAR * path )
```

Open a directory

**Native result:** `FRESULT`.

**Call shape [`f_opendir`](../fs.lm2#L1365):**

```lm2
fs\fatfs\f_opendir(input_dp input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) · [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) · [ff.c:4725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4725) · [ff.c:4726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4726)


<a id="method-capi_2dd15c3e258451ba"></a>
## `f_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Pointer to the file object |
| `str` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the format string |
| `varargs` | `[]lmx` | Optional arguments... |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
int f_printf ( FIL * fp , const TCHAR * str , ... )
```

Put a formatted string to the file

**Native result:** `int`.

**Call form `f_printf`:** variadic arguments require a finite typed specialization

Source: [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) · [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) · [ff.c:7064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7064) · [ff.c:7065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7065) · [ff.c:7066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7066)


<a id="method-capi_0a164f301bf89b8c"></a>
## `f_putc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `c.TCHAR` | A character to be output |
| `fp` | `@c.FIL` | Pointer to the file object |

```c
int f_putc ( TCHAR c , FIL * fp )
```

Put a character to the file

**Native result:** `int`.

**Call shape [`f_putc`](../fs.lm2#L1238):**

```lm2
fs\fatfs\f_putc(input_c input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) · [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) · [ff.c:6901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6901) · [ff.c:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6902)


<a id="method-capi_d1566d0689001688"></a>
## `f_puts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the string to be output |
| `cp` | `@c.FIL` | Pointer to the file object |

```c
int f_puts ( const TCHAR * str , FIL * cp )
```

Put a string to the file

**Native result:** `int`.

**Call shape [`f_puts`](../fs.lm2#L1324):**

```lm2
fs\fatfs\f_puts(input_str input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) · [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) · [ff.c:6922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6922) · [ff.c:6921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6921)


<a id="method-capi_59fbb6e1ff4223b9"></a>
## `f_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Open file to be read |
| `buff` | `@` | Data buffer to store the read data |
| `btr` | `c.UINT` | Number of bytes to read |
| `br` | `@c.UINT` | Number of bytes read |

```c
FRESULT f_read ( FIL * fp , void * buff , UINT btr , UINT * br )
```

Read data from the file

**Native result:** `FRESULT`.

**Call shape [`f_read`](../fs.lm2#L1511):**

```lm2
fs\fatfs\f_read(input_fp input_buff input_btr input_br)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) · [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) · [ff.c:4005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4005) · [ff.c:4004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4004) · [ff.c:4003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4003) · [ff.c:4002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4002)


<a id="method-capi_4d5f0efef7654c48"></a>
## `f_readdir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@c.DIR` | Pointer to the open directory object |
| `fno` | `@c.FILINFO` | Pointer to file information to return |

```c
FRESULT f_readdir ( DIR * dp , FILINFO * fno )
```

Read a directory item

**Native result:** `FRESULT`.

**Call shape [`f_readdir`](../fs.lm2#L1385):**

```lm2
fs\fatfs\f_readdir(input_dp input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) · [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) · [ff.c:4817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4817) · [ff.c:4818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4818)


<a id="method-capi_88250c5e2d917287"></a>
## `f_rename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path_old` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the object name to be renamed |
| `path_new` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the new name |

```c
FRESULT f_rename ( const TCHAR * path_old , const TCHAR * path_new )
```

Rename/Move a file or directory

**Native result:** `FRESULT`.

**Call shape [`f_rename`](../fs.lm2#L1137):**

```lm2
fs\fatfs\f_rename(input_path_old input_path_new)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) · [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) · [ff.c:5268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5268) · [ff.c:5267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5267)


<a id="method-capi_162b2d1a5b8bec64"></a>
## `f_setcp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `c.WORD` | Value to be set as active code page |

```c
FRESULT f_setcp ( WORD cp )
```

Set current code page

**Native result:** `FRESULT`.

**Call shape [`f_setcp`](../fs.lm2#L1114):**

```lm2
fs\fatfs\f_setcp(input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) · [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) · [ff.c:7233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7233)


<a id="method-capi_f44ffb14ab3399f1"></a>
## `f_setlabel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Volume label to set with heading logical drive number |

```c
FRESULT f_setlabel ( const TCHAR * label )
```

Set volume label

**Native result:** `FRESULT`.

**Call shape [`f_setlabel`](../fs.lm2#L1125):**

```lm2
fs\fatfs\f_setlabel(input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) · [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) · [ff.c:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5609)


<a id="method-capi_04909a77c6946780"></a>
## `f_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the file path |
| `fno` | `@c.FILINFO` | Pointer to file information to return |

```c
FRESULT f_stat ( const TCHAR * path , FILINFO * fno )
```

Get file status

**Native result:** `FRESULT`.

**Call shape [`f_stat`](../fs.lm2#L1337):**

```lm2
fs\fatfs\f_stat(input_path input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) · [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) · [ff.c:4909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4909) · [ff.c:4908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4908)


<a id="method-capi_70c715ab40f8b4d8"></a>
## `f_sync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Open file to be synced |

```c
FRESULT f_sync ( FIL * fp )
```

Flush cached data of the writing file

**Native result:** `FRESULT`.

**Call shape [`f_sync`](../fs.lm2#L1587):**

```lm2
fs\fatfs\f_sync(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) · [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) · [ff.c:4224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4224)


<a id="method-capi_414c58f1bb7b512d"></a>
## `f_truncate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Pointer to the file object |

```c
FRESULT f_truncate ( FIL * fp )
```

Truncate the file

**Native result:** `FRESULT`.

**Call shape [`f_truncate`](../fs.lm2#L1593):**

```lm2
fs\fatfs\f_truncate(input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) · [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) · [ff.c:5042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5042)


<a id="method-capi_cb32b6184aa1540f"></a>
## `f_unlink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the file or directory path |

```c
FRESULT f_unlink ( const TCHAR * path )
```

Delete an existing file or directory

**Native result:** `FRESULT`.

**Call shape [`f_unlink`](../fs.lm2#L1165):**

```lm2
fs\fatfs\f_unlink(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) · [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) · [ff.c:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5093)


<a id="method-capi_423a51211db1ed86"></a>
## `f_utime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `c.lmx_storage_extra_fatfs_readonly_TCHAR_db3171fe6f` | Pointer to the file/directory name |
| `fno` | `c.lmx_storage_extra_fatfs_readonly_FILINFO_e71a4652aa` | Timestamp to be set |

```c
FRESULT f_utime ( const TCHAR * path , const FILINFO * fno )
```

Change timestamp of a file/dir

**Native result:** `FRESULT`.

**Call shape [`f_utime`](../fs.lm2#L1296):**

```lm2
fs\fatfs\f_utime(input_path input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) · [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) · [ff.c:5441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5441) · [ff.c:5440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5440)


<a id="method-capi_39ebf2fc77beda30"></a>
## `f_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@c.FIL` | Open file to be written |
| `buff` | `c.lmx_storage_extra_fatfs_readonly_void_e41798ccbd` | Data to be written |
| `btw` | `c.UINT` | Number of bytes to write |
| `bw` | `@c.UINT` | Number of bytes written |

```c
FRESULT f_write ( FIL * fp , const void * buff , UINT btw , UINT * bw )
```

Write data to the file

**Native result:** `FRESULT`.

**Call shape [`f_write`](../fs.lm2#L1494):**

```lm2
fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) · [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) · [ff.c:4105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4105) · [ff.c:4104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4104) · [ff.c:4106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4106) · [ff.c:4103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4103)


<a id="method-capi_16f5f86e9828ccbc"></a>
## `ff_memalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msize` | `c.UINT` | Number of bytes to allocate |

```c
void * ff_memalloc ( UINT msize )
```

Allocate memory block

**Native result:** `void *`.

**Call shape [`ff_memalloc`](../fs.lm2#L1103):**

```lm2
fs\fatfs\ff_memalloc(input_msize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) · [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) · [ffsystem.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L18)


<a id="method-capi_db041e9eb754e70b"></a>
## `ff_memfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mblock` | `@` | Pointer to the memory block to free (no effect if null) |

```c
void ff_memfree ( void * mblock )
```

Free memory block

**Native result:** `void`.

**Call shape [`ff_memfree`](../fs.lm2#L1559):**

```lm2
fs\fatfs\ff_memfree(input_mblock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) · [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) · [ffsystem.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L26)


<a id="method-capi_70763e2c8a569165"></a>
## `ff_mutex_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

```c
int ff_mutex_create ( int vol )
```

Create a sync object

**Native result:** `int`.

**Call shape [`ff_mutex_create`](../fs.lm2#L1176):**

```lm2
fs\fatfs\ff_mutex_create(input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) · [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) · [ffsystem.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L80)


<a id="method-capi_20112cada1e07768"></a>
## `ff_mutex_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

```c
void ff_mutex_delete ( int vol )
```

Delete a sync object

**Native result:** `void`.

**Call shape [`ff_mutex_delete`](../fs.lm2#L1191):**

```lm2
fs\fatfs\ff_mutex_delete(input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) · [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) · [ffsystem.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L121)


<a id="method-capi_c9bc79d5ae9498a9"></a>
## `ff_mutex_give`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

```c
void ff_mutex_give ( int vol )
```

Unlock sync object

**Native result:** `void`.

**Call shape [`ff_mutex_give`](../fs.lm2#L1197):**

```lm2
fs\fatfs\ff_mutex_give(input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) · [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) · [ffsystem.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L186)


<a id="method-capi_399423854342c596"></a>
## `ff_mutex_take`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vol` | `int` | Mutex ID: Volume mutex (0 to FF_VOLUMES - 1) or system mutex (FF_VOLUMES) |

```c
int ff_mutex_take ( int vol )
```

Lock sync object

**Native result:** `int`.

**Call shape [`ff_mutex_take`](../fs.lm2#L1182):**

```lm2
fs\fatfs\ff_mutex_take(input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) · [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) · [ffsystem.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L153)


<a id="method-capi_a0eb8380a2094c06"></a>
## `ff_oem2uni`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oem` | `c.WCHAR` | OEM code to be converted (DBC if >=0x100) |
| `cp` | `c.WORD` | Code page for the conversion |

```c
WCHAR ff_oem2uni ( WCHAR oem , WORD cp )
```

LFN support functions (defined in ffunicode.c)

**Native result:** `WCHAR`.

**Call shape [`ff_oem2uni`](../fs.lm2#L1251):**

```lm2
fs\fatfs\ff_oem2uni(input_oem input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L382) · [ff.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L385) · [ffunicode.c:10760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10760) · [ffunicode.c:10759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10759)


<a id="method-capi_97db878b74e3c424"></a>
## `ff_uni2oem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uni` | `c.DWORD` | UTF-16 encoded character to be converted |
| `cp` | `c.WORD` | Code page for the conversion |

```c
WCHAR ff_uni2oem ( DWORD uni , WORD cp )
```

Unicode to OEM code conversion

**Native result:** `WCHAR`.

**Call shape [`ff_uni2oem`](../fs.lm2#L1225):**

```lm2
fs\fatfs\ff_uni2oem(input_uni input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) · [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) · [ffunicode.c:10737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10737) · [ffunicode.c:10736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10736)


<a id="method-capi_234f37c346faef77"></a>
## `ff_wtoupper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uni` | `c.DWORD` | Unicode code point to be up-converted |

```c
DWORD ff_wtoupper ( DWORD uni )
```

Unicode upper-case conversion

**Native result:** `DWORD`.

**Call shape [`ff_wtoupper`](../fs.lm2#L1092):**

```lm2
fs\fatfs\ff_wtoupper(input_uni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) · [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) · [ffunicode.c:10781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10781)


<a id="method-capi_6ece739b2b358b5c"></a>
## `get_fattime`

### Arguments

No arguments.

```c
DWORD get_fattime ( void )
```

RTC function (provided by user)

**Native result:** `DWORD`.

**Call shape [`get_fattime`](../fs.lm2#L1549):**

```lm2
fs\fatfs\get_fattime()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [ff.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L376) · [ff.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L378)
