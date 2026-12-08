# knowledge_extra:matio — method reference

Pinned source version: `1.6.0`. License: BSD-2-Clause AND CC0-1.0 AND LicenseRef-snprintf-permissive.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_4b7870784a51d670"></a>
## `Mat_CalcSingleSubscript`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const_int_ptr` | Dimensions of the variable |
| `subs` | `const_int_ptr` | Array of dimension subscripts |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript ( int rank , const int * dims , const int * subs )
```

Other functions

Calculate a single subscript from a set of subscript values

Calculates a single linear subscript (0-relative) given a 1-relative
subscript for each dimension.  The calculation uses the formula below where
index is the linear index, s is an array of length RANK where each element
is the subscript for the corresponding dimension, D is an array whose
elements are the dimensions of the variable.
[
index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ]
]

**Result:** Single (linear) subscript

**Call shape [`Mat_CalcSingleSubscript`](../document.lm2#L69359):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2180)

Source: [mat.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2163) · [matio.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L342) · [matio.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L343)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_1bb3065c6ee5943c"></a>
## `Mat_CalcSingleSubscript2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const_size_t_ptr` | Dimensions of the variable |
| `subs` | `const_size_t_ptr` | Array of dimension subscripts |
| `index` | `@size_t` | [out] Single (linear) subscript |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript2 ( int rank , const size_t * dims , const size_t * subs , size_t * index )
```

Calculate a single subscript from a set of subscript values

Calculates a single linear subscript (0-relative) given a 1-relative
subscript for each dimension.  The calculation uses the formula below where
index is the linear index, s is an array of length RANK where each element
is the subscript for the corresponding dimension, D is an array whose
elements are the dimensions of the variable.
[
index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ]
]

**Result:** 0 on success

**Call shape [`Mat_CalcSingleSubscript2`](../document.lm2#L69393):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2229)

Source: [mat.c:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2211) · [matio.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L344)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_8495062b4e612b53"></a>
## `Mat_CalcSubscripts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const_int_ptr` | Dimensions of the variable |
| `index` | `int` | Linear index |

**LMX result type:** `@EXTERN_int`.

```c
EXTERN int * Mat_CalcSubscripts ( int rank , const int * dims , int index )
```

Calculate a set of subscript values from a single(linear) subscript

Calculates 1-relative subscripts for each dimension given a 0-relative
linear index.  Subscripts are calculated as follows where s is the array
of dimension subscripts, D is the array of dimensions, and index is the
linear index.
[
s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1
]
[
L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m
]

**Result:** Array of dimension subscripts

**Call shape [`Mat_CalcSubscripts`](../document.lm2#L69375):**

```lm2
document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2272)

Source: [mat.c:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2253) · [matio.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L346)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_08e99f1257bce819"></a>
## `Mat_CalcSubscripts2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const_size_t_ptr` | Dimensions of the variable |
| `index` | `size_t` | Linear index |

**LMX result type:** `@EXTERN_size_t`.

```c
EXTERN size_t * Mat_CalcSubscripts2 ( int rank , const size_t * dims , size_t index )
```

Calculate a set of subscript values from a single(linear) subscript

Calculates 1-relative subscripts for each dimension given a 0-relative
linear index.  Subscripts are calculated as follows where s is the array
of dimension subscripts, D is the array of dimensions, and index is the
linear index.
[
s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1
]
[
L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m
]

**Result:** Array of dimension subscripts

**Call shape [`Mat_CalcSubscripts2`](../document.lm2#L69409):**

```lm2
document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2314)

Source: [mat.c:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2295) · [matio.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L347)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_970060d7a2afaa63"></a>
## `Mat_Close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_Close ( mat_t * mat )
```

Closes an open Matlab MAT file

Closes the given Matlab MAT file and frees any memory with it.

**Result:** 0 on success

**Call shape [`Mat_Close`](../document.lm2#L69980):**

```lm2
document\matrix\matio\Mat_Close(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-927)

Source: [mat.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L919) · [matio.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L276)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_892d5a89fbe4c2b6"></a>
## `Mat_CreateVer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matname` | `const_char_ptr` | Name of MAT file to create |
| `hdr_str` | `const_char_ptr` | Optional header string, NULL to use default |
| `mat_file_ver` | `enum_mat_ft` | MAT file version to create |

**LMX result type:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_CreateVer ( const char * matname , const char * hdr_str , enum mat_ft mat_file_ver )
```

Create new Matlab MAT file

Creates a new Matlab MAT file

Tries to create a new Matlab MAT file with the given name and optional
header string.  If no header string is given, the default string
is used containing the software, version, and date in it.  If a header
string is given, at most the first 116 characters is written to the file.
The given header string need not be the full 116 characters, but MUST be
NULL terminated.

**Result:** A pointer to the MAT file or NULL if it failed.  This is not a
simple FILE * and should not be used as one.

**Call shape [`Mat_CreateVer`](../document.lm2#L69261):**

```lm2
document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-683)

Source: [mat.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L667) · [matio.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L273) · [matio.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L275)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_764572380f522dcf"></a>
## `Mat_Critical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const_char_ptr` | format string identical to printf format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_Critical ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN void`.

**Call form `Mat_Critical`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-381)

Source: [matio.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L257) · [io.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L377)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_92577a2fdaafba24"></a>
## `Mat_DebugMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `level` | `int` | debug level |
| `format` | `const_char_ptr` | message format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_DebugMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Native result:** `EXTERN int`.

