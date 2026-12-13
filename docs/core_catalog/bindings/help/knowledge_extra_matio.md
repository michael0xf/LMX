# knowledge_extra:matio — method reference

Pinned source version: `1.6.0`. License: BSD-2-Clause AND CC0-1.0 AND LicenseRef-snprintf-permissive.

<a id="example"></a>
## LMX example · `Mat_CalcSingleSubscript`

A matrix has two rows and three columns. Pass dimensions `[2, 3]` and one-based indices `[2, 3]` for the final element.

```lm2
LastMatrixOffset:
    const: @int: dimensions
    const: @int: indices
    return: document\matrix\matio\EXTERN_int
    run:
        int: rank := 2
        return: document\matrix\matio\Mat_CalcSingleSubscript(rank dimensions indices)
```

The linear offset starts at zero, so the sixth element has offset 5.

[`Mat_CalcSingleSubscript`](#method-capi_4b7870784a51d670)

## Practical examples

- [Save a matrix in a MAT file](#scenario-more_data_matio_matrix)

## Function examples

[`Mat_SizeOf`](#worked-capi_3ded817195ca9354) · [`Mat_VarGetSize`](#worked-capi_566426dd470ad09a)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_4b7870784a51d670"></a>
## `Mat_CalcSingleSubscript`

Other functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const: @int` | Dimensions of the variable |
| `subs` | `const: @int` | Array of dimension subscripts |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript ( int rank , const int * dims , const int * subs )
```

**Result:** Single (linear) subscript

**Call shape [`Mat_CalcSingleSubscript`](../document.lm2#L70212):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
```

<details>
<summary>Details from the library documentation</summary>

Calculate a single subscript from a set of subscript values

Calculates a single linear subscript (0-relative) given a 1-relative
subscript for each dimension.  The calculation uses the formula below where
index is the linear index, s is an array of length RANK where each element
is the subscript for the corresponding dimension, D is an array whose
elements are the dimensions of the variable.
[
index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ]
]

</details>

**C implementation:** [mat.c:2180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2180)

Source: [mat.c:2163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2163) · [matio.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-342) · [LMX adapter: document.lm2:70202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70202) · [matio.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-343) · [LMX adapter: document.lm2:70202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70202)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_1bb3065c6ee5943c"></a>
## `Mat_CalcSingleSubscript2`

Calculate a single subscript from a set of subscript values

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const: @size_t` | Dimensions of the variable |
| `subs` | `const: @size_t` | Array of dimension subscripts |
| `index` | `@size_t` | [out] Single (linear) subscript |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript2 ( int rank , const size_t * dims , const size_t * subs , size_t * index )
```

**Result:** 0 on success

**Call shape [`Mat_CalcSingleSubscript2`](../document.lm2#L70245):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
```

<details>
<summary>Details from the library documentation</summary>

Calculates a single linear subscript (0-relative) given a 1-relative
subscript for each dimension.  The calculation uses the formula below where
index is the linear index, s is an array of length RANK where each element
is the subscript for the corresponding dimension, D is an array whose
elements are the dimensions of the variable.
[
index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ]
]

</details>

**C implementation:** [mat.c:2229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2229)

Source: [mat.c:2211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2211) · [matio.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-344) · [LMX adapter: document.lm2:70233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70233)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_8495062b4e612b53"></a>
## `Mat_CalcSubscripts`

Calculate a set of subscript values from a single(linear) subscript

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const: @int` | Dimensions of the variable |
| `index` | `int` | Linear index |

**LMX result type:** `@EXTERN_int`.

```c
EXTERN int * Mat_CalcSubscripts ( int rank , const int * dims , int index )
```

**Result:** Array of dimension subscripts

**Call shape [`Mat_CalcSubscripts`](../document.lm2#L70228):**

```lm2
document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [mat.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2272)

Source: [mat.c:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2253) · [matio.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-346) · [LMX adapter: document.lm2:70217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70217)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_08e99f1257bce819"></a>
## `Mat_CalcSubscripts2`

Calculate a set of subscript values from a single(linear) subscript

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rank` | `int` | Rank of the variable |
| `dims` | `const: @size_t` | Dimensions of the variable |
| `index` | `size_t` | Linear index |

**LMX result type:** `@EXTERN_size_t`.

```c
EXTERN size_t * Mat_CalcSubscripts2 ( int rank , const size_t * dims , size_t index )
```

**Result:** Array of dimension subscripts

**Call shape [`Mat_CalcSubscripts2`](../document.lm2#L70261):**

```lm2
document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [mat.c:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2314)

Source: [mat.c:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2295) · [matio.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-347) · [LMX adapter: document.lm2:70250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70250)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_970060d7a2afaa63"></a>
## `Mat_Close`

Closes an open Matlab MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_Close ( mat_t * mat )
```

**Result:** 0 on success

**Call shape [`Mat_Close`](../document.lm2#L70813):**

```lm2
document\matrix\matio\Mat_Close(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Closes the given Matlab MAT file and frees any memory with it.

</details>

**C implementation:** [mat.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-927)

Source: [mat.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-919) · [matio.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-276) · [LMX adapter: document.lm2:70806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70806)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_892d5a89fbe4c2b6"></a>
## `Mat_CreateVer`

Create new Matlab MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matname` | `const: @char` | Name of MAT file to create |
| `hdr_str` | `const: @char` | Optional header string, NULL to use default |
| `mat_file_ver` | `enum_mat_ft` | MAT file version to create |

**LMX result type:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_CreateVer ( const char * matname , const char * hdr_str , enum mat_ft mat_file_ver )
```

**Result:** A pointer to the MAT file or NULL if it failed.  This is not a
simple FILE * and should not be used as one.

**Call shape [`Mat_CreateVer`](../document.lm2#L70115):**

```lm2
document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
```

<details>
<summary>Details from the library documentation</summary>

Creates a new Matlab MAT file

Tries to create a new Matlab MAT file with the given name and optional
header string.  If no header string is given, the default string
is used containing the software, version, and date in it.  If a header
string is given, at most the first 116 characters is written to the file.
The given header string need not be the full 116 characters, but MUST be
NULL terminated.

</details>

**C implementation:** [mat.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-683)

Source: [mat.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-667) · [matio.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-273) · [LMX adapter: document.lm2:70104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70104) · [matio.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-275) · [LMX adapter: document.lm2:70104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70104)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_764572380f522dcf"></a>
## `Mat_Critical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | format string identical to printf format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_Critical ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN void`.

**Call form `Mat_Critical`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-381)

Source: [matio.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-257) · [LMX description: knowledge_extra_matio.lmx:52](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-52) · [io.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-377)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_92577a2fdaafba24"></a>
## `Mat_DebugMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `level` | `int` | debug level |
| `format` | `const: @char` | message format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_DebugMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Native result:** `EXTERN int`.

**Call form `Mat_DebugMessage`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-332)

Source: [matio.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-266) · [LMX description: knowledge_extra_matio.lmx:53](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-53) · [io.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-329) · [io.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-328)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_726c9349a840d28c"></a>
## `Mat_Error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | format string identical to printf format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Error ( const char * format , ... ) MATIO_NORETURNATTR MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN MATIO_NORETURN void`.

**Call form `Mat_Error`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-398)

Source: [matio.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-258) · [LMX description: knowledge_extra_matio.lmx:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-54) · [io.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-394)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_7aace6b0c4141e69"></a>
## `Mat_GetDir`

Gets a list of the variables of a MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `n` | `@size_t` | [out] Number of variables in the given MAT file |

**LMX result type:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_GetDir ( mat_t * mat , size_t * n )
```

**Result:** Array of variable names

**Call shape [`Mat_GetDir`](../document.lm2#L70618):**

```lm2
document\matrix\matio\Mat_GetDir(input_mat input_n)
```

<details>
<summary>Details from the library documentation</summary>

Gets a list of the variables of a MAT file

</details>

**C implementation:** [mat.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1046)

Source: [mat.c:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1037) · [matio.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-282) · [LMX adapter: document.lm2:70609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70609)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_628668d4fc2e7f43"></a>
## `Mat_GetFileAccessMode`

Gets the file access mode of the given MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `const: @mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_enum_mat_acc`.

```c
EXTERN enum mat_acc Mat_GetFileAccessMode ( const mat_t * mat )
```

**Result:** MAT file access mode

**Call shape [`Mat_GetFileAccessMode`](../document.lm2#L70714):**

```lm2
document\matrix\matio\Mat_GetFileAccessMode(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Gets the file access mode of the given MAT file

</details>

**C implementation:** [mat.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-981)

Source: [mat.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-973) · [matio.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-278) · [LMX adapter: document.lm2:70707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70707)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_c40510c58bb2f1c4"></a>
## `Mat_GetFilename`

Gets the filename for the given MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `const: @mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetFilename ( const mat_t * mat )
```

**Result:** MAT filename

**Call shape [`Mat_GetFilename`](../document.lm2#L70736):**

```lm2
document\matrix\matio\Mat_GetFilename(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Gets the filename for the given MAT file

</details>

**C implementation:** [mat.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-997)

Source: [mat.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-989) · [matio.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-279) · [LMX adapter: document.lm2:70729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70729)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_5e27162d17a3dbe7"></a>
## `Mat_GetHeader`

Gets the header for the given MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `const: @mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetHeader ( const mat_t * mat )
```

**Result:** MAT header

**Call shape [`Mat_GetHeader`](../document.lm2#L70743):**

```lm2
document\matrix\matio\Mat_GetHeader(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Gets the header for the given MAT file

</details>

**C implementation:** [mat.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1013)

Source: [mat.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1005) · [matio.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-280) · [LMX adapter: document.lm2:70729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70729)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_6e2028f0726b0831"></a>
## `Mat_GetLibraryVersion`

Library function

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

**Native result:** `EXTERN void`.

**Call shape [`Mat_GetLibraryVersion`](../document.lm2#L70801):**

```lm2
document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
```

<details>
<summary>Details from the library documentation</summary>

Get the version of the library

Gets the version number of the library

</details>

**C implementation:** [mat.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-657)

Source: [mat.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-649) · [matio.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-251) · [LMX adapter: document.lm2:70793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70793) · [matio.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-252) · [LMX adapter: document.lm2:70793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70793)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_dac68f6e93d5db8a"></a>
## `Mat_GetVersion`

Gets the version of the given MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `const: @mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_enum_mat_ft`.

```c
EXTERN enum mat_ft Mat_GetVersion ( const mat_t * mat )
```

**Result:** MAT file version

**Call shape [`Mat_GetVersion`](../document.lm2#L70725):**

```lm2
document\matrix\matio\Mat_GetVersion(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Gets the version of the given MAT file

</details>

**C implementation:** [mat.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1029)

Source: [mat.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1021) · [matio.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-281) · [LMX adapter: document.lm2:70718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70718)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_14a09d69a1866858"></a>
## `Mat_Help`

Prints a helpstring to stdout and exits with status EXIT_SUCCESS (typically 0)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `helpstr` | `const: @[]@char` | array of strings with NULL as its last element |

**LMX result type:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Help ( const char * helpstr [ ] )
```

**Native result:** `EXTERN MATIO_NORETURN void`.

**Upstream example:**

```c
char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
Mat_Help(helpstr);
```

**Call shape [`Mat_Help`](../document.lm2#L69956):**

```lm2
document\matrix\matio\Mat_Help(input_helpstr)
```

<details>
<summary>Details from the library documentation</summary>

Prints the array of strings to stdout and exits with status EXIT_SUCCESS.  The array
of strings should have NULL as its last element

</details>

**C implementation:** [io.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-420)

Source: [io.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-408) · [matio.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-260) · [LMX adapter: document.lm2:69950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69950)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_145845907154d34d"></a>
## `Mat_LogClose`

Closes the logging system

### Arguments

No arguments.

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_LogClose ( void )
```

**Native result:** `EXTERN int`.

**Call shape [`Mat_LogClose`](../document.lm2#L70693):**

```lm2
document\matrix\matio\Mat_LogClose()
```

**C implementation:** [io.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-434)

Source: [io.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-428) · [matio.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-262) · [LMX adapter: document.lm2:70687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70687)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_d8c13f6aae912530"></a>
## `Mat_LogInit`

Initializes the logging system

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prog_name` | `const: @char` | Name of the program initializing the logging functions |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_LogInit ( const char * prog_name )
```

**Result:** 0 on success

**Call shape [`Mat_LogInit`](../document.lm2#L69945):**

```lm2
document\matrix\matio\Mat_LogInit(input_prog_name)
```

**C implementation:** [io.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-450)

Source: [io.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-443) · [matio.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-261) · [LMX adapter: document.lm2:69938](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-69938)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_ccef6c225b427574"></a>
## `Mat_LogInitFunc`

Initializes the logging system

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prog_name` | `const: @char` | Name of the program initializing the logging functions |
| `log_func` | `Mat_LogInitFunc_log_func_callback` | pointer to the function to do the logging |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_LogInitFunc ( const char * prog_name , void ( * log_func ) ( int log_level , const char * message ) )
```

**Result:** 0 on success

**Call shape [`Mat_LogInitFunc`](../document.lm2#L70099):**

```lm2
document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
```

**C implementation:** [io.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-471)

Source: [io.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-463) · [matio.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-263) · [LMX adapter: document.lm2:70090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70090)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_34106572540ce0cb"></a>
## `Mat_Message`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | message format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_Message ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN int`.

**Call form `Mat_Message`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-307)

Source: [matio.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-265) · [LMX description: knowledge_extra_matio.lmx:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-65) · [io.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-304)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a87a9710926dc74f"></a>
## `Mat_Open`

Opens an existing Matlab MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matname` | `const: @char` | Name of MAT file to open |
| `mode` | `int` | File access mode (MAT_ACC_RDONLY,MAT_ACC_RDWR,etc). |

**LMX result type:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_Open ( const char * matname , int mode )
```

**Result:** A pointer to the MAT file or NULL if it failed.  This is not a
simple FILE * and should not be used as one.

**Call shape [`Mat_Open`](../document.lm2#L70159):**

```lm2
document\matrix\matio\Mat_Open(input_matname input_mode)
```

<details>
<summary>Details from the library documentation</summary>

Tries to open a Matlab MAT file with the given name

</details>

**C implementation:** [mat.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-719)

Source: [mat.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-709) · [matio.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-277) · [LMX adapter: document.lm2:70149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70149)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_e4a0fd5db1f648b0"></a>
## `Mat_Rewind`

Rewinds a Matlab MAT file to the first variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_Rewind ( mat_t * mat )
```

**Result:** 0 on success

**Call shape [`Mat_Rewind`](../document.lm2#L70820):**

```lm2
document\matrix\matio\Mat_Rewind(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Rewinds a Matlab MAT file to the first variable

</details>

**C implementation:** [mat.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1128)

Source: [mat.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1120) · [matio.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-283) · [LMX adapter: document.lm2:70806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70806)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_455163f1ae540e99"></a>
## `Mat_SetDebug`

Set debug parameter

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | sets logging debug level |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_SetDebug ( int d )
```

**Native result:** `EXTERN int`.

**Call shape [`Mat_SetDebug`](../document.lm2#L70038):**

```lm2
document\matrix\matio\Mat_SetDebug(input_d)
```

<details>
<summary>Details from the library documentation</summary>

Sets the debug level.  This value is used by
program to determine what information should be printed to the screen

</details>

**C implementation:** [io.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-293)

Source: [io.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-285) · [matio.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-256) · [LMX adapter: document.lm2:70032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70032)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a48212b0db5c35bb"></a>
## `Mat_SetVerbose`

io.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `verb` | `int` | sets logging verbosity level |
| `s` | `int` | sets logging silent level |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_SetVerbose ( int verb , int s )
```

**Native result:** `EXTERN int`.

**Call shape [`Mat_SetVerbose`](../document.lm2#L70049):**

```lm2
document\matrix\matio\Mat_SetVerbose(input_verb input_s)
```

<details>
<summary>Details from the library documentation</summary>

Sets verbose parameters

Sets the verbose level and silent level.  These values are used by
programs to determine what information should be printed to the screen

</details>

**C implementation:** [io.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-277)

Source: [io.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-268) · [matio.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-254) · [LMX adapter: document.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70042) · [matio.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-255) · [LMX adapter: document.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70042)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_3ded817195ca9354"></a>
## `Mat_SizeOf`

Calculate the size of MAT data types

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data_type` | `enum_matio_types` | Data type enumeration |

**LMX result type:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOf ( enum matio_types data_type )
```

**Result:** size of the data type in bytes

**Call shape [`Mat_SizeOf`](../document.lm2#L70016):**

```lm2
document\matrix\matio\Mat_SizeOf(input_data_type)
```

<a id="worked-capi_3ded817195ca9354"></a>
**LMX example · `Mat_SizeOf`**

Collect the inputs of `Mat_SizeOf` in one method description.

```lm2
ReadMatSizeOf:
    document\matrix\matio\enum_matio_types: data_type
    return: document\matrix\matio\EXTERN_size_t
    run:
        return: document\matrix\matio\Mat_SizeOf(data_type)
```

Calling `run` yields a `EXTERN_size_t` value that another method of the same input type can receive.

**C implementation:** [io.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-507)

Source: [io.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-500) · [matio.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-269) · [LMX adapter: document.lm2:70009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70009)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_27196d4aa267f7d1"></a>
## `Mat_SizeOfClass`

Returns the size of a Matlab Class

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `class_type` | `int` | Matlab class type (MAT_C_*) |

**LMX result type:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOfClass ( int class_type )
```

**Result:** Size of the class

**Call shape [`Mat_SizeOfClass`](../document.lm2#L70028):**

```lm2
document\matrix\matio\Mat_SizeOfClass(input_class_type)
```

<details>
<summary>Details from the library documentation</summary>

Returns the size (in bytes) of the matlab class class_type

</details>

**C implementation:** [mat.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1156)

Source: [mat.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1148) · [matio.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-270) · [LMX adapter: document.lm2:70021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70021)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_62bdea1956fd1b3b"></a>
## `Mat_VarAddStructField`

Adds a field to a structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the Structure MAT variable |
| `fieldname` | `const: @char` | Name of field to be added |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarAddStructField ( matvar_t * matvar , const char * fieldname )
```

**Result:** 0 on success

**Call shape [`Mat_VarAddStructField`](../document.lm2#L70632):**

```lm2
document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
```

<details>
<summary>Details from the library documentation</summary>

Adds the given field to the structure. fields should be an array of matvar_t
pointers of the same size as the structure (i.e. 1 field per structure
element).

deprecated: Use Mat_VarAddStructField2 instead.

</details>

**C implementation:** [matvar_struct.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-131)

Source: [matvar_struct.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-119) · [matio.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-304) · [LMX adapter: document.lm2:70623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70623)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_23f1404b2baccebe"></a>
## `Mat_VarCalloc`

MAT variable functions

### Arguments

No arguments.

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCalloc ( void )
```

**Native result:** `EXTERN matvar_t *`.

**Call shape [`Mat_VarCalloc`](../document.lm2#L70702):**

```lm2
document\matrix\matio\Mat_VarCalloc()
```

<details>
<summary>Details from the library documentation</summary>

Allocates memory for a new matvar_t and initializes all the fields

</details>

**C implementation:** [mat.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1202)

Source: [mat.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1196) · [matio.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-285) · [LMX adapter: document.lm2:70696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70696) · [matio.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-286) · [LMX adapter: document.lm2:70696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70696)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_0bc89ff60791ba18"></a>
## `Mat_VarCreate`

Creates a MAT Variable with the given name and (optionally) data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Name of the variable to create |
| `class_type` | `enum_matio_classes` | class type of the variable in Matlab(one of the mx Classes) |
| `data_type` | `enum_matio_types` | data type of the variable (one of the MAT_T_ Types) |
| `rank` | `int` | Rank of the variable |
| `dims` | `const: @size_t` | array of dimensions of the variable of size rank |
| `data` | `const: @` | pointer to the data |
| `opt` | `int` | 0, or bitwise or of the following options: - MAT_F_DONT_COPY_DATA to just use the pointer to the data and not copy the data itself. Note that the pointer should not be freed until you are done with the mat variable.  The Mat_VarFree function will NOT free data that was created with MAT_F_DONT_COPY_DATA, so free it yourself. - MAT_F_COMPLEX to specify that the data is complex.  The data variable should be a pointer to a mat_complex_split_t type. - MAT_F_GLOBAL to assign the variable as a global variable - MAT_F_LOGICAL to specify that it is a logical variable |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreate ( const char * name , enum matio_classes class_type , enum matio_types data_type , int rank , const size_t * dims , const void * data , int opt )
```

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

**Upstream example:**

```c
    int rank=2, dims[2] = {3,2};
    matvar_t **vars;

    vars = malloc(3*2*sizeof(matvar_t *));
    vars[0]             = Mat_VarCreate(...);
       :
    vars[5] = Mat_VarCreate(...);
```

**Call shape [`Mat_VarCreate`](../document.lm2#L70144):**

```lm2
document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [mat.c:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1308)

Source: [mat.c:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1251) · [matio.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-287) · [LMX adapter: document.lm2:70120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70120)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_c3526c350f5e7f2a"></a>
## `Mat_VarCreateStruct`

Creates a structure MATLAB variable with the given name and fields

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Name of the structure variable to create |
| `rank` | `int` | Rank of the variable |
| `dims` | `const: @size_t` | array of dimensions of the variable of size rank |
| `fields` | `const_char_ptr_const_ptr` | Array of `nfields` fieldnames |
| `nfields` | `uint` | Number of fields in the structure |

**LMX result type:** `@EXTERN_MATIO_DEPRECATED_matvar_t`.

```c
EXTERN MATIO_DEPRECATED matvar_t * Mat_VarCreateStruct ( const char * name , int rank , const size_t * dims , const char * const * fields , unsigned nfields )
```

**Result:** Pointer to the new structure MATLAB variable on success, NULL on error

**Call shape [`Mat_VarCreateStruct`](../document.lm2#L70197):**

```lm2
document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
```

**C implementation:** [matvar_struct.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-91)

Source: [matvar_struct.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-80) · [matio.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-290) · [LMX adapter: document.lm2:70182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70182)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_73592af256724ed5"></a>
## `Mat_VarCreateStruct2`

Creates a structure MATLAB variable with the given name and fields

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Name of the structure variable to create |
| `rank` | `int` | Rank of the variable |
| `dims` | `const: @size_t` | array of dimensions of the variable of size rank |
| `fields` | `const_char_ptr_const_ptr` | NULL-terminated array of fieldnames |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreateStruct2 ( const char * name , int rank , const size_t * dims , const char * const * fields )
```

**Result:** Pointer to the new structure MATLAB variable on success, NULL on error

**Call shape [`Mat_VarCreateStruct2`](../document.lm2#L70177):**

```lm2
document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
```

**C implementation:** [matvar_struct.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-107)

Source: [matvar_struct.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-97) · [matio.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-293) · [LMX adapter: document.lm2:70164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70164)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_237f5b0c5033445d"></a>
## `Mat_VarDelete`

Deletes a variable from a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the mat_t file structure |
| `name` | `const: @char` | Name of the variable to delete |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarDelete ( mat_t * mat , const char * name )
```

**Result:** 0 on success

**Call shape [`Mat_VarDelete`](../document.lm2#L70467):**

```lm2
document\matrix\matio\Mat_VarDelete(input_mat input_name)
```

**C implementation:** [mat.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1597)

Source: [mat.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1589) · [matio.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-295) · [LMX adapter: document.lm2:70458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70458)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_7208cb418400d258"></a>
## `Mat_VarDuplicate`

Duplicates a matvar_t structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `const: @matvar_t` | pointer to the matvar_t structure to be duplicated |
| `opt` | `int` | 0 does a shallow duplicate and only assigns the data pointer to the duplicated array.  1 will do a deep duplicate and actually duplicate the contents of the data.  Warning: If you do a shallow copy and free both structures, the data will be freed twice and memory will be corrupted.  This may be fixed in a later release. |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarDuplicate ( const matvar_t * in , int opt )
```

**Result:** Pointer to the duplicated matvar_t structure.

**Call shape [`Mat_VarDuplicate`](../document.lm2#L70362):**

```lm2
document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
```

<details>
<summary>Details from the library documentation</summary>

Provides a clean function for duplicating a matvar_t structure.

</details>

**C implementation:** [mat.c:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1749)

Source: [mat.c:1736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1736) · [matio.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-296) · [LMX adapter: document.lm2:70350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70350)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_d28005bff9ff7151"></a>
## `Mat_VarFree`

Frees all the allocated memory associated with the structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the matvar_t structure |

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_VarFree ( matvar_t * matvar )
```

**Native result:** `EXTERN void`.

**Call shape [`Mat_VarFree`](../document.lm2#L70849):**

```lm2
document\matrix\matio\Mat_VarFree(input_matvar)
```

<details>
<summary>Details from the library documentation</summary>

Frees memory used by a MAT variable.  Frees the data associated with a
MAT variable if it's non-NULL and MAT_F_DONT_COPY_DATA was not used.

</details>

**C implementation:** [mat.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1984)

Source: [mat.c:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-1976) · [matio.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-297) · [LMX adapter: document.lm2:70843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70843)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_791506cf277c7a8a"></a>
## `Mat_VarGetCell`

Returns a pointer to the Cell array at a specific index

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Pointer to the Cell Array MAT variable |
| `index` | `int` | linear index of cell to return |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetCell ( const matvar_t * matvar , int index )
```

**Result:** Pointer to the Cell Array Field on success, NULL on error

**Call shape [`Mat_VarGetCell`](../document.lm2#L70375):**

```lm2
document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
```

<details>
<summary>Details from the library documentation</summary>

Returns a pointer to the Cell Array Field at the given 1-relative index.
MAT file must be a version 5 matlab file.

</details>

**C implementation:** [matvar_cell.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-23)

Source: [matvar_cell.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-13) · [matio.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-298) · [LMX adapter: document.lm2:70366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70366)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_239ec5a73ac5ce57"></a>
## `Mat_VarGetCells`

Indexes a cell array

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Cell Array matlab variable |
| `start` | `const: @int` | vector of length rank with 0-relative starting coordinates for each dimension. |
| `stride` | `const: @int` | vector of length rank with strides for each dimension. |
| `edge` | `const: @int` | vector of length rank with the number of elements to read in each dimension. |

**LMX result type:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCells ( const matvar_t * matvar , const int * start , const int * stride , const int * edge )
```

**Result:** an array of pointers to the cells

**Call shape [`Mat_VarGetCells`](../document.lm2#L70327):**

```lm2
document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
```

<details>
<summary>Details from the library documentation</summary>

Finds cells of a cell array given a start, stride, and edge for each.
dimension.  The cells are placed in a pointer array.  The cells should not
be freed, but the array of pointers should be.  If copies are needed,
use Mat_VarDuplicate on each cell.

Note that this function is limited to structure arrays with a rank less than
10.

</details>

**C implementation:** [matvar_cell.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-62)

Source: [matvar_cell.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-42) · [matio.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-299) · [LMX adapter: document.lm2:70316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70316)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_cd8ffccbfb291340"></a>
## `Mat_VarGetCellsLinear`

Indexes a cell array

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Cell Array matlab variable |
| `start` | `int` | starting index |
| `stride` | `int` | stride |
| `edge` | `int` | Number of cells to get |

**LMX result type:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCellsLinear ( const matvar_t * matvar , int start , int stride , int edge )
```

**Result:** an array of pointers to the cells

**Call shape [`Mat_VarGetCellsLinear`](../document.lm2#L70403):**

```lm2
document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
```

<details>
<summary>Details from the library documentation</summary>

Finds cells of a cell array given a linear indexed start, stride, and edge.
The cells are placed in a pointer array.  The cells themself should not
be freed as they are part of the original cell array, but the pointer array
should be.  If copies are needed, use Mat_VarDuplicate on each of the cells.
MAT file version must be 5.

</details>

**C implementation:** [matvar_cell.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-147)

Source: [matvar_cell.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-132) · [matio.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-301) · [LMX adapter: document.lm2:70392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70392)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_04da0cb78b52aa8b"></a>
## `Mat_VarGetClassName`

Returns the MCOS class name for an opaque/object variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Pointer to the matvar_t structure |

**LMX result type:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_VarGetClassName ( const matvar_t * matvar )
```

**Result:** Class name string, or NULL if not an MCOS variable

**Call shape [`Mat_VarGetClassName`](../document.lm2#L70788):**

```lm2
document\matrix\matio\Mat_VarGetClassName(input_matvar)
```

**C implementation:** [mat.c:2649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2649)

Source: [mat.c:2642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2642) · [matio.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-317) · [LMX adapter: document.lm2:70781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70781)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_9c415487db8ccc25"></a>
## `Mat_VarGetNumberOfFields`

Returns the number of fields in a structure variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Structure matlab variable |

**LMX result type:** `EXTERN_unsigned`.

```c
EXTERN unsigned Mat_VarGetNumberOfFields ( const matvar_t * matvar )
```

**Result:** Number of fields

**Call shape [`Mat_VarGetNumberOfFields`](../document.lm2#L70766):**

```lm2
document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
```

<details>
<summary>Details from the library documentation</summary>

Returns the number of fields in the given structure.

</details>

**C implementation:** [matvar_struct.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-192)

Source: [matvar_struct.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-184) · [matio.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-303) · [LMX adapter: document.lm2:70759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70759)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_566426dd470ad09a"></a>
## `Mat_VarGetSize`

Calculates the size of a matlab variable in bytes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | matlab variable |

**LMX result type:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_VarGetSize ( const matvar_t * matvar )
```

**Result:** size of the variable in bytes, or 0 on error

**Call shape [`Mat_VarGetSize`](../document.lm2#L70755):**

```lm2
document\matrix\matio\Mat_VarGetSize(input_matvar)
```

<a id="worked-capi_566426dd470ad09a"></a>
**LMX example · `Mat_VarGetSize`**

Collect the inputs of `Mat_VarGetSize` in one method description.

```lm2
ReadMatVarGetSize:
    const: @document\matrix\matio\matvar_t: matvar
    return: document\matrix\matio\EXTERN_size_t
    run:
        return: document\matrix\matio\Mat_VarGetSize(matvar)
```

Calling `run` yields a `EXTERN_size_t` value that another method of the same input type can receive.

**C implementation:** [mat.c:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2346)

Source: [mat.c:2339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2339) · [matio.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-302) · [LMX adapter: document.lm2:70748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70748)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_7a91f8e86d57b5b4"></a>
## `Mat_VarGetStructField`

Finds a field of a structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Pointer to the Structure MAT variable |
| `name_or_index` | `@` | Name of the field, or the 1-relative index of the field If the index is used, it should be the address of an integer variable whose value is the index number. |
| `opt` | `int` | MAT_BY_NAME if the name_or_index is the name or MAT_BY_INDEX if the index was passed. |
| `index` | `int` | linear index of the structure to find the field of |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructField ( const matvar_t * matvar , void * name_or_index , int opt , int index )
```

**Result:** Pointer to the Structure Field on success, NULL on error

**Call shape [`Mat_VarGetStructField`](../document.lm2#L70438):**

```lm2
document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
```

<details>
<summary>Details from the library documentation</summary>

Returns a pointer to the structure field at the given 0-relative index.

</details>

**C implementation:** [matvar_struct.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-325)

Source: [matvar_struct.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-311) · [matio.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-310) · [LMX adapter: document.lm2:70425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70425)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_1d71c3566bddee65"></a>
## `Mat_VarGetStructFieldByIndex`

Finds a field of a structure by the field's index

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Pointer to the Structure MAT variable |
| `field_index` | `size_t` | 0-relative index of the field. |
| `index` | `size_t` | linear index of the structure array |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByIndex ( const matvar_t * matvar , size_t field_index , size_t index )
```

**Result:** Pointer to the structure field on success, NULL on error

**Call shape [`Mat_VarGetStructFieldByIndex`](../document.lm2#L70453):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
```

<details>
<summary>Details from the library documentation</summary>

Returns a pointer to the structure field at the given 0-relative index.

</details>

**C implementation:** [matvar_struct.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-235)

Source: [matvar_struct.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-225) · [matio.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-306) · [LMX adapter: document.lm2:70443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70443)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_f2d2e7cebbf0bc28"></a>
## `Mat_VarGetStructFieldByName`

Finds a field of a structure by the field's name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Pointer to the Structure MAT variable |
| `field_name` | `const: @char` | Name of the structure field |
| `index` | `size_t` | linear index of the structure array |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByName ( const matvar_t * matvar , const char * field_name , size_t index )
```

**Result:** Pointer to the structure field on success, NULL on error

**Call shape [`Mat_VarGetStructFieldByName`](../document.lm2#L70311):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
```

<details>
<summary>Details from the library documentation</summary>

Returns a pointer to the structure field at the given 0-relative index.

</details>

**C implementation:** [matvar_struct.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-275)

Source: [matvar_struct.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-265) · [matio.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-308) · [LMX adapter: document.lm2:70300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70300)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_3f3a7e3d35995321"></a>
## `Mat_VarGetStructFieldnames`

Returns the fieldnames of a structure variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Structure matlab variable |

**LMX result type:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_VarGetStructFieldnames ( const matvar_t * matvar )
```

**Result:** Array of fieldnames

**Call shape [`Mat_VarGetStructFieldnames`](../document.lm2#L70777):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
```

<details>
<summary>Details from the library documentation</summary>

Returns the fieldnames for the given structure. The returned pointers are
internal to the structure and should not be free'd.

</details>

**C implementation:** [matvar_struct.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-214)

Source: [matvar_struct.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-205) · [matio.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-305) · [LMX adapter: document.lm2:70770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70770)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_33d85b3493421b06"></a>
## `Mat_VarGetStructs`

Indexes a structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Structure matlab variable |
| `start` | `const: @int` | vector of length rank with 0-relative starting coordinates for each dimension. |
| `stride` | `const: @int` | vector of length rank with strides for each dimension. |
| `edge` | `const: @int` | vector of length rank with the number of elements to read in each dimension. |
| `copy_fields` | `int` | 1 to copy the fields, 0 to just set pointers to them. |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructs ( const matvar_t * matvar , const int * start , const int * stride , const int * edge , int copy_fields )
```

**Result:** A new structure array with fields indexed from `matvar.`

**Call shape [`Mat_VarGetStructs`](../document.lm2#L70345):**

```lm2
document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
```

<details>
<summary>Details from the library documentation</summary>

Finds structures of a structure array given a start, stride, and edge for
each dimension.  The structures are placed in a new structure array.  If
copy_fields is non-zero, the indexed structures are copied and should be
freed, but if copy_fields is zero, the indexed structures are shallow
duplicates of the original with conserved memory and should be freed.

Note that this function is limited to structure arrays with a rank less than
10.

</details>

**C implementation:** [matvar_struct.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-374)

Source: [matvar_struct.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-352) · [matio.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-312) · [LMX adapter: document.lm2:70332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70332)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_177def12c9bebcc3"></a>
## `Mat_VarGetStructsLinear`

Indexes a structure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Structure matlab variable |
| `start` | `int` | starting index (0-relative) |
| `stride` | `int` | stride (1 reads consecutive elements) |
| `edge` | `int` | Number of elements to read |
| `copy_fields` | `int` | 1 to copy the fields, 0 to just set pointers to them. |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructsLinear ( const matvar_t * matvar , int start , int stride , int edge , int copy_fields )
```

**Result:** A new structure with fields indexed from matvar

**Call shape [`Mat_VarGetStructsLinear`](../document.lm2#L70420):**

```lm2
document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
```

<details>
<summary>Details from the library documentation</summary>

Finds structures of a structure array given a single (linear)start, stride,
and edge.  The structures are placed in a new structure array.  If
copy_fields is non-zero, the indexed structures are copied and should be
freed, but if copy_fields is zero, the indexed structures are shallow
duplicates of the original with conserved memory and should be freed.
MAT file version must be 5.

</details>

**C implementation:** [matvar_struct.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-499)

Source: [matvar_struct.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-482) · [matio.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-314) · [LMX adapter: document.lm2:70408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70408)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_e2d36f969794f612"></a>
## `Mat_VarPrint`

Prints the variable information

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `const: @matvar_t` | Pointer to the matvar_t structure |
| `printdata` | `int` | set to 1 if the Variables data should be printed, else 0 |

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_VarPrint ( const matvar_t * matvar , int printdata )
```

**Native result:** `EXTERN void`.

**Call shape [`Mat_VarPrint`](../document.lm2#L70387):**

```lm2
document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
```

<details>
<summary>Details from the library documentation</summary>

Prints to stdout the values of the `matvar_t` structure

</details>

**C implementation:** [mat.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2481)

Source: [mat.c:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2473) · [matio.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-316) · [LMX adapter: document.lm2:70379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70379)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_bf36a80a4343004e"></a>
## `Mat_VarRead`

Reads the variable with the given name from a MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `name` | `const: @char` | Name of the variable to read |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarRead ( mat_t * mat , const char * name )
```

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarRead`](../document.lm2#L70480):**

```lm2
document\matrix\matio\Mat_VarRead(input_mat input_name)
```

<details>
<summary>Details from the library documentation</summary>

Reads the next variable in the Matlab MAT file

</details>

**C implementation:** [mat.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2941)

Source: [mat.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2931) · [matio.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-318) · [LMX adapter: document.lm2:70471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70471)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_31f6e2ce10ae92fc"></a>
## `Mat_VarReadData`

Reads MAT variable data from a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | MAT file to read data from |
| `matvar` | `@matvar_t` | MAT variable information |
| `data` | `@` | pointer to store data in (must be pre-allocated) |
| `start` | `const: @int` | array of starting indices |
| `stride` | `const: @int` | stride of data |
| `edge` | `const: @int` | array specifying the number to read in each direction |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadData ( mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

**Result:** 0 on success

**Call shape [`Mat_VarReadData`](../document.lm2#L70584):**

```lm2
document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
```

<details>
<summary>Details from the library documentation</summary>

Reads data from a MAT variable.  The variable must have been read by
Mat_VarReadInfo.

</details>

**C implementation:** [mat.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2675)

Source: [mat.c:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2661) · [matio.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-319) · [LMX adapter: document.lm2:70569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70569)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_f90828da1c2361cb"></a>
## `Mat_VarReadDataAll`

Reads all the data for a matlab variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Matlab MAT file structure pointer |
| `matvar` | `@matvar_t` | Variable whose data is to be read |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadDataAll ( mat_t * mat , matvar_t * matvar )
```

**Result:** non-zero on error

**Call shape [`Mat_VarReadDataAll`](../document.lm2#L70528):**

```lm2
document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
```

<details>
<summary>Details from the library documentation</summary>

Allocates memory and reads the data for a given matlab variable.

</details>

**C implementation:** [mat.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2727)

Source: [mat.c:2718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2718) · [matio.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-321) · [LMX adapter: document.lm2:70519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70519)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_9873043966bb4106"></a>
## `Mat_VarReadDataLinear`

Reads a subset of a MAT variable using a 1-D indexing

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

**Result:** 0 on success

**Call shape [`Mat_VarReadDataLinear`](../document.lm2#L70604):**

```lm2
document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
```

<details>
<summary>Details from the library documentation</summary>

Reads data from a MAT variable using a linear (1-D) indexing mode. The
variable must have been read by Mat_VarReadInfo.

</details>

**C implementation:** [mat.c:2753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2753)

Source: [mat.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2739) · [matio.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-322) · [LMX adapter: document.lm2:70589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70589)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_b00ed6a7aa741087"></a>
## `Mat_VarReadInfo`

Reads the information of a variable with the given name from a MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `name` | `const: @char` | Name of the variable to read |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadInfo ( mat_t * mat , const char * name )
```

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadInfo`](../document.lm2#L70488):**

```lm2
document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
```

<details>
<summary>Details from the library documentation</summary>

Reads the named variable (or the next variable if name is NULL) information
(class,flags-complex/global/logical,rank,dimensions,and name) from the
Matlab MAT file

</details>

**C implementation:** [mat.c:2875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2875)

Source: [mat.c:2863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2863) · [matio.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-324) · [LMX adapter: document.lm2:70471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70471)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_220bffe162dc5319"></a>
## `Mat_VarReadNext`

Reads the next variable in a MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNext ( mat_t * mat )
```

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNext`](../document.lm2#L70831):**

```lm2
document\matrix\matio\Mat_VarReadNext(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Reads the next variable in the Matlab MAT file

</details>

**C implementation:** [mat.c:2989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2989)

Source: [mat.c:2980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2980) · [matio.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-325) · [LMX adapter: document.lm2:70824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70824)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a07a016d3b1b45d7"></a>
## `Mat_VarReadNextInfo`

Reads the information of the next variable in a MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfo ( mat_t * mat )
```

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNextInfo`](../document.lm2#L70838):**

```lm2
document\matrix\matio\Mat_VarReadNextInfo(input_mat)
```

<details>
<summary>Details from the library documentation</summary>

Reads the next variable's information (class,flags-complex/global/logical,
rank,dimensions, name, etc) from the Matlab MAT file. After reading, the MAT
file is positioned past the current variable.

</details>

**C implementation:** [mat.c:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2806)

Source: [mat.c:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2795) · [matio.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-327) · [LMX adapter: document.lm2:70824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70824)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_ffb737e24610a0ad"></a>
## `Mat_VarReadNextInfoPredicate`

Reads the information of the next variable in a filtered MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `pred` | `mat_iter_pred_t` | User callback function |
| `user_data` | `const: @` | User data to be passed to the callback function |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfoPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNextInfoPredicate`](../document.lm2#L70504):**

```lm2
document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
```

<details>
<summary>Details from the library documentation</summary>

Reads the next variable's information (class,flags-complex/global/logical,
rank,dimensions, name, etc) from the Matlab MAT file. Calls a user callback
to check where the variable has to be fully read or skipped.
If skipped tries to read next till accepted or EOF.
After reading, the MAT file is positioned past the current variable.

</details>

**C implementation:** [mat.c:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2826)

Source: [mat.c:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2811) · [matio.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-328) · [LMX adapter: document.lm2:70493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70493)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_66feeedd1079788b"></a>
## `Mat_VarReadNextPredicate`

Reads the next variable in a filtered MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `@mat_t` | Pointer to the MAT file |
| `pred` | `mat_iter_pred_t` | Optional callback selecting variables by name and user context; a zero result skips the variable, while null accepts all. † |
| `user_data` | `const: @` | Application-defined context associated with this operation or object. † |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

**Result:** Pointer to the `matvar_t` structure containing the MAT
variable information

**Call shape [`Mat_VarReadNextPredicate`](../document.lm2#L70514):**

```lm2
document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
```

<details>
<summary>Details from the library documentation</summary>

Reads the next variable in the Matlab MAT file. Calls a user callback
to check where the variable has to be fully read of skipped.
If skipped tries to read next till accepted or EOF.

</details>

**C implementation:** [mat.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3006)

Source: [mat.c:2994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-2994) · [matio.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-326) · [LMX adapter: document.lm2:70493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70493)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_0af762344c187dc4"></a>
## `Mat_VarSetCell`

Sets the element of the cell array at the specific index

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

**Result:** Pointer to the previous cell element, or NULL if there was no
previous cell element or error.

**Call shape [`Mat_VarSetCell`](../document.lm2#L70666):**

```lm2
document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
```

<details>
<summary>Details from the library documentation</summary>

Sets the element of the cell array at the given 0-relative index to `cell.`

</details>

**C implementation:** [matvar_cell.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-181)

Source: [matvar_cell.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=en#line-170) · [matio.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-330) · [LMX adapter: document.lm2:70655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70655)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_2316a516b93fd30b"></a>
## `Mat_VarSetStructFieldByIndex`

Sets the structure field to the given variable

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

**Result:** Pointer to the previous field (NULL if no previous field)

**Call shape [`Mat_VarSetStructFieldByIndex`](../document.lm2#L70683):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
```

<details>
<summary>Details from the library documentation</summary>

Sets the structure field specified by the 0-relative field index
field_index for the given 0-relative structure index `index` to
field.

</details>

**C implementation:** [matvar_struct.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-569)

Source: [matvar_struct.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-556) · [matio.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-331) · [LMX adapter: document.lm2:70671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70671)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_910c71733fbca6f6"></a>
## `Mat_VarSetStructFieldByName`

Sets the structure field to the given variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `matvar` | `@matvar_t` | Pointer to the Structure MAT variable |
| `field_name` | `const: @char` | Name of the structure field |
| `index` | `size_t` | linear index of the structure array |
| `field` | `@matvar_t` | New field variable |

**LMX result type:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetStructFieldByName ( matvar_t * matvar , const char * field_name , size_t index , matvar_t * field )
```

**Result:** Pointer to the previous field (NULL if no previous field)

**Call shape [`Mat_VarSetStructFieldByName`](../document.lm2#L70650):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
```

<details>
<summary>Details from the library documentation</summary>

Sets the specified structure fieldname at the given 0-relative `index` to
field.

</details>

**C implementation:** [matvar_struct.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-609)

Source: [matvar_struct.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=en#line-597) · [matio.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-333) · [LMX adapter: document.lm2:70637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70637)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_a687c0f2eaeb2bc7"></a>
## `Mat_VarWrite`

Writes the given MAT variable to a MAT file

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

**Result:** 0 on success

**Call shape [`Mat_VarWrite`](../document.lm2#L70545):**

```lm2
document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
```

<details>
<summary>Details from the library documentation</summary>

Writes the MAT variable information stored in matvar to the given MAT file.
The variable will be written to the end of the file.

</details>

**C implementation:** [mat.c:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3101)

Source: [mat.c:3088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3088) · [matio.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-335) · [LMX adapter: document.lm2:70533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70533)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)

<a id="scenario-more_data_matio_matrix"></a>
**Save a matrix in a MAT file**

Create a MAT file containing a 2×2 double matrix. Values use MAT’s column order: [1, 2] forms the first column and [3, 4] the second.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_matio.lm2"

MatioMatrix:
    return: int
    run:
        [2]size_t: dimensions := [2, 2]
        [4]double: values := [1, 2, 3, 4]
        @document\matrix\matio\mat_t: file := document\matrix\Mat_CreateVer("matrix.mat", "Example matrix", MatioNative\MAT_FT_MAT5())
        Standard\assert(file != 0)
        @document\matrix\matio\matvar_t: variable := document\matrix\Mat_VarCreate("samples", MatioNative\MAT_C_DOUBLE(), MatioNative\MAT_T_DOUBLE(), 2, @dimensions[0], @values[0], 0)
        Standard\assert(variable != 0 && document\matrix\Mat_VarWrite(file, variable, MatioNative\MAT_COMPRESSION_NONE()) = 0)
        document\matrix\Mat_VarFree(variable)
        Standard\assert(document\matrix\Mat_Close(file) = 0)
        file := document\matrix\Mat_Open("matrix.mat", MatioNative\MAT_ACC_RDONLY())
        Standard\assert(file != 0)
        variable := document\matrix\Mat_VarRead(file, "samples")
        Standard\assert(variable != 0 && variable\rank = 2 && variable\dims[0] = 2 && variable\dims[1] = 2)
        Standard\assert(variable\class_type = MatioNative\MAT_C_DOUBLE() && Standard\memcmp(variable\data, @values[0], 4 * sizeof(values[0])) = 0)
        document\matrix\Mat_VarFree(variable)
        Standard\assert(document\matrix\Mat_Close(file) = 0)
        Standard\assert(Standard\remove("matrix.mat") = 0)
        Standard\puts("MAT samples: 2 x 2 matrix restored")
        return: 0
```

Reopen it and verify the variable, type, dimensions and all four values. The variable owns a data copy and is released separately from the file.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f8f3ed7c2c0ac8c4"></a>
## `Mat_VarWriteAppend`

Writes/appends the given MAT variable to a version 7.3 MAT file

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

**Result:** 0 on success

**Call shape [`Mat_VarWriteAppend`](../document.lm2#L70564):**

```lm2
document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
```

<details>
<summary>Details from the library documentation</summary>

Writes the numeric data of the MAT variable stored in matvar to the given
MAT file. The variable will be written to the end of the file if it does
not yet exist or appended to the existing variable.

</details>

**C implementation:** [mat.c:3198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3198)

Source: [mat.c:3183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3183) · [matio.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-336) · [LMX adapter: document.lm2:70550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70550)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_dc8135c294f75046"></a>
## `Mat_VarWriteData`

Writes the given data to the MAT variable

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `const: @mat_t` | MAT file to write to |
| `matvar` | `@matvar_t` | MAT variable information to write |
| `data` | `@` | pointer to the data to write |
| `start` | `const: @int` | array of starting indices |
| `stride` | `const: @int` | stride of data |
| `edge` | `const: @int` | array specifying the number to read in each direction |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteData ( const mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

**Result:** 1

**Call shape [`Mat_VarWriteData`](../document.lm2#L70295):**

```lm2
document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
```

<details>
<summary>Details from the library documentation</summary>

Writes data to a MAT variable.  The variable must have previously been
written with Mat_VarWriteInfo.

deprecated:
see: Mat_VarWrite/Mat_VarWriteAppend

</details>

**C implementation:** [mat.c:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3078)

Source: [mat.c:3062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3062) · [matio.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-339) · [LMX adapter: document.lm2:70280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70280)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_8fe1b55b76e3e58b"></a>
## `Mat_VarWriteInfo`

Writes the given MAT variable to a MAT file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mat` | `const: @mat_t` | MAT file to write to |
| `matvar` | `@matvar_t` | MAT variable information to write |

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteInfo ( const mat_t * mat , matvar_t * matvar )
```

**Result:** 1

**Call shape [`Mat_VarWriteInfo`](../document.lm2#L70275):**

```lm2
document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
```

<details>
<summary>Details from the library documentation</summary>

Writes the MAT variable information stored in matvar to the given MAT file.
The variable will be written to the end of the file.

deprecated:
see: Mat_VarWrite/Mat_VarWriteAppend

</details>

**C implementation:** [mat.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3053)

Source: [mat.c:3041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=en#line-3041) · [matio.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-338) · [LMX adapter: document.lm2:70266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70266)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_48e5e6df4d812756"></a>
## `Mat_VerbMessage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `level` | `int` | verbose level |
| `format` | `const: @char` | message format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_int`.

```c
EXTERN int Mat_VerbMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Native result:** `EXTERN int`.

**Call form `Mat_VerbMessage`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-357)

Source: [matio.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-267) · [LMX description: knowledge_extra_matio.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-109) · [io.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-354) · [io.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-353)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)


<a id="method-capi_73704d8df1bc3a3e"></a>
## `Mat_Warning`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | format string identical to printf format |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `EXTERN_void`.

```c
EXTERN void Mat_Warning ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN void`.

**Call form `Mat_Warning`:** variadic arguments require a finite typed specialization

**C implementation:** [io.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-491)

Source: [matio.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=en#line-268) · [LMX description: knowledge_extra_matio.lmx:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=en#line-110) · [io.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=en#line-487)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: MATLAB](https://en.wikipedia.org/wiki/MATLAB) · [Repository: matio](https://github.com/tbeu/matio)
