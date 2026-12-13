# base:sparse_grid_hw — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

<a id="example"></a>
## LMX example · `lmx_sparse_cce_order`

Use a level-three Clenshaw–Curtis rule for two-dimensional integration. First find the node count along one axis.

```lm2
GridPoints:
    return: int
    run:
        int:
            level := 3
            nodes := math\integrate\sparse_grid_hw\lmx_sparse_cce_order(level)
        return: nodes * nodes
```

There are 5 nodes per axis. Taking every pair produces a full grid of 25 points.

[`lmx_sparse_cce_order`](#method-capi_3f328afa80aba66f)

## Practical examples

- [An integral under a uniform distribution](#scenario-more_science_gaussian_quadrature)

## Function examples

[`lmx_sparse_ccl_order`](#worked-capi_0bb0caf1568caef1) · [`lmx_sparse_nwspgr_size`](#worked-capi_40334215c1498655)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_fa156a7169e8f8e5"></a>
## `lmx_sparse_cc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the rule. 1 <= N. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_sparse_cc ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_cc`](../math.lm2#L4001):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cc(input_n input_x input_w)
```

**C implementation:** [sparse_grid_hw.c:202 (cc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-202)

Source: [lmx_sparse_grid_hw.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-11) · [LMX adapter: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-238) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-245) · [sparse_grid_hw.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-243)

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

Expected result — `5`.

**Call shape [`lmx_sparse_cce_order`](../math.lm2#L3850):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(input_l)
```

**C implementation:** [sparse_grid_hw.c:10 (cce_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-10)

Source: [lmx_sparse_grid_hw.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-8) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-32) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_ccl_order`](../math.lm2#L3855):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(input_l)
```

<a id="worked-capi_0bb0caf1568caef1"></a>
**LMX example · `lmx_sparse_ccl_order`**

Compare the result of `lmx_sparse_ccl_order` with a reference value `expected` of the same type.

```lm2
int:
    observed := math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(l)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [sparse_grid_hw.c:63 (ccl_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-63)

Source: [lmx_sparse_grid_hw.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-9) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-85) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_ccs_order`](../math.lm2#L3860):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(input_l)
```

**C implementation:** [sparse_grid_hw.c:110 (ccs_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-110)

Source: [lmx_sparse_grid_hw.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-10) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-165) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_fn_integral`](../math.lm2#L3801):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(input_d)
```

**C implementation:** [sparse_grid_hw.c:321 (fn_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-321)

Source: [lmx_sparse_grid_hw.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-12) · [LMX adapter: math.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3796) · [sparse_grid_hw.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-343) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_243072d639cc1dc5"></a>
## `lmx_sparse_fn_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `x` | `@[]double` | [in] the points. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_fn_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_fn_value`](../math.lm2#L4219):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_value(input_d input_n input_x)
```

**C implementation:** [sparse_grid_hw.c:359 (fn_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-359)

Source: [lmx_sparse_grid_hw.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-13) · [LMX adapter: math.lm2:4211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4211) · [sparse_grid_hw.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-381) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-383) · [sparse_grid_hw.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-385)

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

**Call shape [`lmx_sparse_fu_integral`](../math.lm2#L3806):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(input_d)
```

**C implementation:** [sparse_grid_hw.c:407 (fu_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-407)

Source: [lmx_sparse_grid_hw.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-14) · [LMX adapter: math.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3796) · [sparse_grid_hw.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-434) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f034acd3ce33d027"></a>
## `lmx_sparse_fu_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `x` | `@[]double` | [in] the points. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_fu_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_fu_value`](../math.lm2#L4226):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_value(input_d input_n input_x)
```

**C implementation:** [sparse_grid_hw.c:449 (fu_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-449)

Source: [lmx_sparse_grid_hw.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-15) · [LMX adapter: math.lm2:4211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4211) · [sparse_grid_hw.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-471) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-473) · [sparse_grid_hw.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-475)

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

**Call shape [`lmx_sparse_get_seq`](../math.lm2#L3792):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_get_seq(input_d input_norm input_seq_num)
```

**C implementation:** [sparse_grid_hw.c:503 (get_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-503)

Source: [lmx_sparse_grid_hw.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-16) · [LMX adapter: math.lm2:3785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3785) · [sparse_grid_hw.c:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-547) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-550) · [sparse_grid_hw.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-553)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_054f664d7cc7334b"></a>
## `lmx_sparse_gqn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of points and weights. 1 <= N <= 25. |
| `x` | `@[]double` | [out] the nodes. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_sparse_gqn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_gqn`](../math.lm2#L4008):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn(input_n input_x input_w)
```

**C implementation:** [sparse_grid_hw.c:639 (gqn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-639)

Source: [lmx_sparse_grid_hw.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-17) · [LMX adapter: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-674) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-681) · [sparse_grid_hw.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-679)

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

**Call shape [`lmx_sparse_gqn2_order`](../math.lm2#L3865):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(input_l)
```

**C implementation:** [sparse_grid_hw.c:1163 (gqn2_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1163)

Source: [lmx_sparse_grid_hw.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-19) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1191) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_gqn_order`](../math.lm2#L3870):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(input_l)
```

**C implementation:** [sparse_grid_hw.c:1106 (gqn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1106)

Source: [lmx_sparse_grid_hw.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-18) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1128) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_71a0683b022c6735"></a>
## `lmx_sparse_gqu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of points and weights. 1 <= N <= 25. |
| `x` | `@[]double` | [out] the nodes. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_sparse_gqu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_gqu`](../math.lm2#L4015):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu(input_n input_x input_w)
```

**C implementation:** [sparse_grid_hw.c:1226 (gqu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1226)

Source: [lmx_sparse_grid_hw.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-20) · [LMX adapter: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1260) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1267) · [sparse_grid_hw.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1265)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

<a id="scenario-more_science_gaussian_quadrature"></a>
**An integral under a uniform distribution**

A three-point Gaussian rule on [0,1] supplies nodes and weights for integrating x⁴. Sum the function values multiplied by these weights.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

GaussianQuadrature:
    return: int
    run:
        [3]double: x w
        double:
            value := 0
            mass := 0
        math\integrate\lmx_sparse_gqu(3 @x[0] @w[0])
        int: i := 0
        while: i < 3
            value := value + w[i] * x[i] * x[i] * x[i] * x[i]
            mass := mass + w[i]
            i := i + 1
        Standard\assert(math\fabs(mass - 1.0) < 1e-14)
        Standard\assert(math\fabs(value - 0.2) < 1e-14)
        Standard\puts("integral x^4 on [0,1] = 0.2; weight sum = 1")
        return: 0
```

The weights sum to 1 and the integral is 1/5 with absolute error below 10⁻¹⁴. On this interval, the integral is also the function’s mean value.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.lm3&lang=en&ref=main#line-1)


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

**Call shape [`lmx_sparse_gqu_order`](../math.lm2#L3875):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(input_l)
```

**C implementation:** [sparse_grid_hw.c:1692 (gqu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1692)

Source: [lmx_sparse_grid_hw.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-21) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1714) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_i4_choose`](../math.lm2#L3905):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(input_n input_k)
```

**C implementation:** [sparse_grid_hw.c:1749 (i4_choose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1749)

Source: [lmx_sparse_grid_hw.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-22) · [LMX adapter: math.lm2:3899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3899) · [sparse_grid_hw.c:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1788) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_i4_factorial2`](../math.lm2#L3895):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(input_n)
```

**C implementation:** [sparse_grid_hw.c:1826 (i4_factorial2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1826)

Source: [lmx_sparse_grid_hw.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-23) · [LMX adapter: math.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3889) · [sparse_grid_hw.c:1853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1853) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_i4_max`](../math.lm2#L3825):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_max(input_i1 input_i2)
```

**C implementation:** [sparse_grid_hw.c:1883 (i4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1883)

Source: [lmx_sparse_grid_hw.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-24) · [LMX adapter: math.lm2:3819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3819) · [sparse_grid_hw.c:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1905) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_i4_min`](../math.lm2#L3831):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_min(input_i1 input_i2)
```

**C implementation:** [sparse_grid_hw.c:1926 (i4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1926)

Source: [lmx_sparse_grid_hw.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-25) · [LMX adapter: math.lm2:3819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3819) · [sparse_grid_hw.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1948) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_i4_mop`](../math.lm2#L3815):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(input_i)
```

**C implementation:** [sparse_grid_hw.c:1969 (i4_mop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1969)

Source: [lmx_sparse_grid_hw.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-26) · [LMX adapter: math.lm2:3810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3810) · [sparse_grid_hw.c:1995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-1995) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_i4_power`](../math.lm2#L3841):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_power(input_i input_j)
```

**C implementation:** [sparse_grid_hw.c:2017 (i4_power)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2017)

Source: [lmx_sparse_grid_hw.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-27) · [LMX adapter: math.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3835) · [sparse_grid_hw.c:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2039) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b748b42163c8afa5"></a>
## `lmx_sparse_i4mat_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows in A. |
| `n` | `int` | [in] the number of columns in A. |
| `a` | `@[]int` | [in] the M by N matrix. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4mat_print ( int m , int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4mat_print`](../math.lm2#L4372):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(input_m input_n input_a input_title)
```

**C implementation:** [sparse_grid_hw.c:2097 (i4mat_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2097)

Source: [lmx_sparse_grid_hw.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-28) · [LMX adapter: math.lm2:4363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4363) · [sparse_grid_hw.c:2127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2127) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2123) · [sparse_grid_hw.c:2125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2125) · [sparse_grid_hw.c:2129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2129)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b34539324294eec9"></a>
## `lmx_sparse_i4mat_print_some`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows of the matrix. M must be positive. |
| `n` | `int` | [in] the number of columns of the matrix. N must be positive. |
| `a` | `@[]int` | [in] the matrix. |
| `ilo` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 1 of the source group `ilo, jlo, ihi, jhi`). |
| `jlo` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 2 of the source group `ilo, jlo, ihi, jhi`). |
| `ihi` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 3 of the source group `ilo, jlo, ihi, jhi`). |
| `jhi` | `int` | [in] designate the first row and column, and the last row and column to be printed. (argument 4 of the source group `ilo, jlo, ihi, jhi`). |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4mat_print_some ( int m , int n , int a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4mat_print_some`](../math.lm2#L4358):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

**C implementation:** [sparse_grid_hw.c:2138 (i4mat_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2138)

Source: [lmx_sparse_grid_hw.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-29) · [LMX adapter: math.lm2:4340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4340) · [sparse_grid_hw.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2171) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2173) · [sparse_grid_hw.c:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2165) · [sparse_grid_hw.c:2168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2168) · [sparse_grid_hw.c:2176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2176)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1d0abb9cdf9922b3"></a>
## `lmx_sparse_i4vec_cum0_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]int` | [in] the vector to be summed. |

**LMX result type:** `@int`.

```c
int * lmx_sparse_i4vec_cum0_new ( int n , int a [ ] )
```

**Native result:** `int *`.

**Call shape [`lmx_sparse_i4vec_cum0_new`](../math.lm2#L4165):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(input_n input_a)
```

**C implementation:** [sparse_grid_hw.c:2245 (i4vec_cum0_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2245)

Source: [lmx_sparse_grid_hw.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-31) · [LMX adapter: math.lm2:4158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4158) · [sparse_grid_hw.c:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2286) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2284)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_23a5d0bfa4e94e7d"></a>
## `lmx_sparse_i4vec_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `@[]int` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4vec_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4vec_print`](../math.lm2#L4199):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(input_n input_a input_title)
```

**C implementation:** [sparse_grid_hw.c:2309 (i4vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2309)

Source: [lmx_sparse_grid_hw.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-32) · [LMX adapter: math.lm2:4191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4191) · [sparse_grid_hw.c:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2337) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2335) · [sparse_grid_hw.c:2339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2339)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c206b04bde242206"></a>
## `lmx_sparse_i4vec_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]int` | [in] the vector |

**LMX result type:** `int`.

```c
int lmx_sparse_i4vec_product ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4vec_product`](../math.lm2#L4148):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(input_n input_a)
```

**C implementation:** [sparse_grid_hw.c:2356 (i4vec_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2356)

Source: [lmx_sparse_grid_hw.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-33) · [LMX adapter: math.lm2:4141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4141) · [sparse_grid_hw.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2394) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2392)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dc74f509b3ff66a9"></a>
## `lmx_sparse_i4vec_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]int` | [in] the vector to be summed. |

**LMX result type:** `int`.

```c
int lmx_sparse_i4vec_sum ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_i4vec_sum`](../math.lm2#L4154):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(input_n input_a)
```

**C implementation:** [sparse_grid_hw.c:2414 (i4vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2414)

Source: [lmx_sparse_grid_hw.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-34) · [LMX adapter: math.lm2:4141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4141) · [sparse_grid_hw.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2452) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2450)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_39df382874b79cad"></a>
## `lmx_sparse_i4vec_transpose_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `@[]int` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_i4vec_transpose_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_i4vec_transpose_print`](../math.lm2#L4206):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(input_n input_a input_title)
```

**C implementation:** [sparse_grid_hw.c:2472 (i4vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2472)

Source: [lmx_sparse_grid_hw.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-35) · [LMX adapter: math.lm2:4191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4191) · [sparse_grid_hw.c:2509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2507) · [sparse_grid_hw.c:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_a1aab498d4e8cea6"></a>
## `lmx_sparse_kpn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the rule. |
| `x` | `@[]double` | [out] the nodes. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_sparse_kpn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_kpn`](../math.lm2#L4022):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn(input_n input_x input_w)
```

**C implementation:** [sparse_grid_hw.c:2546 (kpn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2546)

Source: [lmx_sparse_grid_hw.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-36) · [LMX adapter: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:2592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2592) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2598) · [sparse_grid_hw.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2596)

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

**Call shape [`lmx_sparse_kpn_order`](../math.lm2#L3880):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(input_l)
```

**C implementation:** [sparse_grid_hw.c:2786 (kpn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2786)

Source: [lmx_sparse_grid_hw.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-37) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2808) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_de3c2cb2f132d4a4"></a>
## `lmx_sparse_kpu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the rule. Only 1, 3, 7, 15, 31 and 63 are legal input values for N. |
| `x` | `@[]double` | [out] the nodes. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_sparse_kpu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_kpu`](../math.lm2#L4029):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu(input_n input_x input_w)
```

**C implementation:** [sparse_grid_hw.c:2874 (kpu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2874)

Source: [lmx_sparse_grid_hw.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-38) · [LMX adapter: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3994) · [sparse_grid_hw.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2923) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2930) · [sparse_grid_hw.c:2928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-2928)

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

**Call shape [`lmx_sparse_kpu_order`](../math.lm2#L3885):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(input_l)
```

**C implementation:** [sparse_grid_hw.c:3233 (kpu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3233)

Source: [lmx_sparse_grid_hw.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-39) · [LMX adapter: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3845) · [sparse_grid_hw.c:3255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3255) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Call shape [`lmx_sparse_num_seq`](../math.lm2#L3911):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_num_seq(input_n input_k)
```

**C implementation:** [sparse_grid_hw.c:3310 (num_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3310)

Source: [lmx_sparse_grid_hw.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-40) · [LMX adapter: math.lm2:3899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3899) · [sparse_grid_hw.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3370) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3368)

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
| `nodes` | `@[]double` | [out] the nodes of the sparse rule. |
| `weights` | `@[]double` | [out] the weights of the sparse rule. |

```c
void lmx_sparse_nwspgr ( void rule ( int n , double x [ ] , double w [ ] ) , int rule_order ( int l ) , int dim , int k , int r_size , int * s_size , double nodes [ ] , double weights [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_nwspgr`](../math.lm2#L4468):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(input_rule input_rule_order input_dim input_k input_r_size input_s_size input_nodes input_weights)
```

**C implementation:** [sparse_grid_hw.c:3386 (nwspgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3386)

Source: [lmx_sparse_grid_hw.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-41) · [LMX adapter: math.lm2:4451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4451) · [sparse_grid_hw.c:3425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3425) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3427) · [sparse_grid_hw.c:3436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3436) · [sparse_grid_hw.c:3429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3429) · [sparse_grid_hw.c:3418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3418) · [sparse_grid_hw.c:3422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3422) · [sparse_grid_hw.c:3433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3433) · [sparse_grid_hw.c:3438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3438)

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

**Call shape [`lmx_sparse_nwspgr_size`](../math.lm2#L4446):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(input_rule_order input_dim input_k)
```

<a id="worked-capi_40334215c1498655"></a>
**LMX example · `lmx_sparse_nwspgr_size`**

Compare the result of `lmx_sparse_nwspgr_size` with a threshold of 16, including the boundary.

```lm2
int:
    measured := math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(rule_order dim k)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [sparse_grid_hw.c:3705 (nwspgr_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3705)

Source: [lmx_sparse_grid_hw.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-44) · [LMX adapter: math.lm2:4435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4435) · [sparse_grid_hw.c:3743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3743) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3745) · [sparse_grid_hw.c:3740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3740)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4d71ee1acfcfe636"></a>
## `lmx_sparse_quad_rule_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `x` | `@[]double` | [in] the abscissas. |
| `w` | `@[]double` | [in] the weights. |
| `title` | `@char` | [in] a title for the rule. |

```c
void lmx_sparse_quad_rule_print ( int m , int n , double x [ ] , double w [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_quad_rule_print`](../math.lm2#L4269):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(input_m input_n input_x input_w input_title)
```

**C implementation:** [sparse_grid_hw.c:3823 (quad_rule_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3823)

Source: [lmx_sparse_grid_hw.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-45) · [LMX adapter: math.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4259) · [sparse_grid_hw.c:3845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3845) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3847) · [sparse_grid_hw.c:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3853) · [sparse_grid_hw.c:3851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3851) · [sparse_grid_hw.c:3849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3849)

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

**Call shape [`lmx_sparse_r8_uniform_01`](../math.lm2#L4478):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(input_seed)
```

**C implementation:** [sparse_grid_hw.c:3884 (r8_uniform_01)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3884)

Source: [lmx_sparse_grid_hw.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-46) · [LMX adapter: math.lm2:4473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4473)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dded2b400a27c4fb"></a>
## `lmx_sparse_r8cvv_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows in the array. |
| `nr` | `@[]int` | [in] the row sizes. |

**LMX result type:** `@int`.

```c
int * lmx_sparse_r8cvv_offset ( int m , int nr [ ] )
```

**Native result:** `int *`.

**Call shape [`lmx_sparse_r8cvv_offset`](../math.lm2#L4137):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(input_m input_nr)
```

**C implementation:** [sparse_grid_hw.c:3977 (r8cvv_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-3977)

Source: [lmx_sparse_grid_hw.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-47) · [LMX adapter: math.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4130) · [sparse_grid_hw.c:4003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4003) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4005)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b7e47b9e7be4a1b6"></a>
## `lmx_sparse_r8cvv_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mn` | `int` | [in] the size of the cell array. |
| `a` | `@[]double` | [in] the cell array. |
| `m` | `int` | [in] the number of rows in the array. |
| `roff` | `@[]int` | [in] the row offsets. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8cvv_print ( int mn , double a [ ] , int m , int roff [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8cvv_print`](../math.lm2#L4105):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(input_mn input_a input_m input_roff input_title)
```

**C implementation:** [sparse_grid_hw.c:4027 (r8cvv_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4027)

Source: [lmx_sparse_grid_hw.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-48) · [LMX adapter: math.lm2:4093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4093) · [sparse_grid_hw.c:4055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4055) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4057) · [sparse_grid_hw.c:4053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4053) · [sparse_grid_hw.c:4059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4059) · [sparse_grid_hw.c:4061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4061)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_8d6e703a8830ddf7"></a>
## `lmx_sparse_r8cvv_rget_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mn` | `int` | [in] the size of the cell array. |
| `a` | `@[]double` | [in] the cell array. |
| `m` | `int` | [in] the number of rows in the array. |
| `roff` | `@[]int` | [in] the row offsets. |
| `i` | `int` | [in] the row. 0 <= I < M. |

**LMX result type:** `@double`.

```c
double * lmx_sparse_r8cvv_rget_new ( int mn , double a [ ] , int m , int roff [ ] , int i )
```

**Native result:** `double *`.

**Call shape [`lmx_sparse_r8cvv_rget_new`](../math.lm2#L4069):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(input_mn input_a input_m input_roff input_i)
```

**C implementation:** [sparse_grid_hw.c:4103 (r8cvv_rget_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4103)

Source: [lmx_sparse_grid_hw.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-49) · [LMX adapter: math.lm2:4056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4056) · [sparse_grid_hw.c:4131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4131) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4137) · [sparse_grid_hw.c:4133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4133) · [sparse_grid_hw.c:4129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4129) · [sparse_grid_hw.c:4135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4135)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_87e59a5c74bba415"></a>
## `lmx_sparse_r8cvv_rset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mn` | `int` | [in] the size of the cell array. |
| `a` | `@[]double` | [in] the cell array. |
| `m` | `int` | [in] the number of rows in the array. |
| `roff` | `@[]int` | [in] the row offsets. |
| `i` | `int` | [in] the row. 0 <= I < M. |
| `ai` | `@[]double` | Source values copied into row i of the compressed ragged array. † |

```c
void lmx_sparse_r8cvv_rset ( int mn , double a [ ] , int m , int roff [ ] , int i , double ai [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8cvv_rset`](../math.lm2#L4088):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(input_mn input_a input_m input_roff input_i input_ai)
```

**C implementation:** [sparse_grid_hw.c:4164 (r8cvv_rset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4164)

Source: [lmx_sparse_grid_hw.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-50) · [LMX adapter: math.lm2:4074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4074) · [sparse_grid_hw.c:4192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4192) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4198) · [sparse_grid_hw.c:4194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4194) · [sparse_grid_hw.c:4190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4190) · [sparse_grid_hw.c:4196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4196)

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

**Call shape [`lmx_sparse_r8mat_normal_01_new`](../math.lm2#L4385):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(input_m input_n input_seed)
```

**C implementation:** [sparse_grid_hw.c:4225 (r8mat_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4225)

Source: [lmx_sparse_grid_hw.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-51) · [LMX adapter: math.lm2:4377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4377) · [sparse_grid_hw.c:4265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4265) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4267)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4a168f806e29c712"></a>
## `lmx_sparse_r8mat_transpose_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns. (argument 2 of the source group `m, n`). |
| `a` | `@[]double` | [in] an M by N matrix to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8mat_transpose_print ( int m , int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8mat_transpose_print`](../math.lm2#L4335):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(input_m input_n input_a input_title)
```

**C implementation:** [sparse_grid_hw.c:4284 (r8mat_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4284)

Source: [lmx_sparse_grid_hw.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-52) · [LMX adapter: math.lm2:4326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4326) · [sparse_grid_hw.c:4313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4313) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4311) · [sparse_grid_hw.c:4315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4315)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_26cf9f010176a88f"></a>
## `lmx_sparse_r8mat_transpose_print_some`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns. (argument 2 of the source group `m, n`). |
| `a` | `@[]double` | [in] an M by N matrix to be printed. |
| `ilo` | `int` | [in] the first row and column to print. (argument 1 of the source group `ilo, jlo`). |
| `jlo` | `int` | [in] the first row and column to print. (argument 2 of the source group `ilo, jlo`). |
| `ihi` | `int` | [in] the last row and column to print. (argument 1 of the source group `ihi, jhi`). |
| `jhi` | `int` | [in] the last row and column to print. (argument 2 of the source group `ihi, jhi`). |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8mat_transpose_print_some ( int m , int n , double a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8mat_transpose_print_some`](../math.lm2#L4321):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

**C implementation:** [sparse_grid_hw.c:4324 (r8mat_transpose_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4324)

Source: [lmx_sparse_grid_hw.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-53) · [LMX adapter: math.lm2:4307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4307) · [sparse_grid_hw.c:4354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4354) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4358) · [sparse_grid_hw.c:4356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4356) · [sparse_grid_hw.c:4352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4352) · [sparse_grid_hw.c:4360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4360)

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

**Call shape [`lmx_sparse_r8mat_uniform_01_new`](../math.lm2#L4392):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(input_m input_n input_seed)
```

**C implementation:** [sparse_grid_hw.c:4422 (r8mat_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4422)

Source: [lmx_sparse_grid_hw.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-55) · [LMX adapter: math.lm2:4377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4377) · [sparse_grid_hw.c:4475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4475) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4477)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2d856230c5e48b71"></a>
## `lmx_sparse_r8vec_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vectors. |
| `a1` | `@[]double` | [in] the vector to be copied. |
| `a2` | `@[]double` | [in] the copy of A1. |

```c
void lmx_sparse_r8vec_copy ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_copy`](../math.lm2#L3990):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(input_n input_a1 input_a2)
```

**C implementation:** [sparse_grid_hw.c:4513 (r8vec_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4513)

Source: [lmx_sparse_grid_hw.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-56) · [LMX adapter: math.lm2:3983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3983) · [sparse_grid_hw.c:4541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4541) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4543) · [sparse_grid_hw.c:4539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_70a197e5934a0973"></a>
## `lmx_sparse_r8vec_direct_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `factor_index` | `int` | [in] the index of the factor being processed. The first factor processed must be factor 0. |
| `factor_order` | `int` | [in] the order of the factor. |
| `factor_value` | `@[]double` | [in] the factor values for factor FACTOR_INDEX. |
| `factor_num` | `int` | [in] the number of factors. |
| `point_num` | `int` | [in] the number of elements in the direct product. |
| `x` | `@[]double` | [in] the elements of the direct product, which are built up gradually. |

```c
void lmx_sparse_r8vec_direct_product ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double x [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_direct_product`](../math.lm2#L4302):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_x)
```

**C implementation:** [sparse_grid_hw.c:4556 (r8vec_direct_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4556)

Source: [lmx_sparse_grid_hw.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-57) · [LMX adapter: math.lm2:4290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4290) · [sparse_grid_hw.c:4653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4653) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4661) · [sparse_grid_hw.c:4656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4656) · [sparse_grid_hw.c:4658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4658) · [sparse_grid_hw.c:4663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4663) · [sparse_grid_hw.c:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4665)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c51bfc183c00966c"></a>
## `lmx_sparse_r8vec_direct_product2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `factor_index` | `int` | [in] the index of the factor being processed. The first factor processed must be factor 0. |
| `factor_order` | `int` | [in] the order of the factor. |
| `factor_value` | `@[]double` | [in] the factor values for factor FACTOR_INDEX. |
| `factor_num` | `int` | [in] the number of factors. |
| `point_num` | `int` | [in] the number of elements in the direct product. |
| `w` | `@[]double` | [in] the elements of the direct product, which are built up gradually. |

```c
void lmx_sparse_r8vec_direct_product2 ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_direct_product2`](../math.lm2#L4286):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_w)
```

**C implementation:** [sparse_grid_hw.c:4729 (r8vec_direct_product2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4729)

Source: [lmx_sparse_grid_hw.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-59) · [LMX adapter: math.lm2:4274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4274) · [sparse_grid_hw.c:4826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4826) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4834) · [sparse_grid_hw.c:4829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4829) · [sparse_grid_hw.c:4831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4831) · [sparse_grid_hw.c:4836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4836) · [sparse_grid_hw.c:4838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4838)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_9ac12f74d9bc8647"></a>
## `lmx_sparse_r8vec_dot_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vectors. |
| `a1` | `@[]double` | [in] the two vectors to be considered. (argument 1 of the source group `a1, a2`). |
| `a2` | `@[]double` | [in] the two vectors to be considered. (argument 2 of the source group `a1, a2`). |

**LMX result type:** `double`.

```c
double lmx_sparse_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_sparse_r8vec_dot_product`](../math.lm2#L3979):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(input_n input_a1 input_a2)
```

**C implementation:** [sparse_grid_hw.c:4900 (r8vec_dot_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4900)

Source: [lmx_sparse_grid_hw.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-61) · [LMX adapter: math.lm2:3971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3971) · [sparse_grid_hw.c:4924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4924) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4922)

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

**Call shape [`lmx_sparse_r8vec_normal_01_new`](../math.lm2#L4406):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(input_n input_seed)
```

**C implementation:** [sparse_grid_hw.c:4943 (r8vec_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4943)

Source: [lmx_sparse_grid_hw.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-62) · [LMX adapter: math.lm2:4397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4397) · [sparse_grid_hw.c:4983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4983) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-4989)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_59e36911b4825f45"></a>
## `lmx_sparse_r8vec_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `@[]double` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8vec_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_print`](../math.lm2#L4118):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(input_n input_a input_title)
```

**C implementation:** [sparse_grid_hw.c:5141 (r8vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5141)

Source: [lmx_sparse_grid_hw.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-63) · [LMX adapter: math.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4110) · [sparse_grid_hw.c:5169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5169) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5167) · [sparse_grid_hw.c:5171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5171)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1e1fc2a0f21cba3a"></a>
## `lmx_sparse_r8vec_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]double` | [in] the vector. |

**LMX result type:** `double`.

```c
double lmx_sparse_r8vec_sum ( int n , double a [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_sparse_r8vec_sum`](../math.lm2#L3966):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(input_n input_a)
```

**C implementation:** [sparse_grid_hw.c:5188 (r8vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5188)

Source: [lmx_sparse_grid_hw.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-64) · [LMX adapter: math.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3959) · [sparse_grid_hw.c:5216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5216) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5214)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c275a9d34f8ccf4a"></a>
## `lmx_sparse_r8vec_transpose_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `@[]double` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_sparse_r8vec_transpose_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_r8vec_transpose_print`](../math.lm2#L4125):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(input_n input_a input_title)
```

**C implementation:** [sparse_grid_hw.c:5236 (r8vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5236)

Source: [lmx_sparse_grid_hw.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-65) · [LMX adapter: math.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4110) · [sparse_grid_hw.c:5275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5275) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5273) · [sparse_grid_hw.c:5277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5277)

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

**Call shape [`lmx_sparse_r8vec_uniform_01_new`](../math.lm2#L4412):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(input_n input_seed)
```

**C implementation:** [sparse_grid_hw.c:5308 (r8vec_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5308)

Source: [lmx_sparse_grid_hw.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-66) · [LMX adapter: math.lm2:4397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4397) · [sparse_grid_hw.c:5369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5369) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5371)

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
| `x` | `@[]double` | [in] the abscissas. |
| `w` | `@[]double` | [in] the weights. |

```c
void lmx_sparse_rule_adjust ( double a , double b , double c , double d , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_rule_adjust`](../math.lm2#L3954):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(input_a input_b input_c input_d input_n input_x input_w)
```

**C implementation:** [sparse_grid_hw.c:5413 (rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5413)

Source: [lmx_sparse_grid_hw.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-67) · [LMX adapter: math.lm2:3940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-3940) · [sparse_grid_hw.c:5441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5441) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5444) · [sparse_grid_hw.c:5447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5447) · [sparse_grid_hw.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5452) · [sparse_grid_hw.c:5450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5450)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f9361a2476db9801"></a>
## `lmx_sparse_rule_sort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | [in] the number of rows and columns. (argument 1 of the source group `m, n`). |
| `n` | `int` | [in] the number of rows and columns. (argument 2 of the source group `m, n`). |
| `x` | `@[]double` | [in] the points and weights. (argument 1 of the source group `x, w`). |
| `w` | `@[]double` | [in] the points and weights. (argument 2 of the source group `x, w`). |

```c
void lmx_sparse_rule_sort ( int m , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_rule_sort`](../math.lm2#L4254):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(input_m input_n input_x input_w)
```

**C implementation:** [sparse_grid_hw.c:5482 (rule_sort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5482)

Source: [lmx_sparse_grid_hw.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-69) · [LMX adapter: math.lm2:4246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4246) · [sparse_grid_hw.c:5509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5511)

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

**Call shape [`lmx_sparse_sort_heap_external`](../math.lm2#L4430):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(input_n input_indx input_i input_j input_isgn)
```

**C implementation:** [sparse_grid_hw.c:5597 (sort_heap_external)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5597)

Source: [lmx_sparse_grid_hw.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-70) · [LMX adapter: math.lm2:4417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4417) · [sparse_grid_hw.c:5657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5657) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5654) · [sparse_grid_hw.c:5637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5637)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_aef59598771a4dfc"></a>
## `lmx_sparse_symmetric_sparse_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nr` | `int` | [in] the dimension of the rule in the positive orthant. |
| `dim` | `int` | [in] the dimension. |
| `nodes` | `@[]double` | [in] the nodes for the positive orthant. |
| `x0` | `double` | [in] the point of symmetry for the 1D rule, typically 0. |

**LMX result type:** `int`.

```c
int lmx_sparse_symmetric_sparse_size ( int nr , int dim , double nodes [ ] , double x0 )
```

**Native result:** `int`.

**Call shape [`lmx_sparse_symmetric_sparse_size`](../math.lm2#L4241):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(input_nr input_dim input_nodes input_x0)
```

**C implementation:** [sparse_grid_hw.c:5791 (symmetric_sparse_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5791)

Source: [lmx_sparse_grid_hw.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-71) · [LMX adapter: math.lm2:4231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4231) · [sparse_grid_hw.c:5820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5820) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5825) · [sparse_grid_hw.c:5822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5822) · [sparse_grid_hw.c:5827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5827)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2e10068388e92b71"></a>
## `lmx_sparse_tensor_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `d` | `int` | [in] the spatial dimension. |
| `order1d` | `@[]int` | [in] the order of each 1D rule. |
| `n1d` | `int` | [in] the number of 1D items. |
| `x1d` | `@[]double` | [in] the 1D nodes. |
| `w1d` | `@[]double` | [in] the 1D weights. |
| `n` | `int` | [in] the number of N-dimensional items. |
| `xnd` | `@[]double` | [out] the nodes. |
| `wnd` | `@[]double` | [out] the weights. |

```c
void lmx_sparse_tensor_product ( int d , int order1d [ ] , int n1d , double x1d [ ] , double w1d [ ] , int n , double xnd [ ] , double wnd [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_tensor_product`](../math.lm2#L4186):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(input_d input_order1d input_n1d input_x1d input_w1d input_n input_xnd input_wnd)
```

**C implementation:** [sparse_grid_hw.c:5862 (tensor_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5862)

Source: [lmx_sparse_grid_hw.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-72) · [LMX adapter: math.lm2:4170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4170) · [sparse_grid_hw.c:5903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5903) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5913) · [sparse_grid_hw.c:5907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5907) · [sparse_grid_hw.c:5905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5905) · [sparse_grid_hw.c:5911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5911) · [sparse_grid_hw.c:5919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5919) · [sparse_grid_hw.c:5909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5909) · [sparse_grid_hw.c:5917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5917)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_05de92f1b3ab9f8d"></a>
## `lmx_sparse_tensor_product_cell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nc` | `int` | [in] the number of items in the cell arrays. |
| `xc` | `@[]double` | [in] a cell array containing points for 1D rules. |
| `wc` | `@[]double` | [in] a cell array containing weights for 1D rules. |
| `dim` | `int` | [in] the spatial dimension. |
| `nr` | `@[]int` | [in] the length of each row of the cell array. |
| `roff` | `@[]int` | [in] offsets for the cell arrays. |
| `np` | `int` | [in] the number of points in the product rule. |
| `xp` | `@[]double` | [out] the nodes. |
| `wp` | `@[]double` | [out] the weights. |

```c
void lmx_sparse_tensor_product_cell ( int nc , double xc [ ] , double wc [ ] , int dim , int nr [ ] , int roff [ ] , int np , double xp [ ] , double wp [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sparse_tensor_product_cell`](../math.lm2#L4051):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(input_nc input_xc input_wc input_dim input_nr input_roff input_np input_xp input_wp)
```

**C implementation:** [sparse_grid_hw.c:5950 (tensor_product_cell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5950)

Source: [lmx_sparse_grid_hw.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=en#line-74) · [LMX adapter: math.lm2:4034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4034) · [sparse_grid_hw.c:5993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5993) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5985) · [sparse_grid_hw.c:6000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-6000) · [sparse_grid_hw.c:5995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5995) · [sparse_grid_hw.c:5998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5998) · [sparse_grid_hw.c:5990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5990) · [sparse_grid_hw.c:6006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-6006) · [sparse_grid_hw.c:5987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-5987) · [sparse_grid_hw.c:6004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=en#line-6004)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sparse grid](https://en.wikipedia.org/wiki/Sparse_grid) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)