**Call form `Mat_DebugMessage`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-332)

Source: [matio.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L266) · [io.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L329) · [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L328)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_726c9349a840d28c"></a>
## `Mat_Error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const_char_ptr` | format string identical to printf format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Error ( const char * format , ... ) MATIO_NORETURNATTR MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN MATIO_NORETURN void`.

**Call form `Mat_Error`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-398)

Source: [matio.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L258) · [io.c:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L394)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_7aace6b0c4141e69"></a>
## `Mat_GetDir`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `n` | `@size_t` | [out] Number of variables in the given MAT file |

**LMX result type:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_GetDir ( mat_t * mat , size_t * n )
```

Gets a list of the variables of a MAT file

Gets a list of the variables of a MAT file

**Result:** Array of variable names

**Call shape [`Mat_GetDir`](../document.lm2#L69782):**

```lm2
document\matrix\matio\Mat_GetDir(input_mat input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1046)

Source: [mat.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1037) · [matio.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L282)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_628668d4fc2e7f43"></a>
## `Mat_GetFileAccessMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@const_mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_enum_mat_acc`.

```c
EXTERN enum mat_acc Mat_GetFileAccessMode ( const mat_t * mat )
```

Gets the file access mode of the given MAT file

Gets the file access mode of the given MAT file

**Result:** MAT file access mode

**Call shape [`Mat_GetFileAccessMode`](../document.lm2#L69879):**

```lm2
document\matrix\matio\Mat_GetFileAccessMode(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-981)

Source: [mat.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L973) · [matio.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L278)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_c40510c58bb2f1c4"></a>
## `Mat_GetFilename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@const_mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetFilename ( const mat_t * mat )
```

Gets the filename for the given MAT file

Gets the filename for the given MAT file

**Result:** MAT filename

**Call shape [`Mat_GetFilename`](../document.lm2#L69901):**

```lm2
document\matrix\matio\Mat_GetFilename(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-997)

Source: [mat.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L989) · [matio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L279)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_5e27162d17a3dbe7"></a>
## `Mat_GetHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@const_mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetHeader ( const mat_t * mat )
```

Gets the header for the given MAT file

Gets the header for the given MAT file

**Result:** MAT header

**Call shape [`Mat_GetHeader`](../document.lm2#L69908):**

```lm2
document\matrix\matio\Mat_GetHeader(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1013)

Source: [mat.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1005) · [matio.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L280)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_6e2028f0726b0831"></a>
## `Mat_GetLibraryVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `major` | `@int` | Pointer to store the library major version number |
| `minor` | `@int` | Pointer to store the library minor version number |
| `release` | `@int` | Pointer to store the library release version number |

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_GetLibraryVersion ( int * major , int * minor , int * release )
```

Library function

Get the version of the library

Gets the version number of the library

**Native result:** `EXTERN void`.

**Call shape [`Mat_GetLibraryVersion`](../document.lm2#L69968):**

```lm2
document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-657)

Source: [mat.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L649) · [matio.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L251) · [matio.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L252)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_dac68f6e93d5db8a"></a>
## `Mat_GetVersion`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@const_mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_enum_mat_ft`.

```c
EXTERN enum mat_ft Mat_GetVersion ( const mat_t * mat )
```

Gets the version of the given MAT file

Gets the version of the given MAT file

**Result:** MAT file version

**Call shape [`Mat_GetVersion`](../document.lm2#L69890):**

```lm2
document\matrix\matio\Mat_GetVersion(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1029)

Source: [mat.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1021) · [matio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L281)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_14a09d69a1866858"></a>
## `Mat_Help`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `helpstr` | `const_char_ptr_array_parameter` | array of strings with NULL as its last element |

**LMX result type:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Help ( const char * helpstr [ ] )
```

Prints a helpstring to stdout and exits with status EXIT_SUCCESS (typically 0)

Prints the array of strings to stdout and exits with status EXIT_SUCCESS.  The array
of strings should have NULL as its last element

**Native result:** `EXTERN MATIO_NORETURN void`.

**Upstream example:**

```c
char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
Mat_Help(helpstr);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`Mat_Help`](../document.lm2#L69094):**

```lm2
document\matrix\matio\Mat_Help(input_helpstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-420)

Source: [io.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L408) · [matio.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L260)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_145845907154d34d"></a>
## `Mat_LogClose`

### Arguments

No arguments.

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_LogClose ( void )
```

Closes the logging system

**Native result:** `EXTERN int`.

**Call shape [`Mat_LogClose`](../document.lm2#L69858):**

```lm2
document\matrix\matio\Mat_LogClose()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [io.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-434)

Source: [io.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L428) · [matio.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L262)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_d8c13f6aae912530"></a>
## `Mat_LogInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prog_name` | `const_char_ptr` | Name of the program initializing the logging functions |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_LogInit ( const char * prog_name )
```

Initializes the logging system

**Result:** 0 on success

**Call shape [`Mat_LogInit`](../document.lm2#L69083):**

```lm2
document\matrix\matio\Mat_LogInit(input_prog_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-450)

Source: [io.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L443) · [matio.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L261)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_ccef6c225b427574"></a>
## `Mat_LogInitFunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prog_name` | `const_char_ptr` | Name of the program initializing the logging functions |
| `log_func` | `Mat_LogInitFunc_log_func_callback` | pointer to the function to do the logging |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_LogInitFunc ( const char * prog_name , void ( * log_func ) ( int log_level , const char * message ) )
```

Initializes the logging system

**Result:** 0 on success

**Call shape [`Mat_LogInitFunc`](../document.lm2#L69244):**

```lm2
document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-471)

