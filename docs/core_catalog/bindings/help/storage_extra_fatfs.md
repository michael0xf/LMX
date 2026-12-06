# storage_extra:fatfs — method reference

Pinned source version: `R0.16 + official patch 1 + patch 2 (2026-07-10) + official compact Unicode source`. License: LicenseRef-FatFs-ChaN.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_294fd1e9db8023cd"></a>
## `disk_initialize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Parameter of the source C declaration. |

```c
DSTATUS disk_initialize ( BYTE pdrv )
```

Prototypes for disk control functions

**Native result:** `DSTATUS`.

**Call form:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L26) · [diskio.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L29)


<a id="method-capi_f3e0a702e5211500"></a>
## `disk_ioctl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Parameter of the source C declaration. |
| `cmd` | `BYTE` | Parameter of the source C declaration. |
| `buff` | `void *` | Parameter of the source C declaration. |

```c
DRESULT disk_ioctl ( BYTE pdrv , BYTE cmd , void * buff )
```

**Native result:** `DRESULT`.

**Call form:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_53c49a3680375bd3"></a>
## `disk_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Parameter of the source C declaration. |
| `buff` | `BYTE *` | Parameter of the source C declaration. |
| `sector` | `LBA_t` | Parameter of the source C declaration. |
| `count` | `UINT` | Parameter of the source C declaration. |

```c
DRESULT disk_read ( BYTE pdrv , BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Call form:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L31)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0445fa7edc9e5266"></a>
## `disk_status`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Parameter of the source C declaration. |

```c
DSTATUS disk_status ( BYTE pdrv )
```

**Native result:** `DSTATUS`.

**Call form:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7de8397035465e24"></a>
## `disk_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Parameter of the source C declaration. |
| `buff` | `const BYTE *` | Parameter of the source C declaration. |
| `sector` | `LBA_t` | Parameter of the source C declaration. |
| `count` | `UINT` | Parameter of the source C declaration. |

```c
DRESULT disk_write ( BYTE pdrv , const BYTE * buff , LBA_t sector , UINT count )
```

**Native result:** `DRESULT`.

**Call form:** application/port-owned hook requires an explicit owner implementation

Source: [diskio.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f577d9c0633b09c8"></a>
## `f_chdir`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_chdir ( const TCHAR * path )
```

Change current directory

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_chdir(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) · [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341)


<a id="method-capi_bd2f150a1217df5d"></a>
## `f_chdrive`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_chdrive ( const TCHAR * path )
```

Change current drive

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_chdrive(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) · [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342)


<a id="method-capi_cede3b1efc930057"></a>
## `f_chmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `attr` | `BYTE` | Parameter of the source C declaration. |
| `mask` | `BYTE` | Parameter of the source C declaration. |

```c
FRESULT f_chmod ( const TCHAR * path , BYTE attr , BYTE mask )
```

Change attribute of a file/dir

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_chmod(path := input_path; attr := input_attr; mask := input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) · [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339)


<a id="method-capi_40d9de916f340e83"></a>
## `f_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |

```c
FRESULT f_close ( FIL * fp )
```

Close an open file object

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_close(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) · [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324)


<a id="method-capi_1ba4f53c16859693"></a>
## `f_closedir`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dp` | `DIR *` | Parameter of the source C declaration. |

```c
FRESULT f_closedir ( DIR * dp )
```

Close an open directory

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_closedir(dp := input_dp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) · [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331)


<a id="method-capi_d54c3636327add94"></a>
## `f_expand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |
| `fsz` | `FSIZE_t` | Parameter of the source C declaration. |
| `opt` | `BYTE` | Parameter of the source C declaration. |

```c
FRESULT f_expand ( FIL * fp , FSIZE_t fsz , BYTE opt )
```

Allocate a contiguous block to the file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_expand(fp := input_fp; fsz := input_fsz; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) · [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348)


<a id="method-capi_ac57f737ccf36558"></a>
## `f_fdisk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pdrv` | `BYTE` | Parameter of the source C declaration. |
| `ptbl` | `const LBA_t [ ]` | Parameter of the source C declaration. |
| `work` | `void *` | Parameter of the source C declaration. |

```c
FRESULT f_fdisk ( BYTE pdrv , const LBA_t ptbl [ ] , void * work )
```

Divide a physical drive into some partitions

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_fdisk(pdrv := input_pdrv; ptbl := input_ptbl; work := input_work)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) · [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351)


