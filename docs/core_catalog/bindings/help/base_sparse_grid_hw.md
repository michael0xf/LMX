# base:sparse_grid_hw — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_fa156a7169e8f8e5"></a>
## `lmx_sparse_cc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the rule. 1 <= N. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_sparse_cc ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_cc`](../math.lm2#L4147):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cc(input_n input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:202 (cc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-202)

Source: [lmx_sparse_grid_hw.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L11) · [sparse_grid_hw.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L238) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L245) · [sparse_grid_hw.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L243)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_3f328afa80aba66f"></a>
## `lmx_sparse_cce_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L. |

**LMX result type:** `int`.

```c
int lmx_sparse_cce_order ( int l )
```

**Native result:** `int`.

**LMX example:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
```

Source-grounded example from the component help. Expected result: 5. Execution: NOT_RUN.

**Call shape [`lmx_sparse_cce_order`](../math.lm2#L3992):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:10 (cce_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-10)

Source: [lmx_sparse_grid_hw.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L8) · [sparse_grid_hw.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L32) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_0bb0caf1568caef1"></a>
## `lmx_sparse_ccl_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L. |

**LMX result type:** `int`.

```c
int lmx_sparse_ccl_order ( int l )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_ccl_order`](../math.lm2#L3997):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:63 (ccl_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-63)

Source: [lmx_sparse_grid_hw.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L9) · [sparse_grid_hw.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L85) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_a03526b6db4d8f63"></a>
## `lmx_sparse_ccs_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L. |

**LMX result type:** `int`.

```c
int lmx_sparse_ccs_order ( int l )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_ccs_order`](../math.lm2#L4002):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:110 (ccs_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-110)

Source: [lmx_sparse_grid_hw.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L10) · [sparse_grid_hw.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L165) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_d9a08dbbd164a0cd"></a>
## `lmx_sparse_fn_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |

**LMX result type:** `double`.

```c
double lmx_sparse_fn_integral ( int d )
```

**Native result:** `double`.

**Call shape [`lmx_sparse_fn_integral`](../math.lm2#L3941):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:321 (fn_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-321)

Source: [lmx_sparse_grid_hw.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L12) · [sparse_grid_hw.c:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L343) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_243072d639cc1dc5"></a>
## `lmx_sparse_fn_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `x` | `double_array_parameter` | [in] the points. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_fn_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_fn_value`](../math.lm2#L4371):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_value(input_d input_n input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:359 (fn_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-359)

Source: [lmx_sparse_grid_hw.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L13) · [sparse_grid_hw.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L381) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L383) · [sparse_grid_hw.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L385)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f5494d257c69f42e"></a>
## `lmx_sparse_fu_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |

**LMX result type:** `double`.

```c
double lmx_sparse_fu_integral ( int d )
```

**Native result:** `double`.

**Call shape [`lmx_sparse_fu_integral`](../math.lm2#L3946):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:407 (fu_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-407)

Source: [lmx_sparse_grid_hw.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L14) · [sparse_grid_hw.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L434) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f034acd3ce33d027"></a>
## `lmx_sparse_fu_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `x` | `double_array_parameter` | [in] the points. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_fu_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_fu_value`](../math.lm2#L4378):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_value(input_d input_n input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:449 (fu_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-449)

Source: [lmx_sparse_grid_hw.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L15) · [sparse_grid_hw.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L471) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L473) · [sparse_grid_hw.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L475)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_825e28996303e99b"></a>
## `lmx_sparse_get_seq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the dimension. 1 <= D. |
| `norm` | `int` | [in] the value that each row must sum to. D <= NORM. |
| `seq_num` | `int` | [in] the number of rows of FS. |

**LMX result type:** `@int`.

```c
int * lmx_sparse_get_seq ( int d , int norm , int seq_num )
```

**Native result:** `int *`.

**Call shape [`lmx_sparse_get_seq`](../math.lm2#L3932):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_get_seq(input_d input_norm input_seq_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:503 (get_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-503)

Source: [lmx_sparse_grid_hw.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L16) · [sparse_grid_hw.c:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L547) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L550) · [sparse_grid_hw.c:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L553)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_054f664d7cc7334b"></a>
## `lmx_sparse_gqn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of points and weights. 1 <= N <= 25. |
| `x` | `double_array_parameter` | [out] the nodes. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_sparse_gqn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_gqn`](../math.lm2#L4154):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn(input_n input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:639 (gqn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-639)

Source: [lmx_sparse_grid_hw.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L17) · [sparse_grid_hw.c:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L674) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L681) · [sparse_grid_hw.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L679)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_ae2124eb7d074bc9"></a>
## `lmx_sparse_gqn2_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L. |

**LMX result type:** `int`.

```c
int lmx_sparse_gqn2_order ( int l )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_gqn2_order`](../math.lm2#L4007):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1163 (gqn2_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1163)

Source: [lmx_sparse_grid_hw.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L19) · [sparse_grid_hw.c:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1191) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f71b55cd3e6f56bf"></a>
## `lmx_sparse_gqn_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L. |

**LMX result type:** `int`.

```c
int lmx_sparse_gqn_order ( int l )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_gqn_order`](../math.lm2#L4012):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1106 (gqn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1106)

Source: [lmx_sparse_grid_hw.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L18) · [sparse_grid_hw.c:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1128) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_71a0683b022c6735"></a>
## `lmx_sparse_gqu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of points and weights. 1 <= N <= 25. |
| `x` | `double_array_parameter` | [out] the nodes. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_sparse_gqu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_gqu`](../math.lm2#L4161):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu(input_n input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1226 (gqu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1226)

Source: [lmx_sparse_grid_hw.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L20) · [sparse_grid_hw.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1260) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1267) · [sparse_grid_hw.c:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1265)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_bdbbee1ccb7cb112"></a>
## `lmx_sparse_gqu_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L <= 25. |

**LMX result type:** `int`.

```c
int lmx_sparse_gqu_order ( int l )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_gqu_order`](../math.lm2#L4017):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1692 (gqu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1692)

Source: [lmx_sparse_grid_hw.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L21) · [sparse_grid_hw.c:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1714) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_32d2ef686613e5ab"></a>
## `lmx_sparse_i4_choose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] are the values of N and K. (argument 1 of the source group `n, k`). |
| `k` | `int` | [in] are the values of N and K. (argument 2 of the source group `n, k`). |

**LMX result type:** `int`.

```c
int lmx_sparse_i4_choose ( int n , int k )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4_choose`](../math.lm2#L4048):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1749 (i4_choose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1749)

Source: [lmx_sparse_grid_hw.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L22) · [sparse_grid_hw.c:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1788) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_6a4ebd4d5476d844"></a>
## `lmx_sparse_i4_factorial2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the argument of the double factorial function. If N is less than 1, I4_FACTORIAL2 is returned as 1. |

**LMX result type:** `int`.

```c
int lmx_sparse_i4_factorial2 ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4_factorial2`](../math.lm2#L4037):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1826 (i4_factorial2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1826)

Source: [lmx_sparse_grid_hw.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L23) · [sparse_grid_hw.c:1853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1853) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f1098ad99975f5bd"></a>
## `lmx_sparse_i4_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `int` | [in] are two integers to be compared. (argument 1 of the source group `i1, i2`). |
| `i2` | `int` | [in] are two integers to be compared. (argument 2 of the source group `i1, i2`). |

**LMX result type:** `int`.

```c
int lmx_sparse_i4_max ( int i1 , int i2 )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4_max`](../math.lm2#L3966):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_max(input_i1 input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1883 (i4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1883)

Source: [lmx_sparse_grid_hw.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L24) · [sparse_grid_hw.c:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1905) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_35f0ec3f3cabee4a"></a>
## `lmx_sparse_i4_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `int` | [in] two integers to be compared. (argument 1 of the source group `i1, i2`). |
| `i2` | `int` | [in] two integers to be compared. (argument 2 of the source group `i1, i2`). |

**LMX result type:** `int`.

```c
int lmx_sparse_i4_min ( int i1 , int i2 )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4_min`](../math.lm2#L3972):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_min(input_i1 input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1926 (i4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1926)

Source: [lmx_sparse_grid_hw.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L25) · [sparse_grid_hw.c:1948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1948) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_af88064caed3e68e"></a>
## `lmx_sparse_i4_mop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `int` | [in] the power of -1. |

**LMX result type:** `int`.

```c
int lmx_sparse_i4_mop ( int i )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4_mop`](../math.lm2#L3955):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:1969 (i4_mop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1969)

Source: [lmx_sparse_grid_hw.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L26) · [sparse_grid_hw.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1995) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f2d8ab7c06fde24b"></a>
## `lmx_sparse_i4_power`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `int` | [in] the base and the power. J should be nonnegative. (argument 1 of the source group `i, j`). |
| `j` | `int` | [in] the base and the power. J should be nonnegative. (argument 2 of the source group `i, j`). |

**LMX result type:** `int`.

```c
int lmx_sparse_i4_power ( int i , int j )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4_power`](../math.lm2#L3983):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_power(input_i input_j)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2017 (i4_power)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2017)

Source: [lmx_sparse_grid_hw.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L27) · [sparse_grid_hw.c:2039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2039) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b748b42163c8afa5"></a>
## `lmx_sparse_i4mat_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows in A. |
| `n` | `int` | [in] the number of columns in A. |
| `a` | `int_array_parameter` | [in] the M by N matrix. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4mat_print ( int m , int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4mat_print`](../math.lm2#L4543):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(input_m input_n input_a input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2097 (i4mat_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2097)

Source: [lmx_sparse_grid_hw.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L28) · [sparse_grid_hw.c:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2127) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2123) · [sparse_grid_hw.c:2125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2125) · [sparse_grid_hw.c:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2129)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b34539324294eec9"></a>
## `lmx_sparse_i4mat_print_some`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows of the matrix. M must be positive. |
| `n` | `int` | [in] the number of columns of the matrix. N must be positive. |
| `a` | `int_array_parameter` | [in] the matrix. |
| `ilo` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 1 of the source group `ilo, jlo, ihi, jhi`). |
| `jlo` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 2 of the source group `ilo, jlo, ihi, jhi`). |
| `ihi` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 3 of the source group `ilo, jlo, ihi, jhi`). |
| `jhi` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 4 of the source group `ilo, jlo, ihi, jhi`). |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4mat_print_some ( int m , int n , int a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4mat_print_some`](../math.lm2#L4528):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2138 (i4mat_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2138)

Source: [lmx_sparse_grid_hw.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L29) · [sparse_grid_hw.c:2171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2171) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2173) · [sparse_grid_hw.c:2165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2165) · [sparse_grid_hw.c:2168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2168) · [sparse_grid_hw.c:2176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2176)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1d0abb9cdf9922b3"></a>
## `lmx_sparse_i4vec_cum0_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `int_array_parameter` | [in] the vector to be summed. |

**LMX result type:** `@int`.

```c
int * lmx_sparse_i4vec_cum0_new ( int n , int a [ ] )
```

**Native result:** `int *`.

**Call shape [`lmx_sparse_i4vec_cum0_new`](../math.lm2#L4314):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2245 (i4vec_cum0_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2245)

Source: [lmx_sparse_grid_hw.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L31) · [sparse_grid_hw.c:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2286) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2284)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_23a5d0bfa4e94e7d"></a>
## `lmx_sparse_i4vec_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `int_array_parameter` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4vec_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4vec_print`](../math.lm2#L4350):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(input_n input_a input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2309 (i4vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2309)

Source: [lmx_sparse_grid_hw.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L32) · [sparse_grid_hw.c:2337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2337) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2335) · [sparse_grid_hw.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2339)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c206b04bde242206"></a>
## `lmx_sparse_i4vec_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `int_array_parameter` | [in] the vector |