Source: [io.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L463) · [matio.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L263)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_34106572540ce0cb"></a>
## `Mat_Message`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const_char_ptr` | message format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_Message ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN int`.

**Call form `Mat_Message`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-307)

Source: [matio.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L265) · [io.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L304)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a87a9710926dc74f"></a>
## `Mat_Open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matname` | `const_char_ptr` | Name of MAT file to open |
| `mode` | `int` | File access mode (MAT_ACC_RDONLY,MAT_ACC_RDWR,etc). |

**LMX result type:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_Open ( const char * matname , int mode )
```

Opens an existing Matlab MAT file

Tries to open a Matlab MAT file with the given name

**Result:** A pointer to the MAT file or NULL if it failed.  This is not a
simple FILE * and should not be used as one.

**Call shape [`Mat_Open`](../document.lm2#L69305):**

```lm2
document\matrix\matio\Mat_Open(input_matname input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-719)

Source: [mat.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L709) · [matio.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L277)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_e4a0fd5db1f648b0"></a>
## `Mat_Rewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_Rewind ( mat_t * mat )
```

Rewinds a Matlab MAT file to the first variable

Rewinds a Matlab MAT file to the first variable

**Result:** 0 on success

**Call shape [`Mat_Rewind`](../document.lm2#L69987):**

```lm2
document\matrix\matio\Mat_Rewind(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1128)

Source: [mat.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1120) · [matio.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L283)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_455163f1ae540e99"></a>
## `Mat_SetDebug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | sets logging debug level |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_SetDebug ( int d )
```

Set debug parameter

Sets the debug level.  This value is used by
program to determine what information should be printed to the screen

**Native result:** `EXTERN int`.

**Call shape [`Mat_SetDebug`](../document.lm2#L69188):**

```lm2
document\matrix\matio\Mat_SetDebug(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-293)

Source: [io.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L285) · [matio.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L256)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a48212b0db5c35bb"></a>
## `Mat_SetVerbose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `verb` | `int` | sets logging verbosity level |
| `s` | `int` | sets logging silent level |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_SetVerbose ( int verb , int s )
```

io.c

Sets verbose parameters

Sets the verbose level and silent level.  These values are used by
programs to determine what information should be printed to the screen

**Native result:** `EXTERN int`.

**Call shape [`Mat_SetVerbose`](../document.lm2#L69200):**

```lm2
document\matrix\matio\Mat_SetVerbose(input_verb input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-277)

Source: [io.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L268) · [matio.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L254) · [matio.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L255)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_3ded817195ca9354"></a>
## `Mat_SizeOf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data_type` | `enum_matio_types` | Data type enumeration |

**LMX result type:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOf ( enum matio_types data_type )
```

Calculate the size of MAT data types

**Result:** size of the data type in bytes

**Call shape [`Mat_SizeOf`](../document.lm2#L69166):**

```lm2
document\matrix\matio\Mat_SizeOf(input_data_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [io.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-507)

Source: [io.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L500) · [matio.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L269)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_27196d4aa267f7d1"></a>
## `Mat_SizeOfClass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `class_type` | `int` | Matlab class type (MAT_C_*) |

**LMX result type:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOfClass ( int class_type )
```

Returns the size of a Matlab Class

Returns the size (in bytes) of the matlab class class_type

**Result:** Size of the class

**Call shape [`Mat_SizeOfClass`](../document.lm2#L69178):**

```lm2
document\matrix\matio\Mat_SizeOfClass(input_class_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1156)

Source: [mat.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1148) · [matio.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L270)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_62bdea1956fd1b3b"></a>
## `Mat_VarAddStructField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the Structure MAT variable |
| `fieldname` | `const_char_ptr` | Name of field to be added |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarAddStructField ( matvar_t * matvar , const char * fieldname )
```

Adds a field to a structure

Adds the given field to the structure. fields should be an array of matvar_t
pointers of the same size as the structure (i.e. 1 field per structure
element).

**Result:** 0 on success

deprecated: Use Mat_VarAddStructField2 instead.

**Call shape [`Mat_VarAddStructField`](../document.lm2#L69796):**

```lm2
document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-131)

Source: [matvar_struct.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L119) · [matio.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L304)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_23f1404b2baccebe"></a>
## `Mat_VarCalloc`

### Arguments

No arguments.

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCalloc ( void )
```

MAT variable functions

Allocates memory for a new matvar_t and initializes all the fields

**Native result:** `EXTERN matvar_t *`.

**Call shape [`Mat_VarCalloc`](../document.lm2#L69867):**

```lm2
document\matrix\matio\Mat_VarCalloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [mat.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1202)

