# knowledge_extra:libtiff — method reference

Pinned source version: `4.7.2`. License: TIFF permissive license and Berkeley permissive notices with acknowledgment requirement for LZW; port/getopt BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_eeec952f04222238"></a>
## `LogL10fromY`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `double` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
extern int LogL10fromY ( double , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\LogL10fromY(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L630)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5bc24f63861b7ce"></a>
## `LogL10toY`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |

```c
extern double LogL10toY ( int )
```

**Native result:** `double`.

**LMX example:**

```lm2
image\tiff\libtiff\LogL10toY(0)
```

Source-grounded example from the component help. Expected result: 0.0. Execution: NOT_RUN.

**Call shape:**

```lm2
image\tiff\libtiff\LogL10toY(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L617)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a8196a96eae671d"></a>
## `LogL16fromY`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `double` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
extern int LogL16fromY ( double , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\LogL16fromY(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L629)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4fca2cdd7ed0edba"></a>
## `LogL16toY`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |

```c
extern double LogL16toY ( int )
```

**Native result:** `double`.

**Call shape:**

```lm2
image\tiff\libtiff\LogL16toY(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L616)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5db8d9a7cc3299ac"></a>
## `LogLuv24fromXYZ`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
extern uint32_t LogLuv24fromXYZ ( float * , int )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\LogLuv24fromXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L632)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_106d81dd4e0dadd6"></a>
## `LogLuv24toXYZ`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |
| `arg2` | `float *` | Parameter of the source C declaration. |

```c
extern void LogLuv24toXYZ ( uint32_t , float * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\LogLuv24toXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L620)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f4445094569745d7"></a>
## `LogLuv32fromXYZ`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
extern uint32_t LogLuv32fromXYZ ( float * , int )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\LogLuv32fromXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L633)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5694797d6f607801"></a>
## `LogLuv32toXYZ`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Parameter of the source C declaration. |
| `arg2` | `float *` | Parameter of the source C declaration. |

```c
extern void LogLuv32toXYZ ( uint32_t , float * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\LogLuv32toXYZ(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L621)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dca1c65fad6c17d4"></a>
## `TIFFAccessTagMethods`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFTagMethods * TIFFAccessTagMethods ( TIFF * )
```

* This provides read/write access to the TIFFTagMethods within the TIFF * structure to application code without giving access to the private * TIFF structure.

**Native result:** `TIFFTagMethods *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFAccessTagMethods(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_extension.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L53) · [tiffio.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L380)


<a id="method-capi_2a83eef3b8fde6e7"></a>
## `TIFFCIELabToRGBInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFCIELabToRGB *` | Parameter of the source C declaration. |
| `arg2` | `const TIFFDisplay *` | Parameter of the source C declaration. |
| `arg3` | `float *` | Parameter of the source C declaration. |

```c
extern int TIFFCIELabToRGBInit ( TIFFCIELabToRGB * , const TIFFDisplay * , float * )
```

Allocate conversion state structures and make look_up tables for the Yr,Yb,Yg <=> r,g,b conversions.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCIELabToRGBInit(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_color.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L131) · [tiffio.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L637)


<a id="method-capi_600338a7ca3e5721"></a>
## `TIFFCIELabToXYZ`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFCIELabToRGB *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |
| `arg4` | `int32_t` | Parameter of the source C declaration. |
| `arg5` | `float *` | Parameter of the source C declaration. |
| `arg6` | `float *` | Parameter of the source C declaration. |
| `arg7` | `float *` | Parameter of the source C declaration. |

```c
extern void TIFFCIELabToXYZ ( TIFFCIELabToRGB * , uint32_t , int32_t , int32_t , float * , float * , float * )
```

Convert color value from the CIE L*a*b* 1976 space to CIE XYZ.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCIELabToXYZ(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_color.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L40) · [tiffio.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L639)


<a id="method-capi_d7d9a70488e0fc69"></a>
## `TIFFCheckTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `x` | `uint32_t` | Parameter of the source C declaration. |
| `y` | `uint32_t` | Parameter of the source C declaration. |
| `z` | `uint32_t` | Parameter of the source C declaration. |
| `s` | `uint16_t` | Parameter of the source C declaration. |

```c
extern int TIFFCheckTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Check an (x,y,z,s) coordinate against the image bounds.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCheckTile(tif := input_tif; x := input_x; y := input_y; z := input_z; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_tile.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L105) · [tiffio.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L559)


<a id="method-capi_5ee4b887845d9bf6"></a>
## `TIFFCheckpointDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFCheckpointDirectory ( TIFF * )
```

Similar to TIFFWriteDirectory(), writes the directory out but leaves all data structures in memory so that it can be written again. This will make a partially written TIFF file readable before it is successfully completed/closed.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCheckpointDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirwrite.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L286) · [tiffio.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L458)


<a id="method-capi_dbb674a8e648e521"></a>
## `TIFFCleanup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | A TIFF pointer. |

```c
extern void TIFFCleanup ( TIFF * tif )
```

Auxiliary function to free the TIFF structure. Given structure will be completely freed, so you should save opened file handle and pointer to the close procedure in external variables before calling _TIFFCleanup(), if you will need these ones to close the file.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCleanup(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_close.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L35) · [tiffio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L384)


<a id="method-capi_af73a2540ee87539"></a>
## `TIFFClientOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `thandle_t` | Parameter of the source C declaration. |
| `arg4` | `TIFFReadWriteProc` | Parameter of the source C declaration. |
| `arg5` | `TIFFReadWriteProc` | Parameter of the source C declaration. |
| `arg6` | `TIFFSeekProc` | Parameter of the source C declaration. |
| `arg7` | `TIFFCloseProc` | Parameter of the source C declaration. |
| `arg8` | `TIFFSizeProc` | Parameter of the source C declaration. |
| `arg9` | `TIFFMapFileProc` | Parameter of the source C declaration. |
| `arg10` | `TIFFUnmapFileProc` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFClientOpen ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc )
```

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFClientOpen(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L547)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3ef190a6aebffb71"></a>
## `TIFFClientOpenExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `thandle_t` | Parameter of the source C declaration. |
| `arg4` | `TIFFReadWriteProc` | Parameter of the source C declaration. |
| `arg5` | `TIFFReadWriteProc` | Parameter of the source C declaration. |
| `arg6` | `TIFFSeekProc` | Parameter of the source C declaration. |
| `arg7` | `TIFFCloseProc` | Parameter of the source C declaration. |
| `arg8` | `TIFFSizeProc` | Parameter of the source C declaration. |
| `arg9` | `TIFFMapFileProc` | Parameter of the source C declaration. |
| `arg10` | `TIFFUnmapFileProc` | Parameter of the source C declaration. |
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFClientOpenExt ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFClientOpenExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10; opts := input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L551)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4cedcf31d41fe72"></a>
## `TIFFClientdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern thandle_t TIFFClientdata ( TIFF * )
```

Return open file's clientdata.

**Native result:** `thandle_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFClientdata(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L832) · [tiffio.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L417)


<a id="method-capi_29dfd2be8f6a5fce"></a>
## `TIFFClose`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | A TIFF pointer. |

```c
extern void TIFFClose ( TIFF * tif )
```

Close a previously opened TIFF file.

TIFFClose closes a file that was previously opened with TIFFOpen().
Any buffered data are flushed to the file, including the contents of
the current directory (if modified); and all resources are reclaimed.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFClose(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_close.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L145) · [tiffio.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L385)


<a id="method-capi_843d1824801f5d1f"></a>
## `TIFFComputeStrip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint16_t` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFComputeStrip ( TIFF * , uint32_t , uint16_t )
```

Compute which strip a (row,sample) value is in.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFComputeStrip(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L32) · [tiffio.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L566)


<a id="method-capi_e7ff8f0f575ff3c8"></a>
## `TIFFComputeTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `x` | `uint32_t` | Parameter of the source C declaration. |
| `y` | `uint32_t` | Parameter of the source C declaration. |
| `z` | `uint32_t` | Parameter of the source C declaration. |
| `s` | `uint16_t` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFComputeTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Compute which tile an (x,y,z,s) value is in.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFComputeTile(tif := input_tif; x := input_x; y := input_y; z := input_z; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_tile.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L32) · [tiffio.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L557)