**LMX result type:** `int`.

```c
int lmx_sparse_i4vec_product ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4vec_product`](../math.lm2#L4297):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2356 (i4vec_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2356)

Source: [lmx_sparse_grid_hw.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L33) · [sparse_grid_hw.c:2394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2394) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2392)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dc74f509b3ff66a9"></a>
## `lmx_sparse_i4vec_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `int_array_parameter` | [in] the vector to be summed. |

**LMX result type:** `int`.

```c
int lmx_sparse_i4vec_sum ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4vec_sum`](../math.lm2#L4303):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2414 (i4vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2414)

Source: [lmx_sparse_grid_hw.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L34) · [sparse_grid_hw.c:2452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2452) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2450)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_39df382874b79cad"></a>
## `lmx_sparse_i4vec_transpose_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `int_array_parameter` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4vec_transpose_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4vec_transpose_print`](../math.lm2#L4357):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(input_n input_a input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2472 (i4vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2472)

Source: [lmx_sparse_grid_hw.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L35) · [sparse_grid_hw.c:2509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2507) · [sparse_grid_hw.c:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_a1aab498d4e8cea6"></a>
## `lmx_sparse_kpn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the rule. |
| `x` | `double_array_parameter` | [out] the nodes. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_sparse_kpn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_kpn`](../math.lm2#L4168):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn(input_n input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2546 (kpn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2546)

Source: [lmx_sparse_grid_hw.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L36) · [sparse_grid_hw.c:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2592) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2598) · [sparse_grid_hw.c:2596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2596)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f756b6934fee4c63"></a>
## `lmx_sparse_kpn_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L <= 25 |

**LMX result type:** `int`.

```c
int lmx_sparse_kpn_order ( int l )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_kpn_order`](../math.lm2#L4022):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2786 (kpn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2786)

Source: [lmx_sparse_grid_hw.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L37) · [sparse_grid_hw.c:2808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2808) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_de3c2cb2f132d4a4"></a>
## `lmx_sparse_kpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the rule. Only 1, 3, 7, 15, 31 and 63 are legal input values for N. |
| `x` | `double_array_parameter` | [out] the nodes. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_sparse_kpu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_kpu`](../math.lm2#L4175):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu(input_n input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:2874 (kpu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2874)

Source: [lmx_sparse_grid_hw.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L38) · [sparse_grid_hw.c:2923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2923) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2930) · [sparse_grid_hw.c:2928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2928)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_36c3d264245cd136"></a>
## `lmx_sparse_kpu_order`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `int` | [in] the level of the rule. 1 <= L <= 25 |

**LMX result type:** `int`.

```c
int lmx_sparse_kpu_order ( int l )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_kpu_order`](../math.lm2#L4027):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:3233 (kpu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3233)

Source: [lmx_sparse_grid_hw.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L39) · [sparse_grid_hw.c:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3255) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_131b799265049547"></a>
## `lmx_sparse_num_seq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the integer whose compositions are desired. |
| `k` | `int` | [in] the number of parts in the composition. |

**LMX result type:** `int`.

```c
int lmx_sparse_num_seq ( int n , int k )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_num_seq`](../math.lm2#L4054):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_num_seq(input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:3310 (num_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3310)

Source: [lmx_sparse_grid_hw.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L40) · [sparse_grid_hw.c:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3370) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3368)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_8ef60fba332a9c76"></a>
## `lmx_sparse_nwspgr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `void_to_int_n_and_double_x_array_and_double_w_array` | [in] the name of a function which is given the order N and returns the points X and weights W of the corresponding 1D quadrature rule. |
| `rule_order` | `lmx_sparse_nwspgr_rule_order_callback` | [in] the name of a function which is given the level L and returns the order N of the corresponding 1D rule. |
| `dim` | `int` | [in] the spatial dimension. |
| `k` | `int` | [in] the level of the sparse rule. |
| `r_size` | `int` | [in] the "size" of the sparse rule. |
| `s_size` | `@int` | [out] the size of the sparse rule, after duplicate points have been merged. |
| `nodes` | `double_array_parameter` | [out] the nodes of the sparse rule. |
| `weights` | `double_array_parameter` | [out] the weights of the sparse rule. |