<a id="method-capi_8ec1ca3dd8b399b6"></a>
## `f_findfirst`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dp` | `DIR *` | Parameter of the source C declaration. |
| `fno` | `FILINFO *` | Parameter of the source C declaration. |
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `pattern` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_findfirst ( DIR * dp , FILINFO * fno , const TCHAR * path , const TCHAR * pattern )
```

Find first file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_findfirst(dp := input_dp; fno := input_fno; path := input_path; pattern := input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) · [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333)


<a id="method-capi_b63876a51434d249"></a>
## `f_findnext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dp` | `DIR *` | Parameter of the source C declaration. |
| `fno` | `FILINFO *` | Parameter of the source C declaration. |

```c
FRESULT f_findnext ( DIR * dp , FILINFO * fno )
```

Find next file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_findnext(dp := input_dp; fno := input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) · [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334)


<a id="method-capi_b164a46a855ab0ee"></a>
## `f_forward`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |
| `func` | `UINT ( * ) ( const BYTE * , UINT )` | Parameter of the source C declaration. |
| `btf` | `UINT` | Parameter of the source C declaration. |
| `bf` | `UINT *` | Parameter of the source C declaration. |

```c
FRESULT f_forward ( FIL * fp , UINT ( * func ) ( const BYTE * , UINT ) , UINT btf , UINT * bf )
```

Forward data to the stream

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_forward(fp := input_fp; func := input_func; btf := input_btf; bf := input_bf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) · [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347)


<a id="method-capi_7191cb83e00d0cab"></a>
## `f_getcwd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buff` | `TCHAR *` | Parameter of the source C declaration. |
| `len` | `UINT` | Parameter of the source C declaration. |

```c
FRESULT f_getcwd ( TCHAR * buff , UINT len )
```

Get current directory

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_getcwd(buff := input_buff; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) · [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343)


<a id="method-capi_161f538904957afb"></a>
## `f_getfree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `nclst` | `DWORD *` | Parameter of the source C declaration. |
| `fatfs` | `FATFS * *` | Parameter of the source C declaration. |

```c
FRESULT f_getfree ( const TCHAR * path , DWORD * nclst , FATFS * * fatfs )
```

Get number of free clusters on the drive

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_getfree(path := input_path; nclst := input_nclst; fatfs := input_fatfs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) · [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344)


<a id="method-capi_eeab82ac7969cd42"></a>
## `f_getlabel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `label` | `TCHAR *` | Parameter of the source C declaration. |
| `vsn` | `DWORD *` | Parameter of the source C declaration. |

```c
FRESULT f_getlabel ( const TCHAR * path , TCHAR * label , DWORD * vsn )
```

Get volume label

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_getlabel(path := input_path; label := input_label; vsn := input_vsn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) · [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345)


<a id="method-capi_0f9485a2f0b0de64"></a>
## `f_gets`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buff` | `TCHAR *` | Parameter of the source C declaration. |
| `len` | `int` | Parameter of the source C declaration. |
| `fp` | `FIL *` | Parameter of the source C declaration. |

```c
TCHAR * f_gets ( TCHAR * buff , int len , FIL * fp )
```

Get a string from the file

**Native result:** `TCHAR *`.

**Call shape:**

```lm2
fs\fatfs\f_gets(buff := input_buff; len := input_len; fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) · [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356)


<a id="method-capi_52fdb19ad85e85a2"></a>
## `f_lseek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |
| `ofs` | `FSIZE_t` | Parameter of the source C declaration. |

```c
FRESULT f_lseek ( FIL * fp , FSIZE_t ofs )
```

Move file pointer of the file object

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_lseek(fp := input_fp; ofs := input_ofs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) · [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327)


<a id="method-capi_749028598b9b9a9c"></a>
## `f_mkdir`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_mkdir ( const TCHAR * path )
```

Create a sub directory

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_mkdir(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) · [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335)


<a id="method-capi_3ba4962843481532"></a>
## `f_mkfs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `opt` | `const MKFS_PARM *` | Parameter of the source C declaration. |
| `work` | `void *` | Parameter of the source C declaration. |
| `len` | `UINT` | Parameter of the source C declaration. |

```c
FRESULT f_mkfs ( const TCHAR * path , const MKFS_PARM * opt , void * work , UINT len )
```

Create a FAT volume

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_mkfs(path := input_path; opt := input_opt; work := input_work; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) · [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350)


<a id="method-capi_3d0c9226b48a115f"></a>
## `f_mount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fs` | `FATFS *` | Parameter of the source C declaration. |
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `opt` | `BYTE` | Parameter of the source C declaration. |

```c
FRESULT f_mount ( FATFS * fs , const TCHAR * path , BYTE opt )
```

Mount/Unmount a logical drive

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_mount(fs := input_fs; path := input_path; opt := input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) · [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349)