<a id="method-capi_6bf1c0aec1268038"></a>
## `TIFFCreateCustomDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `const TIFFFieldArray *` | Parameter of the source C declaration. |

```c
extern int TIFFCreateCustomDirectory ( TIFF * , const TIFFFieldArray * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCreateCustomDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L446)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23b071c619d9eab0"></a>
## `TIFFCreateDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFCreateDirectory ( TIFF * )
```

Setup for a new directory. Should we automatically call TIFFWriteDirectory() if the current one is dirty?

The newly created directory will not exist on the file till
TIFFWriteDirectory(), TIFFFlush() or TIFFClose() is called.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCreateDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1723) · [tiffio.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L445)


<a id="method-capi_5a11271476b2fbd4"></a>
## `TIFFCreateEXIFDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFCreateEXIFDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCreateEXIFDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L447)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_38b3ee78405a08cc"></a>
## `TIFFCreateGPSDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFCreateGPSDirectory ( TIFF * )
```

Creates the EXIF GPS custom directory

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCreateGPSDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1774) · [tiffio.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L448)


<a id="method-capi_20a04f8ee4e0230f"></a>
## `TIFFCurrentDirOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFCurrentDirOffset ( TIFF * )
```

Return file offset of the current directory.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCurrentDirOffset(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2257) · [tiffio.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L437)


<a id="method-capi_868688993e9bc2fe"></a>
## `TIFFCurrentDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern tdir_t TIFFCurrentDirectory ( TIFF * )
```

Return index of the current directory.

**Native result:** `tdir_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCurrentDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L873) · [tiffio.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L435)


<a id="method-capi_7887e78c9af88c88"></a>
## `TIFFCurrentRow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFCurrentRow ( TIFF * )
```

Return current row being read/written.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCurrentRow(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L868) · [tiffio.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L434)


<a id="method-capi_30d158839436359e"></a>
## `TIFFCurrentStrip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFCurrentStrip ( TIFF * )
```

Return current strip.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCurrentStrip(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L878) · [tiffio.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L438)


<a id="method-capi_271b4d4a42e5ff5b"></a>
## `TIFFCurrentTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFCurrentTile ( TIFF * tif )
```

Return current tile.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFCurrentTile(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L883) · [tiffio.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L439)


<a id="method-capi_b8fc4b2cb6320a09"></a>
## `TIFFDataWidth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFDataType` | Parameter of the source C declaration. |

```c
extern int TIFFDataWidth ( TIFFDataType )
```

table of tag datatype widths within TIFF file.

Return size of TIFFDataType within TIFF-file in bytes

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFDataWidth(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirinfo.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L692) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588)


<a id="method-capi_7f9680242e78a362"></a>
## `TIFFDefaultStripSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `request` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFDefaultStripSize ( TIFF * tif , uint32_t request )
```

Compute a default strip size based on the image characteristics and a requested value. If the request is <1 then we choose a strip size according to certain heuristics.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFDefaultStripSize(tif := input_tif; request := input_request)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L246) · [tiffio.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L413)


<a id="method-capi_b1cf2f88c39b7d4e"></a>
## `TIFFDefaultTileSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint32_t *` | Parameter of the source C declaration. |

```c
extern void TIFFDefaultTileSize ( TIFF * , uint32_t * , uint32_t * )
```

Compute a default tile size based on the image characteristics and a requested value. If a request is <1 then we choose a size according to certain heuristics.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFDefaultTileSize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_tile.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L254) · [tiffio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L414)


<a id="method-capi_3f451298305ee3fb"></a>
## `TIFFDeferStrileArrayWriting`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFDeferStrileArrayWriting ( TIFF * )
```

This is an advanced writing function that must be used in a particular sequence, and generally together with TIFFForceStrileArrayWriting(), to make its intended effect. Its aim is to modify the location where the [Strip/Tile][Offsets/ByteCounts] arrays are located in the file. More precisely, when TIFFWriteCheck() will be called, the tag entries for those arrays will be written with type = count = offset = 0 as a temporary value.

Its effect is only valid for the current directory, and before
TIFFWriteDirectory() is first called, and  will be reset when
changing directory.

The typical sequence of calls is:
TIFFOpen()
[ TIFFCreateDirectory(tif) ]
Set fields with calls to TIFFSetField(tif, ...)
TIFFDeferStrileArrayWriting(tif)
TIFFWriteCheck(tif, ...)
TIFFWriteDirectory(tif)
... potentially create other directories and come back to the above directory
TIFFForceStrileArrayWriting(tif): emit the arrays at the end of file

Returns 1 in case of success, 0 otherwise.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFDeferStrileArrayWriting(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirwrite.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L243) · [tiffio.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L460)


<a id="method-capi_e592f8646a758913"></a>
## `TIFFError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern void TIFFError ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L498)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44446e60d02774c0"></a>
## `TIFFErrorExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `thandle_t` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern void TIFFErrorExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41497ac628389a63"></a>
## `TIFFErrorExtR`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern void TIFFErrorExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L513)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b679ebb18f145e9c"></a>
## `TIFFFdOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFFdOpen ( int , const char * , const char * )
```

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFdOpen(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L544)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_409086e7d13acead"></a>
## `TIFFFdOpenExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFFdOpenExt ( int , const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFdOpenExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; opts := input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L545)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b670b232d17c9f4"></a>
## `TIFFFieldDataType`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern TIFFDataType TIFFFieldDataType ( const TIFFField * )
```

**Native result:** `TIFFDataType`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldDataType(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L357)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23a61b4e5c0db6ca"></a>
## `TIFFFieldIsAnonymous`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern int TIFFFieldIsAnonymous ( const TIFFField * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldIsAnonymous(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L367)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_913e1579e5066dd2"></a>
## `TIFFFieldName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern const char * TIFFFieldName ( const TIFFField * )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldName(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L356)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8489bb758c25b9d5"></a>
## `TIFFFieldPassCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern int TIFFFieldPassCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldPassCount(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L358)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c2100868675643c"></a>
## `TIFFFieldReadCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern int TIFFFieldReadCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldReadCount(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L359)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5230f1cf4da420d7"></a>
## `TIFFFieldSetGetCountSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern int TIFFFieldSetGetCountSize ( const TIFFField * )
```

Return size of count parameter of TIFFSetField() and TIFFGetField() and also if it is required: 0=none, 2=uint16_t, 4=uint32_t

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldSetGetCountSize(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirinfo.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L811) · [tiffio.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L364)


<a id="method-capi_e14f409ed493cebb"></a>
## `TIFFFieldSetGetSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern int TIFFFieldSetGetSize ( const TIFFField * )
```

Return internal storage size of TIFFSetGetFieldType in bytes. TIFFSetField() and TIFFGetField() have to provide the parameter accordingly. Replaces internal functions _TIFFDataSize() and _TIFFSetGetFieldSize() with now extern available function TIFFFieldSetGetSize().

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldSetGetSize(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirinfo.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L725) · [tiffio.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L362)


<a id="method-capi_a32cf226c4f86d2c"></a>
## `TIFFFieldTag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFFieldTag ( const TIFFField * )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldTag(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L355)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2fc87dccb6479729"></a>
## `TIFFFieldWithName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern const TIFFField * TIFFFieldWithName ( TIFF * , const char * )
```

**Native result:** `const TIFFField *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldWithName(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L353)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1945b6f1842bfd18"></a>
## `TIFFFieldWithTag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern const TIFFField * TIFFFieldWithTag ( TIFF * , uint32_t )
```

**Native result:** `const TIFFField *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldWithTag(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L352)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08a1474bca012659"></a>
## `TIFFFieldWriteCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const TIFFField *` | Parameter of the source C declaration. |

```c
extern int TIFFFieldWriteCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFieldWriteCount(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L360)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90a5af98a126e695"></a>
## `TIFFFileName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern const char * TIFFFileName ( TIFF * )
```

Return open file's name.

**Native result:** `const char *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFileName(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L802) · [tiffio.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L496)


<a id="method-capi_8529c80af56ed092"></a>
## `TIFFFileno`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFFileno ( TIFF * )
```

Return open file's I/O descriptor.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFileno(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L817) · [tiffio.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L415)


<a id="method-capi_76e0c4e696c94d70"></a>
## `TIFFFindCODEC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | Parameter of the source C declaration. |