```c
void lmx_sparse_nwspgr ( void rule ( int n , double x [ ] , double w [ ] ) , int rule_order ( int l ) , int dim , int k , int r_size , int * s_size , double nodes [ ] , double weights [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_nwspgr`](../math.lm2#L4644):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(input_rule input_rule_order input_dim input_k input_r_size input_s_size input_nodes input_weights)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:3386 (nwspgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3386)

Source: [lmx_sparse_grid_hw.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L41) · [sparse_grid_hw.c:3425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3425) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3427) · [sparse_grid_hw.c:3436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3436) · [sparse_grid_hw.c:3429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3429) · [sparse_grid_hw.c:3418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3418) · [sparse_grid_hw.c:3422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3422) · [sparse_grid_hw.c:3433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3433) · [sparse_grid_hw.c:3438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3438)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_40334215c1498655"></a>
## `lmx_sparse_nwspgr_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule_order` | `lmx_sparse_nwspgr_size_rule_order_callback` | [in] the name of a function which is given the level L and returns the order N of the corresponding rule. |
| `dim` | `int` | [in] the dimension of the integration problem. |
| `k` | `int` | [in] the level. When using the built in 1D rules, the resulting sparse grid will be exact for polynomials up to total order 2*K-1. When using the built-in quadrature rules, the maximum value of K that is available is 25. |