<a id="method-capi_9e5d0e73fde725df"></a>
## `f_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `mode` | `BYTE` | Parameter of the source C declaration. |

```c
FRESULT f_open ( FIL * fp , const TCHAR * path , BYTE mode )
```

Open or create a file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_open(fp := input_fp; path := input_path; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) · [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323)


<a id="method-capi_8f202c6ecdab47c7"></a>
## `f_opendir`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dp` | `DIR *` | Parameter of the source C declaration. |
| `path` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_opendir ( DIR * dp , const TCHAR * path )
```

Open a directory

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_opendir(dp := input_dp; path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) · [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330)


<a id="method-capi_2dd15c3e258451ba"></a>
## `f_printf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |
| `str` | `const TCHAR *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
int f_printf ( FIL * fp , const TCHAR * str , ... )
```

Put a formatted string to the file

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) · [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355)


<a id="method-capi_0a164f301bf89b8c"></a>
## `f_putc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `TCHAR` | Parameter of the source C declaration. |
| `fp` | `FIL *` | Parameter of the source C declaration. |

```c
int f_putc ( TCHAR c , FIL * fp )
```

Put a character to the file

**Native result:** `int`.

**Call shape:**

```lm2
fs\fatfs\f_putc(c := input_c; fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) · [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353)


<a id="method-capi_d1566d0689001688"></a>
## `f_puts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const TCHAR *` | Parameter of the source C declaration. |
| `cp` | `FIL *` | Parameter of the source C declaration. |

```c
int f_puts ( const TCHAR * str , FIL * cp )
```

Put a string to the file

**Native result:** `int`.

**Call shape:**

```lm2
fs\fatfs\f_puts(str := input_str; cp := input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) · [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354)


<a id="method-capi_59fbb6e1ff4223b9"></a>
## `f_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |
| `buff` | `void *` | Parameter of the source C declaration. |
| `btr` | `UINT` | Parameter of the source C declaration. |
| `br` | `UINT *` | Parameter of the source C declaration. |

```c
FRESULT f_read ( FIL * fp , void * buff , UINT btr , UINT * br )
```

Read data from the file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_read(fp := input_fp; buff := input_buff; btr := input_btr; br := input_br)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) · [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325)


<a id="method-capi_4d5f0efef7654c48"></a>
## `f_readdir`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dp` | `DIR *` | Parameter of the source C declaration. |
| `fno` | `FILINFO *` | Parameter of the source C declaration. |

```c
FRESULT f_readdir ( DIR * dp , FILINFO * fno )
```

Read a directory item

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_readdir(dp := input_dp; fno := input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) · [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332)


<a id="method-capi_88250c5e2d917287"></a>
## `f_rename`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path_old` | `const TCHAR *` | Parameter of the source C declaration. |
| `path_new` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_rename ( const TCHAR * path_old , const TCHAR * path_new )
```

Rename/Move a file or directory

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_rename(path_old := input_path_old; path_new := input_path_new)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) · [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337)


<a id="method-capi_162b2d1a5b8bec64"></a>
## `f_setcp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cp` | `WORD` | Parameter of the source C declaration. |

```c
FRESULT f_setcp ( WORD cp )
```

Set current code page

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_setcp(cp := input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) · [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352)


<a id="method-capi_f44ffb14ab3399f1"></a>
## `f_setlabel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `label` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_setlabel ( const TCHAR * label )
```

Set volume label

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_setlabel(label := input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) · [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346)


<a id="method-capi_04909a77c6946780"></a>
## `f_stat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `fno` | `FILINFO *` | Parameter of the source C declaration. |

```c
FRESULT f_stat ( const TCHAR * path , FILINFO * fno )
```

Get file status

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_stat(path := input_path; fno := input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) · [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338)


<a id="method-capi_70c715ab40f8b4d8"></a>
## `f_sync`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |

```c
FRESULT f_sync ( FIL * fp )
```

Flush cached data of the writing file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_sync(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) · [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329)


<a id="method-capi_414c58f1bb7b512d"></a>
## `f_truncate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |

```c
FRESULT f_truncate ( FIL * fp )
```

Truncate the file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_truncate(fp := input_fp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) · [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328)


<a id="method-capi_cb32b6184aa1540f"></a>
## `f_unlink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |

```c
FRESULT f_unlink ( const TCHAR * path )
```

Delete an existing file or directory

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_unlink(path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) · [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336)


<a id="method-capi_423a51211db1ed86"></a>
## `f_utime`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `path` | `const TCHAR *` | Parameter of the source C declaration. |
| `fno` | `const FILINFO *` | Parameter of the source C declaration. |

```c
FRESULT f_utime ( const TCHAR * path , const FILINFO * fno )
```