```c
extern const TIFFCodec * TIFFFindCODEC ( uint16_t )
```

**Native result:** `const TIFFCodec *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFindCODEC(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L316)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf185ab1a2612a30"></a>
## `TIFFFindField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `TIFFDataType` | Parameter of the source C declaration. |

```c
extern const TIFFField * TIFFFindField ( TIFF * , uint32_t , TIFFDataType )
```

**Native result:** `const TIFFField *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFindField(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L351)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6195af5dbe83e48"></a>
## `TIFFFlush`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFFlush ( TIFF * tif )
```

TIFF Library.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFlush(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_flush.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L25) · [tiffio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L386)


<a id="method-capi_559f8fa69fd607f2"></a>
## `TIFFFlushData`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFFlushData ( TIFF * tif )
```

Flush buffered data to the file.

Frank Warmerdam'2000: I modified this to return 1 if TIFF_BEENWRITING
is not set, so that TIFFFlush() will proceed to write out the directory.
The documentation says returning 1 is an error indicator, but not having
been writing isn't exactly a an error.  Hopefully this doesn't cause
problems for other people.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFlushData(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_flush.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L137) · [tiffio.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L387)


<a id="method-capi_b15fa1d0e83e876a"></a>
## `TIFFForceStrileArrayWriting`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFForceStrileArrayWriting ( TIFF * )
```

This is an advanced writing function that must be used in a particular sequence, and together with TIFFDeferStrileArrayWriting(), to make its intended effect. Its aim is to force the writing of the [Strip/Tile][Offsets/ByteCounts] arrays at the end of the file, when they have not yet been rewritten.

The typical sequence of calls is:
TIFFOpen()
[ TIFFCreateDirectory(tif) ]
Set fields with calls to TIFFSetField(tif, ...)
TIFFDeferStrileArrayWriting(tif)
TIFFWriteCheck(tif, ...)
TIFFWriteDirectory(tif)
... potentially create other directories and come back to the above directory
TIFFForceStrileArrayWriting(tif)

Returns 1 in case of success, 0 otherwise.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFForceStrileArrayWriting(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_flush.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L57) · [tiffio.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L461)


<a id="method-capi_8689ece2a64e6379"></a>
## `TIFFFreeDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern void TIFFFreeDirectory ( TIFF * )
```

Release storage associated with a directory.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFFreeDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1656) · [tiffio.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L444)


<a id="method-capi_4cf7b52b520f4da9"></a>
## `TIFFGetBitRevTable`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `int` | Parameter of the source C declaration. |

```c
extern const unsigned char * TIFFGetBitRevTable ( int )
```

**Native result:** `const unsigned char *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetBitRevTable(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L603)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2086fcb9db45882b"></a>
## `TIFFGetClientInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern void * TIFFGetClientInfo ( TIFF * , const char * )
```

**Native result:** `void *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetClientInfo(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L381)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_187370964aacabcd"></a>
## `TIFFGetCloseProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFCloseProc TIFFGetCloseProc ( TIFF * )
```

Return pointer to file close method.

**Native result:** `TIFFCloseProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetCloseProc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L931) · [tiffio.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L430)


<a id="method-capi_581ba05e313b9013"></a>
## `TIFFGetConfiguredCODECs`

### Arguments

No arguments.

```c
extern TIFFCodec * TIFFGetConfiguredCODECs ( void )
```

Get list of configured codecs, both built-in and registered by user. Caller is responsible to free this structure.

**Result:** returns array of TIFFCodec records (the last record should be NULL)
or NULL if function failed.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetConfiguredCODECs()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tif_compress.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L277) · [tiffio.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L320)


<a id="method-capi_2b008a5394fb44b1"></a>
## `TIFFGetField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tag` | `uint32_t` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern int TIFFGetField ( TIFF * tif , uint32_t tag , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L388)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b4fcd502ccb905ce"></a>
## `TIFFGetFieldDefaulted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tag` | `uint32_t` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern int TIFFGetFieldDefaulted ( TIFF * tif , uint32_t tag , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L390)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_137116ccc523adf8"></a>
## `TIFFGetMapFileProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFMapFileProc TIFFGetMapFileProc ( TIFF * )
```

Return pointer to memory mapping method.

**Native result:** `TIFFMapFileProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetMapFileProc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L941) · [tiffio.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L432)


<a id="method-capi_d3fb917aa6d28da6"></a>
## `TIFFGetMaxCompressionRatio`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFGetMaxCompressionRatio ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetMaxCompressionRatio(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L587)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ddc4c296b2d696d"></a>
## `TIFFGetMode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFGetMode ( TIFF * )
```

Return read/write mode.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetMode(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L847) · [tiffio.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L419)


<a id="method-capi_cdc2701fa9b2720b"></a>
## `TIFFGetReadProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFReadWriteProc TIFFGetReadProc ( TIFF * )
```

Return pointer to file read method.

**Native result:** `TIFFReadWriteProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetReadProc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L916) · [tiffio.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L427)


<a id="method-capi_c19e78d8cd579d7f"></a>
## `TIFFGetSeekProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFSeekProc TIFFGetSeekProc ( TIFF * )
```

Return pointer to file seek method.

**Native result:** `TIFFSeekProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetSeekProc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L926) · [tiffio.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L429)


<a id="method-capi_792bd1bd025a65c6"></a>
## `TIFFGetSizeProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFSizeProc TIFFGetSizeProc ( TIFF * )
```

Return pointer to file size requesting method.

**Native result:** `TIFFSizeProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetSizeProc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L936) · [tiffio.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L431)


<a id="method-capi_415a7315472816f7"></a>
## `TIFFGetStrileByteCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strile` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFGetStrileByteCount ( TIFF * tif , uint32_t strile )
```

Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCount(tif := input_tif; strile := input_strile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:8522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8522) · [tiffio.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L606)


<a id="method-capi_b4f686f54d79ca21"></a>
## `TIFFGetStrileByteCountWithErr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strile` | `uint32_t` | Parameter of the source C declaration. |
| `pbErr` | `int *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFGetStrileByteCountWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCountWithErr(tif := input_tif; strile := input_strile; pbErr := input_pbErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:8529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8529) · [tiffio.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L609)


<a id="method-capi_7875a8ce1a075a56"></a>
## `TIFFGetStrileOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strile` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFGetStrileOffset ( TIFF * tif , uint32_t strile )
```

Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetStrileOffset(tif := input_tif; strile := input_strile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:8505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8505) · [tiffio.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L605)


<a id="method-capi_b4d8378c3f655c3c"></a>
## `TIFFGetStrileOffsetWithErr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strile` | `uint32_t` | Parameter of the source C declaration. |
| `pbErr` | `int *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFGetStrileOffsetWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetStrileOffsetWithErr(tif := input_tif; strile := input_strile; pbErr := input_pbErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:8512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8512) · [tiffio.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L607)


<a id="method-capi_1b9d32b0a518e2f2"></a>
## `TIFFGetTagListCount`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFGetTagListCount ( TIFF * )
```

* Stuff, related to tag handling and creating custom tags.

TIFF Library.

Various routines support external extension of the tag set, and other
application extension capabilities.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetTagListCount(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_extension.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L25) · [tiffio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L335) · [tiffio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L338)


<a id="method-capi_6e8a6abc74f90ea2"></a>
## `TIFFGetTagListEntry`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `tag_index` | `int` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFGetTagListEntry ( TIFF * , int tag_index )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetTagListEntry(arg1 := input_arg1; tag_index := input_tag_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L339)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9b37096c068f4b2"></a>
## `TIFFGetUnmapFileProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFUnmapFileProc TIFFGetUnmapFileProc ( TIFF * )
```

Return pointer to memory unmapping method.

**Native result:** `TIFFUnmapFileProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetUnmapFileProc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L946) · [tiffio.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L433)


<a id="method-capi_e431c40c18f4fcd4"></a>
## `TIFFGetVersion`

### Arguments

No arguments.

```c
extern const char * TIFFGetVersion ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tiffio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7db1f3e93a3fddb"></a>
## `TIFFGetWriteProc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern TIFFReadWriteProc TIFFGetWriteProc ( TIFF * )
```

Return pointer to file write method.

**Native result:** `TIFFReadWriteProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFGetWriteProc(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L921) · [tiffio.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L428)