**LMX result type:** `int`.

```c
int lmx_sparse_nwspgr_size ( int rule_order ( int l ) , int dim , int k )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_nwspgr_size`](../math.lm2#L4619):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(input_rule_order input_dim input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:3705 (nwspgr_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3705)

Source: [lmx_sparse_grid_hw.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L44) · [sparse_grid_hw.c:3743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3743) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3745) · [sparse_grid_hw.c:3740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3740)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4d71ee1acfcfe636"></a>
## `lmx_sparse_quad_rule_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `x` | `double_array_parameter` | [in] the abscissas. |
| `w` | `double_array_parameter` | [in] the weights. |
| `title` | `@char` | [in] a title for the rule. |

```c
void lmx_sparse_quad_rule_print ( int m , int n , double x [ ] , double w [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_quad_rule_print`](../math.lm2#L4426):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(input_m input_n input_x input_w input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:3823 (quad_rule_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3823)

Source: [lmx_sparse_grid_hw.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L45) · [sparse_grid_hw.c:3845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3845) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3847) · [sparse_grid_hw.c:3853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3853) · [sparse_grid_hw.c:3851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3851) · [sparse_grid_hw.c:3849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3849)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dfc10c309502fbe4"></a>
## `lmx_sparse_r8_uniform_01`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `@int` | Nonzero integer state of the uniform pseudorandom generator, updated on each draw. † |