Source: [mat.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1196) · [matio.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L285) · [matio.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L286)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_0bc89ff60791ba18"></a>
## `Mat_VarCreate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Name of the variable to create |
| `class_type` | `enum_matio_classes` | class type of the variable in Matlab(one of the mx Classes) |
| `data_type` | `enum_matio_types` | data type of the variable (one of the MAT_T_ Types) |
| `rank` | `int` | Rank of the variable |
| `dims` | `const_size_t_ptr` | array of dimensions of the variable of size rank |
| `data` | `const_void_ptr` | pointer to the data |
| `opt` | `int` | 0, or bitwise or of the following options: - MAT_F_DONT_COPY_DATA to just use the pointer to the data and not copy the data itself. Note that the pointer should not be freed until you are done with the mat variable.  The Mat_VarFree function will NOT free data that was created with MAT_F_DONT_COPY_DATA, so free it yourself. - MAT_F_COMPLEX to specify that the data is complex.  The data variable should be a pointer to a mat_complex_split_t type. - MAT_F_GLOBAL to assign the variable as a global variable - MAT_F_LOGICAL to specify that it is a logical variable |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreate ( const char * name , enum matio_classes class_type , enum matio_types data_type , int rank , const size_t * dims , const void * data , int opt )
```

Creates a MAT Variable with the given name and (optionally) data

Creates a MAT variable that can be written to a Matlab MAT file with the
given name, data type, dimensions and data.  Rank should always be 2 or more.
i.e. Scalar values would have rank=2 and dims[2] = {1,1}.  Data type is
one of the MAT_T types.  MAT adds MAT_T_STRUCT and MAT_T_CELL to create
Structures and Cell Arrays respectively.  For MAT_T_STRUCT, data should be a
NULL terminated array of matvar_t * variables (i.e. for a 3x2 structure with
10 fields, there should be 61 matvar_t * variables where the last one is
NULL).  For cell arrays, the NULL termination isn't necessary.  So to create
a cell array of size 3x2, data would be the address of an array of 6
matvar_t * variables.

EXAMPLE:
To create a struct of size 3x2 with 3 fields:

EXAMPLE:
To create a cell array of size 3x2:

**Result:** A MAT variable that can be written to a file or otherwise used

**Upstream example:**

```c
    int rank=2, dims[2] = {3,2}, nfields = 3;
    matvar_t **vars;

    vars = malloc((3*2*nfields+1)*sizeof(matvar_t *));
    vars[0]             = Mat_VarCreate(...);
       :
    vars[3*2*nfields-1] = Mat_VarCreate(...);
    vars[3*2*nfields]   = NULL;
```

Example included in the pinned source documentation; not executed here.

**Upstream example:**

```c
    int rank=2, dims[2] = {3,2};
    matvar_t **vars;

    vars = malloc(3*2*sizeof(matvar_t *));
    vars[0]             = Mat_VarCreate(...);
       :
    vars[5] = Mat_VarCreate(...);
```

Example included in the pinned source documentation; not executed here.

**Call shape [`Mat_VarCreate`](../document.lm2#L69290):**

```lm2
document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1308)

Source: [mat.c:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1251) · [matio.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L287)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_c3526c350f5e7f2a"></a>
## `Mat_VarCreateStruct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Name of the structure variable to create |
| `rank` | `int` | Rank of the variable |
| `dims` | `const_size_t_ptr` | array of dimensions of the variable of size rank |
| `fields` | `const_char_ptr_const_ptr` | Array of `nfields` fieldnames |
| `nfields` | `uint` | Number of fields in the structure |

**LMX result type:** `@EXTERN_MATIO_DEPRECATED_matvar_t`.

```c
EXTERN MATIO_DEPRECATED matvar_t * Mat_VarCreateStruct ( const char * name , int rank , const size_t * dims , const char * const * fields , unsigned nfields )
```

Creates a structure MATLAB variable with the given name and fields

**Result:** Pointer to the new structure MATLAB variable on success, NULL on error

**Call shape [`Mat_VarCreateStruct`](../document.lm2#L69343):**

```lm2
document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-91)

Source: [matvar_struct.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L80) · [matio.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L290)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_73592af256724ed5"></a>
## `Mat_VarCreateStruct2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Name of the structure variable to create |
| `rank` | `int` | Rank of the variable |
| `dims` | `const_size_t_ptr` | array of dimensions of the variable of size rank |
| `fields` | `const_char_ptr_const_ptr` | NULL-terminated array of fieldnames |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreateStruct2 ( const char * name , int rank , const size_t * dims , const char * const * fields )
```

Creates a structure MATLAB variable with the given name and fields

**Result:** Pointer to the new structure MATLAB variable on success, NULL on error

**Call shape [`Mat_VarCreateStruct2`](../document.lm2#L69323):**

```lm2
document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-107)

Source: [matvar_struct.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L97) · [matio.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L293)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_237f5b0c5033445d"></a>
## `Mat_VarDelete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the mat_t file structure |
| `name` | `const_char_ptr` | Name of the variable to delete |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarDelete ( mat_t * mat , const char * name )
```

Deletes a variable from a file

**Result:** 0 on success

**Call shape [`Mat_VarDelete`](../document.lm2#L69628):**

```lm2
document\matrix\matio\Mat_VarDelete(input_mat input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1597)

Source: [mat.c:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1589) · [matio.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L295)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_7208cb418400d258"></a>
## `Mat_VarDuplicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@const_matvar_t` | pointer to the matvar_t structure to be duplicated |
| `opt` | `int` | 0 does a shallow duplicate and only assigns the data pointer to the duplicated array.  1 will do a deep duplicate and actually duplicate the contents of the data.  Warning: If you do a shallow copy and free both structures, the data will be freed twice and memory will be corrupted.  This may be fixed in a later release. |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarDuplicate ( const matvar_t * in , int opt )
```

Duplicates a matvar_t structure

Provides a clean function for duplicating a matvar_t structure.

**Result:** Pointer to the duplicated matvar_t structure.

**Call shape [`Mat_VarDuplicate`](../document.lm2#L69516):**

```lm2
document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1749)