<a id="method-capi_afdb2f613c7e81d6"></a>
## `TIFFIsBigEndian`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFIsBigEndian ( TIFF * )
```

Return nonzero if given file was written in big-endian order.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFIsBigEndian(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L903) · [tiffio.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L425)


<a id="method-capi_155e1eadb483a51f"></a>
## `TIFFIsBigTIFF`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFIsBigTIFF ( TIFF * )
```

Return nonzero if given file is BigTIFF style.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFIsBigTIFF(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L911) · [tiffio.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L426)


<a id="method-capi_c64e1b49f4c3aff0"></a>
## `TIFFIsByteSwapped`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFIsByteSwapped ( TIFF * )
```

Return nonzero if the file has byte-swapped data.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFIsByteSwapped(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L888) · [tiffio.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L422)


<a id="method-capi_f0701bb764382ae6"></a>
## `TIFFIsCODECConfigured`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | Parameter of the source C declaration. |

```c
extern int TIFFIsCODECConfigured ( uint16_t )
```

Check whether we have working codec for the specific coding scheme.

**Result:** returns 1 if the codec is configured and working. Otherwise
0 will be returned.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFIsCODECConfigured(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_codec.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L139) · [tiffio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L319)


<a id="method-capi_c92fe91053e52bbf"></a>
## `TIFFIsMSB2LSB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFIsMSB2LSB ( TIFF * )
```

Return nonzero if the data is returned in MSB-to-LSB bit order.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFIsMSB2LSB(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L898) · [tiffio.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L424)


<a id="method-capi_79772dcd77b41f63"></a>
## `TIFFIsTiled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFIsTiled ( TIFF * )
```

Return nonzero if file is organized in tiles; zero if organized as strips.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFIsTiled(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L862) · [tiffio.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L421)


<a id="method-capi_acbd6252251b79e4"></a>
## `TIFFIsUpSampled`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFIsUpSampled ( TIFF * )
```

Return nonzero if the data is returned up-sampled.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFIsUpSampled(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L893) · [tiffio.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L423)


<a id="method-capi_86ece1600e0f5b9e"></a>
## `TIFFLastDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFLastDirectory ( TIFF * )
```

Return an indication of whether or not we are at the last directory in the file.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFLastDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2262) · [tiffio.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L449)


<a id="method-capi_ecc289faeb7dc23e"></a>
## `TIFFMergeFieldInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `const TIFFFieldInfo [ ]` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |

```c
extern int TIFFMergeFieldInfo ( TIFF * , const TIFFFieldInfo [ ] , uint32_t )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFMergeFieldInfo(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L666)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c3255f8fc70ac1b8"></a>
## `TIFFNumberOfDirectories`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern tdir_t TIFFNumberOfDirectories ( TIFF * )
```

Count the number of directories in a file.

**Native result:** `tdir_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFNumberOfDirectories(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2066) · [tiffio.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L436)


<a id="method-capi_d4b9df1ecb67ba36"></a>
## `TIFFNumberOfStrips`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFNumberOfStrips ( TIFF * )
```

Compute how many strips are in an image.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFNumberOfStrips(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L73) · [tiffio.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L567)


<a id="method-capi_fe0f060a176adfa4"></a>
## `TIFFNumberOfTiles`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint32_t TIFFNumberOfTiles ( TIFF * )
```

Compute how many tiles are in an image.

**Native result:** `uint32_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFNumberOfTiles(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_tile.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L143) · [tiffio.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L561)


<a id="method-capi_14f3b07949f990f4"></a>
## `TIFFOpen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFOpen ( const char * , const char * )
```

Open a TIFF file for read/writing.

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpen(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_unix.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L230) · [tiffio.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L537)


<a id="method-capi_e1a1dc5ee55ded25"></a>
## `TIFFOpenExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFOpenExt ( const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenExt(arg1 := input_arg1; arg2 := input_arg2; opts := input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L538)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc2c2737f00f8acd"></a>
## `TIFFOpenOptionsAlloc`

### Arguments

No arguments.

```c
extern TIFFOpenOptions * TIFFOpenOptionsAlloc ( void )
```

**Native result:** `TIFFOpenOptions *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsAlloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tiffio.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L517)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0d93ccd814d07697"></a>
## `TIFFOpenOptionsFree`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFOpenOptions *` | Parameter of the source C declaration. |

```c
extern void TIFFOpenOptionsFree ( TIFFOpenOptions * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsFree(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L518)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6ed0ba09abd0ae8"></a>
## `TIFFOpenOptionsSetErrorHandlerExtR`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |
| `handler` | `TIFFErrorHandlerExtR` | Parameter of the source C declaration. |
| `errorhandler_user_data` | `void *` | Parameter of the source C declaration. |

```c
extern void TIFFOpenOptionsSetErrorHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * errorhandler_user_data )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(opts := input_opts; handler := input_handler; errorhandler_user_data := input_errorhandler_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L529)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_50f31fb7d12463c3"></a>
## `TIFFOpenOptionsSetMaxCumulatedMemAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |
| `max_cumulated_mem_alloc` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFOpenOptionsSetMaxCumulatedMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_cumulated_mem_alloc )
```

Define a limit in bytes for the cumulated memory allocations done by libtiff on a given TIFF handle. If max_cumulated_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxSingleMemAlloc() will be applied.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(opts := input_opts; max_cumulated_mem_alloc := input_max_cumulated_mem_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L100) · [tiffio.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L523)


<a id="method-capi_70f4c4f33f29ecea"></a>
## `TIFFOpenOptionsSetMaxSingleMemAlloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |
| `max_single_mem_alloc` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFOpenOptionsSetMaxSingleMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_single_mem_alloc )
```

Define a limit in bytes for a single memory allocation done by libtiff. If max_single_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxCumulatedMemAlloc() will be applied.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(opts := input_opts; max_single_mem_alloc := input_max_single_mem_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L89) · [tiffio.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L520)


<a id="method-capi_a6bef27d58dc8fcf"></a>
## `TIFFOpenOptionsSetWarnAboutUnknownTags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |
| `warn_about_unknown_tags` | `int` | Parameter of the source C declaration. |

```c
extern void TIFFOpenOptionsSetWarnAboutUnknownTags ( TIFFOpenOptions * opts , int warn_about_unknown_tags )
```

Whether a warning should be emitted when encountering a unknown tag. Default is FALSE since libtiff 4.7.1

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(opts := input_opts; warn_about_unknown_tags := input_warn_about_unknown_tags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L112) · [tiffio.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L526)


<a id="method-capi_df072e46746d1476"></a>
## `TIFFOpenOptionsSetWarningHandlerExtR`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |
| `handler` | `TIFFErrorHandlerExtR` | Parameter of the source C declaration. |
| `warnhandler_user_data` | `void *` | Parameter of the source C declaration. |

```c
extern void TIFFOpenOptionsSetWarningHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * warnhandler_user_data )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(opts := input_opts; handler := input_handler; warnhandler_user_data := input_warnhandler_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L533)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0995f39b4a2e6f7d"></a>
## `TIFFOpenW`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const wchar_t *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFOpenW ( const wchar_t * , const char * )
```

Open a TIFF file with a Unicode filename, for read/writing.

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenW(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_unix.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L276) · [tiffio.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L540)


<a id="method-capi_7c022437737fc613"></a>
## `TIFFOpenWExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const wchar_t *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `opts` | `TIFFOpenOptions *` | Parameter of the source C declaration. |

```c
extern TIFF * TIFFOpenWExt ( const wchar_t * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFOpenWExt(arg1 := input_arg1; arg2 := input_arg2; opts := input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L541)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f9e78e8d853eec90"></a>
## `TIFFPrintDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `FILE *` | Parameter of the source C declaration. |
| `arg3` | `long` | Parameter of the source C declaration. |

```c
extern void TIFFPrintDirectory ( TIFF * , FILE * , long )
```

Print the contents of the current directory to the specified stdio file stream.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFPrintDirectory(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_print.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L244) · [tiffio.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L474)