**LMX result type:** `double`.

```c
double lmx_sparse_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Call shape [`lmx_sparse_r8_uniform_01`](../math.lm2#L4654):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:3884 (r8_uniform_01)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3884)

Source: [lmx_sparse_grid_hw.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L46)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dded2b400a27c4fb"></a>
## `lmx_sparse_r8cvv_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows in the array. |
| `nr` | `int_array_parameter` | [in] the row sizes. |

**LMX result type:** `@int`.

```c
int * lmx_sparse_r8cvv_offset ( int m , int nr [ ] )
```

**Native result:** `int *`.

**Call shape [`lmx_sparse_r8cvv_offset`](../math.lm2#L4286):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(input_m input_nr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:3977 (r8cvv_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3977)

Source: [lmx_sparse_grid_hw.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L47) · [sparse_grid_hw.c:4003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4003) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4005)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b7e47b9e7be4a1b6"></a>
## `lmx_sparse_r8cvv_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mn` | `int` | [in] the size of the cell array. |
| `a` | `double_array_parameter` | [in] the cell array. |
| `m` | `int` | [in] the number of rows in the array. |
| `roff` | `int_array_parameter` | [in] the row offsets. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8cvv_print ( int mn , double a [ ] , int m , int roff [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8cvv_print`](../math.lm2#L4254):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(input_mn input_a input_m input_roff input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4027 (r8cvv_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4027)

Source: [lmx_sparse_grid_hw.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L48) · [sparse_grid_hw.c:4055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4055) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4057) · [sparse_grid_hw.c:4053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4053) · [sparse_grid_hw.c:4059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4059) · [sparse_grid_hw.c:4061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4061)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_8d6e703a8830ddf7"></a>
## `lmx_sparse_r8cvv_rget_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mn` | `int` | [in] the size of the cell array. |
| `a` | `double_array_parameter` | [in] the cell array. |
| `m` | `int` | [in] the number of rows in the array. |
| `roff` | `int_array_parameter` | [in] the row offsets. |
| `i` | `int` | [in] the row. 0 <= I < M. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_r8cvv_rget_new ( int mn , double a [ ] , int m , int roff [ ] , int i )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_r8cvv_rget_new`](../math.lm2#L4218):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(input_mn input_a input_m input_roff input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4103 (r8cvv_rget_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4103)

Source: [lmx_sparse_grid_hw.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L49) · [sparse_grid_hw.c:4131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4131) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4137) · [sparse_grid_hw.c:4133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4133) · [sparse_grid_hw.c:4129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4129) · [sparse_grid_hw.c:4135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4135)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_87e59a5c74bba415"></a>
## `lmx_sparse_r8cvv_rset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mn` | `int` | [in] the size of the cell array. |
| `a` | `double_array_parameter` | [in] the cell array. |
| `m` | `int` | [in] the number of rows in the array. |
| `roff` | `int_array_parameter` | [in] the row offsets. |
| `i` | `int` | [in] the row. 0 <= I < M. |
| `ai` | `double_array_parameter` | Source values copied into row i of the compressed ragged array. † |

```c
void lmx_sparse_r8cvv_rset ( int mn , double a [ ] , int m , int roff [ ] , int i , double ai [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8cvv_rset`](../math.lm2#L4237):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(input_mn input_a input_m input_roff input_i input_ai)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4164 (r8cvv_rset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4164)

Source: [lmx_sparse_grid_hw.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L50) · [sparse_grid_hw.c:4192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4192) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4198) · [sparse_grid_hw.c:4194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4194) · [sparse_grid_hw.c:4190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4190) · [sparse_grid_hw.c:4196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4196)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_d69cc6c96f475a19"></a>
## `lmx_sparse_r8mat_normal_01_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns in the array. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns in the array. (argument 2 of the source group `m, n`). |
| `seed` | `@int` | [in] the "seed" value, which should NOT be 0. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_r8mat_normal_01_new ( int m , int n , int * seed )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_r8mat_normal_01_new`](../math.lm2#L4557):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(input_m input_n input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4225 (r8mat_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4225)

Source: [lmx_sparse_grid_hw.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L51) · [sparse_grid_hw.c:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4265) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4267)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4a168f806e29c712"></a>
## `lmx_sparse_r8mat_transpose_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns. (argument 2 of the source group `m, n`). |
| `a` | `double_array_parameter` | [in] an M by N matrix to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8mat_transpose_print ( int m , int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8mat_transpose_print`](../math.lm2#L4501):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(input_m input_n input_a input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4284 (r8mat_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4284)

Source: [lmx_sparse_grid_hw.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L52) · [sparse_grid_hw.c:4313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4313) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4311) · [sparse_grid_hw.c:4315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4315)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_26cf9f010176a88f"></a>
## `lmx_sparse_r8mat_transpose_print_some`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns. (argument 2 of the source group `m, n`). |
| `a` | `double_array_parameter` | [in] an M by N matrix to be printed. |
| `ilo` | `int` | [in] the first row and column to print. (argument 1 of the source group `ilo, jlo`). |
| `jlo` | `int` | [in] the first row and column to print. (argument 2 of the source group `ilo, jlo`). |
| `ihi` | `int` | [in] the last row and column to print. (argument 1 of the source group `ihi, jhi`). |
| `jhi` | `int` | [in] the last row and column to print. (argument 2 of the source group `ihi, jhi`). |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8mat_transpose_print_some ( int m , int n , double a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8mat_transpose_print_some`](../math.lm2#L4486):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4324 (r8mat_transpose_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4324)

Source: [lmx_sparse_grid_hw.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L53) · [sparse_grid_hw.c:4354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4354) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4358) · [sparse_grid_hw.c:4356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4356) · [sparse_grid_hw.c:4352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4352) · [sparse_grid_hw.c:4360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4360)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_79507666fe5f37b4"></a>
## `lmx_sparse_r8mat_uniform_01_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns. (argument 2 of the source group `m, n`). |
| `seed` | `@int` | [in] the "seed" value. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_r8mat_uniform_01_new ( int m , int n , int * seed )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_r8mat_uniform_01_new`](../math.lm2#L4564):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(input_m input_n input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4422 (r8mat_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4422)

Source: [lmx_sparse_grid_hw.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L55) · [sparse_grid_hw.c:4475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4475) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4477)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2d856230c5e48b71"></a>
## `lmx_sparse_r8vec_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vectors. |
| `a1` | `double_array_parameter` | [in] the vector to be copied. |
| `a2` | `double_array_parameter` | [in] the copy of A1. |