Change timestamp of a file/dir

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_utime(path := input_path; fno := input_fno)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) · [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340)


<a id="method-capi_39ebf2fc77beda30"></a>
## `f_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FIL *` | Parameter of the source C declaration. |
| `buff` | `const void *` | Parameter of the source C declaration. |
| `btw` | `UINT` | Parameter of the source C declaration. |
| `bw` | `UINT *` | Parameter of the source C declaration. |

```c
FRESULT f_write ( FIL * fp , const void * buff , UINT btw , UINT * bw )
```

Write data to the file

**Native result:** `FRESULT`.

**Call shape:**

```lm2
fs\fatfs\f_write(fp := input_fp; buff := input_buff; btw := input_btw; bw := input_bw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) · [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326)


<a id="method-capi_16f5f86e9828ccbc"></a>
## `ff_memalloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `msize` | `UINT` | Parameter of the source C declaration. |

```c
void * ff_memalloc ( UINT msize )
```

Allocate memory block

**Native result:** `void *`.

**Call shape:**

```lm2
fs\fatfs\ff_memalloc(msize := input_msize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) · [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394)


<a id="method-capi_db041e9eb754e70b"></a>
## `ff_memfree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mblock` | `void *` | Parameter of the source C declaration. |

```c
void ff_memfree ( void * mblock )
```

Free memory block

**Native result:** `void`.

**Call shape:**

```lm2
fs\fatfs\ff_memfree(mblock := input_mblock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) · [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395)


<a id="method-capi_70763e2c8a569165"></a>
## `ff_mutex_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vol` | `int` | Parameter of the source C declaration. |

```c
int ff_mutex_create ( int vol )
```

Create a sync object

**Native result:** `int`.

**Call shape:**

```lm2
fs\fatfs\ff_mutex_create(vol := input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) · [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398)


<a id="method-capi_20112cada1e07768"></a>
## `ff_mutex_delete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vol` | `int` | Parameter of the source C declaration. |

```c
void ff_mutex_delete ( int vol )
```

Delete a sync object

**Native result:** `void`.

**Call shape:**

```lm2
fs\fatfs\ff_mutex_delete(vol := input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) · [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399)


<a id="method-capi_c9bc79d5ae9498a9"></a>
## `ff_mutex_give`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vol` | `int` | Parameter of the source C declaration. |

```c
void ff_mutex_give ( int vol )
```

Unlock sync object

**Native result:** `void`.

**Call shape:**

```lm2
fs\fatfs\ff_mutex_give(vol := input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) · [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401)


<a id="method-capi_399423854342c596"></a>
## `ff_mutex_take`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vol` | `int` | Parameter of the source C declaration. |

```c
int ff_mutex_take ( int vol )
```

Lock sync object

**Native result:** `int`.

**Call shape:**

```lm2
fs\fatfs\ff_mutex_take(vol := input_vol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) · [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400)


<a id="method-capi_a0eb8380a2094c06"></a>
## `ff_oem2uni`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `oem` | `WCHAR` | Parameter of the source C declaration. |
| `cp` | `WORD` | Parameter of the source C declaration. |

```c
WCHAR ff_oem2uni ( WCHAR oem , WORD cp )
```

LFN support functions (defined in ffunicode.c)

**Native result:** `WCHAR`.

**Call shape:**

```lm2
fs\fatfs\ff_oem2uni(oem := input_oem; cp := input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L382) · [ff.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L385)


<a id="method-capi_97db878b74e3c424"></a>
## `ff_uni2oem`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uni` | `DWORD` | Parameter of the source C declaration. |
| `cp` | `WORD` | Parameter of the source C declaration. |

```c
WCHAR ff_uni2oem ( DWORD uni , WORD cp )
```

Unicode to OEM code conversion

**Native result:** `WCHAR`.

**Call shape:**

```lm2
fs\fatfs\ff_uni2oem(uni := input_uni; cp := input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) · [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386)


<a id="method-capi_234f37c346faef77"></a>
## `ff_wtoupper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `uni` | `DWORD` | Parameter of the source C declaration. |

```c
DWORD ff_wtoupper ( DWORD uni )
```

Unicode upper-case conversion

**Native result:** `DWORD`.

**Call shape:**

```lm2
fs\fatfs\ff_wtoupper(uni := input_uni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) · [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387)


<a id="method-capi_6ece739b2b358b5c"></a>
## `get_fattime`

### Arguments

No arguments.

```c
DWORD get_fattime ( void )
```

RTC function (provided by user)

**Native result:** `DWORD`.

**Call shape:**

```lm2
fs\fatfs\get_fattime()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [ff.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L376) · [ff.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L378)