<a id="method-capi_42836e305fd73d7b"></a>
## `TIFFRGBAImageBegin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFRGBAImage *` | Parameter of the source C declaration. |
| `arg2` | `TIFF *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |
| `arg4` | `char [ 1024 ]` | Parameter of the source C declaration. |

```c
extern int TIFFRGBAImageBegin ( TIFFRGBAImage * , TIFF * , int , char [ 1024 ] )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRGBAImageBegin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L491)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2372a73a4af01b09"></a>
## `TIFFRGBAImageEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFRGBAImage *` | Parameter of the source C declaration. |

```c
extern void TIFFRGBAImageEnd ( TIFFRGBAImage * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRGBAImageEnd(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L494)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_327d51e00922fa33"></a>
## `TIFFRGBAImageGet`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFRGBAImage *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t *` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |
| `arg4` | `uint32_t` | Parameter of the source C declaration. |

```c
extern int TIFFRGBAImageGet ( TIFFRGBAImage * , uint32_t * , uint32_t , uint32_t )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRGBAImageGet(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L492)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c3b86d9dcf1f64f7"></a>
## `TIFFRGBAImageOK`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `char [ 1024 ]` | Parameter of the source C declaration. |

```c
extern int TIFFRGBAImageOK ( TIFF * , char [ 1024 ] )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRGBAImageOK(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L490)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d3392e9d73b2725"></a>
## `TIFFRasterScanlineSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFRasterScanlineSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L400)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11dfc8b0ba97efd3"></a>
## `TIFFRasterScanlineSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFRasterScanlineSize64 ( TIFF * tif )
```

Return the number of bytes required to store a complete decoded and packed raster scanline (as opposed to the I/O size returned by TIFFScanlineSize which may be less if data is store as separate planes).

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize64(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L385) · [tiffio.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L399)


<a id="method-capi_3eac30a68537a58c"></a>
## `TIFFRawStripSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strip` | `uint32_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFRawStripSize ( TIFF * tif , uint32_t strip )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRawStripSize(tif := input_tif; strip := input_strip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L404)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_953253e1220d3ca5"></a>
## `TIFFRawStripSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strip` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFRawStripSize64 ( TIFF * tif , uint32_t strip )
```

Compute the # bytes in a raw strip.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRawStripSize64(tif := input_tif; strip := input_strip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L184) · [tiffio.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L403)


<a id="method-capi_b4ffc73dad62de61"></a>
## `TIFFReadBufferSetup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `bp` | `void *` | Parameter of the source C declaration. |
| `size` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern int TIFFReadBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

Setup the raw data buffer in preparation for reading a strip of raw data. If the buffer is specified as zero, then a buffer of appropriate size is allocated by the library. Otherwise, the client must guarantee that the buffer is large enough to hold any individual strip of raw data.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadBufferSetup(tif := input_tif; bp := input_bp; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_read.c:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1477) · [tiffio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L440)


<a id="method-capi_4cde705b661748e6"></a>
## `TIFFReadCustomDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `diroff` | `toff_t` | Parameter of the source C declaration. |
| `infoarray` | `const TIFFFieldArray *` | Parameter of the source C declaration. |

```c
extern int TIFFReadCustomDirectory ( TIFF * tif , toff_t diroff , const TIFFFieldArray * infoarray )
```

Read custom directory from the arbitrary offset. The code is very similar to TIFFReadDirectory().

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadCustomDirectory(tif := input_tif; diroff := input_diroff; infoarray := input_infoarray)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5370) · [tiffio.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L393)


<a id="method-capi_e9f0444ab9f7c29e"></a>
## `TIFFReadDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFReadDirectory ( TIFF * tif )
```

Read the next TIFF directory from a file and convert it to the internal format. We read directories sequentially.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadDirectory(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:4324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L4324) · [tiffio.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L392)


<a id="method-capi_ec3b982d4dd93cb4"></a>
## `TIFFReadEXIFDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `diroff` | `toff_t` | Parameter of the source C declaration. |

```c
extern int TIFFReadEXIFDirectory ( TIFF * tif , toff_t diroff )
```

EXIF is important special case of custom IFD, so we have a special function to read it.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadEXIFDirectory(tif := input_tif; diroff := input_diroff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:5556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5556) · [tiffio.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L395)


<a id="method-capi_4ca06bd01fc79f91"></a>
## `TIFFReadEncodedStrip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strip` | `uint32_t` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFReadEncodedStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

Read a strip of data and decompress the specified amount into the user-supplied buffer.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadEncodedStrip(tif := input_tif; strip := input_strip; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_read.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L566) · [tiffio.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L568)


<a id="method-capi_319fbd1a381ed05a"></a>
## `TIFFReadEncodedTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tile` | `uint32_t` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFReadEncodedTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

Read a tile of data and decompress the specified amount into the user-supplied buffer.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadEncodedTile(tif := input_tif; tile := input_tile; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_read.c:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1035) · [tiffio.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L572)


<a id="method-capi_0aa823f358536136"></a>
## `TIFFReadFromUserBuffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strile` | `uint32_t` | Parameter of the source C declaration. |
| `inbuf` | `void *` | Parameter of the source C declaration. |
| `insize` | `tmsize_t` | Parameter of the source C declaration. |
| `outbuf` | `void *` | Parameter of the source C declaration. |
| `outsize` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern int TIFFReadFromUserBuffer ( TIFF * tif , uint32_t strile , void * inbuf , tmsize_t insize , void * outbuf , tmsize_t outsize )
```

Use the provided input buffer (inbuf, insize) and decompress it into (outbuf, outsize). This function replaces the use of TIFFReadEncodedStrip()/TIFFReadEncodedTile() when the user can provide the buffer for the input data, for example when he wants to avoid libtiff to read the strile offset/count values from the [Strip|Tile][Offsets/ByteCounts] array. inbuf content must be writable (if bit reversal is needed) Returns 1 in case of success, 0 otherwise.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadFromUserBuffer(tif := input_tif; strile := input_strile; inbuf := input_inbuf; insize := input_insize; outbuf := input_outbuf; outsize := input_outsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_read.c:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1652) · [tiffio.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L576)


<a id="method-capi_f3a1383a41b42dc3"></a>
## `TIFFReadGPSDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `diroff` | `toff_t` | Parameter of the source C declaration. |

```c
extern int TIFFReadGPSDirectory ( TIFF * tif , toff_t diroff )
```

--: EXIF-GPS custom directory reading as another special case of custom IFD.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadGPSDirectory(tif := input_tif; diroff := input_diroff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirread.c:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5565) · [tiffio.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L396)


<a id="method-capi_ba6873cef6396084"></a>
## `TIFFReadRGBAImage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |
| `arg4` | `uint32_t *` | Parameter of the source C declaration. |
| `arg5` | `int` | Parameter of the source C declaration. |

```c
extern int TIFFReadRGBAImage ( TIFF * , uint32_t , uint32_t , uint32_t * , int )
```

Read the specified image into an ABGR-format raster. Use bottom left origin for raster by default.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRGBAImage(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_getimage.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L655) · [tiffio.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L479)


<a id="method-capi_863e3bba3696bc69"></a>
## `TIFFReadRGBAImageOriented`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |
| `arg4` | `uint32_t *` | Parameter of the source C declaration. |
| `arg5` | `int` | Parameter of the source C declaration. |
| `arg6` | `int` | Parameter of the source C declaration. |

```c
extern int TIFFReadRGBAImageOriented ( TIFF * , uint32_t , uint32_t , uint32_t * , int , int )
```

Read the specified image into an ABGR-format rastertaking in account specified orientation.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRGBAImageOriented(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_getimage.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L630) · [tiffio.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L480)


<a id="method-capi_4c9231f42126911b"></a>
## `TIFFReadRGBAStrip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint32_t *` | Parameter of the source C declaration. |

```c
extern int TIFFReadRGBAStrip ( TIFF * , uint32_t , uint32_t * )
```

Read a whole strip off data from the file, and convert to RGBA form. If this is the last strip, then it will only contain the portion of the strip that is actually within the image space. The result is organized in bottom to top form.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRGBAStrip(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_getimage.c:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3419) · [tiffio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L484)


<a id="method-capi_cd8b457c903fdcb0"></a>
## `TIFFReadRGBAStripExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint32_t *` | Parameter of the source C declaration. |
| `stop_on_error` | `int` | Parameter of the source C declaration. |