```c
void lmx_sparse_r8vec_copy ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_copy`](../math.lm2#L4135):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(input_n input_a1 input_a2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4513 (r8vec_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4513)

Source: [lmx_sparse_grid_hw.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L56) · [sparse_grid_hw.c:4541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4541) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4543) · [sparse_grid_hw.c:4539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_70a197e5934a0973"></a>
## `lmx_sparse_r8vec_direct_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `factor_index` | `int` | [in] the index of the factor being processed. The first factor processed must be factor 0. |
| `factor_order` | `int` | [in] the order of the factor. |
| `factor_value` | `double_array_parameter` | [in] the factor values for factor FACTOR_INDEX. |
| `factor_num` | `int` | [in] the number of factors. |
| `point_num` | `int` | [in] the number of elements in the direct product. |
| `x` | `double_array_parameter` | [in] the elements of the direct product, which are built up gradually. |

```c
void lmx_sparse_r8vec_direct_product ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double x [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_direct_product`](../math.lm2#L4463):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4556 (r8vec_direct_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4556)

Source: [lmx_sparse_grid_hw.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L57) · [sparse_grid_hw.c:4653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4653) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4661) · [sparse_grid_hw.c:4656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4656) · [sparse_grid_hw.c:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4658) · [sparse_grid_hw.c:4663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4663) · [sparse_grid_hw.c:4665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4665)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c51bfc183c00966c"></a>
## `lmx_sparse_r8vec_direct_product2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `factor_index` | `int` | [in] the index of the factor being processed. The first factor processed must be factor 0. |
| `factor_order` | `int` | [in] the order of the factor. |
| `factor_value` | `double_array_parameter` | [in] the factor values for factor FACTOR_INDEX. |
| `factor_num` | `int` | [in] the number of factors. |
| `point_num` | `int` | [in] the number of elements in the direct product. |
| `w` | `double_array_parameter` | [in] the elements of the direct product, which are built up gradually. |

```c
void lmx_sparse_r8vec_direct_product2 ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_direct_product2`](../math.lm2#L4445):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4729 (r8vec_direct_product2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4729)

Source: [lmx_sparse_grid_hw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L59) · [sparse_grid_hw.c:4826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4826) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4834) · [sparse_grid_hw.c:4829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4829) · [sparse_grid_hw.c:4831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4831) · [sparse_grid_hw.c:4836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4836) · [sparse_grid_hw.c:4838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4838)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_9ac12f74d9bc8647"></a>
## `lmx_sparse_r8vec_dot_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vectors. |
| `a1` | `double_array_parameter` | [in] the two vectors to be considered. (argument 1 of the source group `a1, a2`). |
| `a2` | `double_array_parameter` | [in] the two vectors to be considered. (argument 2 of the source group `a1, a2`). |