Source: [mat.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1736) · [matio.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L296)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_d28005bff9ff7151"></a>
## `Mat_VarFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the matvar_t structure |

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_VarFree ( matvar_t * matvar )
```

Frees all the allocated memory associated with the structure

Frees memory used by a MAT variable.  Frees the data associated with a
MAT variable if it's non-NULL and MAT_F_DONT_COPY_DATA was not used.

**Native result:** `EXTERN void`.

**Call shape [`Mat_VarFree`](../document.lm2#L70016):**

```lm2
document\matrix\matio\Mat_VarFree(input_matvar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1984)

Source: [mat.c:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1976) · [matio.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L297)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_791506cf277c7a8a"></a>
## `Mat_VarGetCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Pointer to the Cell Array MAT variable |
| `index` | `int` | linear index of cell to return |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetCell ( const matvar_t * matvar , int index )
```

Returns a pointer to the Cell array at a specific index

Returns a pointer to the Cell Array Field at the given 1-relative index.
MAT file must be a version 5 matlab file.

**Result:** Pointer to the Cell Array Field on success, NULL on error

**Call shape [`Mat_VarGetCell`](../document.lm2#L69529):**

```lm2
document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_cell.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-23)

Source: [matvar_cell.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L13) · [matio.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L298)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_239ec5a73ac5ce57"></a>
## `Mat_VarGetCells`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Cell Array matlab variable |
| `start` | `const_int_ptr` | vector of length rank with 0-relative starting coordinates for each dimension. |
| `stride` | `const_int_ptr` | vector of length rank with strides for each dimension. |
| `edge` | `const_int_ptr` | vector of length rank with the number of elements to read in each dimension. |

**LMX result type:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCells ( const matvar_t * matvar , const int * start , const int * stride , const int * edge )
```

Indexes a cell array

Finds cells of a cell array given a start, stride, and edge for each.
dimension.  The cells are placed in a pointer array.  The cells should not
be freed, but the array of pointers should be.  If copies are needed,
use Mat_VarDuplicate on each cell.

Note that this function is limited to structure arrays with a rank less than
10.

**Result:** an array of pointers to the cells

**Call shape [`Mat_VarGetCells`](../document.lm2#L69479):**

```lm2
document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_cell.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-62)

Source: [matvar_cell.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L42) · [matio.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L299)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_cd8ffccbfb291340"></a>
## `Mat_VarGetCellsLinear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Cell Array matlab variable |
| `start` | `int` | starting index |
| `stride` | `int` | stride |
| `edge` | `int` | Number of cells to get |

**LMX result type:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCellsLinear ( const matvar_t * matvar , int start , int stride , int edge )
```

Indexes a cell array

Finds cells of a cell array given a linear indexed start, stride, and edge.
The cells are placed in a pointer array.  The cells themself should not
be freed as they are part of the original cell array, but the pointer array
should be.  If copies are needed, use Mat_VarDuplicate on each of the cells.
MAT file version must be 5.

**Result:** an array of pointers to the cells

**Call shape [`Mat_VarGetCellsLinear`](../document.lm2#L69559):**

```lm2
document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_cell.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-147)

Source: [matvar_cell.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L132) · [matio.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L301)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_04da0cb78b52aa8b"></a>
## `Mat_VarGetClassName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Pointer to the matvar_t structure |

**LMX result type:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_VarGetClassName ( const matvar_t * matvar )
```

Returns the MCOS class name for an opaque/object variable

**Result:** Class name string, or NULL if not an MCOS variable

**Call shape [`Mat_VarGetClassName`](../document.lm2#L69953):**

```lm2
document\matrix\matio\Mat_VarGetClassName(input_matvar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2649)

Source: [mat.c:2642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2642) · [matio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L317)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_9c415487db8ccc25"></a>
## `Mat_VarGetNumberOfFields`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Structure matlab variable |

**LMX result type:** `EXTERN_unsigned`.

```c
EXTERN unsigned Mat_VarGetNumberOfFields ( const matvar_t * matvar )
```

Returns the number of fields in a structure variable

Returns the number of fields in the given structure.

**Result:** Number of fields

**Call shape [`Mat_VarGetNumberOfFields`](../document.lm2#L69931):**

```lm2
document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-192)

Source: [matvar_struct.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L184) · [matio.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L303)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_566426dd470ad09a"></a>
## `Mat_VarGetSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | matlab variable |

**LMX result type:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_VarGetSize ( const matvar_t * matvar )
```

Calculates the size of a matlab variable in bytes

**Result:** size of the variable in bytes, or 0 on error

**Call shape [`Mat_VarGetSize`](../document.lm2#L69920):**

```lm2
document\matrix\matio\Mat_VarGetSize(input_matvar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2346)

Source: [mat.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2339) · [matio.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L302)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_7a91f8e86d57b5b4"></a>
## `Mat_VarGetStructField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Pointer to the Structure MAT variable |
| `name_or_index` | `@` | Name of the field, or the 1-relative index of the field If the index is used, it should be the address of an integer variable whose value is the index number. |
| `opt` | `int` | MAT_BY_NAME if the name_or_index is the name or MAT_BY_INDEX if the index was passed. |
| `index` | `int` | linear index of the structure to find the field of |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructField ( const matvar_t * matvar , void * name_or_index , int opt , int index )
```

Finds a field of a structure

Returns a pointer to the structure field at the given 0-relative index.

**Result:** Pointer to the Structure Field on success, NULL on error

**Call shape [`Mat_VarGetStructField`](../document.lm2#L69598):**

```lm2
document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-325)