```c
extern int TIFFReadRGBAStripExt ( TIFF * , uint32_t , uint32_t * , int stop_on_error )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRGBAStripExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; stop_on_error := input_stop_on_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L486)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff4e3f3b2ecfd4ce"></a>
## `TIFFReadRGBATile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |
| `arg4` | `uint32_t *` | Parameter of the source C declaration. |

```c
extern int TIFFReadRGBATile ( TIFF * , uint32_t , uint32_t , uint32_t * )
```

Read a whole tile off data from the file, and convert to RGBA form. The returned RGBA data is organized from bottom to top of tile, and may include zeroed areas if the tile extends off the image.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRGBATile(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_getimage.c:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3495) · [tiffio.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L485)


<a id="method-capi_8e58091c671188f5"></a>
## `TIFFReadRGBATileExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `uint32_t` | Parameter of the source C declaration. |
| `arg4` | `uint32_t *` | Parameter of the source C declaration. |
| `stop_on_error` | `int` | Parameter of the source C declaration. |

```c
extern int TIFFReadRGBATileExt ( TIFF * , uint32_t , uint32_t , uint32_t * , int stop_on_error )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRGBATileExt(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; stop_on_error := input_stop_on_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L488)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a2a4603f90c33ba"></a>
## `TIFFReadRawStrip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strip` | `uint32_t` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFReadRawStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

Read a strip of data from the file.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRawStrip(tif := input_tif; strip := input_strip; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_read.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L772) · [tiffio.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L570)


<a id="method-capi_f27dedd1d73e13c9"></a>
## `TIFFReadRawTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tile` | `uint32_t` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `size` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFReadRawTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

Read a tile of data from the file.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadRawTile(tif := input_tif; tile := input_tile; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_read.c:1257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1257) · [tiffio.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L574)


<a id="method-capi_532880442c2a0dc9"></a>
## `TIFFReadScanline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `row` | `uint32_t` | Parameter of the source C declaration. |
| `sample` | `uint16_t` | Parameter of the source C declaration. |

```c
extern int TIFFReadScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadScanline(tif := input_tif; buf := input_buf; row := input_row; sample := input_sample)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L475)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84e6ffeda825c37a"></a>
## `TIFFReadTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `x` | `uint32_t` | Parameter of the source C declaration. |
| `y` | `uint32_t` | Parameter of the source C declaration. |
| `z` | `uint32_t` | Parameter of the source C declaration. |
| `s` | `uint16_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFReadTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Read and decompress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReadTile(tif := input_tif; buf := input_buf; x := input_x; y := input_y; z := input_z; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_read.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1022) · [tiffio.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L562)


<a id="method-capi_0835b957c51240b4"></a>
## `TIFFRegisterCODEC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `TIFFInitMethod` | Parameter of the source C declaration. |

```c
extern TIFFCodec * TIFFRegisterCODEC ( uint16_t , const char * , TIFFInitMethod )
```

**Native result:** `TIFFCodec *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRegisterCODEC(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L317)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_141fc35b342c54e2"></a>
## `TIFFReverseBits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cp` | `uint8_t *` | Parameter of the source C declaration. |
| `n` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFReverseBits ( uint8_t * cp , tmsize_t n )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFReverseBits(cp := input_cp; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L602)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5f569faf90aca047"></a>
## `TIFFRewriteDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFRewriteDirectory ( TIFF * )
```

Similar to TIFFWriteDirectory(), but if the directory has already been written once, it is relocated to the end of the file, in case it has changed in size. Note that this will result in the loss of the previously used directory space.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFRewriteDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirwrite.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L476) · [tiffio.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L459)


<a id="method-capi_041f379714864404"></a>
## `TIFFScanlineSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFScanlineSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFScanlineSize(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L398)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a6ec3c9113a2c9e"></a>
## `TIFFScanlineSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFScanlineSize64 ( TIFF * tif )
```

Return the number of bytes to read/write in a call to one of the scanline-oriented i/o routines. Note that this number may be 1/samples-per-pixel if data is stored as separate planes. The ScanlineSize in case of YCbCrSubsampling is defined as the strip size divided by the strip height, i.e. the size of a pack of vertical subsampling lines divided by vertical subsampling. It should thus make sense when multiplied by a multiple of vertical subsampling.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFScanlineSize64(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L281) · [tiffio.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L397)


<a id="method-capi_be2bc553eb1ac087"></a>
## `TIFFSetClientInfo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `void *` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |

```c
extern void TIFFSetClientInfo ( TIFF * , void * , const char * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetClientInfo(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L382)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_93c995472fb61b11"></a>
## `TIFFSetClientdata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `thandle_t` | Parameter of the source C declaration. |

```c
extern thandle_t TIFFSetClientdata ( TIFF * , thandle_t )
```

Set open file's clientdata, and return previous value.

**Native result:** `thandle_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetClientdata(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L837) · [tiffio.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L418)


<a id="method-capi_ab883e94cc4792b6"></a>
## `TIFFSetDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `tdir_t` | Parameter of the source C declaration. |

```c
extern int TIFFSetDirectory ( TIFF * , tdir_t )
```

Set the n-th directory as the current directory. NB: Directories are numbered starting at 0.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2090) · [tiffio.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L450)


<a id="method-capi_ee236d3c225a9e82"></a>
## `TIFFSetErrorHandler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Parameter of the source C declaration. |

```c
extern TIFFErrorHandler TIFFSetErrorHandler ( TIFFErrorHandler )
```

**Native result:** `TIFFErrorHandler`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetErrorHandler(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L506)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc3f46e3ee5abb15"></a>
## `TIFFSetErrorHandlerExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Parameter of the source C declaration. |

```c
extern TIFFErrorHandlerExt TIFFSetErrorHandlerExt ( TIFFErrorHandlerExt )
```

**Native result:** `TIFFErrorHandlerExt`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetErrorHandlerExt(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L507)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ab3690704a5f8f8a"></a>
## `TIFFSetField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern int TIFFSetField ( TIFF * , uint32_t , ... )
```

**Native result:** `int`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L453)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c99669b805e2d0d7"></a>
## `TIFFSetFileName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |

```c
extern const char * TIFFSetFileName ( TIFF * , const char * )
```

Set the file name.

**Native result:** `const char *`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetFileName(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L807) · [tiffio.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L497)


<a id="method-capi_53024d794b1ce445"></a>
## `TIFFSetFileno`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
extern int TIFFSetFileno ( TIFF * , int )
```

Set open file's I/O descriptor, and return previous value.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetFileno(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L822) · [tiffio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L416)


<a id="method-capi_e5328a2d35478bd7"></a>
## `TIFFSetMode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |

```c
extern int TIFFSetMode ( TIFF * , int )
```

Return read/write mode.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetMode(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_open.c:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L852) · [tiffio.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L420)


<a id="method-capi_f7611985755f4d20"></a>
## `TIFFSetSubDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint64_t` | Parameter of the source C declaration. |

```c
extern int TIFFSetSubDirectory ( TIFF * , uint64_t )
```

Set the current directory to be the directory located at the specified file offset. This interface is used mainly to access directories linked with the SubIFD tag (e.g. thumbnail images).

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetSubDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2184) · [tiffio.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L451)


<a id="method-capi_0e36a2e402132539"></a>
## `TIFFSetTagExtender`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFExtendProc` | Parameter of the source C declaration. |

```c
extern TIFFExtendProc TIFFSetTagExtender ( TIFFExtendProc )
```

**Native result:** `TIFFExtendProc`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetTagExtender(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L556)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_687c3e87744108ea"></a>
## `TIFFSetWarningHandler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Parameter of the source C declaration. |

```c
extern TIFFErrorHandler TIFFSetWarningHandler ( TIFFErrorHandler )
```