**LMX result type:** `double`.

```c
double lmx_sparse_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_sparse_r8vec_dot_product`](../math.lm2#L4123):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(input_n input_a1 input_a2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4900 (r8vec_dot_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4900)

Source: [lmx_sparse_grid_hw.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L61) · [sparse_grid_hw.c:4924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4924) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4922)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_df9e8b5ad8dfe5d4"></a>
## `lmx_sparse_r8vec_normal_01_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of values desired. If N is negative, then the code will flush its internal memory; in particular, if there is a saved value to be used on the next call, it is instead discarded. This is useful if the user has reset the random number seed, for instance. |
| `seed` | `@int` | [in] a seed for the random number generator. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_r8vec_normal_01_new ( int n , int * seed )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_r8vec_normal_01_new`](../math.lm2#L4578):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(input_n input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:4943 (r8vec_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4943)

Source: [lmx_sparse_grid_hw.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L62) · [sparse_grid_hw.c:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4983) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4989)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_59e36911b4825f45"></a>
## `lmx_sparse_r8vec_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `double_array_parameter` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8vec_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_print`](../math.lm2#L4267):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(input_n input_a input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5141 (r8vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5141)

Source: [lmx_sparse_grid_hw.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L63) · [sparse_grid_hw.c:5169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5169) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5167) · [sparse_grid_hw.c:5171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5171)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1e1fc2a0f21cba3a"></a>
## `lmx_sparse_r8vec_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `double_array_parameter` | [in] the vector. |

**LMX result type:** `double`.

```c
double lmx_sparse_r8vec_sum ( int n , double a [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_sparse_r8vec_sum`](../math.lm2#L4109):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5188 (r8vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5188)

Source: [lmx_sparse_grid_hw.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L64) · [sparse_grid_hw.c:5216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5216) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5214)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c275a9d34f8ccf4a"></a>
## `lmx_sparse_r8vec_transpose_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `double_array_parameter` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8vec_transpose_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_transpose_print`](../math.lm2#L4274):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(input_n input_a input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5236 (r8vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5236)

Source: [lmx_sparse_grid_hw.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L65) · [sparse_grid_hw.c:5275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5275) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5273) · [sparse_grid_hw.c:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5277)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b451e74d53563739"></a>
## `lmx_sparse_r8vec_uniform_01_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `seed` | `@int` | [in] a seed for the random number generator. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_r8vec_uniform_01_new ( int n , int * seed )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_r8vec_uniform_01_new`](../math.lm2#L4584):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(input_n input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5308 (r8vec_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5308)

Source: [lmx_sparse_grid_hw.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L66) · [sparse_grid_hw.c:5369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5369) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5371)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b9402640310133f9"></a>
## `lmx_sparse_rule_adjust`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] the left and right endpoints of the original interval. (argument 1 of the source group `a, b`). |
| `b` | `double` | [in] the left and right endpoints of the original interval. (argument 2 of the source group `a, b`). |
| `c` | `double` | [in] the left and right endpoints of the new interval. (argument 1 of the source group `c, d`). |
| `d` | `double` | [in] the left and right endpoints of the new interval. (argument 2 of the source group `c, d`). |
| `n` | `int` | [in] the order of the rule. 1 <= N. |
| `x` | `double_array_parameter` | [in] the abscissas. |
| `w` | `double_array_parameter` | [in] the weights. |

```c
void lmx_sparse_rule_adjust ( double a , double b , double c , double d , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_rule_adjust`](../math.lm2#L4097):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(input_a input_b input_c input_d input_n input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5413 (rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5413)

Source: [lmx_sparse_grid_hw.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L67) · [sparse_grid_hw.c:5441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5441) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5444) · [sparse_grid_hw.c:5447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5447) · [sparse_grid_hw.c:5452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5452) · [sparse_grid_hw.c:5450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5450)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f9361a2476db9801"></a>
## `lmx_sparse_rule_sort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns. (argument 2 of the source group `m, n`). |
| `x` | `double_array_parameter` | [in] the points and weights. (argument 1 of the source group `x, w`). |
| `w` | `double_array_parameter` | [in] the points and weights. (argument 2 of the source group `x, w`). |

