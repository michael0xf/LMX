# numeric_extra:libfixmatrix — method reference

Pinned source version: `snapshot a8d583e4fe1f`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_b300240bbb38e718"></a>
## `fa16_dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_fix16_t` | Strided fixed-point vector used in the dot product or norm. † |
| `a_stride` | `uint_fast8_t` | Step between consecutive elements of the corresponding vector, measured in fix16_t elements. † |
| `b` | `@const_fix16_t` | Strided fixed-point vector used in the dot product or norm. † |
| `b_stride` | `uint_fast8_t` | Step between consecutive elements of the corresponding vector, measured in fix16_t elements. † |
| `n` | `uint_fast8_t` | Number of vector elements included in the dot product or norm. † |

**LMX result type:** `fix16_t`.

```c
fix16_t fa16_dot ( const fix16_t * a , uint_fast8_t a_stride , const fix16_t * b , uint_fast8_t b_stride , uint_fast8_t n )
```

Calculates the dotproduct of two vectors of size n. If overflow happens, returns fix16_overflow.

**Native result:** `fix16_t`.

**Call shape [`fa16_dot`](../math.lm2#L33532):**

```lm2
math\linear\libfixmatrix\fa16_dot(input_a input_a_stride input_b input_b_stride input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fixarray.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-8) · [fixarray.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-40)

Source: [fixarray.h:8](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L8) · [fixarray.h:10](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L10)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c894517d45a4f507"></a>
## `fa16_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_fix16_t` | Strided fixed-point vector used in the dot product or norm. † |
| `a_stride` | `uint_fast8_t` | Step between consecutive elements of the corresponding vector, measured in fix16_t elements. † |
| `n` | `uint_fast8_t` | Number of vector elements included in the dot product or norm. † |

**LMX result type:** `fix16_t`.

```c
fix16_t fa16_norm ( const fix16_t * a , uint_fast8_t a_stride , uint_fast8_t n )
```

Calculates the norm of a vector of size n.

Calculates the norm of a vector

**Native result:** `fix16_t`.

**Call shape [`fa16_norm`](../math.lm2#L33547):**

```lm2
math\linear\libfixmatrix\fa16_norm(input_a input_a_stride input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [fixarray.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-121) · [fixarray.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-161)

Source: [fixarray.c:120](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.c#L120) · [fixarray.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L14) · [fixarray.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_4640c8884ca5e34b"></a>
## `fa16_unalias`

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

Unalias function arguments using a temporary storage if necessary (not really related to arrays, but common to fixquat/fixvector/fixmatrix)

**Native result:** `void`.

**Call shape [`fa16_unalias`](../math.lm2#L33513):**

```lm2
math\linear\libfixmatrix\fa16_unalias(input_dest input_a input_b input_tmp input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixarray.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixarray.c&lang=en#line-199)

Source: [fixarray.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L17) · [fixarray.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixarray.h#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_9b5f724e8d4e66de"></a>
## `mf16_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the componentwise sum in fixed-point representation. † |
| `a` | `@const_mf16` | Left source matrix in the ordered matrix operation. † |
| `b` | `@const_mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_add ( mf16 * dest , const mf16 * a , const mf16 * b )
```

In addition and subtraction, a = dest and b = dest are allowed.

**Native result:** `void`.

**Call shape [`mf16_add`](../math.lm2#L33628):**

```lm2
math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-162)

Source: [fixmatrix.h:80](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L80) · [fixmatrix.h:81](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)


<a id="method-capi_eeddb47ff9c38534"></a>
## `mf16_cholesky`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the lower triangular Cholesky factor L with L times transpose(L) equal to matrix in fixed-point representation. † |
| `matrix` | `@const_mf16` | Symmetric positive-definite matrix A; its lower triangle is used to compute the Cholesky factor. † |

```c
void mf16_cholesky ( mf16 * dest , const mf16 * matrix )
```

Cholesky decomposition of a symmetric positive-definite matrix (matrix square root)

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

**Native result:** `void`.

**Call shape [`mf16_cholesky`](../math.lm2#L33579):**

```lm2
math\linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-410)

Source: [fixmatrix.c:406](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L406) · [fixmatrix.h:125](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L125) · [fixmatrix.h:139](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L139)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_cholesky](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L139)


<a id="method-capi_8fe3b7524ccf3b09"></a>
## `mf16_div_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `matrix` | `@const_mf16` | Source fixed-point matrix read by the transpose or scalar operation. † |
| `scalar` | `fix16_t` | Fixed-point scalar multiplying or dividing every matrix element. † |

```c
void mf16_div_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

**Native result:** `void`.

**Call shape [`mf16_div_s`](../math.lm2#L33606):**

```lm2
math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-247)

Source: [fixmatrix.h:91](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)


<a id="method-capi_d47daf5b099cb261"></a>
## `mf16_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Matrix whose row and column counts are already set; its values and error flags are initialized by this call. † |
| `value` | `fix16_t` | Fixed-point value written to every element, or only the diagonal for fill_diagonal. † |

```c
void mf16_fill ( mf16 * dest , fix16_t value )
```

Initialization functions. These expect rows and column counts to be set be the caller, everything else is initialized by the functions.

Fill all the entries with the same value, and clear error status.

*************************
Initialization functions *
**************************

**Native result:** `void`.

**Call shape [`mf16_fill`](../math.lm2#L33560):**

```lm2
math\linear\libfixmatrix\mf16_fill(input_dest input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-8)

Source: [fixmatrix.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L4) · [fixmatrix.h:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L62) · [fixmatrix.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L66)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_fill](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L66)


<a id="method-capi_815efb4ef6d87d4e"></a>
## `mf16_fill_diagonal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Matrix whose row and column counts are already set; its values and error flags are initialized by this call. † |
| `value` | `fix16_t` | Fixed-point value written to every element, or only the diagonal for fill_diagonal. † |

```c
void mf16_fill_diagonal ( mf16 * dest , fix16_t value )
```

Fill the diagonal entries with the given value and everything else with zeroes, and clear error status.

**Native result:** `void`.

**Call shape [`mf16_fill_diagonal`](../math.lm2#L33567):**

```lm2
math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-22)

Source: [fixmatrix.h:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L68) · [fixmatrix.h:69](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_fill_diagonal](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)


<a id="method-capi_dabeddf574585582"></a>
## `mf16_invert_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the inverse of A given the lower triangular factor L where A = L times transpose(L) in fixed-point representation. † |
| `matrix` | `@const_mf16` | Lower triangular factor L, as produced by Cholesky decomposition of A = L times transpose(L). † |

```c
void mf16_invert_lt ( mf16 * dest , const mf16 * matrix )
```

Matrix inversion of a matrix through its lower triangular decomposition.

Finds inv(A) through L, so that A inv(A) = I and I is the identitiy matrix
and L a lower triangular matrix such that L L' = A.

The required lower triangular matrix can be obtained through mf16_cholesky().

Matrix is not checked for symmetricity. Only values in
the lower left triangle are used.

Dest and matrix can alias.

********************************
Lower-triangular matrix inverse *
********************************

**Native result:** `void`.

**Call shape [`mf16_invert_lt`](../math.lm2#L33586):**

```lm2
math\linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-488)

Source: [fixmatrix.c:484](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L484) · [fixmatrix.h:141](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L141) · [fixmatrix.h:152](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_invert_lt](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L152)


<a id="method-capi_6cf9b89544559a6a"></a>
## `mf16_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the ordered product in fixed-point representation. † |
| `a` | `@const_mf16` | Left source matrix in the ordered matrix operation. † |
| `b` | `@const_mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_mul ( mf16 * dest , const mf16 * a , const mf16 * b )
```

Operations between two matrices

******************************
Operations between 2 matrices *
*******************************

**Native result:** `void`.

**Call shape [`mf16_mul`](../math.lm2#L33636):**

```lm2
math\linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-39)

Source: [fixmatrix.c:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L35) · [fixmatrix.h:71](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L71) · [fixmatrix.h:72](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L72)


<a id="method-capi_1b658dde67f7005f"></a>
## `mf16_mul_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the transpose(at) multiplied by b in fixed-point representation. † |
| `at` | `@const_mf16` | Matrix transposed before multiplication by b. † |
| `b` | `@const_mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_mul_at ( mf16 * dest , const mf16 * at , const mf16 * b )
```

Multiply transpose of at with b

**Native result:** `void`.

**Call shape [`mf16_mul_at`](../math.lm2#L33669):**

```lm2
math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-71)

Source: [fixmatrix.c:70](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L70) · [fixmatrix.h:74](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L74) · [fixmatrix.h:75](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L75)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul_at](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L75)


<a id="method-capi_e750a3b914e05c59"></a>
## `mf16_mul_bt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the a multiplied by transpose(bt) in fixed-point representation. † |
| `a` | `@const_mf16` | Left source matrix in the ordered matrix operation. † |
| `bt` | `@const_mf16` | Matrix transposed before left multiplication by a. † |

```c
void mf16_mul_bt ( mf16 * dest , const mf16 * a , const mf16 * bt )
```

Multiply a with transpose of bt

**Native result:** `void`.

**Call shape [`mf16_mul_bt`](../math.lm2#L33656):**

```lm2
math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-102)

Source: [fixmatrix.h:77](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L77) · [fixmatrix.h:78](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul_bt](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)


<a id="method-capi_8b99ed3c63cc877c"></a>
## `mf16_mul_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `matrix` | `@const_mf16` | Source fixed-point matrix read by the transpose or scalar operation. † |
| `scalar` | `fix16_t` | Fixed-point scalar multiplying or dividing every matrix element. † |

```c
void mf16_mul_s ( mf16 * dest , const mf16 * matrix , fix16_t scalar )
```

Operations of a matrix and a scalar matrix and dest can alias.

**Native result:** `void`.

**Call shape [`mf16_mul_s`](../math.lm2#L33614):**

```lm2
math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-242)

Source: [fixmatrix.h:88](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L88) · [fixmatrix.h:90](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)


<a id="method-capi_430c6b6cd34a0b11"></a>
## `mf16_qr_decomposition`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@mf16` | Output orthogonal factor Q of the QR decomposition. † |
| `r` | `@mf16` | Output upper triangular factor R of the QR decomposition. † |
| `matrix` | `@const_mf16` | Input matrix A to factor as Q times R. † |
| `reorthogonalize` | `int` | Number of additional orthogonalization iterations used to improve numerical accuracy. † |

```c
void mf16_qr_decomposition ( mf16 * q , mf16 * r , const mf16 * matrix , int reorthogonalize )
```

QR-decomposition of a matrix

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

**Native result:** `void`.

**Call shape [`mf16_qr_decomposition`](../math.lm2#L33716):**

```lm2
math\linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-282)

Source: [fixmatrix.h:93](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L93) · [fixmatrix.h:112](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_qr_decomposition](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)


<a id="method-capi_3ad3cbe1f15c479f"></a>
## `mf16_solve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Solution x, or the least-squares solution for an overdetermined system. † |
| `q` | `@const_mf16` | Previously computed Q or R factor of the coefficient matrix A. † |
| `r` | `@const_mf16` | Previously computed Q or R factor of the coefficient matrix A. † |
| `matrix` | `@const_mf16` | Right-hand side b of A*x=b; multiple columns describe independent right-hand sides. † |

```c
void mf16_solve ( mf16 * dest , const mf16 * q , const mf16 * r , const mf16 * matrix )
```

Solving a system of linear equations Ax = b, or equivalently, left division A\b, using QR-decomposition. matrix is the b and x is stored to dest. Dest can alias with matrix or q, but not with r. matrix may have multiple columns, which are then solved independently. If you really really want and think that it is a good idea to invert matrices, you can do it by passing identity matrix as 'matrix'.

**Native result:** `void`.

**Call shape [`mf16_solve`](../math.lm2#L33688):**

```lm2
math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-352)

Source: [fixmatrix.h:114](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L114) · [fixmatrix.h:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_solve](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)


<a id="method-capi_8efd1b3e777d52e6"></a>
## `mf16_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the ordered componentwise difference in fixed-point representation. † |
| `a` | `@const_mf16` | Left source matrix in the ordered matrix operation. † |
| `b` | `@const_mf16` | Right source matrix in the ordered matrix operation. † |

```c
void mf16_sub ( mf16 * dest , const mf16 * a , const mf16 * b )
```

**Native result:** `void`.

**Call shape [`mf16_sub`](../math.lm2#L33643):**

```lm2
math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-167)

Source: [fixmatrix.h:82](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_sub](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)


<a id="method-capi_19748d40ecea5ec3"></a>
## `mf16_transpose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the transposed matrix in fixed-point representation. † |
| `matrix` | `@const_mf16` | Source fixed-point matrix read by the transpose or scalar operation. † |

```c
void mf16_transpose ( mf16 * dest , const mf16 * matrix )
```

Operations on a single matrix matrix and dest can alias.

******************************
Operations on a single matrix *
*******************************

**Native result:** `void`.

**Call shape [`mf16_transpose`](../math.lm2#L33593):**

```lm2
math\linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixmatrix.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=en#line-176)

Source: [fixmatrix.c:172](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L172) · [fixmatrix.h:84](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L84) · [fixmatrix.h:86](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L86)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: mf16_transpose](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L86)


<a id="method-capi_53fa2f5972d1b2e0"></a>
## `print_fix16_t`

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

All print_*() functions have interface similar to fprintf().

**Native result:** `void`.

**Call shape [`print_fix16_t`](../math.lm2#L33450):**

```lm2
math\linear\libfixmatrix\print_fix16_t(input_stream input_value input_width input_decimals)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixstring.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-4)

Source: [fixstring.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L13) · [fixstring.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_a489ae06ca7ad3c9"></a>
## `print_mf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `matrix` | `@const_mf16` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_mf16 ( FILE * stream , const mf16 * matrix )
```

**Native result:** `void`.

**Call shape [`print_mf16`](../math.lm2#L33461):**

```lm2
math\linear\libfixmatrix\print_mf16(input_stream input_matrix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixstring.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-20)

Source: [fixstring.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_2025b4c3e6e2cbd4"></a>
## `print_qf16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `quat` | `@const_qf16` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_qf16 ( FILE * stream , const qf16 * quat )
```

**Native result:** `void`.

**Call shape [`print_qf16`](../math.lm2#L33472):**

```lm2
math\linear\libfixmatrix\print_qf16(input_stream input_quat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixstring.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-40)

Source: [fixstring.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_c621a06c648f2082"></a>
## `print_v2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `vector` | `@const_v2d` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_v2d ( FILE * stream , const v2d * vector )
```

**Native result:** `void`.

**Call shape [`print_v2d`](../math.lm2#L33483):**

```lm2
math\linear\libfixmatrix\print_v2d(input_stream input_vector)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixstring.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-63)

Source: [fixstring.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L19)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_e8fd47bd9eae80d1"></a>
## `print_v3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@FILE` | C file stream used by the operation. † |
| `vector` | `@const_v3d` | Fixed-point matrix, quaternion or vector whose numerical components are printed. † |

```c
void print_v3d ( FILE * stream , const v3d * vector )
```

**Native result:** `void`.

**Call shape [`print_v3d`](../math.lm2#L33494):**

```lm2
math\linear\libfixmatrix\print_v3d(input_stream input_vector)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixstring.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixstring.c&lang=en#line-52)

Source: [fixstring.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixstring.h#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_7e5420bcffd72436"></a>
## `qf16_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the componentwise sum in fixed-point representation. † |
| `q` | `@const_qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |
| `r` | `@const_qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |

```c
void qf16_add ( qf16 * dest , const qf16 * q , const qf16 * r )
```

Add two quaternions, dest = q + r

**Native result:** `void`.

**Call shape [`qf16_add`](../math.lm2#L33784):**

```lm2
math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-25)

Source: [fixquat.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L23) · [fixquat.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)


<a id="method-capi_2449dd299436a853"></a>
## `qf16_avg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the attitude-weighted average of q1 and q2 in fixed-point representation. † |
| `q1` | `@const_qf16` | First or second orientation quaternion to average. † |
| `q2` | `@const_qf16` | First or second orientation quaternion to average. † |
| `weight` | `fix16_t` | Weight of q1; q2 receives the complementary weight one minus weight. † |

```c
void qf16_avg ( qf16 * dest , const qf16 * q1 , const qf16 * q2 , fix16_t weight )
```

Weighted average of two quaternions Think of it as q = w * q1 + (1 - w) * q2, but the internal algorithm considers attitudes.

Weighted average
See http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf

**Native result:** `void`.

**Call shape [`qf16_avg`](../math.lm2#L33809):**

```lm2
math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-89)

Source: [fixquat.c:87](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L87) · [fixquat.h:44](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L44) · [fixquat.h:46](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L46)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_avg](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L46)


<a id="method-capi_424ff4a7a943b459"></a>
## `qf16_conj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the quaternion conjugate in fixed-point representation. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
void qf16_conj ( qf16 * dest , const qf16 * q )
```

Conjugate of quaternion

**Native result:** `void`.

**Call shape [`qf16_conj`](../math.lm2#L33728):**

```lm2
math\linear\libfixmatrix\qf16_conj(input_dest input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-5)

Source: [fixquat.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L4) · [fixquat.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L17) · [fixquat.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_conj](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L18)


<a id="method-capi_0d7ed99fafeb573e"></a>
## `qf16_div_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `s` | `fix16_t` | Fixed-point scalar used to multiply or divide every quaternion component. † |

```c
void qf16_div_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

Divide quaternion by scalar

**Native result:** `void`.

**Call shape [`qf16_div_s`](../math.lm2#L33762):**

```lm2
math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-43)

Source: [fixquat.c:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L42) · [fixquat.h:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L29) · [fixquat.h:30](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L30)


<a id="method-capi_b8b10c164bbc214e"></a>
## `qf16_dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |
| `r` | `@const_qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |

**LMX result type:** `fix16_t`.

```c
fix16_t qf16_dot ( const qf16 * q , const qf16 * r )
```

Dot product of two quaternions

**Native result:** `fix16_t`.

**Call shape [`qf16_dot`](../math.lm2#L34018):**

```lm2
math\linear\libfixmatrix\qf16_dot(input_q input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-51)

Source: [fixquat.h:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L32) · [fixquat.h:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_dot](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)


<a id="method-capi_46412928403c9f3d"></a>
## `qf16_from_axis_angle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the unit quaternion for the supplied axis and angle in fixed-point representation. † |
| `axis` | `@const_v3d` | Unit-length rotation axis. † |
| `angle` | `fix16_t` | Rotation angle in radians represented in fixed point. † |

```c
void qf16_from_axis_angle ( qf16 * dest , const v3d * axis , fix16_t angle )
```

Unit quaternion from axis and angle. Axis should have unit length and angle in radians.

**Native result:** `void`.

**Call shape [`qf16_from_axis_angle`](../math.lm2#L33823):**

```lm2
math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-112)

Source: [fixquat.h:48](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L48) · [fixquat.h:50](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_from_axis_angle](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)


<a id="method-capi_caf67d397fb6d1ba"></a>
## `qf16_from_v3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@qf16` | Destination quaternion combining scalar a and vector v. † |
| `v` | `@const_v3d` | Vector providing the three imaginary quaternion components. † |
| `a` | `fix16_t` | Real quaternion component, supplied separately from the vector part. † |

```c
static inline void qf16_from_v3d ( qf16 * q , const v3d * v , fix16_t a )
```

**Native result:** `void`.

**Call shape [`qf16_from_v3d`](../math.lm2#L33835):**

```lm2
math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixquat.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-58)

Source: [fixquat.h:58](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_from_v3d](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)


<a id="method-capi_8ec9bb6f01782916"></a>
## `qf16_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the ordered product in fixed-point representation. † |
| `q` | `@const_qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |
| `r` | `@const_qf16` | Quaternion operand of the ordered q/r arithmetic operation, with fixed-point real and i,j,k components. † |

```c
void qf16_mul ( qf16 * dest , const qf16 * q , const qf16 * r )
```

Multiply two quaternions, dest = q * r.

Multiply two quaternions, dest = a * b.

**Native result:** `void`.

**Call shape [`qf16_mul`](../math.lm2#L33792):**

```lm2
math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-14)

Source: [fixquat.c:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L13) · [fixquat.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L20) · [fixquat.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_mul](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L21)


<a id="method-capi_7c4add17fbb1e0a8"></a>
## `qf16_mul_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `s` | `fix16_t` | Fixed-point scalar used to multiply or divide every quaternion component. † |

```c
void qf16_mul_s ( qf16 * dest , const qf16 * q , fix16_t s )
```

Multiply quaternion by scalar

**Native result:** `void`.

**Call shape [`qf16_mul_s`](../math.lm2#L33770):**

```lm2
math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-34)

Source: [fixquat.c:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L33) · [fixquat.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L26) · [fixquat.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L27)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L27)


<a id="method-capi_5ca2106055515a97"></a>
## `qf16_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

**LMX result type:** `fix16_t`.

```c
fix16_t qf16_norm ( const qf16 * q )
```

Quaternion norm

**Native result:** `fix16_t`.

**Call shape [`qf16_norm`](../math.lm2#L34006):**

```lm2
math\linear\libfixmatrix\qf16_norm(input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-57)

Source: [fixquat.c:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L56) · [fixquat.h:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L35) · [fixquat.h:36](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_norm](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L36)


<a id="method-capi_ab3d6b934ae953d0"></a>
## `qf16_normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the unit-length input direction in fixed-point representation. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
void qf16_normalize ( qf16 * dest , const qf16 * q )
```

Normalize quaternion

**Native result:** `void`.

**Call shape [`qf16_normalize`](../math.lm2#L33735):**

```lm2
math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-63)

Source: [fixquat.c:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L62) · [fixquat.h:38](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L38) · [fixquat.h:39](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L39)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_normalize](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L39)


<a id="method-capi_f7e0c40787bdfe37"></a>
## `qf16_pow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@qf16` | Destination receiving the quaternion raised to power in fixed-point representation. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `power` | `fix16_t` | Exponent applied to the input quaternion. † |

```c
void qf16_pow ( qf16 * dest , const qf16 * q , fix16_t power )
```

Quaternion power (exponentation)

Quaternion power

**Native result:** `void`.

**Call shape [`qf16_pow`](../math.lm2#L33749):**

```lm2
math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-69)

Source: [fixquat.c:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L68) · [fixquat.h:41](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L41) · [fixquat.h:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L42)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_pow](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L42)


<a id="method-capi_adf80ad7aeb7cb19"></a>
## `qf16_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the rotated vector in fixed-point representation. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |
| `v` | `@const_v3d` | Three-dimensional vector to rotate by quaternion q. † |

```c
void qf16_rotate ( v3d * dest , const qf16 * q , const v3d * v )
```

Rotate vector using quaternion

**Native result:** `void`.

**Call shape [`qf16_rotate`](../math.lm2#L33925):**

```lm2
math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-142)

Source: [fixquat.h:55](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L55) · [fixquat.h:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_rotate](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)


<a id="method-capi_e895db2fac699dbc"></a>
## `qf16_to_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@mf16` | Destination receiving the rotation matrix represented by q in fixed-point representation. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
void qf16_to_matrix ( mf16 * dest , const qf16 * q )
```

Unit quaternion to rotation matrix

**Native result:** `void`.

**Call shape [`qf16_to_matrix`](../math.lm2#L33700):**

```lm2
math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixquat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=en#line-124)

Source: [fixquat.c:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L123) · [fixquat.h:52](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L52) · [fixquat.h:53](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L53)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_to_matrix](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L53)


<a id="method-capi_0080df7c5e529414"></a>
## `qf16_to_v3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v` | `@v3d` | Destination vector receiving the imaginary b,c,d components of q. † |
| `q` | `@const_qf16` | Input quaternion with fixed-point real component a and imaginary components b,c,d. † |

```c
static inline void qf16_to_v3d ( v3d * v , const qf16 * q )
```

**Native result:** `void`.

**Call shape [`qf16_to_v3d`](../math.lm2#L33911):**

```lm2
math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fixquat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=en#line-66)

Source: [fixquat.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: qf16_to_v3d](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)


<a id="method-capi_bb07c74937b31e4f"></a>
## `v2d_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the componentwise sum in fixed-point representation. † |
| `a` | `@const_v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `@const_v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v2d_add ( v2d * dest , const v2d * a , const v2d * b )
```

Basic arithmetic

**Native result:** `void`.

**Call shape [`v2d_add`](../math.lm2#L33893):**

```lm2
math\linear\libfixmatrix\v2d_add(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-5)

Source: [fixvector2d.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L4) · [fixvector2d.h:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L13) · [fixvector2d.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_fd8c7329fd804b48"></a>
## `v2d_div_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `a` | `@const_v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v2d_div_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v2d_div_s`](../math.lm2#L33872):**

```lm2
math\linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-23)

Source: [fixvector2d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_0200870c1a405c7c"></a>
## `v2d_dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `@const_v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v2d_dot ( const v2d * a , const v2d * b )
```

Dot product

**Native result:** `fix16_t`.

**Call shape [`v2d_dot`](../math.lm2#L34041):**

```lm2
math\linear\libfixmatrix\v2d_dot(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-41)

Source: [fixvector2d.c:40](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L40) · [fixvector2d.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L23) · [fixvector2d.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L24)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_cabe3f5691f8419f"></a>
## `v2d_mul_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `a` | `@const_v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v2d_mul_s ( v2d * dest , const v2d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v2d_mul_s`](../math.lm2#L33879):**

```lm2
math\linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-17)

Source: [fixvector2d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_116d8407d7e2e312"></a>
## `v2d_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v2d_norm ( const v2d * a )
```

Norm

**Native result:** `fix16_t`.

**Call shape [`v2d_norm`](../math.lm2#L34029):**

```lm2
math\linear\libfixmatrix\v2d_norm(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-30)

Source: [fixvector2d.c:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L29) · [fixvector2d.h:19](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L19) · [fixvector2d.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_acaedb4ac69e43da"></a>
## `v2d_normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the unit-length input direction in fixed-point representation. † |
| `a` | `@const_v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

```c
void v2d_normalize ( v2d * dest , const v2d * a )
```

**Native result:** `void`.

**Call shape [`v2d_normalize`](../math.lm2#L33846):**

```lm2
math\linear\libfixmatrix\v2d_normalize(input_dest input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-35)

Source: [fixvector2d.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_8e0f0da3ab9f40da"></a>
## `v2d_rotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the rotated vector in fixed-point representation. † |
| `a` | `@const_v2d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `angle` | `fix16_t` | Rotation angle in radians represented in fixed point. † |

```c
void v2d_rotate ( v2d * dest , const v2d * a , fix16_t angle )
```

Rotation (positive direction = counter-clockwise, angle in radians)

**Native result:** `void`.

**Call shape [`v2d_rotate`](../math.lm2#L33860):**

```lm2
math\linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-47)

Source: [fixvector2d.c:46](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.c#L46) · [fixvector2d.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L26) · [fixvector2d.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L27)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_5c8c60e05182f6b8"></a>
## `v2d_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v2d` | Destination receiving the ordered componentwise difference in fixed-point representation. † |
| `a` | `@const_v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `@const_v2d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v2d_sub ( v2d * dest , const v2d * a , const v2d * b )
```

**Native result:** `void`.

**Call shape [`v2d_sub`](../math.lm2#L33900):**

```lm2
math\linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector2d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=en#line-11)

Source: [fixvector2d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector2d.h#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix](https://github.com/PetteriAimonen/libfixmatrix)


<a id="method-capi_001a2a64d8f1e3ef"></a>
## `v3d_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the componentwise sum in fixed-point representation. † |
| `a` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v3d_add ( v3d * dest , const v3d * a , const v3d * b )
```

Basic arithmetic

**Native result:** `void`.

**Call shape [`v3d_add`](../math.lm2#L33970):**

```lm2
math\linear\libfixmatrix\v3d_add(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:4](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-4)

Source: [fixvector3d.h:14](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L14) · [fixvector3d.h:15](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L15)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_add](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L15)


<a id="method-capi_b0f9f67632c9f374"></a>
## `v3d_cross`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the cross product of a and b in fixed-point representation. † |
| `a` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v3d_cross ( v3d * dest , const v3d * a , const v3d * b )
```

Cross product

**Native result:** `void`.

**Call shape [`v3d_cross`](../math.lm2#L33978):**

```lm2
math\linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-50)

Source: [fixvector3d.c:49](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L49) · [fixvector3d.h:27](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L27) · [fixvector3d.h:28](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cross product](https://en.wikipedia.org/wiki/Cross_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_cross](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L28)


<a id="method-capi_ad09d934997d9760"></a>
## `v3d_div_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the input divided by the scalar in fixed-point representation. † |
| `a` | `@const_v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v3d_div_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v3d_div_s`](../math.lm2#L33949):**

```lm2
math\linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-25)

Source: [fixvector3d.h:18](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_div_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L18)


<a id="method-capi_d2a7f51042d2c690"></a>
## `v3d_dot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v3d_dot ( const v3d * a , const v3d * b )
```

Dot product

**Native result:** `fix16_t`.

**Call shape [`v3d_dot`](../math.lm2#L34064):**

```lm2
math\linear\libfixmatrix\v3d_dot(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-44)

Source: [fixvector3d.c:43](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L43) · [fixvector3d.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L24) · [fixvector3d.h:25](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L25)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Dot product](https://en.wikipedia.org/wiki/Dot_product) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_dot](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L25)


<a id="method-capi_2eca95d81c0327c1"></a>
## `v3d_mul_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the input multiplied by the scalar in fixed-point representation. † |
| `a` | `@const_v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |
| `b` | `fix16_t` | Scalar multiplying or dividing the vector a. † |

```c
void v3d_mul_s ( v3d * dest , const v3d * a , fix16_t b )
```

**Native result:** `void`.

**Call shape [`v3d_mul_s`](../math.lm2#L33956):**

```lm2
math\linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-18)

Source: [fixvector3d.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_mul_s](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L17)


<a id="method-capi_b0bf8822bf94a129"></a>
## `v3d_norm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

**LMX result type:** `fix16_t`.

```c
fix16_t v3d_norm ( const v3d * a )
```

Norm

**Native result:** `fix16_t`.

**Call shape [`v3d_norm`](../math.lm2#L34052):**

```lm2
math\linear\libfixmatrix\v3d_norm(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-33)

Source: [fixvector3d.c:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.c#L32) · [fixvector3d.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L20) · [fixvector3d.h:21](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Euclidean vector](https://en.wikipedia.org/wiki/Euclidean_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_norm](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L21)


<a id="method-capi_41ba0c60e8b9e45e"></a>
## `v3d_normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the unit-length input direction in fixed-point representation. † |
| `a` | `@const_v3d` | Input fixed-point vector whose norm, normalization, rotation or scalar product is computed. † |

```c
void v3d_normalize ( v3d * dest , const v3d * a )
```

**Native result:** `void`.

**Call shape [`v3d_normalize`](../math.lm2#L33936):**

```lm2
math\linear\libfixmatrix\v3d_normalize(input_dest input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-38)

Source: [fixvector3d.h:22](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Unit vector](https://en.wikipedia.org/wiki/Unit_vector) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_normalize](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L22)


<a id="method-capi_9674cd49e2002f6a"></a>
## `v3d_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@v3d` | Destination receiving the ordered componentwise difference in fixed-point representation. † |
| `a` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |
| `b` | `@const_v3d` | Left or right fixed-point vector operand of the declared arithmetic operation. † |

```c
void v3d_sub ( v3d * dest , const v3d * a , const v3d * b )
```

**Native result:** `void`.

**Call shape [`v3d_sub`](../math.lm2#L33985):**

```lm2
math\linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fixvector3d.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=en#line-11)

Source: [fixvector3d.h:16](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Matrix (mathematics)](https://en.wikipedia.org/wiki/Matrix_%28mathematics%29) · [Repository: libfixmatrix: v3d_sub](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixvector3d.h#L16)