**Native result:** `TIFFErrorHandler`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetWarningHandler(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_98db305019e654b9"></a>
## `TIFFSetWarningHandlerExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Parameter of the source C declaration. |

```c
extern TIFFErrorHandlerExt TIFFSetWarningHandlerExt ( TIFFErrorHandlerExt )
```

**Native result:** `TIFFErrorHandlerExt`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetWarningHandlerExt(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L509)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_faa83f12d3a96423"></a>
## `TIFFSetWriteOffset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `off` | `toff_t` | Parameter of the source C declaration. |

```c
extern void TIFFSetWriteOffset ( TIFF * tif , toff_t off )
```

Set the current write offset. This should only be used to set the offset to a known previous location (very carefully), or to 0 so that the next write gets appended to the end of the file.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetWriteOffset(tif := input_tif; off := input_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L1016) · [tiffio.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L590)


<a id="method-capi_0a27f26c3b2c3576"></a>
## `TIFFSetupStrips`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFSetupStrips ( TIFF * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSetupStrips(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L442)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41e4d8a19c0c0dc0"></a>
## `TIFFStripSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFStripSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFStripSize(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L402)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aae128034e23d557"></a>
## `TIFFStripSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFStripSize64 ( TIFF * tif )
```

Compute the # bytes in a (row-aligned) strip.

Note that if RowsPerStrip is larger than the
recorded ImageLength, then the strip size is
truncated to reflect the actual space required
to hold the strip.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFStripSize64(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L222) · [tiffio.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L401)


<a id="method-capi_c75172a049f460f0"></a>
## `TIFFSwabArrayOfDouble`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dp` | `double *` | Parameter of the source C declaration. |
| `n` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFSwabArrayOfDouble ( double * dp , tmsize_t n )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfDouble(dp := input_dp; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L601)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_484c1f4b618834e4"></a>
## `TIFFSwabArrayOfFloat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `float *` | Parameter of the source C declaration. |
| `n` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFSwabArrayOfFloat ( float * fp , tmsize_t n )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfFloat(fp := input_fp; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L600)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4ee8b9e92d256d7"></a>
## `TIFFSwabArrayOfLong`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lp` | `uint32_t *` | Parameter of the source C declaration. |
| `n` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFSwabArrayOfLong ( uint32_t * lp , tmsize_t n )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong(lp := input_lp; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L598)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_516882ab55283a80"></a>
## `TIFFSwabArrayOfLong8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lp` | `uint64_t *` | Parameter of the source C declaration. |
| `n` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFSwabArrayOfLong8 ( uint64_t * lp , tmsize_t n )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong8(lp := input_lp; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L599)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d52ebecbf3326b4"></a>
## `TIFFSwabArrayOfShort`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `wp` | `uint16_t *` | Parameter of the source C declaration. |
| `n` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFSwabArrayOfShort ( uint16_t * wp , tmsize_t n )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfShort(wp := input_wp; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_227d656ebd7432f7"></a>
## `TIFFSwabArrayOfTriples`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tp` | `uint8_t *` | Parameter of the source C declaration. |
| `n` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern void TIFFSwabArrayOfTriples ( uint8_t * tp , tmsize_t n )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfTriples(tp := input_tp; n := input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L597)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cf72dd17e4edf009"></a>
## `TIFFSwabDouble`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `double *` | Parameter of the source C declaration. |

```c
extern void TIFFSwabDouble ( double * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabDouble(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L595)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e2b5499b719023a9"></a>
## `TIFFSwabFloat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float *` | Parameter of the source C declaration. |

```c
extern void TIFFSwabFloat ( float * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabFloat(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L594)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0b8054fd0565a9de"></a>
## `TIFFSwabLong`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint32_t *` | Parameter of the source C declaration. |

```c
extern void TIFFSwabLong ( uint32_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabLong(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L592)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4173a3c9b4de31e9"></a>
## `TIFFSwabLong8`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint64_t *` | Parameter of the source C declaration. |

```c
extern void TIFFSwabLong8 ( uint64_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabLong8(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L593)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_734fa8948d2118f0"></a>
## `TIFFSwabShort`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `uint16_t *` | Parameter of the source C declaration. |

```c
extern void TIFFSwabShort ( uint16_t * )
```

TIFF Library Bit & Byte Swapping Support.

XXX We assume short = 16-bits and long = 32-bits XXX

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFSwabShort(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_swab.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L25) · [tiffio.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L591)


<a id="method-capi_8b7337419c298b30"></a>
## `TIFFTileRowSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFTileRowSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFTileRowSize(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L408)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8196b5263367e9b0"></a>
## `TIFFTileRowSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFTileRowSize64 ( TIFF * tif )
```

Compute the # bytes in each row of a tile.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFTileRowSize64(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_tile.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L175) · [tiffio.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L407)


<a id="method-capi_f3d03e38144f0933"></a>
## `TIFFTileSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFTileSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFTileSize(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L410)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f5dab2d7c1602eb"></a>
## `TIFFTileSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFTileSize64 ( TIFF * tif )
```

Compute the # bytes in a row-aligned tile.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFTileSize64(tif := input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_tile.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L239) · [tiffio.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L409)


<a id="method-capi_465110cddc65ee67"></a>
## `TIFFUnRegisterCODEC`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFCodec *` | Parameter of the source C declaration. |

```c
extern void TIFFUnRegisterCODEC ( TIFFCodec * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFUnRegisterCODEC(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L318)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8eda840c1ac7f599"></a>
## `TIFFUnlinkDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `tdir_t` | Parameter of the source C declaration. |

```c
extern int TIFFUnlinkDirectory ( TIFF * , tdir_t )
```

Unlink the specified directory from the directory chain. Note: First directory starts with number dirn=1. This is different to TIFFSetDirectory() where the first directory starts with zero.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFUnlinkDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2268) · [tiffio.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L452)


<a id="method-capi_80116722000e87e3"></a>
## `TIFFUnsetField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |

```c
extern int TIFFUnsetField ( TIFF * , uint32_t )
```

Clear the contents of the field in the internal structure.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFUnsetField(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1178) · [tiffio.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L455)


<a id="method-capi_6e9f2e354f94add4"></a>
## `TIFFVGetField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tag` | `uint32_t` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
extern int TIFFVGetField ( TIFF * tif , uint32_t tag , va_list ap )
```

Like TIFFGetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFVGetField(tif := input_tif; tag := input_tag; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1618) · [tiffio.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L389)


<a id="method-capi_c10f304ef092d5dd"></a>
## `TIFFVGetFieldDefaulted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tag` | `uint32_t` | Parameter of the source C declaration. |
| `ap` | `va_list` | Parameter of the source C declaration. |

```c
extern int TIFFVGetFieldDefaulted ( TIFF * tif , uint32_t tag , va_list ap )
```

Like TIFFGetField, but return any default value if the tag is not present in the directory.

NB:	We use the value in the directory, rather than
explicit values so that defaults exist only one
place in the library -- in TIFFDefaultDirectory.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFVGetFieldDefaulted(tif := input_tif; tag := input_tag; ap := input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_aux.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_aux.c#L300) · [tiffio.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L391)


<a id="method-capi_e0de4c18a277a747"></a>
## `TIFFVSetField`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `va_list` | Parameter of the source C declaration. |

```c
extern int TIFFVSetField ( TIFF * , uint32_t , va_list )
```

Like TIFFSetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFVSetField(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dir.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1220) · [tiffio.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L454)


<a id="method-capi_58e8ca0381008125"></a>
## `TIFFVStripSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `nrows` | `uint32_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFVStripSize ( TIFF * tif , uint32_t nrows )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFVStripSize(tif := input_tif; nrows := input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L406)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca5bede6ba017b51"></a>
## `TIFFVStripSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `nrows` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFVStripSize64 ( TIFF * tif , uint32_t nrows )
```

Compute the # bytes in a variable height, row-aligned strip.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFVStripSize64(tif := input_tif; nrows := input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_strip.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L168) · [tiffio.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L405)


<a id="method-capi_c80a3d2af5e14b65"></a>
## `TIFFVTileSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `nrows` | `uint32_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFVTileSize ( TIFF * tif , uint32_t nrows )
```

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFVTileSize(tif := input_tif; nrows := input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L412)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8578504c8149dad"></a>
## `TIFFVTileSize64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `nrows` | `uint32_t` | Parameter of the source C declaration. |

```c
extern uint64_t TIFFVTileSize64 ( TIFF * tif , uint32_t nrows )
```

Compute the # bytes in a variable length, row-aligned tile.

**Native result:** `uint64_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFVTileSize64(tif := input_tif; nrows := input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_tile.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L223) · [tiffio.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L411)


<a id="method-capi_fed3a927e75c05ae"></a>
## `TIFFWarning`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `const char *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern void TIFFWarning ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L502)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b4acd641e597672"></a>
## `TIFFWarningExt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `thandle_t` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern void TIFFWarningExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L504)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3800512ee49a1863"></a>
## `TIFFWarningExtR`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `const char *` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
extern void TIFFWarningExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tiffio.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L511)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96404151f108f5b0"></a>
## `TIFFWriteBufferSetup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `bp` | `void *` | Parameter of the source C declaration. |
| `size` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern int TIFFWriteBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

