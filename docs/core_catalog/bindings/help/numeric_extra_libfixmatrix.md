# numeric_extra:libfixmatrix — method reference

Pinned source version: `snapshot a8d583e4fe1f`. License: MIT.

<a id="example"></a>
## LMX example · `v2d_dot`

Store vectors (1, 2) and (3, 4) in Q16.16, scaling each coordinate by 65536.

```lm2
DotProduct:
    const: @math\linear\libfixmatrix\v2d: first
    const: @math\linear\libfixmatrix\v2d: second
    return: math\linear\libfixmatrix\fix16_t
    run:
        return: math\linear\libfixmatrix\v2d_dot(first second)
```

The dot product is 1 × 3 + 2 × 4, or 11. In the same fixed-point format this is encoded as 720896.

[`v2d_dot`](#method-capi_0200870c1a405c7c)

## Practical examples

- [Scaling a point with a matrix](#scenario-more_science_fixed_matrix_scale)

## Function examples

[`fa16_norm`](#worked-capi_c894517d45a4f507) · [`mf16_fill`](#worked-capi_d47daf5b099cb261) · [`v2d_norm`](#worked-capi_116d8407d7e2e312)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_b300240bbb38e718"></a>
## `fa16_dot`

Calculates the dotproduct of two vectors of size n. If overflow happens, returns fix16_overflow.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @fix16_t` | Strided fixed-point vector used in the dot product or norm. † |
| `a_stride` | `uint_fast8_t` | Step between consecutive elements of the corresponding vector, measured in fix16_t elements. † |
| `b` | `const: @fix16_t` | Strided fixed-point vector used in the dot product or norm. † |
| `b_stride` | `uint_fast8_t` | Step between consecutive elements of the corresponding vector, measured in fix16_t elements. † |
| `n` | `uint_fast8_t` | Number of vector elements included in the dot product or norm. † |

**LMX result type:** `fix16_t`.

```c
fix16_t fa16_dot ( const fix16_t * a , uint_fast8_t a_stride , const fix16_t * b , uint_fast8_t b_stride , uint_fast8_t n )
```

**Native result:** `fix16_t`.

**Call shape [`fa16_dot`](../math.lm2#L33215):**

```lm2
math\linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
```

**C implementation — source variants:** [fixarray.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-8) · [fixarray.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-40)

Source: [fixarray.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-8) · [LMX adapter: math.lm2:33199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33199) · [fixarray.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-10) · [LMX adapter: math.lm2:33199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33199)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c894517d45a4f507"></a>
## `fa16_norm`

Calculates the norm of a vector of size n.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @fix16_t` | Strided fixed-point vector used in the dot product or norm. † |
| `a_stride` | `uint_fast8_t` | Step between consecutive elements of the corresponding vector, measured in fix16_t elements. † |
| `n` | `uint_fast8_t` | Number of vector elements included in the dot product or norm. † |

**LMX result type:** `fix16_t`.

```c
fix16_t fa16_norm ( const fix16_t * a , uint_fast8_t a_stride , uint_fast8_t n )
```

**Native result:** `fix16_t`.

**Call shape [`fa16_norm`](../math.lm2#L33231):**

```lm2
math\linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
```

<a id="worked-capi_c894517d45a4f507"></a>
**LMX example · `fa16_norm`**

Collect the inputs of `fa16_norm` in one method description.

```lm2
ReadFa16Norm:
    const: @math\linear\libfixmatrix\fix16_t: a
    uint_fast8_t: a_stride
    uint_fast8_t: n
    return: math\linear\libfixmatrix\fix16_t
    run:
        return: math\linear\libfixmatrix\fa16_norm(a a_stride n)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Calculates the norm of a vector

</details>

**C implementation — source variants:** [fixarray.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-121) · [fixarray.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-161)

Source: [fixarray.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-120) · [fixarray.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-14) · [LMX adapter: math.lm2:33220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33220) · [fixarray.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-15) · [LMX adapter: math.lm2:33220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33220)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_4640c8884ca5e34b"></a>
## `fa16_unalias`

Unalias function arguments using a temporary storage if necessary (not really related to arrays, but common to fixquat/fixvector/fixmatrix)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@` | Destination address against which source aliasing is checked. † |
| `a` | `@@` | Address of a source pointer; it is redirected to tmp if it aliases dest. † |
| `b` | `@@` | Address of a source pointer; it is redirected to tmp if it aliases dest. † |
| `tmp` | `@` | Temporary storage receiving a copy of an aliased source object. † |
| `size` | `uint` | Number of bytes copied when a source object aliases the destination. † |

```c
void fa16_unalias ( void * dest , void * * a , void * * b , void * tmp , unsigned size )
```

**Native result:** `void`.

**Call shape [`fa16_unalias`](../math.lm2#L33194):**

```lm2
math\linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
```

**C implementation:** [fixarray.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-199)

Source: [fixarray.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-17) · [LMX adapter: math.lm2:33180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33180) · [fixarray.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.h&lang=en#line-19) · [LMX adapter: math.lm2:33180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33180)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_9b5f724e8d4e66de"></a>
## `mf16_add`

In addition and subtraction, a = dest and b = dest are allowed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the componentwise sum in fixed-point representation. † |
| `a` | `const: @mf16` | Left source matrix in the ordered matrix operation. † |
| `b` | `const: @mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_add ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Native result:** `void`.

**Call shape [`mf16_add`](../math.lm2#L33318):**

```lm2
math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
```

**C implementation:** [fixmatrix.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-162)

Source: [fixmatrix.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-80) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309) · [fixmatrix.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-81) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:81 (libfixmatrix: mf16_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-81) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)


<a id="method-capi_eeddb47ff9c38534"></a>
## `mf16_cholesky`

Cholesky decomposition of a symmetric positive-definite matrix (matrix square root)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the lower triangular Cholesky factor L with L times transpose(L) equal to matrix in fixed-point representation. † |
| `matrix` | `const: @mf16` | Symmetric positive-definite matrix A; its lower triangle is used to compute the Cholesky factor. † |

```c
void mf16_cholesky ( mf16 * dest , const mf16 * matrix )
```

**Native result:** `void`.

**Call shape [`mf16_cholesky`](../math.lm2#L33267):**

```lm2
math\linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
```

<details>
<summary>Details from the library documentation</summary>

Finds L so that L L' = A and L is lower triangular.

Any negative square roots in computation are floored to
zero. If they are smaller than -0.001, FIXMATRIX_NEGATIVE
error flag is set. Small negative values are often caused
by rounding errors, while large negative values indicate
non-positive definite matrix.

Matrix is not checked for symmetricity. Only values in
the lower left triangle are used.

Dest and matrix can alias.

***********************
Cholesky decomposition *
************************

</details>

**C implementation:** [fixmatrix.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-410)

Source: [fixmatrix.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-406) · [fixmatrix.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-125) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258) · [fixmatrix.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-139) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:139 (libfixmatrix: mf16_cholesky)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-139) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)


<a id="method-capi_8fe3b7524ccf3b09"></a>
## `mf16_div_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `matrix` | `const: @mf16` | Source fixed-point matrix read by the transpose or scalar operation. † |
| `scalar` | `fix16_t` | Fixed-point scalar multiplying or dividing every matrix element. † |

```c
void mf16_div_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

**Native result:** `void`.

**Call shape [`mf16_div_s`](../math.lm2#L33296):**

```lm2
math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
```

**C implementation:** [fixmatrix.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-247)

Source: [fixmatrix.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-91) · [LMX adapter: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:91 (libfixmatrix: mf16_div_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-91) · [LMX adapter: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)


<a id="method-capi_d47daf5b099cb261"></a>
## `mf16_fill`

Initialization functions. These expect rows and column counts to be set be the caller, everything else is initialized by the functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Matrix whose row and column counts are already set; its values and error flags are initialized by this call. † |
| `value` | `fix16_t` | Fixed-point value written to every element, or only the diagonal for fill_diagonal. † |

```c
void mf16_fill ( mf16 * dest , fix16_t value )
```

**Native result:** `void`.

**Call shape [`mf16_fill`](../math.lm2#L33245):**

```lm2
math\linear\libfixmatrix\mf16_fill(input_dest input_value)
```

<a id="worked-capi_d47daf5b099cb261"></a>
**LMX example · `mf16_fill`**

Count calls to `mf16_fill` while processing the next item.

```lm2
if: hasItem
    math\linear\libfixmatrix\mf16_fill(dest givenValue)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

<details>
<summary>Details from the library documentation</summary>

Fill all the entries with the same value, and clear error status.

*************************
Initialization functions *
**************************

</details>

**C implementation:** [fixmatrix.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-8)

Source: [fixmatrix.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-4) · [fixmatrix.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-62) · [LMX adapter: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236) · [fixmatrix.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-66) · [LMX adapter: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:66 (libfixmatrix: mf16_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-66) · [LMX adapter: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)


<a id="method-capi_815efb4ef6d87d4e"></a>
## `mf16_fill_diagonal`

Fill the diagonal entries with the given value and everything else with zeroes, and clear error status.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Matrix whose row and column counts are already set; its values and error flags are initialized by this call. † |
| `value` | `fix16_t` | Fixed-point value written to every element, or only the diagonal for fill_diagonal. † |

```c
void mf16_fill_diagonal ( mf16 * dest , fix16_t value )
```

**Native result:** `void`.

**Call shape [`mf16_fill_diagonal`](../math.lm2#L33253):**

```lm2
math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
```

**C implementation:** [fixmatrix.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-22)

Source: [fixmatrix.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-68) · [LMX adapter: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236) · [fixmatrix.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-69) · [LMX adapter: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:69 (libfixmatrix: mf16_fill_diagonal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-69) · [LMX adapter: math.lm2:33236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33236)


<a id="method-capi_dabeddf574585582"></a>
## `mf16_invert_lt`

Matrix inversion of a matrix through its lower triangular decomposition.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the inverse of A given the lower triangular factor L where A = L times transpose(L) in fixed-point representation. † |
| `matrix` | `const: @mf16` | Lower triangular factor L, as produced by Cholesky decomposition of A = L times transpose(L). † |

```c
void mf16_invert_lt ( mf16 * dest , const mf16 * matrix )
```

**Native result:** `void`.

**Call shape [`mf16_invert_lt`](../math.lm2#L33276):**

```lm2
math\linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
```

<details>
<summary>Details from the library documentation</summary>

Finds inv(A) through L, so that A inv(A) = I and I is the identitiy matrix
and L a lower triangular matrix such that L L' = A.

The required lower triangular matrix can be obtained through mf16_cholesky().

Matrix is not checked for symmetricity. Only values in
the lower left triangle are used.

Dest and matrix can alias.

********************************
Lower-triangular matrix inverse *
********************************

</details>

**C implementation:** [fixmatrix.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-488)

Source: [fixmatrix.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-484) · [fixmatrix.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-141) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258) · [fixmatrix.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-152) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:152 (libfixmatrix: mf16_invert_lt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-152) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)


<a id="method-capi_6cf9b89544559a6a"></a>
## `mf16_mul`

Operations between two matrices

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the ordered product in fixed-point representation. † |
| `a` | `const: @mf16` | Left source matrix in the ordered matrix operation. † |
| `b` | `const: @mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_mul ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Native result:** `void`.

**Call shape [`mf16_mul`](../math.lm2#L33326):**

```lm2
math\linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

******************************
Operations between 2 matrices *
*******************************

</details>

**C implementation:** [fixmatrix.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-39)

Source: [fixmatrix.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-35) · [fixmatrix.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-71) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309) · [fixmatrix.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-72) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:72 (libfixmatrix: mf16_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-72) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

<a id="scenario-more_science_fixed_matrix_scale"></a>
**Scaling a point with a matrix**

The matrix diag(2,3) scales the two coordinates independently. Multiply it by the column [4,5] in Q16.16 fixed-point format.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/numeric_extra_libfixmath.lm2"

FixedMatrixScale:
    return: int
    run:
        math\linear\libfixmatrix\mf16: a
        math\linear\libfixmatrix\mf16: b
        math\linear\libfixmatrix\mf16: out
        Standard\memset(@a 0 sizeof(a))
        Standard\memset(@b 0 sizeof(b))
        Standard\memset(@out 0 sizeof(out))
        a\rows := 2
        a\columns := 2
        b\rows := 2
        b\columns := 1
        a\data[0][0] := 2 * LibFixMathNative\one()
        a\data[1][1] := 3 * LibFixMathNative\one()
        b\data[0][0] := 4 * LibFixMathNative\one()
        b\data[1][0] := 5 * LibFixMathNative\one()
        math\linear\mf16_mul(@out @a @b)
        Standard\assert(out\rows = 2 && out\columns = 1 && out\errors = 0)
        Standard\assert(out\data[0][0] = 8 * LibFixMathNative\one() && out\data[1][0] = 15 * LibFixMathNative\one())
        Standard\puts("Q16.16 matrix result = [8, 15]; shape = 2x1")
        return: 0
```

The result is a 2×1 column [8,15]. Also check that no overflow or incompatible-dimension flags were raised.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1b658dde67f7005f"></a>
## `mf16_mul_at`

Multiply transpose of at with b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the transpose(at) multiplied by b in fixed-point representation. † |
| `at` | `const: @mf16` | Matrix transposed before multiplication by b. † |
| `b` | `const: @mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_mul_at ( mf16 * dest , const mf16 * at , const mf16 * b )
```

**Native result:** `void`.

**Call shape [`mf16_mul_at`](../math.lm2#L33359):**

```lm2
math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
```

**C implementation:** [fixmatrix.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-71)

Source: [fixmatrix.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-70) · [fixmatrix.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-74) · [LMX adapter: math.lm2:33350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33350) · [fixmatrix.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-75) · [LMX adapter: math.lm2:33350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33350)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:75 (libfixmatrix: mf16_mul_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-75) · [LMX adapter: math.lm2:33350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33350)


<a id="method-capi_e750a3b914e05c59"></a>
## `mf16_mul_bt`

Multiply a with transpose of bt

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the a multiplied by transpose(bt) in fixed-point representation. † |
| `a` | `const: @mf16` | Left source matrix in the ordered matrix operation. † |
| `bt` | `const: @mf16` | Matrix transposed before left multiplication by a. † |

```c
void mf16_mul_bt ( mf16 * dest , const mf16 * a , const mf16 * bt )
```

**Native result:** `void`.

**Call shape [`mf16_mul_bt`](../math.lm2#L33346):**

```lm2
math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
```

**C implementation:** [fixmatrix.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-102)

Source: [fixmatrix.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-77) · [LMX adapter: math.lm2:33337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33337) · [fixmatrix.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-78) · [LMX adapter: math.lm2:33337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33337)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:78 (libfixmatrix: mf16_mul_bt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-78) · [LMX adapter: math.lm2:33337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33337)


<a id="method-capi_8b99ed3c63cc877c"></a>
## `mf16_mul_s`

Operations of a matrix and a scalar matrix and dest can alias.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `matrix` | `const: @mf16` | Source fixed-point matrix read by the transpose or scalar operation. † |
| `scalar` | `fix16_t` | Fixed-point scalar multiplying or dividing every matrix element. † |

```c
void mf16_mul_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

**Native result:** `void`.

**Call shape [`mf16_mul_s`](../math.lm2#L33304):**

```lm2
math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
```

**C implementation:** [fixmatrix.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-242)

Source: [fixmatrix.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-88) · [LMX adapter: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288) · [fixmatrix.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-90) · [LMX adapter: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:90 (libfixmatrix: mf16_mul_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-90) · [LMX adapter: math.lm2:33288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33288)


<a id="method-capi_430c6b6cd34a0b11"></a>
## `mf16_qr_decomposition`

QR-decomposition of a matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mf16` | Output orthogonal factor Q of the QR decomposition. † |
| `r` | `@mf16` | Output upper triangular factor R of the QR decomposition. † |
| `matrix` | `const: @mf16` | Input matrix A to factor as Q times R. † |
| `reorthogonalize` | `int` | Number of additional orthogonalization iterations used to improve numerical accuracy. † |

```c
void mf16_qr_decomposition ( mf16 * q , mf16 * r , const mf16 * matrix , int reorthogonalize )
```

**Native result:** `void`.

**Call shape [`mf16_qr_decomposition`](../math.lm2#L33406):**

```lm2
math\linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
```

<details>
<summary>Details from the library documentation</summary>

Finds Q and R so that QR = A and Q is orthogonal and R is upper triangular.

This function does not support rank-deficient matrices.
If rank(A) < cols(A), FIXMATRIX_SINGULAR is set.

Overdetermined systems of rows(A) > cols(A) are supported.
For them, an 'economy' factorization is returned, with q
being non-square. mf16_solve will then return least squares
solution.

Specifying reorthogonalize > 0 increases iterations and
improves result accuracy. Reorthogonalize = 0 is the fastest
and typically gives rounding error of 0.1-0.5%. Values >1
rarely improve precision.

In mf16_qr_decomposition, q and matrix, or alternatively, r and matrix
may alias i.e. point to the same memory location.

</details>

**C implementation:** [fixmatrix.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-282)

Source: [fixmatrix.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-93) · [LMX adapter: math.lm2:33395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395) · [fixmatrix.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-112) · [LMX adapter: math.lm2:33395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:112 (libfixmatrix: mf16_qr_decomposition)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-112) · [LMX adapter: math.lm2:33395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33395)


<a id="method-capi_3ad3cbe1f15c479f"></a>
## `mf16_solve`

Solving a system of linear equations Ax = b, or equivalently, left division A\b, using QR-decomposition. matrix is the b and x is stored to dest. Dest can alias with matrix or q, but not with r. matrix may have multiple columns, which are then solved independently. If you really really want and think that it is a good idea to invert matrices, you can do it by passing identity matrix as 'matrix'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Solution x, or the least-squares solution for an overdetermined system. † |
| `q` | `const: @mf16` | Previously computed Q or R factor of the coefficient matrix A. † |
| `r` | `const: @mf16` | Previously computed Q or R factor of the coefficient matrix A. † |
| `matrix` | `const: @mf16` | Right-hand side b of A*x=b; multiple columns describe independent right-hand sides. † |

```c
void mf16_solve ( mf16 * dest , const mf16 * q , const mf16 * r , const mf16 * matrix )
```

**Native result:** `void`.

**Call shape [`mf16_solve`](../math.lm2#L33378):**

```lm2
math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
```

**C implementation:** [fixmatrix.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-352)

Source: [fixmatrix.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-114) · [LMX adapter: math.lm2:33364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33364) · [fixmatrix.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-123) · [LMX adapter: math.lm2:33364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33364)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:123 (libfixmatrix: mf16_solve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-123) · [LMX adapter: math.lm2:33364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33364)


<a id="method-capi_8efd1b3e777d52e6"></a>
## `mf16_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the ordered componentwise difference in fixed-point representation. † |
| `a` | `const: @mf16` | Left source matrix in the ordered matrix operation. † |
| `b` | `const: @mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_sub ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Native result:** `void`.

**Call shape [`mf16_sub`](../math.lm2#L33333):**

```lm2
math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
```

**C implementation:** [fixmatrix.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-167)

Source: [fixmatrix.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-82) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:82 (libfixmatrix: mf16_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-82) · [LMX adapter: math.lm2:33309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33309)


<a id="method-capi_19748d40ecea5ec3"></a>
## `mf16_transpose`

Operations on a single matrix matrix and dest can alias.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the transposed matrix in fixed-point representation. † |
| `matrix` | `const: @mf16` | Source fixed-point matrix read by the transpose or scalar operation. † |

```c
void mf16_transpose ( mf16 * dest , const mf16 * matrix )
```

**Native result:** `void`.

**Call shape [`mf16_transpose`](../math.lm2#L33283):**

```lm2
math\linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
```

<details>
<summary>Details from the library documentation</summary>

******************************
Operations on a single matrix *
*******************************

</details>

**C implementation:** [fixmatrix.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-176)

Source: [fixmatrix.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-172) · [fixmatrix.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-84) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258) · [fixmatrix.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-86) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixmatrix.h:86 (libfixmatrix: mf16_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=en#line-86) · [LMX adapter: math.lm2:33258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33258)


<a id="method-capi_53fa2f5972d1b2e0"></a>
## `print_fix16_t`

All print_*() functions have interface similar to fprintf().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `value` | `fix16_t` | Fixed-point number to print as decimal text. † |
| `width` | `uint_fast8_t` | Requested output field width. † |
| `decimals` | `uint_fast8_t` | Number of fractional decimal places to print. † |

```c
void print_fix16_t ( FILE * stream , fix16_t value , uint_fast8_t width , uint_fast8_t decimals )
```

**Native result:** `void`.

**Call shape [`print_fix16_t`](../math.lm2#L33131):**

```lm2
math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
```

**C implementation:** [fixstring.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-4)

Source: [fixstring.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-13) · [LMX adapter: math.lm2:33120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33120) · [fixstring.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-15) · [LMX adapter: math.lm2:33120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33120)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_a489ae06ca7ad3c9"></a>
## `print_mf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `matrix` | `const: @mf16` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_mf16 ( FILE * stream , const mf16 * matrix )
```

**Native result:** `void`.

**Call shape [`print_mf16`](../math.lm2#L33142):**

```lm2
math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
```

**C implementation:** [fixstring.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-20)

Source: [fixstring.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-16) · [LMX adapter: math.lm2:33136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_2025b4c3e6e2cbd4"></a>
## `print_qf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `quat` | `const: @qf16` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_qf16 ( FILE * stream , const qf16 * quat )
```

**Native result:** `void`.

**Call shape [`print_qf16`](../math.lm2#L33153):**

```lm2
math\linear\libfixmatrix\print_qf16(input_stream input_quat)
```

**C implementation:** [fixstring.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-40)

Source: [fixstring.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-17) · [LMX adapter: math.lm2:33147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33147)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c621a06c648f2082"></a>
## `print_v2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `vector` | `const: @v2d` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_v2d ( FILE * stream , const v2d * vector )
```

**Native result:** `void`.

**Call shape [`print_v2d`](../math.lm2#L33164):**

```lm2
math\linear\libfixmatrix\print_v2d(input_stream input_vector)
```

**C implementation:** [fixstring.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-63)

Source: [fixstring.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-19) · [LMX adapter: math.lm2:33158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33158)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_e8fd47bd9eae80d1"></a>
## `print_v3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `vector` | `const: @v3d` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_v3d ( FILE * stream , const v3d * vector )
```

**Native result:** `void`.

**Call shape [`print_v3d`](../math.lm2#L33175):**

```lm2
math\linear\libfixmatrix\print_v3d(input_stream input_vector)
```

**C implementation:** [fixstring.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-52)

Source: [fixstring.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.h&lang=en#line-18) · [LMX adapter: math.lm2:33169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33169)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_7e5420bcffd72436"></a>
## `qf16_add`

Add two quaternions, dest = q + r

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the componentwise sum in fixed-point representation. † |
| `q` | `const: @qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |
| `r` | `const: @qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |

```c
void qf16_add ( qf16 * dest , const qf16 * q , const qf16 * r )
```

**Native result:** `void`.

**Call shape [`qf16_add`](../math.lm2#L33476):**

```lm2
math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
```

**C implementation:** [fixquat.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-25)

Source: [fixquat.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-23) · [LMX adapter: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465) · [fixquat.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-24) · [LMX adapter: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:24 (libfixmatrix: qf16_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-24) · [LMX adapter: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)


<a id="method-capi_2449dd299436a853"></a>
## `qf16_avg`

Weighted average of two quaternions Think of it as q = w * q1 + (1 - w) * q2, but the internal algorithm considers attitudes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the attitude-weighted average of q1 and q2 in fixed-point representation. † |
| `q1` | `const: @qf16` | First or second orientation quaternion to average. † |
| `q2` | `const: @qf16` | First or second orientation quaternion to average. † |
| `weight` | `fix16_t` | Weight of q1; q2 receives the complementary weight one minus weight. † |

```c
void qf16_avg ( qf16 * dest , const qf16 * q1 , const qf16 * q2 , fix16_t weight )
```

**Native result:** `void`.

**Call shape [`qf16_avg`](../math.lm2#L33503):**

```lm2
math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
```

<details>
<summary>Details from the library documentation</summary>

Weighted average
See http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf

</details>

**C implementation:** [fixquat.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-89)

Source: [fixquat.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-87) · [fixquat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-44) · [LMX adapter: math.lm2:33491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33491) · [fixquat.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-46) · [LMX adapter: math.lm2:33491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33491)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:46 (libfixmatrix: qf16_avg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-46) · [LMX adapter: math.lm2:33491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33491)


<a id="method-capi_424ff4a7a943b459"></a>
## `qf16_conj`

Conjugate of quaternion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the quaternion conjugate in fixed-point representation. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
void qf16_conj ( qf16 * dest , const qf16 * q )
```

**Native result:** `void`.

**Call shape [`qf16_conj`](../math.lm2#L33418):**

```lm2
math\linear\libfixmatrix\qf16_conj(input_dest input_q)
```

**C implementation:** [fixquat.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-5)

Source: [fixquat.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-4) · [fixquat.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-17) · [LMX adapter: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411) · [fixquat.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-18) · [LMX adapter: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:18 (libfixmatrix: qf16_conj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-18) · [LMX adapter: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)


<a id="method-capi_0d7ed99fafeb573e"></a>
## `qf16_div_s`

Divide quaternion by scalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `s` | `fix16_t` | Fixed-point scalar used to multiply or divide every quaternion component. † |

```c
void qf16_div_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

**Native result:** `void`.

**Call shape [`qf16_div_s`](../math.lm2#L33452):**

```lm2
math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
```

**C implementation:** [fixquat.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-43)

Source: [fixquat.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-42) · [fixquat.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-29) · [LMX adapter: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443) · [fixquat.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-30) · [LMX adapter: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:30 (libfixmatrix: qf16_div_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-30) · [LMX adapter: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)


<a id="method-capi_b8b10c164bbc214e"></a>
## `qf16_dot`

Dot product of two quaternions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: @qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |
| `r` | `const: @qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |

**LMX result type:** `fix16_t`.

```c
fix16_t qf16_dot ( const qf16 * q , const qf16 * r )
```

**Native result:** `fix16_t`.

**Call shape [`qf16_dot`](../math.lm2#L33715):**

```lm2
math\linear\libfixmatrix\qf16_dot(input_q input_r)
```

**C implementation:** [fixquat.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-51)

Source: [fixquat.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-32) · [LMX adapter: math.lm2:33705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33705) · [fixquat.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-33) · [LMX adapter: math.lm2:33705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33705)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:33 (libfixmatrix: qf16_dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-33) · [LMX adapter: math.lm2:33705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33705)


<a id="method-capi_46412928403c9f3d"></a>
## `qf16_from_axis_angle`

Unit quaternion from axis and angle. Axis should have unit length and angle in radians.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the unit quaternion for the supplied axis and angle in fixed-point representation. † |
| `axis` | `const: @v3d` | Unit-length rotation axis. † |
| `angle` | `fix16_t` | Rotation angle in radians represented in fixed point. † |

```c
void qf16_from_axis_angle ( qf16 * dest , const v3d * axis , fix16_t angle )
```

**Native result:** `void`.

**Call shape [`qf16_from_axis_angle`](../math.lm2#L33518):**

```lm2
math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
```

**C implementation:** [fixquat.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-112)

Source: [fixquat.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-48) · [LMX adapter: math.lm2:33508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33508) · [fixquat.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-50) · [LMX adapter: math.lm2:33508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33508)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:50 (libfixmatrix: qf16_from_axis_angle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-50) · [LMX adapter: math.lm2:33508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33508)


<a id="method-capi_caf67d397fb6d1ba"></a>
## `qf16_from_v3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@qf16` | Destination quaternion combining scalar a and vector v. † |
| `v` | `const: @v3d` | Vector providing the three imaginary quaternion components. † |
| `a` | `fix16_t` | Real quaternion component, supplied separately from the vector part. † |

```c
static inline void qf16_from_v3d ( qf16 * q , const v3d * v , fix16_t a )
```

**Native result:** `void`.

**Call shape [`qf16_from_v3d`](../math.lm2#L33530):**

```lm2
math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
```

**Implementation in header:** [fixquat.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:33522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33522)

Source: [fixquat.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:33522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33522)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:58 (libfixmatrix: qf16_from_v3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58) · [LMX adapter: math.lm2:33522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33522)


<a id="method-capi_8ec9bb6f01782916"></a>
## `qf16_mul`

Multiply two quaternions, dest = q * r.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the ordered product in fixed-point representation. † |
| `q` | `const: @qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |
| `r` | `const: @qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |

```c
void qf16_mul ( qf16 * dest , const qf16 * q , const qf16 * r )
```

**Native result:** `void`.

**Call shape [`qf16_mul`](../math.lm2#L33486):**

```lm2
math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
```

<details>
<summary>Details from the library documentation</summary>

Multiply two quaternions, dest = a * b.

</details>

**C implementation:** [fixquat.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-14)

Source: [fixquat.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-13) · [fixquat.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-20) · [LMX adapter: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465) · [fixquat.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-21) · [LMX adapter: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:21 (libfixmatrix: qf16_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-21) · [LMX adapter: math.lm2:33465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33465)


<a id="method-capi_7c4add17fbb1e0a8"></a>
## `qf16_mul_s`

Multiply quaternion by scalar

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `s` | `fix16_t` | Fixed-point scalar used to multiply or divide every quaternion component. † |

```c
void qf16_mul_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

**Native result:** `void`.

**Call shape [`qf16_mul_s`](../math.lm2#L33460):**

```lm2
math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
```

**C implementation:** [fixquat.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-34)

Source: [fixquat.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-33) · [fixquat.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-26) · [LMX adapter: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443) · [fixquat.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-27) · [LMX adapter: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:27 (libfixmatrix: qf16_mul_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-27) · [LMX adapter: math.lm2:33443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33443)


<a id="method-capi_5ca2106055515a97"></a>
## `qf16_norm`

Quaternion norm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

**LMX result type:** `fix16_t`.

```c
fix16_t qf16_norm ( const qf16 * q )
```

**Native result:** `fix16_t`.

**Call shape [`qf16_norm`](../math.lm2#L33701):**

```lm2
math\linear\libfixmatrix\qf16_norm(input_q)
```

**C implementation:** [fixquat.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-57)

Source: [fixquat.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-56) · [fixquat.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-35) · [LMX adapter: math.lm2:33695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33695) · [fixquat.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-36) · [LMX adapter: math.lm2:33695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33695)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:36 (libfixmatrix: qf16_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-36) · [LMX adapter: math.lm2:33695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33695)


<a id="method-capi_ab3d6b934ae953d0"></a>
## `qf16_normalize`

Normalize quaternion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the unit-length input direction in fixed-point representation. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
void qf16_normalize ( qf16 * dest , const qf16 * q )
```

**Native result:** `void`.

**Call shape [`qf16_normalize`](../math.lm2#L33425):**

```lm2
math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
```

**C implementation:** [fixquat.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-63)

Source: [fixquat.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-62) · [fixquat.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-38) · [LMX adapter: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411) · [fixquat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-39) · [LMX adapter: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:39 (libfixmatrix: qf16_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-39) · [LMX adapter: math.lm2:33411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33411)


<a id="method-capi_f7e0c40787bdfe37"></a>
## `qf16_pow`

Quaternion power (exponentation)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the quaternion raised to power in fixed-point representation. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `power` | `fix16_t` | Exponent applied to the input quaternion. † |

```c
void qf16_pow ( qf16 * dest , const qf16 * q , fix16_t power )
```

**Native result:** `void`.

**Call shape [`qf16_pow`](../math.lm2#L33439):**

```lm2
math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
```

<details>
<summary>Details from the library documentation</summary>

Quaternion power

</details>

**C implementation:** [fixquat.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-69)

Source: [fixquat.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-68) · [fixquat.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-41) · [LMX adapter: math.lm2:33430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33430) · [fixquat.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-42) · [LMX adapter: math.lm2:33430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33430)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:42 (libfixmatrix: qf16_pow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-42) · [LMX adapter: math.lm2:33430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33430)


<a id="method-capi_adf80ad7aeb7cb19"></a>
## `qf16_rotate`

Rotate vector using quaternion

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the rotated vector in fixed-point representation. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `v` | `const: @v3d` | Three-dimensional vector to rotate by quaternion q. † |

```c
void qf16_rotate ( v3d * dest , const qf16 * q , const v3d * v )
```

**Native result:** `void`.

**Call shape [`qf16_rotate`](../math.lm2#L33620):**

```lm2
math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
```

**C implementation:** [fixquat.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-142)

Source: [fixquat.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-55) · [LMX adapter: math.lm2:33611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33611) · [fixquat.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-56) · [LMX adapter: math.lm2:33611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33611)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:56 (libfixmatrix: qf16_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-56) · [LMX adapter: math.lm2:33611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33611)


<a id="method-capi_e895db2fac699dbc"></a>
## `qf16_to_matrix`

Unit quaternion to rotation matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the rotation matrix represented by q in fixed-point representation. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
void qf16_to_matrix ( mf16 * dest , const qf16 * q )
```

**Native result:** `void`.

**Call shape [`qf16_to_matrix`](../math.lm2#L33390):**

```lm2
math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
```

**C implementation:** [fixquat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-124)

Source: [fixquat.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-123) · [fixquat.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-52) · [LMX adapter: math.lm2:33383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33383) · [fixquat.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-53) · [LMX adapter: math.lm2:33383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33383)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:53 (libfixmatrix: qf16_to_matrix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-53) · [LMX adapter: math.lm2:33383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33383)


<a id="method-capi_0080df7c5e529414"></a>
## `qf16_to_v3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@v3d` | Destination vector receiving the imaginary b,c,d components of q. † |
| `q` | `const: @qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
static inline void qf16_to_v3d ( v3d * v , const qf16 * q )
```

**Native result:** `void`.

**Call shape [`qf16_to_v3d`](../math.lm2#L33606):**

```lm2
math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
```

**Implementation in header:** [fixquat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:33600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)

Source: [fixquat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:33600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixquat.h:66 (libfixmatrix: qf16_to_v3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66) · [LMX adapter: math.lm2:33600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33600)


<a id="method-capi_bb07c74937b31e4f"></a>
## `v2d_add`

Basic arithmetic

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the componentwise sum in fixed-point representation. † |
| `a` | `const: @v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `const: @v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v2d_add ( v2d * dest , const v2d * a , const v2d * b )
```

**Native result:** `void`.

**Call shape [`v2d_add`](../math.lm2#L33588):**

```lm2
math\linear\libfixmatrix\v2d_add(input_dest input_a input_b)
```

**C implementation:** [fixvector2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-5)

Source: [fixvector2d.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-4) · [fixvector2d.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-13) · [LMX adapter: math.lm2:33579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33579) · [fixvector2d.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-14) · [LMX adapter: math.lm2:33579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33579)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_fd8c7329fd804b48"></a>
## `v2d_div_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `a` | `const: @v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v2d_div_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v2d_div_s`](../math.lm2#L33567):**

```lm2
math\linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
```

**C implementation:** [fixvector2d.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-23)

Source: [fixvector2d.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-17) · [LMX adapter: math.lm2:33559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33559)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_0200870c1a405c7c"></a>
## `v2d_dot`

Dot product

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `const: @v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v2d_dot ( const v2d * a , const v2d * b )
```

**Native result:** `fix16_t`.

**Call shape [`v2d_dot`](../math.lm2#L33738):**

```lm2
math\linear\libfixmatrix\v2d_dot(input_a input_b)
```

**C implementation:** [fixvector2d.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-41)

Source: [fixvector2d.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-40) · [fixvector2d.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-23) · [LMX adapter: math.lm2:33730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33730) · [fixvector2d.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-24) · [LMX adapter: math.lm2:33730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33730)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_cabe3f5691f8419f"></a>
## `v2d_mul_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `a` | `const: @v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v2d_mul_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v2d_mul_s`](../math.lm2#L33574):**

```lm2
math\linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
```

**C implementation:** [fixvector2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-17)

Source: [fixvector2d.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-16) · [LMX adapter: math.lm2:33559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33559)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_116d8407d7e2e312"></a>
## `v2d_norm`

Norm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v2d_norm ( const v2d * a )
```

**Native result:** `fix16_t`.

**Call shape [`v2d_norm`](../math.lm2#L33726):**

```lm2
math\linear\libfixmatrix\v2d_norm(input_a)
```

<a id="worked-capi_116d8407d7e2e312"></a>
**LMX example · `v2d_norm`**

Collect the inputs of `v2d_norm` in one method description.

```lm2
ReadV2dNorm:
    const: @math\linear\libfixmatrix\v2d: a
    return: math\linear\libfixmatrix\fix16_t
    run:
        return: math\linear\libfixmatrix\v2d_norm(a)
```

Calling `run` yields a `fix16_t` value that another method of the same input type can receive.

**C implementation:** [fixvector2d.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-30)

Source: [fixvector2d.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-29) · [fixvector2d.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-19) · [LMX adapter: math.lm2:33720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33720) · [fixvector2d.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-20) · [LMX adapter: math.lm2:33720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33720)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_acaedb4ac69e43da"></a>
## `v2d_normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the unit-length input direction in fixed-point representation. † |
| `a` | `const: @v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

```c
void v2d_normalize ( v2d * dest , const v2d * a )
```

**Native result:** `void`.

**Call shape [`v2d_normalize`](../math.lm2#L33541):**

```lm2
math\linear\libfixmatrix\v2d_normalize(input_dest input_a)
```

**C implementation:** [fixvector2d.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-35)

Source: [fixvector2d.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-21) · [LMX adapter: math.lm2:33535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33535)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_8e0f0da3ab9f40da"></a>
## `v2d_rotate`

Rotation (positive direction = counter-clockwise, angle in radians)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the rotated vector in fixed-point representation. † |
| `a` | `const: @v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `angle` | `fix16_t` | Rotation angle in radians represented in fixed point. † |

```c
void v2d_rotate ( v2d * dest , const v2d * a , fix16_t angle )
```

**Native result:** `void`.

**Call shape [`v2d_rotate`](../math.lm2#L33555):**

```lm2
math\linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
```

**C implementation:** [fixvector2d.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-47)

Source: [fixvector2d.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-46) · [fixvector2d.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-26) · [LMX adapter: math.lm2:33546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33546) · [fixvector2d.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-27) · [LMX adapter: math.lm2:33546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33546)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_5c8c60e05182f6b8"></a>
## `v2d_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the ordered componentwise difference in fixed-point representation. † |
| `a` | `const: @v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `const: @v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v2d_sub ( v2d * dest , const v2d * a , const v2d * b )
```

**Native result:** `void`.

**Call shape [`v2d_sub`](../math.lm2#L33595):**

```lm2
math\linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
```

**C implementation:** [fixvector2d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-11)

Source: [fixvector2d.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=en#line-15) · [LMX adapter: math.lm2:33579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33579)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_001a2a64d8f1e3ef"></a>
## `v3d_add`

Basic arithmetic

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the componentwise sum in fixed-point representation. † |
| `a` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v3d_add ( v3d * dest , const v3d * a , const v3d * b )
```

**Native result:** `void`.

**Call shape [`v3d_add`](../math.lm2#L33665):**

```lm2
math\linear\libfixmatrix\v3d_add(input_dest input_a input_b)
```

**C implementation:** [fixvector3d.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-4)

Source: [fixvector3d.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-14) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656) · [fixvector3d.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-15) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:15 (libfixmatrix: v3d_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-15) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656)


<a id="method-capi_b0f9f67632c9f374"></a>
## `v3d_cross`

Cross product

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the cross product of a and b in fixed-point representation. † |
| `a` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v3d_cross ( v3d * dest , const v3d * a , const v3d * b )
```

**Native result:** `void`.

**Call shape [`v3d_cross`](../math.lm2#L33673):**

```lm2
math\linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
```

**C implementation:** [fixvector3d.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-50)

Source: [fixvector3d.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-49) · [fixvector3d.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-27) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656) · [fixvector3d.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-28) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:28 (libfixmatrix: v3d_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-28) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656)


<a id="method-capi_ad09d934997d9760"></a>
## `v3d_div_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `a` | `const: @v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v3d_div_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v3d_div_s`](../math.lm2#L33644):**

```lm2
math\linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
```

**C implementation:** [fixvector3d.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-25)

Source: [fixvector3d.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-18) · [LMX adapter: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33636)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:18 (libfixmatrix: v3d_div_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-18) · [LMX adapter: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33636)


<a id="method-capi_d2a7f51042d2c690"></a>
## `v3d_dot`

Dot product

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v3d_dot ( const v3d * a , const v3d * b )
```

**Native result:** `fix16_t`.

**Call shape [`v3d_dot`](../math.lm2#L33761):**

```lm2
math\linear\libfixmatrix\v3d_dot(input_a input_b)
```

**C implementation:** [fixvector3d.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-44)

Source: [fixvector3d.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-43) · [fixvector3d.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-24) · [LMX adapter: math.lm2:33753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33753) · [fixvector3d.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-25) · [LMX adapter: math.lm2:33753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33753)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:25 (libfixmatrix: v3d_dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-25) · [LMX adapter: math.lm2:33753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33753)


<a id="method-capi_2eca95d81c0327c1"></a>
## `v3d_mul_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `a` | `const: @v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v3d_mul_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v3d_mul_s`](../math.lm2#L33651):**

```lm2
math\linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
```

**C implementation:** [fixvector3d.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-18)

Source: [fixvector3d.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-17) · [LMX adapter: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33636)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:17 (libfixmatrix: v3d_mul_s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-17) · [LMX adapter: math.lm2:33636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33636)


<a id="method-capi_b0bf8822bf94a129"></a>
## `v3d_norm`

Norm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v3d_norm ( const v3d * a )
```

**Native result:** `fix16_t`.

**Call shape [`v3d_norm`](../math.lm2#L33749):**

```lm2
math\linear\libfixmatrix\v3d_norm(input_a)
```

**C implementation:** [fixvector3d.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-33)

Source: [fixvector3d.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-32) · [fixvector3d.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-20) · [LMX adapter: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33743) · [fixvector3d.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-21) · [LMX adapter: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33743)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:21 (libfixmatrix: v3d_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-21) · [LMX adapter: math.lm2:33743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33743)


<a id="method-capi_41ba0c60e8b9e45e"></a>
## `v3d_normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the unit-length input direction in fixed-point representation. † |
| `a` | `const: @v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

```c
void v3d_normalize ( v3d * dest , const v3d * a )
```

**Native result:** `void`.

**Call shape [`v3d_normalize`](../math.lm2#L33631):**

```lm2
math\linear\libfixmatrix\v3d_normalize(input_dest input_a)
```

**C implementation:** [fixvector3d.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-38)

Source: [fixvector3d.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-22) · [LMX adapter: math.lm2:33625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33625)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:22 (libfixmatrix: v3d_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-22) · [LMX adapter: math.lm2:33625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33625)


<a id="method-capi_9674cd49e2002f6a"></a>
## `v3d_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the ordered componentwise difference in fixed-point representation. † |
| `a` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `const: @v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v3d_sub ( v3d * dest , const v3d * a , const v3d * b )
```

**Native result:** `void`.

**Call shape [`v3d_sub`](../math.lm2#L33680):**

```lm2
math\linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
```

**C implementation:** [fixvector3d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-11)

Source: [fixvector3d.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-16) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [C source: fixvector3d.h:16 (libfixmatrix: v3d_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=en#line-16) · [LMX adapter: math.lm2:33656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33656)