Source: [matvar_struct.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L311) · [matio.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L310)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_1d71c3566bddee65"></a>
## `Mat_VarGetStructFieldByIndex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Pointer to the Structure MAT variable |
| `field_index` | `size_t` | 0-relative index of the field. |
| `index` | `size_t` | linear index of the structure array |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByIndex ( const matvar_t * matvar , size_t field_index , size_t index )
```

Finds a field of a structure by the field's index

Returns a pointer to the structure field at the given 0-relative index.

**Result:** Pointer to the structure field on success, NULL on error

**Call shape [`Mat_VarGetStructFieldByIndex`](../document.lm2#L69614):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-235)

Source: [matvar_struct.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L225) · [matio.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L306)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_f2d2e7cebbf0bc28"></a>
## `Mat_VarGetStructFieldByName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Pointer to the Structure MAT variable |
| `field_name` | `const_char_ptr` | Name of the structure field |
| `index` | `size_t` | linear index of the structure array |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByName ( const matvar_t * matvar , const char * field_name , size_t index )
```

Finds a field of a structure by the field's name

Returns a pointer to the structure field at the given 0-relative index.

**Result:** Pointer to the structure field on success, NULL on error

**Call shape [`Mat_VarGetStructFieldByName`](../document.lm2#L69461):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-275)

Source: [matvar_struct.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L265) · [matio.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L308)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_3f3a7e3d35995321"></a>
## `Mat_VarGetStructFieldnames`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Structure matlab variable |

**LMX result type:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_VarGetStructFieldnames ( const matvar_t * matvar )
```

Returns the fieldnames of a structure variable

Returns the fieldnames for the given structure. The returned pointers are
internal to the structure and should not be free'd.

**Result:** Array of fieldnames

**Call shape [`Mat_VarGetStructFieldnames`](../document.lm2#L69942):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-214)

Source: [matvar_struct.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L205) · [matio.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L305)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_33d85b3493421b06"></a>
## `Mat_VarGetStructs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Structure matlab variable |
| `start` | `const_int_ptr` | vector of length rank with 0-relative starting coordinates for each dimension. |
| `stride` | `const_int_ptr` | vector of length rank with strides for each dimension. |
| `edge` | `const_int_ptr` | vector of length rank with the number of elements to read in each dimension. |
| `copy_fields` | `int` | 1 to copy the fields, 0 to just set pointers to them. |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructs ( const matvar_t * matvar , const int * start , const int * stride , const int * edge , int copy_fields )
```

Indexes a structure

Finds structures of a structure array given a start, stride, and edge for
each dimension.  The structures are placed in a new structure array.  If
copy_fields is non-zero, the indexed structures are copied and should be
freed, but if copy_fields is zero, the indexed structures are shallow
duplicates of the original with conserved memory and should be freed.

Note that this function is limited to structure arrays with a rank less than
10.

**Result:** A new structure array with fields indexed from `matvar.`

**Call shape [`Mat_VarGetStructs`](../document.lm2#L69499):**

```lm2
document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-374)

Source: [matvar_struct.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L352) · [matio.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L312)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_177def12c9bebcc3"></a>
## `Mat_VarGetStructsLinear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Structure matlab variable |
| `start` | `int` | starting index (0-relative) |
| `stride` | `int` | stride (1 reads consecutive elements) |
| `edge` | `int` | Number of elements to read |
| `copy_fields` | `int` | 1 to copy the fields, 0 to just set pointers to them. |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructsLinear ( const matvar_t * matvar , int start , int stride , int edge , int copy_fields )
```

Indexes a structure

Finds structures of a structure array given a single (linear)start, stride,
and edge.  The structures are placed in a new structure array.  If
copy_fields is non-zero, the indexed structures are copied and should be
freed, but if copy_fields is zero, the indexed structures are shallow
duplicates of the original with conserved memory and should be freed.
MAT file version must be 5.

**Result:** A new structure with fields indexed from matvar

**Call shape [`Mat_VarGetStructsLinear`](../document.lm2#L69579):**

```lm2
document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-499)

Source: [matvar_struct.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L482) · [matio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L314)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_e2d36f969794f612"></a>
## `Mat_VarPrint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@const_matvar_t` | Pointer to the matvar_t structure |
| `printdata` | `int` | set to 1 if the Variables data should be printed, else 0 |

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_VarPrint ( const matvar_t * matvar , int printdata )
```

Prints the variable information

Prints to stdout the values of the `matvar_t` structure

**Native result:** `EXTERN void`.

**Call shape [`Mat_VarPrint`](../document.lm2#L69541):**

```lm2
document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2481)