```c
void lmx_sparse_rule_sort ( int m , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_rule_sort`](../math.lm2#L4409):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(input_m input_n input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5482 (rule_sort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5482)

Source: [lmx_sparse_grid_hw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L69) · [sparse_grid_hw.c:5509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2e76b0db8c0f4d12"></a>
## `lmx_sparse_sort_heap_external`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the length of the input list. |
| `indx` | `@int` | Reverse-communication control: initialize to zero, then follow returned comparison or swap requests until zero signals completion. † |
| `i` | `@int` | [out] *J. On return with INDX positive, elements I and J of the user's list should be interchanged. On return with INDX negative, elements I and J are to be compared by the user. |
| `j` | `@int` | [out] and a positive value otherwise. If INDX is 0, the sorting is done. |
| `isgn` | `int` | Comparison result supplied after a negative indx request: negative if item i precedes item j, positive otherwise. † |

```c
void lmx_sparse_sort_heap_external ( int n , int * indx , int * i , int * j , int isgn )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_sort_heap_external`](../math.lm2#L4602):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(input_n input_indx input_i input_j input_isgn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5597 (sort_heap_external)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5597)

Source: [lmx_sparse_grid_hw.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L70) · [sparse_grid_hw.c:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5657) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5654) · [sparse_grid_hw.c:5637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5637)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_aef59598771a4dfc"></a>
## `lmx_sparse_symmetric_sparse_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nr` | `int` | [in] the dimension of the rule in the positive orthant. |
| `dim` | `int` | [in] the dimension. |
| `nodes` | `double_array_parameter` | [in] the nodes for the positive orthant. |
| `x0` | `double` | [in] the point of symmetry for the 1D rule, typically 0. |

**LMX result type:** `int`.

```c
int lmx_sparse_symmetric_sparse_size ( int nr , int dim , double nodes [ ] , double x0 )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_symmetric_sparse_size`](../math.lm2#L4394):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(input_nr input_dim input_nodes input_x0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5791 (symmetric_sparse_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5791)

Source: [lmx_sparse_grid_hw.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L71) · [sparse_grid_hw.c:5820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5820) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5825) · [sparse_grid_hw.c:5822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5822) · [sparse_grid_hw.c:5827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5827)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2e10068388e92b71"></a>
## `lmx_sparse_tensor_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |
| `order1d` | `int_array_parameter` | [in] the order of each 1D rule. |
| `n1d` | `int` | [in] the number of 1D items. |
| `x1d` | `double_array_parameter` | [in] the 1D nodes. |
| `w1d` | `double_array_parameter` | [in] the 1D weights. |
| `n` | `int` | [in] the number of N-dimensional items. |
| `xnd` | `double_array_parameter` | [out] the nodes. |
| `wnd` | `double_array_parameter` | [out] the weights. |

```c
void lmx_sparse_tensor_product ( int d , int order1d [ ] , int n1d , double x1d [ ] , double w1d [ ] , int n , double xnd [ ] , double wnd [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_tensor_product`](../math.lm2#L4337):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(input_d input_order1d input_n1d input_x1d input_w1d input_n input_xnd input_wnd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5862 (tensor_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5862)

Source: [lmx_sparse_grid_hw.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L72) · [sparse_grid_hw.c:5903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5903) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5913) · [sparse_grid_hw.c:5907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5907) · [sparse_grid_hw.c:5905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5905) · [sparse_grid_hw.c:5911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5911) · [sparse_grid_hw.c:5919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5919) · [sparse_grid_hw.c:5909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5909) · [sparse_grid_hw.c:5917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5917)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_05de92f1b3ab9f8d"></a>
## `lmx_sparse_tensor_product_cell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nc` | `int` | [in] the number of items in the cell arrays. |
| `xc` | `double_array_parameter` | [in] a cell array containing points for 1D rules. |
| `wc` | `double_array_parameter` | [in] a cell array containing weights for 1D rules. |
| `dim` | `int` | [in] the spatial dimension. |
| `nr` | `int_array_parameter` | [in] the length of each row of the cell array. |
| `roff` | `int_array_parameter` | [in] offsets for the cell arrays. |
| `np` | `int` | [in] the number of points in the product rule. |
| `xp` | `double_array_parameter` | [out] the nodes. |
| `wp` | `double_array_parameter` | [out] the weights. |

```c
void lmx_sparse_tensor_product_cell ( int nc , double xc [ ] , double wc [ ] , int dim , int nr [ ] , int roff [ ] , int np , double xp [ ] , double wp [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_tensor_product_cell`](../math.lm2#L4200):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(input_nc input_xc input_wc input_dim input_nr input_roff input_np input_xp input_wp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sparse_grid_hw.c:5950 (tensor_product_cell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5950)

Source: [lmx_sparse_grid_hw.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L74) · [sparse_grid_hw.c:5993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5993) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5985) · [sparse_grid_hw.c:6000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L6000) · [sparse_grid_hw.c:5995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5995) · [sparse_grid_hw.c:5998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5998) · [sparse_grid_hw.c:5990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5990) · [sparse_grid_hw.c:6006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L6006) · [sparse_grid_hw.c:5987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5987) · [sparse_grid_hw.c:6004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L6004)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)