Setup the raw data buffer used for encoding.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteBufferSetup(tif := input_tif; bp := input_bp; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L710) · [tiffio.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L441)


<a id="method-capi_8a2ec1a9c73af85f"></a>
## `TIFFWriteCheck`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `int` | Parameter of the source C declaration. |
| `arg3` | `const char *` | Parameter of the source C declaration. |

```c
extern int TIFFWriteCheck ( TIFF * , int , const char * )
```

Verify file is writable and that the directory information is setup properly. In doing the latter we also "freeze" the state of the directory so that important information is not changed.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteCheck(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L635) · [tiffio.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L443)


<a id="method-capi_4d69ea5273519ed3"></a>
## `TIFFWriteCustomDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |
| `arg2` | `uint64_t *` | Parameter of the source C declaration. |

```c
extern int TIFFWriteCustomDirectory ( TIFF * , uint64_t * )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteCustomDirectory(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L457)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a919531025ef3d06"></a>
## `TIFFWriteDirectory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFF *` | Parameter of the source C declaration. |

```c
extern int TIFFWriteDirectory ( TIFF * )
```

Write the contents of the current directory to the specified file. This routine doesn't handle overwriting a directory with auxiliary storage that's been changed.

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteDirectory(arg1 := input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_dirwrite.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L232) · [tiffio.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L456)


<a id="method-capi_6b16e2d9fe14ac5b"></a>
## `TIFFWriteEncodedStrip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strip` | `uint32_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `cc` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFWriteEncodedStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

Encode the supplied data and write it to the specified strip.

NB: Image length must be setup before writing.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteEncodedStrip(tif := input_tif; strip := input_strip; data := input_data; cc := input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L243) · [tiffio.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L579)


<a id="method-capi_617db38a761fd4a2"></a>
## `TIFFWriteEncodedTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tile` | `uint32_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `cc` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFWriteEncodedTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

Encode the supplied data and write it to the specified tile. There must be space for the data. The function clamps individual writes to a tile to the tile size, but does not (and can not) check that multiple writes to the same tile do not write more than tile size data.

NB: Image length must be setup before writing; this
interface does not support automatically growing
the image on each write (as TIFFWriteScanline does).

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteEncodedTile(tif := input_tif; tile := input_tile; data := input_data; cc := input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L436) · [tiffio.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L583)


<a id="method-capi_dcf0dd20aa8c5a8c"></a>
## `TIFFWriteRawStrip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `strip` | `uint32_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `cc` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFWriteRawStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

Write the supplied data to the specified strip.

NB: Image length must be setup before writing.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteRawStrip(tif := input_tif; strip := input_strip; data := input_data; cc := input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L357) · [tiffio.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L581)


<a id="method-capi_9c328cc646a8e45b"></a>
## `TIFFWriteRawTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `tile` | `uint32_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `cc` | `tmsize_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFWriteRawTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

Write the supplied data to the specified strip. There must be space for the data; we don't check if strips overlap!

NB: Image length must be setup before writing; this
interface does not support automatically growing
the image on each write (as TIFFWriteScanline does).

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteRawTile(tif := input_tif; tile := input_tile; data := input_data; cc := input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L558) · [tiffio.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L585)


<a id="method-capi_9ebf776d5177c96c"></a>
## `TIFFWriteScanline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `row` | `uint32_t` | Parameter of the source C declaration. |
| `sample` | `uint16_t` | Parameter of the source C declaration. |

```c
extern int TIFFWriteScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteScanline(tif := input_tif; buf := input_buf; row := input_row; sample := input_sample)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L477)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19ec7bf35183aa91"></a>
## `TIFFWriteTile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tif` | `TIFF *` | Parameter of the source C declaration. |
| `buf` | `void *` | Parameter of the source C declaration. |
| `x` | `uint32_t` | Parameter of the source C declaration. |
| `y` | `uint32_t` | Parameter of the source C declaration. |
| `z` | `uint32_t` | Parameter of the source C declaration. |
| `s` | `uint16_t` | Parameter of the source C declaration. |

```c
extern tmsize_t TIFFWriteTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Write and compress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

**Native result:** `tmsize_t`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFWriteTile(tif := input_tif; buf := input_buf; x := input_x; y := input_y; z := input_z; s := input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_write.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L417) · [tiffio.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L564)


<a id="method-capi_b89f3b03741355b3"></a>
## `TIFFXYZToRGB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFCIELabToRGB *` | Parameter of the source C declaration. |
| `arg2` | `float` | Parameter of the source C declaration. |
| `arg3` | `float` | Parameter of the source C declaration. |
| `arg4` | `float` | Parameter of the source C declaration. |
| `arg5` | `uint32_t *` | Parameter of the source C declaration. |
| `arg6` | `uint32_t *` | Parameter of the source C declaration. |
| `arg7` | `uint32_t *` | Parameter of the source C declaration. |

```c
extern void TIFFXYZToRGB ( TIFFCIELabToRGB * , float , float , float , uint32_t * , uint32_t * , uint32_t * )
```

Convert color value from the XYZ space to RGB.

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFXYZToRGB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_color.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L86) · [tiffio.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L641)


<a id="method-capi_64f7e6315e64ab2c"></a>
## `TIFFYCbCrToRGBInit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFYCbCrToRGB *` | Parameter of the source C declaration. |
| `arg2` | `float *` | Parameter of the source C declaration. |
| `arg3` | `float *` | Parameter of the source C declaration. |

```c
extern int TIFFYCbCrToRGBInit ( TIFFYCbCrToRGB * , float * , float * )
```

Initialize the YCbCr->RGB conversion tables. The conversion is done according to the 6.0 spec:

R = Y + Cr*(2 - 2*LumaRed)
B = Y + Cb*(2 - 2*LumaBlue)
G =   Y
- LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
- LumaRed*Cr*(2-2*LumaRed)/LumaGreen

To avoid floating point arithmetic the fractional constants that
come out of the equations are represented as fixed point values
in the range 0...2^16.  We also eliminate multiplications by
pre-calculating possible values indexed by Cb and Cr (this code
assumes conversion is being done for 8-bit samples).

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFYCbCrToRGBInit(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tif_color.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L235) · [tiffio.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L644)


<a id="method-capi_03f7623eee27e85d"></a>
## `TIFFYCbCrtoRGB`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `TIFFYCbCrToRGB *` | Parameter of the source C declaration. |
| `arg2` | `uint32_t` | Parameter of the source C declaration. |
| `arg3` | `int32_t` | Parameter of the source C declaration. |
| `arg4` | `int32_t` | Parameter of the source C declaration. |
| `arg5` | `uint32_t *` | Parameter of the source C declaration. |
| `arg6` | `uint32_t *` | Parameter of the source C declaration. |
| `arg7` | `uint32_t *` | Parameter of the source C declaration. |

```c
extern void TIFFYCbCrtoRGB ( TIFFYCbCrToRGB * , uint32_t , int32_t , int32_t , uint32_t * , uint32_t * , uint32_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\TIFFYCbCrtoRGB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L645)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_34f84cf4f4f0c972"></a>
## `XYZtoRGB24`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `float *` | Parameter of the source C declaration. |
| `arg2` | `uint8_t *` | Parameter of the source C declaration. |

```c
extern void XYZtoRGB24 ( float * , uint8_t * )
```

**Native result:** `void`.

**Call shape:**

```lm2
image\tiff\libtiff\XYZtoRGB24(arg1 := input_arg1; arg2 := input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L618)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1487229d27c7dc59"></a>
## `uv_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `double *` | Parameter of the source C declaration. |
| `arg2` | `double *` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
extern int uv_decode ( double * , double * , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\uv_decode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L619)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d060f56690b4b9b"></a>
## `uv_encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg1` | `double` | Parameter of the source C declaration. |
| `arg2` | `double` | Parameter of the source C declaration. |
| `arg3` | `int` | Parameter of the source C declaration. |

```c
extern int uv_encode ( double , double , int )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\tiff\libtiff\uv_encode(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tiffio.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L631)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