Source: [mat.c:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2473) · [matio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L316)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_bf36a80a4343004e"></a>
## `Mat_VarRead`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `name` | `const_char_ptr` | Name of the variable to read |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarRead ( mat_t * mat , const char * name )
```

Reads the variable with the given name from a MAT file

Reads the next variable in the Matlab MAT file

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarRead`](../document.lm2#L69641):**

```lm2
document\matrix\matio\Mat_VarRead(input_mat input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2941)

Source: [mat.c:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2931) · [matio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L318)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_31f6e2ce10ae92fc"></a>
## `Mat_VarReadData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | MAT file to read data from |
| `matvar` | `@matvar_t` | MAT variable information |
| `data` | `@` | pointer to store data in (must be pre-allocated) |
| `start` | `const_int_ptr` | array of starting indices |
| `stride` | `const_int_ptr` | stride of data |
| `edge` | `const_int_ptr` | array specifying the number to read in each direction |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadData ( mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

Reads MAT variable data from a file

Reads data from a MAT variable.  The variable must have been read by
Mat_VarReadInfo.

**Result:** 0 on success

**Call shape [`Mat_VarReadData`](../document.lm2#L69746):**

```lm2
document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2675)

Source: [mat.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2661) · [matio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L319)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_f90828da1c2361cb"></a>
## `Mat_VarReadDataAll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Matlab MAT file structure pointer |
| `matvar` | `@matvar_t` | Variable whose data is to be read |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadDataAll ( mat_t * mat , matvar_t * matvar )
```

Reads all the data for a matlab variable

Allocates memory and reads the data for a given matlab variable.

**Result:** non-zero on error

**Call shape [`Mat_VarReadDataAll`](../document.lm2#L69688):**

```lm2
document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2727)

Source: [mat.c:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2718) · [matio.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L321)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_9873043966bb4106"></a>
## `Mat_VarReadDataLinear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | MAT file to read data from |
| `matvar` | `@matvar_t` | MAT variable information |
| `data` | `@` | pointer to store data in (must be pre-allocated) |
| `start` | `int` | starting index |
| `stride` | `int` | stride of data |
| `edge` | `int` | number of elements to read |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadDataLinear ( mat_t * mat , matvar_t * matvar , void * data , int start , int stride , int edge )
```

Reads a subset of a MAT variable using a 1-D indexing

Reads data from a MAT variable using a linear (1-D) indexing mode. The
variable must have been read by Mat_VarReadInfo.

**Result:** 0 on success

**Call shape [`Mat_VarReadDataLinear`](../document.lm2#L69768):**

```lm2
document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2753)

Source: [mat.c:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2739) · [matio.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L322)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_b00ed6a7aa741087"></a>
## `Mat_VarReadInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `name` | `const_char_ptr` | Name of the variable to read |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadInfo ( mat_t * mat , const char * name )
```

Reads the information of a variable with the given name from a MAT file

Reads the named variable (or the next variable if name is NULL) information
(class,flags-complex/global/logical,rank,dimensions,and name) from the
Matlab MAT file

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadInfo`](../document.lm2#L69649):**

```lm2
document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2875)

Source: [mat.c:2863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2863) · [matio.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L324)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_220bffe162dc5319"></a>
## `Mat_VarReadNext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNext ( mat_t * mat )
```

Reads the next variable in a MAT file

Reads the next variable in the Matlab MAT file

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNext`](../document.lm2#L69998):**

```lm2
document\matrix\matio\Mat_VarReadNext(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2989)

Source: [mat.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2980) · [matio.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L325)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a07a016d3b1b45d7"></a>
## `Mat_VarReadNextInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfo ( mat_t * mat )
```

Reads the information of the next variable in a MAT file

Reads the next variable's information (class,flags-complex/global/logical,
rank,dimensions, name, etc) from the Matlab MAT file. After reading, the MAT
file is positioned past the current variable.

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNextInfo`](../document.lm2#L70005):**

```lm2
document\matrix\matio\Mat_VarReadNextInfo(input_mat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2806)

Source: [mat.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2795) · [matio.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L327)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_ffb737e24610a0ad"></a>
## `Mat_VarReadNextInfoPredicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `pred` | `mat_iter_pred_t` | User callback function |
| `user_data` | `const_void_ptr` | User data to be passed to the callback function |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfoPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

Reads the information of the next variable in a filtered MAT file

Reads the next variable's information (class,flags-complex/global/logical,
rank,dimensions, name, etc) from the Matlab MAT file. Calls a user callback
to check where the variable has to be fully read or skipped.
If skipped tries to read next till accepted or EOF.
After reading, the MAT file is positioned past the current variable.

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNextInfoPredicate`](../document.lm2#L69665):**

```lm2
document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2826)

Source: [mat.c:2811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2811) · [matio.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L328)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_66feeedd1079788b"></a>
## `Mat_VarReadNextPredicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `pred` | `mat_iter_pred_t` | Optional callback selecting variables by name and user context; a zero result skips the variable, while null accepts all. † |
| `user_data` | `const_void_ptr` | Application-defined context associated with this operation or object. † |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

Reads the next variable in a filtered MAT file

Reads the next variable in the Matlab MAT file. Calls a user callback
to check where the variable has to be fully read of skipped.
If skipped tries to read next till accepted or EOF.

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNextPredicate`](../document.lm2#L69674):**

```lm2
document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3006)

Source: [mat.c:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2994) · [matio.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L326)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_0af762344c187dc4"></a>
## `Mat_VarSetCell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the cell array variable |
| `index` | `int` | 0-relative linear index of the cell to set |
| `cell` | `@matvar_t` | Pointer to the cell to set |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetCell ( matvar_t * matvar , int index , matvar_t * cell )
```

Sets the element of the cell array at the specific index

Sets the element of the cell array at the given 0-relative index to `cell.`

**Result:** Pointer to the previous cell element, or NULL if there was no
previous cell element or error.

**Call shape [`Mat_VarSetCell`](../document.lm2#L69830):**

```lm2
document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_cell.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-181)

Source: [matvar_cell.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L170) · [matio.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L330)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_2316a516b93fd30b"></a>
## `Mat_VarSetStructFieldByIndex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the structure MAT variable |
| `field_index` | `size_t` | 0-relative index of the field. |
| `index` | `size_t` | linear index of the structure array |
| `field` | `@matvar_t` | New field variable |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetStructFieldByIndex ( matvar_t * matvar , size_t field_index , size_t index , matvar_t * field )
```

Sets the structure field to the given variable

Sets the structure field specified by the 0-relative field index
field_index for the given 0-relative structure index `index` to
field.

**Result:** Pointer to the previous field (NULL if no previous field)

**Call shape [`Mat_VarSetStructFieldByIndex`](../document.lm2#L69848):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-569)

Source: [matvar_struct.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L556) · [matio.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L331)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_910c71733fbca6f6"></a>
## `Mat_VarSetStructFieldByName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the Structure MAT variable |
| `field_name` | `const_char_ptr` | Name of the structure field |
| `index` | `size_t` | linear index of the structure array |
| `field` | `@matvar_t` | New field variable |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetStructFieldByName ( matvar_t * matvar , const char * field_name , size_t index , matvar_t * field )
```

Sets the structure field to the given variable

Sets the specified structure fieldname at the given 0-relative `index` to
field.

**Result:** Pointer to the previous field (NULL if no previous field)

**Call shape [`Mat_VarSetStructFieldByName`](../document.lm2#L69814):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [matvar_struct.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-609)

Source: [matvar_struct.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L597) · [matio.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L333)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a687c0f2eaeb2bc7"></a>
## `Mat_VarWrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | MAT file to write to |
| `matvar` | `@matvar_t` | MAT variable information to write |
| `compress` | `enum_matio_compression` | Whether or not to compress the data (Only valid for version 5 and 7.3 MAT files and variables with numeric data) |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarWrite ( mat_t * mat , matvar_t * matvar , enum matio_compression compress )
```

Writes the given MAT variable to a MAT file

Writes the MAT variable information stored in matvar to the given MAT file.
The variable will be written to the end of the file.

**Result:** 0 on success

**Call shape [`Mat_VarWrite`](../document.lm2#L69705):**

```lm2
document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3101)

Source: [mat.c:3088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3088) · [matio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L335)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_f8f3ed7c2c0ac8c4"></a>
## `Mat_VarWriteAppend`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | MAT file to write to |
| `matvar` | `@matvar_t` | MAT variable information to write |
| `compress` | `enum_matio_compression` | Whether or not to compress the data (Only valid for version 7.3 MAT files and variables with numeric data) |
| `dim` | `int` | dimension to append data (Only valid for version 7.3 MAT files and variables with numeric data) |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteAppend ( mat_t * mat , matvar_t * matvar , enum matio_compression compress , int dim )
```

Writes/appends the given MAT variable to a version 7.3 MAT file

Writes the numeric data of the MAT variable stored in matvar to the given
MAT file. The variable will be written to the end of the file if it does
not yet exist or appended to the existing variable.

**Result:** 0 on success

**Call shape [`Mat_VarWriteAppend`](../document.lm2#L69724):**

```lm2
document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:3198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3198)

Source: [mat.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3183) · [matio.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L336)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_dc8135c294f75046"></a>
## `Mat_VarWriteData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@const_mat_t` | MAT file to write to |
| `matvar` | `@matvar_t` | MAT variable information to write |
| `data` | `@` | pointer to the data to write |
| `start` | `const_int_ptr` | array of starting indices |
| `stride` | `const_int_ptr` | stride of data |
| `edge` | `const_int_ptr` | array specifying the number to read in each direction |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteData ( const mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

Writes the given data to the MAT variable

Writes data to a MAT variable.  The variable must have previously been
written with Mat_VarWriteInfo.

**Result:** 1

deprecated:
see: Mat_VarWrite/Mat_VarWriteAppend

**Call shape [`Mat_VarWriteData`](../document.lm2#L69445):**

```lm2
document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3078)

Source: [mat.c:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3062) · [matio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L339)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_8fe1b55b76e3e58b"></a>
## `Mat_VarWriteInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@const_mat_t` | MAT file to write to |
| `matvar` | `@matvar_t` | MAT variable information to write |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteInfo ( const mat_t * mat , matvar_t * matvar )
```

Writes the given MAT variable to a MAT file

Writes the MAT variable information stored in matvar to the given MAT file.
The variable will be written to the end of the file.

**Result:** 1

deprecated:
see: Mat_VarWrite/Mat_VarWriteAppend

**Call shape [`Mat_VarWriteInfo`](../document.lm2#L69423):**

```lm2
document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mat.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3053)

Source: [mat.c:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3041) · [matio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L338)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_48e5e6df4d812756"></a>
## `Mat_VerbMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `level` | `int` | verbose level |
| `format` | `const_char_ptr` | message format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VerbMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Native result:** `EXTERN int`.

**Call form `Mat_VerbMessage`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-357)

Source: [matio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L267) · [io.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L354) · [io.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L353)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_73704d8df1bc3a3e"></a>
## `Mat_Warning`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const_char_ptr` | format string identical to printf format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_Warning ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN void`.

**Call form `Mat_Warning`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-491)

Source: [matio.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L268) · [io.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L487)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)
