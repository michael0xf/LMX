# base:stroud_rule — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

<a id="example"></a>
## LMX example · `lmx_stroud_ball_unit_volume_3d`

Stroud supplies the volume of a unit ball. Find the volume of a ball of radius 2.

```lm2
BallOfRadiusTwo:
    return: double
    run:
        double: unitVolume := math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
        return: unitVolume * 8.0
```

Volume scales with the cube of the radius. Multiplying about 4.189 by 8 gives roughly 33.51 cubic units.

[`lmx_stroud_ball_unit_volume_3d`](#method-capi_2b4c9c5c84be171a)

## Practical examples

- [Squared-distance integral over a square](#scenario-more_science_square_energy_integral)

## Function examples

[`lmx_stroud_ball_volume_3d`](#worked-capi_cf2e9df10c3e64ab) · [`lmx_stroud_circle_area_2d`](#worked-capi_a3dc068ea23ecc18) · [`lmx_stroud_gw_02_xiu_size`](#worked-capi_f4de8928e99cfac6) · [`lmx_stroud_hexagon_area_2d`](#worked-capi_c76c47c23ddadf36)

[`lmx_stroud_lens_half_h_area_2d`](#worked-capi_354fd849422721c6) · [`lmx_stroud_r8_psi`](#worked-capi_594e080715f4c13e) · [`lmx_stroud_square_unit_size`](#worked-capi_4cdb1c8af4b16393) · [`lmx_stroud_tetra_unit_size`](#worked-capi_17bdfe1fcdbaefee)

[`lmx_stroud_tvec_even`](#worked-capi_53c913ac511ebbec)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_dd7e63da60204428"></a>
## `lmx_stroud_ball_f1_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F at the N-vector X. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `@[]double` | [in] the center of the ball. |
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_f1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_f1_nd`](../math.lm2#L6291):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_f1_nd(input_func input_n input_center input_r)
```

**C implementation:** [stroud_rule.c:11 (ball_f1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11)

Source: [lmx_stroud.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-8) · [LMX adapter: math.lm2:6279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-55) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-50) · [stroud_rule.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-53) · [stroud_rule.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98a0cbc63989ff6b"></a>
## `lmx_stroud_ball_f3_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F at the N-vector X. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `@[]double` | [in] the center of the ball. |
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_f3_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_f3_nd`](../math.lm2#L6300):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_f3_nd(input_func input_n input_center input_r)
```

**C implementation:** [stroud_rule.c:171 (ball_f3_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-171)

Source: [lmx_stroud.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-10) · [LMX adapter: math.lm2:6279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-215) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-210) · [stroud_rule.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-213) · [stroud_rule.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-217)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d3dd27267a1c095"></a>
## `lmx_stroud_ball_monomial_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `p` | `@[]int` | [in] the exponents of X(1) through X(N) in the monomial. The exponents must be nonnegative. |
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_monomial_nd ( int n , int p [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_monomial_nd`](../math.lm2#L6980):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_monomial_nd(input_n input_p input_r)
```

**C implementation:** [stroud_rule.c:316 (ball_monomial_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-316)

Source: [lmx_stroud.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-12) · [LMX adapter: math.lm2:6971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6971) · [stroud_rule.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-349) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-351) · [stroud_rule.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-354)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fa293bef8e8da13c"></a>
## `lmx_stroud_ball_unit_07_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_ball_unit_07_3d_func_callback` | [in] the name of the user supplied function which evaluates F(X,Y,Z). |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_unit_07_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_unit_07_3d`](../math.lm2#L5246):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(input_func)
```

**C implementation:** [stroud_rule.c:378 (ball_unit_07_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-378)

Source: [lmx_stroud.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-13) · [LMX adapter: math.lm2:5240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5240) · [stroud_rule.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-416) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3b973aabd259539f"></a>
## `lmx_stroud_ball_unit_14_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_ball_unit_14_3d_func_callback` | [in] the name of the user supplied function which evaluates F(X,Y,Z). |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_unit_14_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_unit_14_3d`](../math.lm2#L5269):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(input_func)
```

**C implementation:** [stroud_rule.c:498 (ball_unit_14_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-498)

Source: [lmx_stroud.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-14) · [LMX adapter: math.lm2:5263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5263) · [stroud_rule.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-536) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9504484a69cb4842"></a>
## `lmx_stroud_ball_unit_15_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_ball_unit_15_3d_func_callback` | [in] the name of the user supplied function which evaluates F(X,Y,Z). |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_unit_15_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_unit_15_3d`](../math.lm2#L5292):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(input_func)
```

**C implementation:** [stroud_rule.c:638 (ball_unit_15_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-638)

Source: [lmx_stroud.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-15) · [LMX adapter: math.lm2:5286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5286) · [stroud_rule.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-676) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ecd70706460ff447"></a>
## `lmx_stroud_ball_unit_f1_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F at the N-vector X. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_unit_f1_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_unit_f1_nd`](../math.lm2#L6186):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:746 (ball_unit_f1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-746)

Source: [lmx_stroud.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-16) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-784) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-787)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a6fb7da4f2653517"></a>
## `lmx_stroud_ball_unit_f3_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F at the N-vector X. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_unit_f3_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_unit_f3_nd`](../math.lm2#L6193):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:896 (ball_unit_f3_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-896)

Source: [lmx_stroud.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-17) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-934) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-937)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2b4c9c5c84be171a"></a>
## `lmx_stroud_ball_unit_volume_3d`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double lmx_stroud_ball_unit_volume_3d ( void )
```

**Native result:** `double`.

**LMX example:**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

Expected result — `4.1887902047863905`.

**Call shape [`lmx_stroud_ball_unit_volume_3d`](../math.lm2#L7945):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

**C implementation:** [stroud_rule.c:1026 (ball_unit_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1026)

Source: [lmx_stroud.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-18) · [LMX adapter: math.lm2:7940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_50f15f82b50d24fb"></a>
## `lmx_stroud_ball_unit_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_unit_volume_nd`](../math.lm2#L5108):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(input_n)
```

**C implementation:** [stroud_rule.c:1064 (ball_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1064)

Source: [lmx_stroud.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-19) · [LMX adapter: math.lm2:5103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1101) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cf2e9df10c3e64ab"></a>
## `lmx_stroud_ball_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_volume_3d ( double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_volume_3d`](../math.lm2#L4619):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_volume_3d(input_r)
```

<a id="worked-capi_cf2e9df10c3e64ab"></a>
**LMX example · `lmx_stroud_ball_volume_3d`**

Measure how far the result of `lmx_stroud_ball_volume_3d` lies from `reference`.

```lm2
double:
    observed := math.integrate\stroud_rule\lmx_stroud_ball_volume_3d(r)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [stroud_rule.c:1136 (ball_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1136)

Source: [lmx_stroud.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-20) · [LMX adapter: math.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1162) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_72f369207abfc050"></a>
## `lmx_stroud_ball_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_volume_nd ( int n , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_volume_nd`](../math.lm2#L6446):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ball_volume_nd(input_n input_r)
```

**C implementation:** [stroud_rule.c:1178 (ball_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1178)

Source: [lmx_stroud.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-21) · [LMX adapter: math.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6439) · [stroud_rule.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1215) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1217)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d30265383ff5ca27"></a>
## `lmx_stroud_c1_geg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alpha` | `double` | [in] the exponent of (1-X^2). - 1.0 < ALPHA. |
| `expon` | `int` | [in] the exponent. 0 <= EXPON. |

**LMX result type:** `double`.

```c
double lmx_stroud_c1_geg_monomial_integral ( double alpha , int expon )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_c1_geg_monomial_integral`](../math.lm2#L6153):**

```lm2
math.integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(input_alpha input_expon)
```

**C implementation:** [stroud_rule.c:1232 (c1_geg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1232)

Source: [lmx_stroud.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-22) · [LMX adapter: math.lm2:6146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6146) · [stroud_rule.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1264) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1267)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1bdab8dbd676df1f"></a>
## `lmx_stroud_c1_jac_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alpha` | `double` | [in] the exponent of (1-X) in the weight factor. |
| `beta` | `double` | [in] the exponent of (1+X) in the weight factor. |
| `expon` | `int` | [in] the exponent. |

**LMX result type:** `double`.

```c
double lmx_stroud_c1_jac_monomial_integral ( double alpha , double beta , int expon )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_c1_jac_monomial_integral`](../math.lm2#L6141):**

```lm2
math.integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(input_alpha input_beta input_expon)
```

**C implementation:** [stroud_rule.c:1313 (c1_jac_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1313)

Source: [lmx_stroud.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-23) · [LMX adapter: math.lm2:6133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6133) · [stroud_rule.c:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1339) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1341) · [stroud_rule.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1343)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cf09a54c2f25b567"></a>
## `lmx_stroud_c1_leg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `expon` | `int` | [in] the exponent. 0 <= EXPON. |

**LMX result type:** `double`.

```c
double lmx_stroud_c1_leg_monomial_integral ( int expon )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_c1_leg_monomial_integral`](../math.lm2#L4914):**

```lm2
math.integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(input_expon)
```

**C implementation:** [stroud_rule.c:1395 (c1_leg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1395)

Source: [lmx_stroud.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-24) · [LMX adapter: math.lm2:4909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4909) · [stroud_rule.c:1425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1425) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2d12d70a31307ab8"></a>
## `lmx_stroud_circle_annulus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_annulus_func_callback` | [in] the name of the user supplied function of two variables which is to be integrated. |
| `center` | `@[]double` | [in] the center of the circle. |
| `radius1` | `double` | [in] the radii of the circles. (argument 1 of the source group `radius1, radius2`). |
| `radius2` | `double` | [in] the radii of the circles. (argument 2 of the source group `radius1, radius2`). |
| `nr` | `int` | [in] the order of the rule. This quantity specifies the number of distinct radii to use. The number of angles used will be 4*NR, for a total of 4*NR*NR points. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_annulus ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , int nr )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_annulus`](../math.lm2#L7405):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_annulus(input_func input_center input_radius1 input_radius2 input_nr)
```

**C implementation:** [stroud_rule.c:1455 (circle_annulus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1455)

Source: [lmx_stroud.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-25) · [LMX adapter: math.lm2:7391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7391) · [stroud_rule.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1492) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1489) · [stroud_rule.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1496) · [stroud_rule.c:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1494)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c2f66fb8690d7d00"></a>
## `lmx_stroud_circle_annulus_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radius1` | `double` | [in] the radii of the circles. (argument 1 of the source group `radius1, radius2`). |
| `radius2` | `double` | [in] the radii of the circles. (argument 2 of the source group `radius1, radius2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_annulus_area_2d ( double radius1 , double radius2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_annulus_area_2d`](../math.lm2#L4742):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(input_radius1 input_radius2)
```

**C implementation:** [stroud_rule.c:1575 (circle_annulus_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1575)

Source: [lmx_stroud.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-27) · [LMX adapter: math.lm2:4736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4736) · [stroud_rule.c:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1601) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f97c252d46251905"></a>
## `lmx_stroud_circle_annulus_sector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_annulus_sector_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `@[]double` | [in] the center of the circle. |
| `radius1` | `double` | [in] the radii of the circles. (argument 1 of the source group `radius1, radius2`). |
| `radius2` | `double` | [in] the radii of the circles. (argument 2 of the source group `radius1, radius2`). |
| `theta1` | `double` | [in] the angles defining the sector. The sector is measured from THETA1 to THETA2. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles defining the sector. The sector is measured from THETA1 to THETA2. (argument 2 of the source group `theta1, theta2`). |
| `nr` | `int` | [in] the order of the rule. This quantity specifies the number of distinct radii to use. The number of angles used will be 4*NR, for a total of 4*NR*NR points. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_annulus_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , double theta1 , double theta2 , int nr )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_annulus_sector`](../math.lm2#L7427):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_annulus_sector(input_func input_center input_radius1 input_radius2 input_theta1 input_theta2 input_nr)
```

**C implementation:** [stroud_rule.c:1617 (circle_annulus_sector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1617)

Source: [lmx_stroud.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-28) · [LMX adapter: math.lm2:7410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7410) · [stroud_rule.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1656) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1653) · [stroud_rule.c:1663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1663) · [stroud_rule.c:1658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1658) · [stroud_rule.c:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1660)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_38cf4392d684cba6"></a>
## `lmx_stroud_circle_annulus_sector_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radius1` | `double` | [in] the radii of the circles. (argument 1 of the source group `radius1, radius2`). |
| `radius2` | `double` | [in] the radii of the circles. (argument 2 of the source group `radius1, radius2`). |
| `theta1` | `double` | [in] the angles of the rays. Ordinarily, (THETA2-THETA1) is between 0 and 2*PI. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles of the rays. Ordinarily, (THETA2-THETA1) is between 0 and 2*PI. (argument 2 of the source group `theta1, theta2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_annulus_sector_area_2d ( double radius1 , double radius2 , double theta1 , double theta2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_annulus_sector_area_2d`](../math.lm2#L4756):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(input_radius1 input_radius2 input_theta1 input_theta2)
```

**C implementation:** [stroud_rule.c:1750 (circle_annulus_sector_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1750)

Source: [lmx_stroud.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-31) · [LMX adapter: math.lm2:4746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4746) · [stroud_rule.c:1778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1778) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1780)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a3dc068ea23ecc18"></a>
## `lmx_stroud_circle_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the circle. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_area_2d ( double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_area_2d`](../math.lm2#L4624):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_area_2d(input_r)
```

<a id="worked-capi_a3dc068ea23ecc18"></a>
**LMX example · `lmx_stroud_circle_area_2d`**

Find the area of a round table 1.2 metres across. The function takes a radius.

```lm2
double:
    diameter := 1.2
    area := math.integrate\stroud_rule\lmx_stroud_circle_area_2d(diameter / 2.0)
```

The tabletop covers about 1.131 square metres.

**C implementation:** [stroud_rule.c:1798 (circle_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1798)

Source: [lmx_stroud.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-33) · [LMX adapter: math.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:1824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1824) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_44d81b678a05c09b"></a>
## `lmx_stroud_circle_cap_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the circle. |
| `h` | `double` | [in] the "height" of the circle cap. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_cap_area_2d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_cap_area_2d`](../math.lm2#L4766):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(input_r input_h)
```

**C implementation:** [stroud_rule.c:1840 (circle_cap_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1840)

Source: [lmx_stroud.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-34) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:1873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1871)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_22716804c9d869b6"></a>
## `lmx_stroud_circle_cum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_cum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `@[]double` | [in] the coordinates of the center of the circle. |
| `radius` | `double` | [in] the radius of the circle. |
| `order` | `int` | [in] the number of points to use. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_cum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int order )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_cum`](../math.lm2#L7443):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_cum(input_func input_center input_radius input_order)
```

**C implementation:** [stroud_rule.c:1907 (circle_cum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1907)

Source: [lmx_stroud.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-35) · [LMX adapter: math.lm2:7432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7432) · [stroud_rule.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1950) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1947) · [stroud_rule.c:1955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1955) · [stroud_rule.c:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1953)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f2a82be6f69e6472"></a>
## `lmx_stroud_circle_rt_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. |
| `nr` | `int` | [in] the number of R abscissas. |
| `nt` | `int` | [in] the number of Theta abscissas. |
| `nc` | `int` | [in] the number of center abscissas (0 or 1 ). |
| `ra` | `@[]double` | [out] the R abscissas and weights. (argument 1 of the source group `ra, rw`). |
| `rw` | `@[]double` | [out] the R abscissas and weights. (argument 2 of the source group `ra, rw`). |
| `ta` | `@[]double` | [out] the THETA abscissas and weights. (argument 1 of the source group `ta, tw`). |
| `tw` | `@[]double` | [out] the THETA abscissas and weights. (argument 2 of the source group `ta, tw`). |
| `cw` | `@double` | Receives the quadrature weight of the circle center. † |

```c
void lmx_stroud_circle_rt_set ( int rule , int nr , int nt , int nc , double ra [ ] , double rw [ ] , double ta [ ] , double tw [ ] , double * cw )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_circle_rt_set`](../math.lm2#L7373):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_rt_set(input_rule input_nr input_nt input_nc input_ra input_rw input_ta input_tw input_cw)
```

**C implementation:** [stroud_rule.c:1990 (circle_rt_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1990)

Source: [lmx_stroud.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-37) · [LMX adapter: math.lm2:7359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7359) · [stroud_rule.c:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2066) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2062) · [stroud_rule.c:2064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2064) · [stroud_rule.c:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2070) · [stroud_rule.c:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2060) · [stroud_rule.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2072)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2f7d3d83a39965f4"></a>
## `lmx_stroud_circle_rt_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. |
| `nr` | `@int` | [out] the number of R abscissas. |
| `nt` | `@int` | [out] the number of Theta abscissas. |
| `nc` | `@int` | [out] the number of center abscissas (0 or 1). |

```c
void lmx_stroud_circle_rt_size ( int rule , int * nr , int * nt , int * nc )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_circle_rt_size`](../math.lm2#L7386):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_rt_size(input_rule input_nr input_nt input_nc)
```

**C implementation:** [stroud_rule.c:2265 (circle_rt_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2265)

Source: [lmx_stroud.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-39) · [LMX adapter: math.lm2:7378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7378) · [stroud_rule.c:2342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2342) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2338) · [stroud_rule.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2340) · [stroud_rule.c:2334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2334)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe4463ccaba2852f"></a>
## `lmx_stroud_circle_rt_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_rt_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `@[]double` | [in] the center of the circle. |
| `radius` | `double` | [in] the radius of the circle. |
| `nr` | `int` | [in] the number of R abscissas. |
| `ra` | `@[]double` | [in] the R abscissas and weights. (argument 1 of the source group `ra, rw`). |
| `rw` | `@[]double` | [in] the R abscissas and weights. (argument 2 of the source group `ra, rw`). |
| `nt` | `int` | [in] the number of Theta abscissas. |
| `ta` | `@[]double` | [in] the THETA abscissas and weights. (argument 1 of the source group `ta, tw`). |
| `tw` | `@[]double` | [in] the THETA abscissas and weights. (argument 2 of the source group `ta, tw`). |
| `zw` | `double` | [in] the weight to use for the center. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_rt_sum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int nr , double ra [ ] , double rw [ ] , int nt , double ta [ ] , double tw [ ] , double zw )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_rt_sum`](../math.lm2#L7469):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_rt_sum(input_func input_center input_radius input_nr input_ra input_rw input_nt input_ta input_tw input_zw)
```

**C implementation:** [stroud_rule.c:2411 (circle_rt_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2411)

Source: [lmx_stroud.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-40) · [LMX adapter: math.lm2:7448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7448) · [stroud_rule.c:2451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2451) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2448) · [stroud_rule.c:2455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2455) · [stroud_rule.c:2459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2459) · [stroud_rule.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2457) · [stroud_rule.c:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2453) · [stroud_rule.c:2461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2461) · [stroud_rule.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_23aced4951d3a3e5"></a>
## `lmx_stroud_circle_sector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_sector_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `@[]double` | [in] the center of the circle. |
| `radius` | `double` | [in] the radius of the circle. |
| `theta1` | `double` | [in] the angles defining the sector. The sector is measured from THETA1 to THETA2. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles defining the sector. The sector is measured from THETA1 to THETA2. (argument 2 of the source group `theta1, theta2`). |
| `nr` | `int` | [in] the number of radial values used in the approximation of the integral. NR must be at least 1. Higher values improve the accuracy of the integration, at the cost of more function evaluations. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius , double theta1 , double theta2 , int nr )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_sector`](../math.lm2#L7490):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_sector(input_func input_center input_radius input_theta1 input_theta2 input_nr)
```

**C implementation:** [stroud_rule.c:2507 (circle_sector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2507)

Source: [lmx_stroud.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-43) · [LMX adapter: math.lm2:7474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7474) · [stroud_rule.c:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2538) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2535) · [stroud_rule.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2545) · [stroud_rule.c:2540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2540) · [stroud_rule.c:2542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2542)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dc2bf4584b255c2b"></a>
## `lmx_stroud_circle_sector_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the circle. |
| `theta1` | `double` | [in] the angles of the rays that delimit the sector. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles of the rays that delimit the sector. (argument 2 of the source group `theta1, theta2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_sector_area_2d ( double r , double theta1 , double theta2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_sector_area_2d`](../math.lm2#L4714):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(input_r input_theta1 input_theta2)
```

**C implementation:** [stroud_rule.c:2632 (circle_sector_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2632)

Source: [lmx_stroud.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-45) · [LMX adapter: math.lm2:4705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4705) · [stroud_rule.c:2659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2659) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2661)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c5434ef19de85a68"></a>
## `lmx_stroud_circle_triangle_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the circle. |
| `theta1` | `double` | [in] the angles of the rays that delimit the arc. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles of the rays that delimit the arc. (argument 2 of the source group `theta1, theta2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_triangle_area_2d ( double r , double theta1 , double theta2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_triangle_area_2d`](../math.lm2#L4723):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(input_r input_theta1 input_theta2)
```

**C implementation:** [stroud_rule.c:2677 (circle_triangle_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2677)

Source: [lmx_stroud.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-46) · [LMX adapter: math.lm2:4705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4705) · [stroud_rule.c:2708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2708) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2710)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_609bf4e9a98107e9"></a>
## `lmx_stroud_circle_xy_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. 1, 1 point 1-st degree; 2, 4 point 3-rd degree, Stroud S2:3-1; 3, 4 point 3-rd degree, Lether #1; 4, 4 point 3-rd degree, Stroud S2:3-2; 5, 5 point 3-rd degree; 6, 7 point 5-th degree; 7, 9 point 5-th degree; 8, 9 point 5-th degree, Lether #2; 9, 12 point 7-th degree; 10, 16 point 7-th degree, Lether #3; 11, 21 point 9-th degree, Stroud S2:9-3; 12, 25 point 9-th degree, Lether #4 (after correcting error); 13, 64 point 15-th degree Gauss product rule. |
| `order` | `int` | [in] the order of the desired rule. |
| `xtab` | `@[]double` | [out] the abscissas of the rule. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [out] the abscissas of the rule. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [out] the ORDER weights of the rule. |

```c
void lmx_stroud_circle_xy_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_circle_xy_set`](../math.lm2#L7191):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_xy_set(input_rule input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:2727 (circle_xy_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2727)

Source: [lmx_stroud.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-47) · [LMX adapter: math.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:2788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2788) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2773) · [stroud_rule.c:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2795) · [stroud_rule.c:2792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2792)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b2cf54c765dbd05c"></a>
## `lmx_stroud_circle_xy_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. 1, 1 point 1-st degree; 2, 4 point 3-rd degree, Stroud S2:3-1; 3, 4 point 3-rd degree, Lether #1; 4, 4 point 3-rd degree, Stroud S2:3-2; 5, 5 point 3-rd degree; 6, 7 point 5-th degree; 7, 9 point 5-th degree; 8, 9 point 5-th degree, Lether #2; 9, 12 point 7-th degree; 10, 16 point 7-th degree, Lether #3; 11, 21 point 9-th degree, Stroud S2:9-3; 12, 25 point 9-th degree, Lether #4 (after correcting error); 13, 64 point 15-th degree Gauss product rule. |

**LMX result type:** `int`.

```c
int lmx_stroud_circle_xy_size ( int rule )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_circle_xy_size`](../math.lm2#L5181):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_xy_size(input_rule)
```

**C implementation:** [stroud_rule.c:3341 (circle_xy_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3341)

Source: [lmx_stroud.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-49) · [LMX adapter: math.lm2:5172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1b6cf91ad3eba4fc"></a>
## `lmx_stroud_circle_xy_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_xy_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `@[]double` | [in] the coordinates of the center of the circle. |
| `r` | `double` | [in] the radius of the circle. |
| `order` | `int` | [in] the order of the rule. The rule is assumed to be defined on the unit circle. |
| `xtab` | `@[]double` | [in] the XY coordinates of the abscissas of the quadrature rule for the unit circle. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the XY coordinates of the abscissas of the quadrature rule for the unit circle. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_xy_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_xy_sum`](../math.lm2#L7512):**

```lm2
math.integrate\stroud_rule\lmx_stroud_circle_xy_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:3473 (circle_xy_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3473)

Source: [lmx_stroud.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-50) · [LMX adapter: math.lm2:7495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7495) · [stroud_rule.c:3503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3503) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3500) · [stroud_rule.c:3508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3508) · [stroud_rule.c:3506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3506) · [stroud_rule.c:3514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3514) · [stroud_rule.c:3511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e69f21b031d76d1d"></a>
## `lmx_stroud_cn_geg_00_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_geg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_00_1`](../math.lm2#L6838):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_00_1(input_n input_alpha input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:3543 (cn_geg_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3543)

Source: [lmx_stroud.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-52) · [LMX adapter: math.lm2:6827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:3579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3579) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3577) · [stroud_rule.c:3582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3582) · [stroud_rule.c:3588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3588) · [stroud_rule.c:3586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3586)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_14b5bd5cc7148e3e"></a>
## `lmx_stroud_cn_geg_00_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_geg_00_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_geg_00_1_size`](../math.lm2#L6399):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:3620 (cn_geg_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3620)

Source: [lmx_stroud.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-53) · [LMX adapter: math.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:3656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3656) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3654)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_792c48473feaf000"></a>
## `lmx_stroud_cn_geg_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_geg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_01_1`](../math.lm2#L6847):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_01_1(input_n input_alpha input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:3680 (cn_geg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3680)

Source: [lmx_stroud.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-54) · [LMX adapter: math.lm2:6827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:3716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3716) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3714) · [stroud_rule.c:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3719) · [stroud_rule.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3725) · [stroud_rule.c:3723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3723)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f26c435625cf9050"></a>
## `lmx_stroud_cn_geg_01_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_geg_01_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_geg_01_1_size`](../math.lm2#L6405):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:3767 (cn_geg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3767)

Source: [lmx_stroud.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-55) · [LMX adapter: math.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:3803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3803) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3801)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_71c7da98339021d0"></a>
## `lmx_stroud_cn_geg_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_geg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_02_xiu`](../math.lm2#L6856):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(input_n input_alpha input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:3827 (cn_geg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3827)

Source: [lmx_stroud.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-56) · [LMX adapter: math.lm2:6827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:3872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3872) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3870) · [stroud_rule.c:3875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3875) · [stroud_rule.c:3881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3881) · [stroud_rule.c:3879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3879)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6098b458c3e91061"></a>
## `lmx_stroud_cn_geg_02_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_geg_02_xiu_size ( int n , double alpha )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_geg_02_xiu_size`](../math.lm2#L6411):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:3948 (cn_geg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3948)

Source: [lmx_stroud.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-57) · [LMX adapter: math.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:3993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3993) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3991)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f96b3e082d5727d6"></a>
## `lmx_stroud_cn_geg_03_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_geg_03_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_03_xiu`](../math.lm2#L6865):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(input_n input_alpha input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:4017 (cn_geg_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4017)

Source: [lmx_stroud.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-58) · [LMX adapter: math.lm2:6827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:4062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4062) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4060) · [stroud_rule.c:4065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4065) · [stroud_rule.c:4071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4071) · [stroud_rule.c:4069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4069)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_61c8765f2641491f"></a>
## `lmx_stroud_cn_geg_03_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_geg_03_xiu_size ( int n , double alpha )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_geg_03_xiu_size`](../math.lm2#L6417):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:4127 (cn_geg_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4127)

Source: [lmx_stroud.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-59) · [LMX adapter: math.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:4172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4172) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4170)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ea9c2af2fcfcb492"></a>
## `lmx_stroud_cn_geg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of (1-X). -1.0 < ALPHA. |
| `expon` | `@[]int` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_cn_geg_monomial_integral ( int n , double alpha , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cn_geg_monomial_integral`](../math.lm2#L6809):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(input_n input_alpha input_expon)
```

**C implementation:** [stroud_rule.c:4196 (cn_geg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4196)

Source: [lmx_stroud.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-60) · [LMX adapter: math.lm2:6800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6800) · [stroud_rule.c:4231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4231) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4234) · [stroud_rule.c:4229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4229)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f3b9239df41014be"></a>
## `lmx_stroud_cn_jac_00_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 1 of the source group `alpha, beta`). |
| `beta` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 2 of the source group `alpha, beta`). |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_jac_00_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_jac_00_1`](../math.lm2#L6773):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_jac_00_1(input_n input_alpha input_beta input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:4264 (cn_jac_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4264)

Source: [lmx_stroud.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-61) · [LMX adapter: math.lm2:6760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6760) · [stroud_rule.c:4301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4301) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4299) · [stroud_rule.c:4304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4304) · [stroud_rule.c:4310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4310) · [stroud_rule.c:4308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4308)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_058f59116bd7ae10"></a>
## `lmx_stroud_cn_jac_00_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 1 of the source group `alpha, beta`). |
| `beta` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 2 of the source group `alpha, beta`). |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_jac_00_1_size ( int n , double alpha , double beta )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_jac_00_1_size`](../math.lm2#L6661):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(input_n input_alpha input_beta)
```

**C implementation:** [stroud_rule.c:4350 (cn_jac_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4350)

Source: [lmx_stroud.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-63) · [LMX adapter: math.lm2:6652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6652) · [stroud_rule.c:4386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4384)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a1e6f8e1b55e5e1c"></a>
## `lmx_stroud_cn_jac_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 1 of the source group `alpha, beta`). |
| `beta` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 2 of the source group `alpha, beta`). |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_jac_01_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_jac_01_1`](../math.lm2#L6784):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_jac_01_1(input_n input_alpha input_beta input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:4418 (cn_jac_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4418)

Source: [lmx_stroud.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-64) · [LMX adapter: math.lm2:6760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6760) · [stroud_rule.c:4455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4455) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4453) · [stroud_rule.c:4458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4458) · [stroud_rule.c:4464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4464) · [stroud_rule.c:4462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4462)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0440c5b309b2d4ef"></a>
## `lmx_stroud_cn_jac_01_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 1 of the source group `alpha, beta`). |
| `beta` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 2 of the source group `alpha, beta`). |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_jac_01_1_size ( int n , double alpha , double beta )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_jac_01_1_size`](../math.lm2#L6669):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(input_n input_alpha input_beta)
```

**C implementation:** [stroud_rule.c:4514 (cn_jac_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4514)

Source: [lmx_stroud.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-66) · [LMX adapter: math.lm2:6652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6652) · [stroud_rule.c:4550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4550) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4548)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e68e2b611bd16758"></a>
## `lmx_stroud_cn_jac_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 1 of the source group `alpha, beta`). |
| `beta` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 2 of the source group `alpha, beta`). |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_jac_02_xiu ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_jac_02_xiu`](../math.lm2#L6795):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(input_n input_alpha input_beta input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:4582 (cn_jac_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4582)

Source: [lmx_stroud.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-69) · [LMX adapter: math.lm2:6760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6760) · [stroud_rule.c:4628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4628) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4626) · [stroud_rule.c:4631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4631) · [stroud_rule.c:4637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4637) · [stroud_rule.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4635)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_89f2f4dee6a03815"></a>
## `lmx_stroud_cn_jac_02_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 1 of the source group `alpha, beta`). |
| `beta` | `double` | [in] the parameters. -1.0 < ALPHA, -1.0 < BETA. (argument 2 of the source group `alpha, beta`). |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_jac_02_xiu_size ( int n , double alpha , double beta )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_jac_02_xiu_size`](../math.lm2#L6677):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(input_n input_alpha input_beta)
```

**C implementation:** [stroud_rule.c:4713 (cn_jac_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4713)

Source: [lmx_stroud.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-71) · [LMX adapter: math.lm2:6652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6652) · [stroud_rule.c:4758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4758) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4756)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_49f70a3a7bfc106c"></a>
## `lmx_stroud_cn_jac_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of (1-X) in the weight factor. |
| `beta` | `double` | [in] the exponent of (1+X) in the weight factor. |
| `expon` | `@[]int` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_cn_jac_monomial_integral ( int n , double alpha , double beta , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cn_jac_monomial_integral`](../math.lm2#L6755):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(input_n input_alpha input_beta input_expon)
```

**C implementation:** [stroud_rule.c:4790 (cn_jac_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4790)

Source: [lmx_stroud.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-67) · [LMX adapter: math.lm2:6745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6745) · [stroud_rule.c:4820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4820) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4822) · [stroud_rule.c:4824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4824) · [stroud_rule.c:4818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4818)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b776effc8a3c2eeb"></a>
## `lmx_stroud_cn_leg_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_leg_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_01_1`](../math.lm2#L7011):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_01_1(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:4846 (cn_leg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4846)

Source: [lmx_stroud.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-72) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4878) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4880) · [stroud_rule.c:4886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4886) · [stroud_rule.c:4884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4884)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6bb91a01010280b8"></a>
## `lmx_stroud_cn_leg_01_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_leg_01_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_leg_01_1_size`](../math.lm2#L4963):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(input_n)
```

**C implementation:** [stroud_rule.c:4910 (cn_leg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4910)

Source: [lmx_stroud.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-73) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:4942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4942) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cbe61848e0d74b3f"></a>
## `lmx_stroud_cn_leg_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_leg_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_02_xiu`](../math.lm2#L7019):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:4957 (cn_leg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4957)

Source: [lmx_stroud.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-74) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:4998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4998) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5000) · [stroud_rule.c:5006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5006) · [stroud_rule.c:5004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5004)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d4362c8c29e61711"></a>
## `lmx_stroud_cn_leg_02_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_leg_02_xiu_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_leg_02_xiu_size`](../math.lm2#L4968):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(input_n)
```

**C implementation:** [stroud_rule.c:5066 (cn_leg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5066)

Source: [lmx_stroud.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-75) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5107) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d2b38adde2fa606"></a>
## `lmx_stroud_cn_leg_03_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_leg_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_03_1`](../math.lm2#L7027):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_03_1(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:5122 (cn_leg_03_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5122)

Source: [lmx_stroud.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-76) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:5167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5167) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5169) · [stroud_rule.c:5175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5175) · [stroud_rule.c:5173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5173)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="scenario-more_science_square_energy_integral"></a>
**Squared-distance integral over a square**

A four-point Stroud rule integrates polynomials through degree three on [−1,1]². Integrate x²+y², reading both coordinates of one node before moving to the next.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

SquareEnergyIntegral:
    return: int
    run:
        [8]double: nodes
        [4]double: weights
        double:
            integral := 0
            mass := 0
        Standard\assert(math.integrate\lmx_stroud_cn_leg_03_1_size(2) = 4)
        math.integrate\lmx_stroud_cn_leg_03_1(2 4 @nodes[0] @weights[0])
        int: i := 0
        while: i < 4
            double:
                x := nodes[2 * i]
                y := nodes[2 * i + 1]
            integral := integral + weights[i] * (x * x + y * y)
            mass := mass + weights[i]
            i := i + 1
        Standard\assert(math.fabs(mass - 4) < 1e-12)
        Standard\assert(math.fabs(integral - 8.0 / 3.0) < 1e-12)
        Standard\puts("square area = 4; integral (x^2+y^2) = 8/3")
        return: 0
```

The weights sum to area 4 and the integral is 8/3 within 10⁻¹². Checking the area guards against an incorrect weight normalization.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_energy_integral.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_energy_integral.lm3&lang=en&ref=main#line-1)


<a id="method-capi_9ab55009c97ace03"></a>
## `lmx_stroud_cn_leg_03_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_leg_03_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_leg_03_1_size`](../math.lm2#L4973):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(input_n)
```

**C implementation:** [stroud_rule.c:5227 (cn_leg_03_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5227)

Source: [lmx_stroud.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-77) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5269) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1cad0adb909f1205"></a>
## `lmx_stroud_cn_leg_03_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_leg_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_03_xiu`](../math.lm2#L7035):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:5284 (cn_leg_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5284)

Source: [lmx_stroud.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-78) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:5325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5325) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5327) · [stroud_rule.c:5333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5333) · [stroud_rule.c:5331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5331)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f91b7a26995db3a1"></a>
## `lmx_stroud_cn_leg_03_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_leg_03_xiu_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_leg_03_xiu_size`](../math.lm2#L4978):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(input_n)
```

**C implementation:** [stroud_rule.c:5383 (cn_leg_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5383)

Source: [lmx_stroud.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-79) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5424) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b9557d07e5b3d1a1"></a>
## `lmx_stroud_cn_leg_05_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. N must be 4, 5, or 6. |
| `option` | `int` | [in] is only used in case N = 4 or 5. In that case, OPTION should be 1 or 2 to select the two available variants of the rule. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_leg_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_05_1`](../math.lm2#L7309):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_05_1(input_n input_option input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:5439 (cn_leg_05_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5439)

Source: [lmx_stroud.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-80) · [LMX adapter: math.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:5481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5481) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5488) · [stroud_rule.c:5484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5484) · [stroud_rule.c:5494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5494) · [stroud_rule.c:5492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5492)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_773ea8b4868cba1b"></a>
## `lmx_stroud_cn_leg_05_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_leg_05_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_leg_05_1_size`](../math.lm2#L4983):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(input_n)
```

**C implementation:** [stroud_rule.c:5662 (cn_leg_05_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5662)

Source: [lmx_stroud.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-81) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5704) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9ef9a454ae21c815"></a>
## `lmx_stroud_cn_leg_05_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. N must be at least 2. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_cn_leg_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_05_2`](../math.lm2#L7043):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_05_2(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:5719 (cn_leg_05_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5719)

Source: [lmx_stroud.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-82) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:5761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5761) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5764) · [stroud_rule.c:5770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5770) · [stroud_rule.c:5768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5768)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4ba8b64fe66829fa"></a>
## `lmx_stroud_cn_leg_05_2_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_cn_leg_05_2_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_cn_leg_05_2_size`](../math.lm2#L4988):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(input_n)
```

**C implementation:** [stroud_rule.c:5875 (cn_leg_05_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5875)

Source: [lmx_stroud.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-83) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:5917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5917) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_47f8576b21f5750a"></a>
## `lmx_stroud_cn_leg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `expon` | `@[]int` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_cn_leg_monomial_integral ( int n , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cn_leg_monomial_integral`](../math.lm2#L6915):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(input_n input_expon)
```

**C implementation:** [stroud_rule.c:5932 (cn_leg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5932)

Source: [lmx_stroud.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-84) · [LMX adapter: math.lm2:6908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6908) · [stroud_rule.c:5964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5964) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5962)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fb8d50ab928dedf6"></a>
## `lmx_stroud_cone_unit_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_cone_unit_3d_func_callback` | [in] the name of the user supplied function which evaluates F(X,Y,Z). |

**LMX result type:** `double`.

```c
double lmx_stroud_cone_unit_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cone_unit_3d`](../math.lm2#L5387):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cone_unit_3d(input_func)
```

**C implementation:** [stroud_rule.c:5986 (cone_unit_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5986)

Source: [lmx_stroud.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-85) · [LMX adapter: math.lm2:5381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5381) · [stroud_rule.c:6030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6030) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_572cf84ee3cf5792"></a>
## `lmx_stroud_cone_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the base of the cone. |
| `h` | `double` | [in] the height of the cone. |

**LMX result type:** `double`.

```c
double lmx_stroud_cone_volume_3d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cone_volume_3d`](../math.lm2#L4772):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cone_volume_3d(input_r input_h)
```

**C implementation:** [stroud_rule.c:6143 (cone_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6143)

Source: [lmx_stroud.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-86) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:6167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6167) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6165)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_db7fddc183a5a1aa"></a>
## `lmx_stroud_cube_shell_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function. |
| `n` | `int` | [in] the dimension of the space. |
| `r1` | `double` | [in] the inner and outer radii of the cubical shell. The outer cube is of side 2*R2, the inner, missing cube of side 2*R1. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the inner and outer radii of the cubical shell. The outer cube is of side 2*R2, the inner, missing cube of side 2*R1. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_cube_shell_nd ( double func ( int n , double x [ ] ) , int n , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cube_shell_nd`](../math.lm2#L6352):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cube_shell_nd(input_func input_n input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:6183 (cube_shell_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6183)

Source: [lmx_stroud.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-87) · [LMX adapter: math.lm2:6340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6340) · [stroud_rule.c:6222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6222) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6225) · [stroud_rule.c:6227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6227)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3ad2d3904aa03331"></a>
## `lmx_stroud_cube_shell_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `r1` | `double` | [in] the inner and outer radii of the cubic shell. The outer cube is of side 2*R2, the inner, missing cube of side 2*R1. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the inner and outer radii of the cubic shell. The outer cube is of side 2*R2, the inner, missing cube of side 2*R1. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_cube_shell_volume_nd ( int n , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cube_shell_volume_nd`](../math.lm2#L6691):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(input_n input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:6297 (cube_shell_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6297)

Source: [lmx_stroud.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-89) · [LMX adapter: math.lm2:6681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6681) · [stroud_rule.c:6323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6323) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6325)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c8c34e0e241c1059"></a>
## `lmx_stroud_cube_unit_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_cube_unit_3d_func_callback` | [in] the name of the user supplied routine to evaluate F(X,Y,Z). |

**LMX result type:** `double`.

```c
double lmx_stroud_cube_unit_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cube_unit_3d`](../math.lm2#L5410):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cube_unit_3d(input_func)
```

**C implementation:** [stroud_rule.c:6344 (cube_unit_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6344)

Source: [lmx_stroud.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-90) · [LMX adapter: math.lm2:5404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5404) · [stroud_rule.c:6386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_908f661e789c0d11"></a>
## `lmx_stroud_cube_unit_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `qa` | `@[]double` | [out] two sets of estimates for the integral. The QB entries are obtained from the QA entries by Richardson extrapolation, and QB(K) is the best estimate for the integral. (argument 1 of the source group `qa, qb`). |
| `qb` | `@[]double` | [out] two sets of estimates for the integral. The QB entries are obtained from the QA entries by Richardson extrapolation, and QB(K) is the best estimate for the integral. (argument 2 of the source group `qa, qb`). |
| `n` | `int` | [in] the dimension of the cube. |
| `k` | `int` | [in] the highest order of integration, and the order of Richardson extrapolation. K can be no greater than 10. |

```c
void lmx_stroud_cube_unit_nd ( double func ( int n , double x [ ] ) , double qa [ ] , double qb [ ] , int n , int k )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cube_unit_nd`](../math.lm2#L6173):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cube_unit_nd(input_func input_qa input_qb input_n input_k)
```

**C implementation:** [stroud_rule.c:6423 (cube_unit_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6423)

Source: [lmx_stroud.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-91) · [LMX adapter: math.lm2:6158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6158) · [stroud_rule.c:6468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6468) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6473) · [stroud_rule.c:6471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6471) · [stroud_rule.c:6478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6478)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a050f42cffbcd016"></a>
## `lmx_stroud_cube_unit_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_cube_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cube_unit_volume_nd`](../math.lm2#L5113):**

```lm2
math.integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(input_n)
```

**C implementation:** [stroud_rule.c:6573 (cube_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6573)

Source: [lmx_stroud.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-93) · [LMX adapter: math.lm2:5103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:6599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6599) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b6d5faaaa754c9b1"></a>
## `lmx_stroud_ellipse_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the major and minor semi-axes. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the major and minor semi-axes. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_ellipse_area_2d ( double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ellipse_area_2d`](../math.lm2#L4654):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ellipse_area_2d(input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:6615 (ellipse_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6615)

Source: [lmx_stroud.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-94) · [LMX adapter: math.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:6641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6641) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1d7a5a3499cf6da3"></a>
## `lmx_stroud_ellipse_circumference_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the major and minor semi-axes. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the major and minor semi-axes. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_ellipse_circumference_2d ( double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ellipse_circumference_2d`](../math.lm2#L4660):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:6657 (ellipse_circumference_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6657)

Source: [lmx_stroud.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-95) · [LMX adapter: math.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:6707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6707) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98e3616312addd46"></a>
## `lmx_stroud_ellipse_eccentricity_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the major and minor semi-axes. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the major and minor semi-axes. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_ellipse_eccentricity_2d ( double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ellipse_eccentricity_2d`](../math.lm2#L4666):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:6754 (ellipse_eccentricity_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6754)

Source: [lmx_stroud.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-96) · [LMX adapter: math.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:6780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6780) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0f2da83b17aa628c"></a>
## `lmx_stroud_ellipsoid_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the semi-axes of the ellipsoid. (argument 1 of the source group `r1, r2, r3`). |
| `r2` | `double` | [in] the semi-axes of the ellipsoid. (argument 2 of the source group `r1, r2, r3`). |
| `r3` | `double` | [in] the semi-axes of the ellipsoid. (argument 3 of the source group `r1, r2, r3`). |

**LMX result type:** `double`.

```c
double lmx_stroud_ellipsoid_volume_3d ( double r1 , double r2 , double r3 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ellipsoid_volume_3d`](../math.lm2#L4701):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(input_r1 input_r2 input_r3)
```

**C implementation:** [stroud_rule.c:6807 (ellipsoid_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6807)

Source: [lmx_stroud.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-97) · [LMX adapter: math.lm2:4694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4694) · [stroud_rule.c:6840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6840) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_17888aa5a879320f"></a>
## `lmx_stroud_en_r2_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_01_1`](../math.lm2#L7051):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_01_1(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:6856 (en_r2_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6856)

Source: [lmx_stroud.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-99) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:6896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6896) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6898) · [stroud_rule.c:6904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6904) · [stroud_rule.c:6902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6902)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_69e6e1d6ee7836de"></a>
## `lmx_stroud_en_r2_01_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_01_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_01_1_size`](../math.lm2#L4993):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(input_n)
```

**C implementation:** [stroud_rule.c:6925 (en_r2_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6925)

Source: [lmx_stroud.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-98) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:6959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6959) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c567f3e65d243d98"></a>
## `lmx_stroud_en_r2_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_02_xiu`](../math.lm2#L7059):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:6974 (en_r2_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6974)

Source: [lmx_stroud.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-101) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7015) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7017) · [stroud_rule.c:7023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7023) · [stroud_rule.c:7021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7021)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_66643105b2f99693"></a>
## `lmx_stroud_en_r2_02_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_02_xiu_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_02_xiu_size`](../math.lm2#L4998):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(input_n)
```

**C implementation:** [stroud_rule.c:7081 (en_r2_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7081)

Source: [lmx_stroud.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-100) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7114) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98a32c2f5121d91a"></a>
## `lmx_stroud_en_r2_03_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_03_1`](../math.lm2#L7067):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_03_1(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:7129 (en_r2_03_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7129)

Source: [lmx_stroud.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-103) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7169) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7171) · [stroud_rule.c:7177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7177) · [stroud_rule.c:7175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7175)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c64c3f7c9569ad5d"></a>
## `lmx_stroud_en_r2_03_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_03_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_03_1_size`](../math.lm2#L5003):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(input_n)
```

**C implementation:** [stroud_rule.c:7212 (en_r2_03_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7212)

Source: [lmx_stroud.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-102) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7246) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_52647cba0eabab94"></a>
## `lmx_stroud_en_r2_03_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_03_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_03_2`](../math.lm2#L7075):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_03_2(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:7261 (en_r2_03_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7261)

Source: [lmx_stroud.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-105) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7301) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7303) · [stroud_rule.c:7309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7309) · [stroud_rule.c:7307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7307)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3624c52ef1c6345f"></a>
## `lmx_stroud_en_r2_03_2_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_03_2_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_03_2_size`](../math.lm2#L5008):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(input_n)
```

**C implementation:** [stroud_rule.c:7367 (en_r2_03_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7367)

Source: [lmx_stroud.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-104) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7401) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f6f5e2bc311479f6"></a>
## `lmx_stroud_en_r2_03_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_03_xiu`](../math.lm2#L7083):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:7416 (en_r2_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7416)

Source: [lmx_stroud.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-106) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7457) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7459) · [stroud_rule.c:7465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7465) · [stroud_rule.c:7463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_63f3037f3b547b7c"></a>
## `lmx_stroud_en_r2_03_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_03_xiu_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_03_xiu_size`](../math.lm2#L5013):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(input_n)
```

**C implementation:** [stroud_rule.c:7507 (en_r2_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7507)

Source: [lmx_stroud.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-107) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7548) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8ccec4fb63a43774"></a>
## `lmx_stroud_en_r2_05_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 2 <= N <= 7. |
| `option` | `int` | [in] selects option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_1`](../math.lm2#L7318):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_1(input_n input_option input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:7563 (en_r2_05_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7563)

Source: [lmx_stroud.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-109) · [LMX adapter: math.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:7614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7614) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7619) · [stroud_rule.c:7617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7617) · [stroud_rule.c:7625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7625) · [stroud_rule.c:7623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7623)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_638308d5b8f5843a"></a>
## `lmx_stroud_en_r2_05_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_05_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_05_1_size`](../math.lm2#L5018):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(input_n)
```

**C implementation:** [stroud_rule.c:7842 (en_r2_05_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7842)

Source: [lmx_stroud.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-108) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:7876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7876) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_148bc8672ed345c8"></a>
## `lmx_stroud_en_r2_05_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_2`](../math.lm2#L7091):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_2(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:7891 (en_r2_05_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7891)

Source: [lmx_stroud.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-111) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:7931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7931) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7933) · [stroud_rule.c:7939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7939) · [stroud_rule.c:7937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7937)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8c8d0718769b0286"></a>
## `lmx_stroud_en_r2_05_2_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_05_2_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_05_2_size`](../math.lm2#L5023):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(input_n)
```

**C implementation:** [stroud_rule.c:8012 (en_r2_05_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8012)

Source: [lmx_stroud.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-110) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8046) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_24535b1adbda406e"></a>
## `lmx_stroud_en_r2_05_3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_3 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_3`](../math.lm2#L7099):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_3(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:8061 (en_r2_05_3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8061)

Source: [lmx_stroud.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-113) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8103) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8106) · [stroud_rule.c:8112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8112) · [stroud_rule.c:8110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8110)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7af75b64601b26aa"></a>
## `lmx_stroud_en_r2_05_3_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_05_3_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_05_3_size`](../math.lm2#L5028):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(input_n)
```

**C implementation:** [stroud_rule.c:8194 (en_r2_05_3_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8194)

Source: [lmx_stroud.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-112) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8228) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8afeefe2beb54ab2"></a>
## `lmx_stroud_en_r2_05_4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_4 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_4`](../math.lm2#L7107):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_4(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:8243 (en_r2_05_4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8243)

Source: [lmx_stroud.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-115) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8283) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8285) · [stroud_rule.c:8291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8291) · [stroud_rule.c:8289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8289)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9c9b47f9bce50b38"></a>
## `lmx_stroud_en_r2_05_4_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_05_4_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_05_4_size`](../math.lm2#L5033):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(input_n)
```

**C implementation:** [stroud_rule.c:8364 (en_r2_05_4_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8364)

Source: [lmx_stroud.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-114) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8398) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6d92c734d6d36a58"></a>
## `lmx_stroud_en_r2_05_5`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_5 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_5`](../math.lm2#L7115):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_5(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:8413 (en_r2_05_5)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8413)

Source: [lmx_stroud.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-117) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8456) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8458) · [stroud_rule.c:8464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8464) · [stroud_rule.c:8462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8462)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_711539856ebe7055"></a>
## `lmx_stroud_en_r2_05_5_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_05_5_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_05_5_size`](../math.lm2#L5038):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(input_n)
```

**C implementation:** [stroud_rule.c:8561 (en_r2_05_5_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8561)

Source: [lmx_stroud.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-116) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8595) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4771dc46dacec44a"></a>
## `lmx_stroud_en_r2_05_6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 5 <= N. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_6 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_6`](../math.lm2#L7123):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_6(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:8610 (en_r2_05_6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8610)

Source: [lmx_stroud.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-119) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:8652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8652) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8655) · [stroud_rule.c:8661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8661) · [stroud_rule.c:8659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8659)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_5e6799fe509d509b"></a>
## `lmx_stroud_en_r2_05_6_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_05_6_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_05_6_size`](../math.lm2#L5043):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(input_n)
```

**C implementation:** [stroud_rule.c:8778 (en_r2_05_6_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8778)

Source: [lmx_stroud.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-118) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:8812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8812) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_906238075cd2e91c"></a>
## `lmx_stroud_en_r2_07_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. N = 3, 4, 6 or 7. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_07_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_07_1`](../math.lm2#L7327):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_07_1(input_n input_option input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:8827 (en_r2_07_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8827)

Source: [lmx_stroud.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-121) · [LMX adapter: math.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:8873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8878) · [stroud_rule.c:8876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8876) · [stroud_rule.c:8884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8884) · [stroud_rule.c:8882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8882)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f44cedbb0e53b6aa"></a>
## `lmx_stroud_en_r2_07_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_07_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_07_1_size`](../math.lm2#L5048):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(input_n)
```

**C implementation:** [stroud_rule.c:9044 (en_r2_07_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9044)

Source: [lmx_stroud.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-120) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:9078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9078) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cc261d05297fb562"></a>
## `lmx_stroud_en_r2_07_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_07_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_07_2`](../math.lm2#L7131):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_07_2(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:9093 (en_r2_07_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9093)

Source: [lmx_stroud.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-123) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:9144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9144) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9147) · [stroud_rule.c:9153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9153) · [stroud_rule.c:9151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9151)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8ce2d02c52774653"></a>
## `lmx_stroud_en_r2_07_2_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_07_2_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_07_2_size`](../math.lm2#L5053):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(input_n)
```

**C implementation:** [stroud_rule.c:9320 (en_r2_07_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9320)

Source: [lmx_stroud.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-122) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:9354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9354) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c3ed75496d716a88"></a>
## `lmx_stroud_en_r2_07_3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N <= 6. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_07_3 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_07_3`](../math.lm2#L7336):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_07_3(input_n input_option input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:9369 (en_r2_07_3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9369)

Source: [lmx_stroud.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-125) · [LMX adapter: math.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:9430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9430) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9435) · [stroud_rule.c:9433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9433) · [stroud_rule.c:9441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9441) · [stroud_rule.c:9439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9439)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4a28ab7452a942d8"></a>
## `lmx_stroud_en_r2_07_3_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_07_3_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_07_3_size`](../math.lm2#L5058):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(input_n)
```

**C implementation:** [stroud_rule.c:9700 (en_r2_07_3_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9700)

Source: [lmx_stroud.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-124) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:9734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9734) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_81b97906a7509ec2"></a>
## `lmx_stroud_en_r2_09_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N <= 6. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_09_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_09_1`](../math.lm2#L7345):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_09_1(input_n input_option input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:9749 (en_r2_09_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9749)

Source: [lmx_stroud.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-127) · [LMX adapter: math.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:9802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9802) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9807) · [stroud_rule.c:9805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9805) · [stroud_rule.c:9813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9813) · [stroud_rule.c:9811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9811)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7af94166149cd83d"></a>
## `lmx_stroud_en_r2_09_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_09_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_09_1_size`](../math.lm2#L5063):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(input_n)
```

**C implementation:** [stroud_rule.c:10290 (en_r2_09_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10290)

Source: [lmx_stroud.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-126) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:10324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10324) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c6701baf8424a524"></a>
## `lmx_stroud_en_r2_11_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N <= 5. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_en_r2_11_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_11_1`](../math.lm2#L7354):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_11_1(input_n input_option input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:10343 (en_r2_11_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10343)

Source: [lmx_stroud.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-129) · [LMX adapter: math.lm2:7299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7299) · [stroud_rule.c:10397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10397) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:10402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10402) · [stroud_rule.c:10400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10400) · [stroud_rule.c:10408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10408) · [stroud_rule.c:10406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10406)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_47247b31203b552f"></a>
## `lmx_stroud_en_r2_11_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_en_r2_11_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_en_r2_11_1_size`](../math.lm2#L5068):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(input_n)
```

**C implementation:** [stroud_rule.c:11547 (en_r2_11_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11547)

Source: [lmx_stroud.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-128) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:11582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11582) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a23250b88bb97457"></a>
## `lmx_stroud_en_r2_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `@[]int` | [in] the polynomial exponents. 0 <= ALPHA[*]. |

**LMX result type:** `double`.

```c
double lmx_stroud_en_r2_monomial_integral ( int n , int alpha [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_en_r2_monomial_integral`](../math.lm2#L6904):**

```lm2
math.integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:11602 (en_r2_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11602)

Source: [lmx_stroud.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-130) · [LMX adapter: math.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6897) · [stroud_rule.c:11647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11647) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11645)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_832770604fa2bd8d"></a>
## `lmx_stroud_ep1_glg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `expon` | `int` | [in] the exponent. 0 <= EXPON. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |

**LMX result type:** `double`.

```c
double lmx_stroud_ep1_glg_monomial_integral ( int expon , double alpha )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ep1_glg_monomial_integral`](../math.lm2#L6388):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(input_expon input_alpha)
```

**C implementation:** [stroud_rule.c:11689 (ep1_glg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11689)

Source: [lmx_stroud.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-131) · [LMX adapter: math.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6381) · [stroud_rule.c:11722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11722) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11719)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_46d810aa43eb3a4b"></a>
## `lmx_stroud_ep1_lag_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `expon` | `int` | [in] the exponent. 0 <= EXPON. |

**LMX result type:** `double`.

```c
double lmx_stroud_ep1_lag_monomial_integral ( int expon )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ep1_lag_monomial_integral`](../math.lm2#L4919):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(input_expon)
```

**C implementation:** [stroud_rule.c:11741 (ep1_lag_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11741)

Source: [lmx_stroud.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-132) · [LMX adapter: math.lm2:4909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4909) · [stroud_rule.c:11771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11771) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d687654142b67731"></a>
## `lmx_stroud_epn_glg_00_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_epn_glg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_glg_00_1`](../math.lm2#L6874):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_glg_00_1(input_n input_alpha input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:11787 (epn_glg_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11787)

Source: [lmx_stroud.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-133) · [LMX adapter: math.lm2:6827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:11822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11822) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11820) · [stroud_rule.c:11825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11825) · [stroud_rule.c:11831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11831) · [stroud_rule.c:11829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11829)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_04676ed7c50d81b5"></a>
## `lmx_stroud_epn_glg_00_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |

**LMX result type:** `int`.

```c
int lmx_stroud_epn_glg_00_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_epn_glg_00_1_size`](../math.lm2#L6423):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:11868 (epn_glg_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11868)

Source: [lmx_stroud.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-134) · [LMX adapter: math.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:11903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11903) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11901)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c2c387d25b1e8a37"></a>
## `lmx_stroud_epn_glg_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_epn_glg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_glg_01_1`](../math.lm2#L6883):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_glg_01_1(input_n input_alpha input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:11927 (epn_glg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11927)

Source: [lmx_stroud.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-135) · [LMX adapter: math.lm2:6827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:11962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11962) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11960) · [stroud_rule.c:11965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11965) · [stroud_rule.c:11971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11971) · [stroud_rule.c:11969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11969)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d491621c48e71016"></a>
## `lmx_stroud_epn_glg_01_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |

**LMX result type:** `int`.

```c
int lmx_stroud_epn_glg_01_1_size ( int n , double alpha )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_epn_glg_01_1_size`](../math.lm2#L6429):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:12013 (epn_glg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12013)

Source: [lmx_stroud.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-136) · [LMX adapter: math.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:12048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12048) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12046)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9ac5c1040a023ff1"></a>
## `lmx_stroud_epn_glg_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_epn_glg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_glg_02_xiu`](../math.lm2#L6892):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(input_n input_alpha input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:12072 (epn_glg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12072)

Source: [lmx_stroud.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-137) · [LMX adapter: math.lm2:6827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6827) · [stroud_rule.c:12116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12116) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12114) · [stroud_rule.c:12119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12119) · [stroud_rule.c:12125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12125) · [stroud_rule.c:12123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12123)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6179eacb9bf67af0"></a>
## `lmx_stroud_epn_glg_02_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |

**LMX result type:** `int`.

```c
int lmx_stroud_epn_glg_02_xiu_size ( int n , double alpha )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_epn_glg_02_xiu_size`](../math.lm2#L6435):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(input_n input_alpha)
```

**C implementation:** [stroud_rule.c:12193 (epn_glg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12193)

Source: [lmx_stroud.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-138) · [LMX adapter: math.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6392) · [stroud_rule.c:12237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12237) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12235)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4833be718d34293e"></a>
## `lmx_stroud_epn_glg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `expon` | `@[]int` | [in] the exponents. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |

**LMX result type:** `double`.

```c
double lmx_stroud_epn_glg_monomial_integral ( int n , int expon [ ] , double alpha )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_epn_glg_monomial_integral`](../math.lm2#L6967):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(input_n input_expon input_alpha)
```

**C implementation:** [stroud_rule.c:12261 (epn_glg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12261)

Source: [lmx_stroud.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-139) · [LMX adapter: math.lm2:6958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6958) · [stroud_rule.c:12297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12297) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12295) · [stroud_rule.c:12293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12293)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_50fda1e14f50a70f"></a>
## `lmx_stroud_epn_lag_00_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_epn_lag_00_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_lag_00_1`](../math.lm2#L7139):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_lag_00_1(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:12320 (epn_lag_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12320)

Source: [lmx_stroud.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-140) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:12353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12353) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12355) · [stroud_rule.c:12361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12361) · [stroud_rule.c:12359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12359)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0ae0895581218962"></a>
## `lmx_stroud_epn_lag_00_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_epn_lag_00_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_epn_lag_00_1_size`](../math.lm2#L5073):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(input_n)
```

**C implementation:** [stroud_rule.c:12390 (epn_lag_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12390)

Source: [lmx_stroud.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-141) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:12423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12423) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c09ff87ac4bdb54f"></a>
## `lmx_stroud_epn_lag_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_epn_lag_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_lag_01_1`](../math.lm2#L7147):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_lag_01_1(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:12438 (epn_lag_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12438)

Source: [lmx_stroud.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-142) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:12471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12471) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12473) · [stroud_rule.c:12479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12479) · [stroud_rule.c:12477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12477)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9e7c38d44f7e35a8"></a>
## `lmx_stroud_epn_lag_01_1_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_epn_lag_01_1_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_epn_lag_01_1_size`](../math.lm2#L5078):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(input_n)
```

**C implementation:** [stroud_rule.c:12513 (epn_lag_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12513)

Source: [lmx_stroud.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-143) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:12546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12546) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6fe157419b928b12"></a>
## `lmx_stroud_epn_lag_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_epn_lag_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_lag_02_xiu`](../math.lm2#L7155):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(input_n input_o input_x input_w)
```

**C implementation:** [stroud_rule.c:12561 (epn_lag_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12561)

Source: [lmx_stroud.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-144) · [LMX adapter: math.lm2:7003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7003) · [stroud_rule.c:12603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12603) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12605) · [stroud_rule.c:12611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12611) · [stroud_rule.c:12609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12609)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_78bc9c4a16e01b94"></a>
## `lmx_stroud_epn_lag_02_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_epn_lag_02_xiu_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_epn_lag_02_xiu_size`](../math.lm2#L5083):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(input_n)
```

**C implementation:** [stroud_rule.c:12670 (epn_lag_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12670)

Source: [lmx_stroud.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-145) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:12712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12712) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dd81d3b068254bfe"></a>
## `lmx_stroud_epn_lag_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `expon` | `@[]int` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_epn_lag_monomial_integral ( int n , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_epn_lag_monomial_integral`](../math.lm2#L6921):**

```lm2
math.integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(input_n input_expon)
```

**C implementation:** [stroud_rule.c:12727 (epn_lag_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12727)

Source: [lmx_stroud.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-146) · [LMX adapter: math.lm2:6908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6908) · [stroud_rule.c:12761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12761) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12759)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0e8382774b43c3a0"></a>
## `lmx_stroud_gw_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `gamma0` | `double` | [in] the ratio 1 / A0. |
| `delta0` | `double` | [in] the ratio B0 / A0. |
| `c1` | `double` | [in] the coefficient of P(0,X) in the definition of P(2,X). |
| `volume_1d` | `double` | [in] the 1D integral of V(X). |
| `x` | `@[]double` | [out] the abscissas. |
| `w` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_gw_02_xiu ( int n , int o , double gamma0 , double delta0 , double c1 , double volume_1d , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_gw_02_xiu`](../math.lm2#L7263):**

```lm2
math.integrate\stroud_rule\lmx_stroud_gw_02_xiu(input_n input_o input_gamma0 input_delta0 input_c1 input_volume_1d input_x input_w)
```

**C implementation:** [stroud_rule.c:12783 (gw_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12783)

Source: [lmx_stroud.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-147) · [LMX adapter: math.lm2:7250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7250) · [stroud_rule.c:12942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12942) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12940) · [stroud_rule.c:12938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12938) · [stroud_rule.c:12934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12934) · [stroud_rule.c:12936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12936) · [stroud_rule.c:12944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12944) · [stroud_rule.c:12950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12950) · [stroud_rule.c:12948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12948)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f4de8928e99cfac6"></a>
## `lmx_stroud_gw_02_xiu_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |

**LMX result type:** `int`.

```c
int lmx_stroud_gw_02_xiu_size ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_gw_02_xiu_size`](../math.lm2#L5088):**

```lm2
math.integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(input_n)
```

<a id="worked-capi_f4de8928e99cfac6"></a>
**LMX example · `lmx_stroud_gw_02_xiu_size`**

Compare the result of `lmx_stroud_gw_02_xiu_size` with a threshold of 16, including the boundary.

```lm2
int:
    measured := math.integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(n)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [stroud_rule.c:12999 (gw_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12999)

Source: [lmx_stroud.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-149) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:13032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13032) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c76c47c23ddadf36"></a>
## `lmx_stroud_hexagon_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the hexagon. |

**LMX result type:** `double`.

```c
double lmx_stroud_hexagon_area_2d ( double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_hexagon_area_2d`](../math.lm2#L4629):**

```lm2
math.integrate\stroud_rule\lmx_stroud_hexagon_area_2d(input_r)
```

<a id="worked-capi_c76c47c23ddadf36"></a>
**LMX example · `lmx_stroud_hexagon_area_2d`**

Measure how far the result of `lmx_stroud_hexagon_area_2d` lies from `reference`.

```lm2
double:
    observed := math.integrate\stroud_rule\lmx_stroud_hexagon_area_2d(r)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [stroud_rule.c:13047 (hexagon_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13047)

Source: [lmx_stroud.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-150) · [LMX adapter: math.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:13075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13075) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1a913caf6954ba3d"></a>
## `lmx_stroud_hexagon_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_hexagon_sum_func_callback` | [in] the name of the user supplied function of two variables which is to be integrated. |
| `center` | `@[]double` | [in] the center of the hexagon. |
| `r` | `double` | [in] the radius of the hexagon. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_hexagon_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_hexagon_sum`](../math.lm2#L7533):**

```lm2
math.integrate\stroud_rule\lmx_stroud_hexagon_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:13090 (hexagon_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13090)

Source: [lmx_stroud.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-151) · [LMX adapter: math.lm2:7517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7517) · [stroud_rule.c:13136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13136) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13133) · [stroud_rule.c:13140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13140) · [stroud_rule.c:13138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13138) · [stroud_rule.c:13144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13144) · [stroud_rule.c:13142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13142)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cff0bee98231bf5e"></a>
## `lmx_stroud_hexagon_unit_area_2d`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double lmx_stroud_hexagon_unit_area_2d ( void )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_hexagon_unit_area_2d`](../math.lm2#L7950):**

```lm2
math.integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
```

**C implementation:** [stroud_rule.c:13173 (hexagon_unit_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13173)

Source: [lmx_stroud.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-153) · [LMX adapter: math.lm2:7940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_91a9f7639092519d"></a>
## `lmx_stroud_hexagon_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. 1, 1 point, degree 1; 2, 4 points, degree 3; 3, 7 points, degree 3; 4, 7 points, degree 5; |
| `order` | `int` | [in] the order of the desired rule. |
| `xtab` | `@[]double` | [out] the abscissas of the rule. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [out] the abscissas of the rule. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [out] the weights of the rule. |

```c
void lmx_stroud_hexagon_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_hexagon_unit_set`](../math.lm2#L7201):**

```lm2
math.integrate\stroud_rule\lmx_stroud_hexagon_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:13220 (hexagon_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13220)

Source: [lmx_stroud.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-154) · [LMX adapter: math.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:13277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13277) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13271) · [stroud_rule.c:13283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13283) · [stroud_rule.c:13281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13281)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_efe95e54e83b627b"></a>
## `lmx_stroud_hexagon_unit_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. 1, 1 point, degree 1; 2, 4 points, degree 3; 3, 7 points, degree 3; 4, 7 points, degree 5; |

**LMX result type:** `int`.

```c
int lmx_stroud_hexagon_unit_size ( int rule )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_hexagon_unit_size`](../math.lm2#L5187):**

```lm2
math.integrate\stroud_rule\lmx_stroud_hexagon_unit_size(input_rule)
```

**C implementation:** [stroud_rule.c:13407 (hexagon_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13407)

Source: [lmx_stroud.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-156) · [LMX adapter: math.lm2:5172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:13457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13457) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_55c7d37256505edc"></a>
## `lmx_stroud_i4_factorial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the argument of the factorial function. 0 <= N. |

**LMX result type:** `int`.

```c
int lmx_stroud_i4_factorial ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_i4_factorial`](../math.lm2#L5093):**

```lm2
math.integrate\stroud_rule\lmx_stroud_i4_factorial(input_n)
```

**C implementation:** [stroud_rule.c:13505 (i4_factorial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13505)

Source: [lmx_stroud.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-157) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:13531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13531) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_686766daeca40dcd"></a>
## `lmx_stroud_i4_factorial2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the argument of the double factorial function. If N is less than 1, I4_FACTORIAL2 is returned as 1. |

**LMX result type:** `int`.

```c
int lmx_stroud_i4_factorial2 ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_i4_factorial2`](../math.lm2#L5099):**

```lm2
math.integrate\stroud_rule\lmx_stroud_i4_factorial2(input_n)
```

**C implementation:** [stroud_rule.c:13563 (i4_factorial2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13563)

Source: [lmx_stroud.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-158) · [LMX adapter: math.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4958) · [stroud_rule.c:13590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13590) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ec4b8edab8b710f0"></a>
## `lmx_stroud_i4_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `int` | [in] are two integers to be compared. (argument 1 of the source group `i1, i2`). |
| `i2` | `int` | [in] are two integers to be compared. (argument 2 of the source group `i1, i2`). |

**LMX result type:** `int`.

```c
int lmx_stroud_i4_max ( int i1 , int i2 )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_i4_max`](../math.lm2#L4929):**

```lm2
math.integrate\stroud_rule\lmx_stroud_i4_max(input_i1 input_i2)
```

**C implementation:** [stroud_rule.c:13619 (i4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13619)

Source: [lmx_stroud.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-159) · [LMX adapter: math.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4923) · [stroud_rule.c:13641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13641) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6da25bda5604ac78"></a>
## `lmx_stroud_i4_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `int` | [in] two integers to be compared. (argument 1 of the source group `i1, i2`). |
| `i2` | `int` | [in] two integers to be compared. (argument 2 of the source group `i1, i2`). |

**LMX result type:** `int`.

```c
int lmx_stroud_i4_min ( int i1 , int i2 )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_i4_min`](../math.lm2#L4935):**

```lm2
math.integrate\stroud_rule\lmx_stroud_i4_min(input_i1 input_i2)
```

**C implementation:** [stroud_rule.c:13662 (i4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13662)

Source: [lmx_stroud.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-160) · [LMX adapter: math.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4923) · [stroud_rule.c:13684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13684) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_79b18c5f020905a4"></a>
## `lmx_stroud_i4_power`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `int` | [in] the base and the power. J should be nonnegative. (argument 1 of the source group `i, j`). |
| `j` | `int` | [in] the base and the power. J should be nonnegative. (argument 2 of the source group `i, j`). |

**LMX result type:** `int`.

```c
int lmx_stroud_i4_power ( int i , int j )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_i4_power`](../math.lm2#L4954):**

```lm2
math.integrate\stroud_rule\lmx_stroud_i4_power(input_i input_j)
```

**C implementation:** [stroud_rule.c:13705 (i4_power)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13705)

Source: [lmx_stroud.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-161) · [LMX adapter: math.lm2:4948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4948) · [stroud_rule.c:13727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13727) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_70de51bb5a33c4ea"></a>
## `lmx_stroud_i4vec_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]int` | [in] the vector to be summed. |

**LMX result type:** `int`.

```c
int lmx_stroud_i4vec_sum ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_i4vec_sum`](../math.lm2#L6932):**

```lm2
math.integrate\stroud_rule\lmx_stroud_i4vec_sum(input_n input_a)
```

**C implementation:** [stroud_rule.c:13785 (i4vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13785)

Source: [lmx_stroud.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-162) · [LMX adapter: math.lm2:6925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6925) · [stroud_rule.c:13823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13823) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13821)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dbf365fb3b64ed62"></a>
## `lmx_stroud_i4vec_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]int` | [out] a vector of zeroes. |

```c
void lmx_stroud_i4vec_zero ( int n , int a [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_i4vec_zero`](../math.lm2#L6942):**

```lm2
math.integrate\stroud_rule\lmx_stroud_i4vec_zero(input_n input_a)
```

**C implementation:** [stroud_rule.c:13843 (i4vec_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13843)

Source: [lmx_stroud.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-163) · [LMX adapter: math.lm2:6936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6936) · [stroud_rule.c:13873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13869)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98eb53ce6a889d55"></a>
## `lmx_stroud_ksub_next2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the size of the set from which subsets are drawn. N must be positive. |
| `k` | `int` | [in] the size of the desired subset. K must be between 0 and N. |
| `a` | `@[]int` | Sorted k-element subset of indices from 1 through n, replaced in place by the next subset. † |
| `in` | `@int` | [out] the element of the output subset which was not in the input set. Each new subset differs from the last one by adding one element and deleting another. |
| `iout` | `@int` | [out] the element of the input subset which is not in the output subset. |

```c
void lmx_stroud_ksub_next2 ( int n , int k , int a [ ] , int * in , int * iout )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_ksub_next2`](../math.lm2#L7294):**

```lm2
math.integrate\stroud_rule\lmx_stroud_ksub_next2(input_n input_k input_a input_in input_iout)
```

**C implementation:** [stroud_rule.c:13886 (ksub_next2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13886)

Source: [lmx_stroud.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-164) · [LMX adapter: math.lm2:7283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7283) · [stroud_rule.c:13938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13938) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13942) · [stroud_rule.c:13927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13927) · [stroud_rule.c:13924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13924)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_437361ec9b788f1a"></a>
## `lmx_stroud_legendre_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `order` | `int` | [in] the order of the rule. N must be between 1 and 33, 63, 64, 65, 127 or 255. |
| `xtab` | `@[]double` | [out] the abscissas of the rule. |
| `weight` | `@[]double` | [out] the weights of the rule. The weights are positive, symmetric and should sum to 2. |

```c
void lmx_stroud_legendre_set ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_legendre_set`](../math.lm2#L6574):**

```lm2
math.integrate\stroud_rule\lmx_stroud_legendre_set(input_order input_xtab input_weight)
```

**C implementation:** [stroud_rule.c:14031 (legendre_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-14031)

Source: [lmx_stroud.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-165) · [LMX adapter: math.lm2:6567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6567) · [stroud_rule.c:14101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-14101) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:14108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-14108) · [stroud_rule.c:14106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-14106)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3b68b120f764242d"></a>
## `lmx_stroud_legendre_set_x1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `order` | `int` | [in] the order of the rule. ORDER must be between 1 and 9. |
| `xtab` | `@[]double` | [out] the abscissas of the rule. |
| `weight` | `@[]double` | [out] the weights of the rule. |

```c
void lmx_stroud_legendre_set_x1 ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_legendre_set_x1`](../math.lm2#L6581):**

```lm2
math.integrate\stroud_rule\lmx_stroud_legendre_set_x1(input_order input_xtab input_weight)
```

**C implementation:** [stroud_rule.c:16416 (legendre_set_x1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16416)

Source: [lmx_stroud.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-166) · [LMX adapter: math.lm2:6567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6567) · [stroud_rule.c:16459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16459) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16466) · [stroud_rule.c:16464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16464)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6e9bb3a75ea5d683"></a>
## `lmx_stroud_legendre_set_x2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `order` | `int` | [in] the order of the rule. ORDER must be between 1 and 9. |
| `xtab` | `@[]double` | [out] the abscissas of the rule. |
| `weight` | `@[]double` | [out] the weights of the rule. |

```c
void lmx_stroud_legendre_set_x2 ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_legendre_set_x2`](../math.lm2#L6588):**

```lm2
math.integrate\stroud_rule\lmx_stroud_legendre_set_x2(input_order input_xtab input_weight)
```

**C implementation:** [stroud_rule.c:16606 (legendre_set_x2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16606)

Source: [lmx_stroud.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-167) · [LMX adapter: math.lm2:6567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6567) · [stroud_rule.c:16649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16649) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16656) · [stroud_rule.c:16654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16654)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_688a31987eff7ef5"></a>
## `lmx_stroud_lens_half_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_lens_half_2d_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `@[]double` | [in] the center of the circle. |
| `r` | `double` | [in] the radius of the circle. |
| `theta1` | `double` | [in] the angles of the rays that begin and end the arc. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles of the rays that begin and end the arc. (argument 2 of the source group `theta1, theta2`). |
| `order` | `int` | [in] the order of the Gauss-Legendre rule to be used. Legal values include 1 through 20, 32 or 64. |

**LMX result type:** `double`.

```c
double lmx_stroud_lens_half_2d ( double func ( double x , double y ) , double center [ 2 ] , double r , double theta1 , double theta2 , int order )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_lens_half_2d`](../math.lm2#L7554):**

```lm2
math.integrate\stroud_rule\lmx_stroud_lens_half_2d(input_func input_center input_r input_theta1 input_theta2 input_order)
```

**C implementation:** [stroud_rule.c:16796 (lens_half_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16796)

Source: [lmx_stroud.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-168) · [LMX adapter: math.lm2:7538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7538) · [stroud_rule.c:16848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16848) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16845) · [stroud_rule.c:16855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16855) · [stroud_rule.c:16850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16850) · [stroud_rule.c:16852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16852)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_135a24308bbb4716"></a>
## `lmx_stroud_lens_half_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the circle. |
| `theta1` | `double` | [in] the angles of the rays that begin and end the arc. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles of the rays that begin and end the arc. (argument 2 of the source group `theta1, theta2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_lens_half_area_2d ( double r , double theta1 , double theta2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_lens_half_area_2d`](../math.lm2#L4732):**

```lm2
math.integrate\stroud_rule\lmx_stroud_lens_half_area_2d(input_r input_theta1 input_theta2)
```

**C implementation:** [stroud_rule.c:16977 (lens_half_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16977)

Source: [lmx_stroud.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-170) · [LMX adapter: math.lm2:4705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4705) · [stroud_rule.c:17004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17004) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17006)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_354fd849422721c6"></a>
## `lmx_stroud_lens_half_h_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the circle. |
| `h` | `double` | [in] the height of the half lens region. |

**LMX result type:** `double`.

```c
double lmx_stroud_lens_half_h_area_2d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_lens_half_h_area_2d`](../math.lm2#L4778):**

```lm2
math.integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(input_r input_h)
```

<a id="worked-capi_354fd849422721c6"></a>
**LMX example · `lmx_stroud_lens_half_h_area_2d`**

Measure how far the result of `lmx_stroud_lens_half_h_area_2d` lies from `reference`.

```lm2
double:
    observed := math.integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(r h)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [stroud_rule.c:17026 (lens_half_h_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17026)

Source: [lmx_stroud.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-171) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:17059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17059) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17057)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_176d780814271bbe"></a>
## `lmx_stroud_lens_half_w_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the circle. |
| `w` | `double` | [in] the width of the half lens region. |

**LMX result type:** `double`.

```c
double lmx_stroud_lens_half_w_area_2d ( double r , double w )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_lens_half_w_area_2d`](../math.lm2#L4818):**

```lm2
math.integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(input_r input_w)
```

**C implementation:** [stroud_rule.c:17093 (lens_half_w_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17093)

Source: [lmx_stroud.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-172) · [LMX adapter: math.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4812) · [stroud_rule.c:17124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17124) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17126)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9a3a7e6df36aa051"></a>
## `lmx_stroud_monomial_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the spatial dimension. |
| `point_num` | `int` | [in] the number of points at which the monomial is to be evaluated. |
| `x` | `@[]double` | [in] the point coordinates. |
| `expon` | `@[]int` | [in] the exponents. |

**LMX result type:** `@double`.

```c
double * lmx_stroud_monomial_value ( int dim_num , int point_num , double x [ ] , int expon [ ] )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_monomial_value`](../math.lm2#L7245):**

```lm2
math.integrate\stroud_rule\lmx_stroud_monomial_value(input_dim_num input_point_num input_x input_expon)
```

**C implementation:** [stroud_rule.c:17162 (monomial_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17162)

Source: [lmx_stroud.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-173) · [LMX adapter: math.lm2:7235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7235) · [stroud_rule.c:17194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17194) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17201) · [stroud_rule.c:17196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17196) · [stroud_rule.c:17199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17199)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2fac9c4d461dade6"></a>
## `lmx_stroud_octahedron_unit_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the octahedron. |

**LMX result type:** `double`.

```c
double lmx_stroud_octahedron_unit_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_octahedron_unit_nd`](../math.lm2#L6199):**

```lm2
math.integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:17234 (octahedron_unit_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17234)

Source: [lmx_stroud.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-174) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:17272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17272) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17275)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8c758c9e35d8c67a"></a>
## `lmx_stroud_octahedron_unit_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_octahedron_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_octahedron_unit_volume_nd`](../math.lm2#L5118):**

```lm2
math.integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(input_n)
```

**C implementation:** [stroud_rule.c:17324 (octahedron_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17324)

Source: [lmx_stroud.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-175) · [LMX adapter: math.lm2:5103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:17350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17350) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3dffc84cf54a6eda"></a>
## `lmx_stroud_parallelipiped_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@[]double` | [in] the coordinates of one corner of the parallelipiped, and its 3 immediate neighbors. (argument 1 of the source group `x, y, z`). |
| `y` | `@[]double` | [in] the coordinates of one corner of the parallelipiped, and its 3 immediate neighbors. (argument 2 of the source group `x, y, z`). |
| `z` | `@[]double` | [in] the coordinates of one corner of the parallelipiped, and its 3 immediate neighbors. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_parallelipiped_volume_3d ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_parallelipiped_volume_3d`](../math.lm2#L4862):**

```lm2
math.integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(input_x input_y input_z)
```

**C implementation:** [stroud_rule.c:17371 (parallelipiped_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17371)

Source: [lmx_stroud.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-176) · [LMX adapter: math.lm2:4852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4852) · [stroud_rule.c:17393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17393) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e1fc1a8b15d4f862"></a>
## `lmx_stroud_parallelipiped_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `v` | `@[]double` | [in] the N+1 columns of V contains the coordinates of the "corners" of the parallelipiped. |

**LMX result type:** `double`.

```c
double lmx_stroud_parallelipiped_volume_nd ( int n , double v [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_parallelipiped_volume_nd`](../math.lm2#L6485):**

```lm2
math.integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(input_n input_v)
```

**C implementation:** [stroud_rule.c:17416 (parallelipiped_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17416)

Source: [lmx_stroud.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-177) · [LMX adapter: math.lm2:6478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6478) · [stroud_rule.c:17438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17438) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17440)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_231bbb7d10dc87a6"></a>
## `lmx_stroud_polygon_1_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_1_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_1_2d`](../math.lm2#L6518):**

```lm2
math.integrate\stroud_rule\lmx_stroud_polygon_1_2d(input_n input_x input_y)
```

**C implementation:** [stroud_rule.c:17491 (polygon_1_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17491)

Source: [lmx_stroud.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-178) · [LMX adapter: math.lm2:6508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17535) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17538)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_41634e90b2cc5f99"></a>
## `lmx_stroud_polygon_x_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_x_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_x_2d`](../math.lm2#L6527):**

```lm2
math.integrate\stroud_rule\lmx_stroud_polygon_x_2d(input_n input_x input_y)
```

**C implementation:** [stroud_rule.c:17577 (polygon_x_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17577)

Source: [lmx_stroud.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-179) · [LMX adapter: math.lm2:6508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17617) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17620)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a86e0cfa2f39a577"></a>
## `lmx_stroud_polygon_xx_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_xx_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_xx_2d`](../math.lm2#L6536):**

```lm2
math.integrate\stroud_rule\lmx_stroud_polygon_xx_2d(input_n input_x input_y)
```

**C implementation:** [stroud_rule.c:17663 (polygon_xx_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17663)

Source: [lmx_stroud.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-180) · [LMX adapter: math.lm2:6508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17704) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17707)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1b8c9cb3a4110e5c"></a>
## `lmx_stroud_polygon_xy_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_xy_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_xy_2d`](../math.lm2#L6545):**

```lm2
math.integrate\stroud_rule\lmx_stroud_polygon_xy_2d(input_n input_x input_y)
```

**C implementation:** [stroud_rule.c:17753 (polygon_xy_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17753)

Source: [lmx_stroud.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-181) · [LMX adapter: math.lm2:6508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17795) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17798)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_28164b187a8b5a70"></a>
## `lmx_stroud_polygon_y_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_y_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_y_2d`](../math.lm2#L6554):**

```lm2
math.integrate\stroud_rule\lmx_stroud_polygon_y_2d(input_n input_x input_y)
```

**C implementation:** [stroud_rule.c:17845 (polygon_y_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17845)

Source: [lmx_stroud.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-182) · [LMX adapter: math.lm2:6508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17885) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17888)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_560f1d80c8ae6ecc"></a>
## `lmx_stroud_polygon_yy_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `@[]double` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_yy_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_yy_2d`](../math.lm2#L6563):**

```lm2
math.integrate\stroud_rule\lmx_stroud_polygon_yy_2d(input_n input_x input_y)
```

**C implementation:** [stroud_rule.c:17933 (polygon_yy_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17933)

Source: [lmx_stroud.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-183) · [LMX adapter: math.lm2:6508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6508) · [stroud_rule.c:17974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17974) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17977)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2862f92b6a919883"></a>
## `lmx_stroud_pyramid_unit_monomial_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alpha` | `int` | [in] the exponents of X, Y and Z in the monomial. (argument 1 of the source group `alpha, beta, gamma`). |
| `beta` | `int` | [in] the exponents of X, Y and Z in the monomial. (argument 2 of the source group `alpha, beta, gamma`). |
| `gamma` | `int` | [in] the exponents of X, Y and Z in the monomial. (argument 3 of the source group `alpha, beta, gamma`). |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_monomial_3d ( int alpha , int beta , int gamma )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_monomial_3d`](../math.lm2#L4896):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(input_alpha input_beta input_gamma)
```

**C implementation:** [stroud_rule.c:19426 (pyramid_unit_monomial_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19426)

Source: [lmx_stroud.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-194) · [LMX adapter: math.lm2:4886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4886) · [stroud_rule.c:19467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19467) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b754b34389ee17f3"></a>
## `lmx_stroud_pyramid_unit_o01_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o01_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o01_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o01_3d`](../math.lm2#L5457):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(input_func)
```

**C implementation:** [stroud_rule.c:18026 (pyramid_unit_o01_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18026)

Source: [lmx_stroud.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-184) · [LMX adapter: math.lm2:5451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5451) · [stroud_rule.c:18071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18071) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_64711bbda706d308"></a>
## `lmx_stroud_pyramid_unit_o05_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o05_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o05_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o05_3d`](../math.lm2#L5480):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(input_func)
```

**C implementation:** [stroud_rule.c:18110 (pyramid_unit_o05_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18110)

Source: [lmx_stroud.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-185) · [LMX adapter: math.lm2:5474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5474) · [stroud_rule.c:18154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18154) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_daec2873563bffa7"></a>
## `lmx_stroud_pyramid_unit_o06_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o06_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o06_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o06_3d`](../math.lm2#L5503):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(input_func)
```

**C implementation:** [stroud_rule.c:18213 (pyramid_unit_o06_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18213)

Source: [lmx_stroud.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-186) · [LMX adapter: math.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5497) · [stroud_rule.c:18257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18257) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_23726ee6f65dcb20"></a>
## `lmx_stroud_pyramid_unit_o08_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o08_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o08_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o08_3d`](../math.lm2#L5526):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(input_func)
```

**C implementation:** [stroud_rule.c:18320 (pyramid_unit_o08_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18320)

Source: [lmx_stroud.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-187) · [LMX adapter: math.lm2:5520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5520) · [stroud_rule.c:18364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18364) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_311c62b98ae4404f"></a>
## `lmx_stroud_pyramid_unit_o08b_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o08b_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o08b_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o08b_3d`](../math.lm2#L5549):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(input_func)
```

**C implementation:** [stroud_rule.c:18435 (pyramid_unit_o08b_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18435)

Source: [lmx_stroud.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-188) · [LMX adapter: math.lm2:5543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5543) · [stroud_rule.c:18479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18479) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_df9f4d7e26f96214"></a>
## `lmx_stroud_pyramid_unit_o09_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o09_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o09_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o09_3d`](../math.lm2#L5572):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(input_func)
```

**C implementation:** [stroud_rule.c:18550 (pyramid_unit_o09_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18550)

Source: [lmx_stroud.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-189) · [LMX adapter: math.lm2:5566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5566) · [stroud_rule.c:18594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18594) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_74de34f117fb6478"></a>
## `lmx_stroud_pyramid_unit_o13_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o13_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o13_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o13_3d`](../math.lm2#L5595):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(input_func)
```

**C implementation:** [stroud_rule.c:18669 (pyramid_unit_o13_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18669)

Source: [lmx_stroud.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-190) · [LMX adapter: math.lm2:5589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5589) · [stroud_rule.c:18713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18713) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_66bd758422c2ceaf"></a>
## `lmx_stroud_pyramid_unit_o18_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o18_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o18_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o18_3d`](../math.lm2#L5618):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(input_func)
```

**C implementation:** [stroud_rule.c:18804 (pyramid_unit_o18_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18804)

Source: [lmx_stroud.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-191) · [LMX adapter: math.lm2:5612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5612) · [stroud_rule.c:18848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18848) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0a9fb039e4efcc89"></a>
## `lmx_stroud_pyramid_unit_o27_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o27_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o27_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o27_3d`](../math.lm2#L5641):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(input_func)
```

**C implementation:** [stroud_rule.c:18959 (pyramid_unit_o27_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18959)

Source: [lmx_stroud.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-192) · [LMX adapter: math.lm2:5635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5635) · [stroud_rule.c:19003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19003) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_846ce70db78c96ee"></a>
## `lmx_stroud_pyramid_unit_o48_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o48_3d_func_callback` | [in] the name of the user supplied function which is to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_o48_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_o48_3d`](../math.lm2#L5664):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(input_func)
```

**C implementation:** [stroud_rule.c:19150 (pyramid_unit_o48_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19150)

Source: [lmx_stroud.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-193) · [LMX adapter: math.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5658) · [stroud_rule.c:19195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19195) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_825a9f718ccc554b"></a>
## `lmx_stroud_pyramid_unit_volume_3d`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_unit_volume_3d ( void )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_unit_volume_3d`](../math.lm2#L7955):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
```

**C implementation:** [stroud_rule.c:19500 (pyramid_unit_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19500)

Source: [lmx_stroud.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-195) · [LMX adapter: math.lm2:7940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2ddb6f4bcca9dbfc"></a>
## `lmx_stroud_pyramid_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the "radius" of the pyramid, that is, half the length of one of the sides of the square base. |
| `h` | `double` | [in] the height of the pyramid. |

**LMX result type:** `double`.

```c
double lmx_stroud_pyramid_volume_3d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_pyramid_volume_3d`](../math.lm2#L4784):**

```lm2
math.integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(input_r input_h)
```

**C implementation:** [stroud_rule.c:19543 (pyramid_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19543)

Source: [lmx_stroud.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-196) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:19579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19579) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19576)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_91fbaec1439513f6"></a>
## `lmx_stroud_qmdpt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the cube. |
| `nsub` | `int` | [in] the number of subdivisions (in each dimension). |

**LMX result type:** `double`.

```c
double lmx_stroud_qmdpt ( double func ( int n , double x [ ] ) , int n , int nsub )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_qmdpt`](../math.lm2#L6365):**

```lm2
math.integrate\stroud_rule\lmx_stroud_qmdpt(input_func input_n input_nsub)
```

**C implementation:** [stroud_rule.c:19594 (qmdpt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19594)

Source: [lmx_stroud.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-197) · [LMX adapter: math.lm2:6357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6357) · [stroud_rule.c:19628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19628) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19631) · [stroud_rule.c:19633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19633)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d077bca53284fc9"></a>
## `lmx_stroud_qmult_1d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_qmult_1d_func_callback` | [in] the name of the user supplied function which evaluates F(X). |
| `a` | `double` | [in] the lower and upper limits of integration. (argument 1 of the source group `a, b`). |
| `b` | `double` | [in] the lower and upper limits of integration. (argument 2 of the source group `a, b`). |

**LMX result type:** `double`.

```c
double lmx_stroud_qmult_1d ( double func ( double x ) , double a , double b )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_qmult_1d`](../math.lm2#L7567):**

```lm2
math.integrate\stroud_rule\lmx_stroud_qmult_1d(input_func input_a input_b)
```

**C implementation:** [stroud_rule.c:19681 (qmult_1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19681)

Source: [lmx_stroud.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-198) · [LMX adapter: math.lm2:7559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7559) · [stroud_rule.c:19722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19722) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19719)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_eb2606fb3163c367"></a>
## `lmx_stroud_qmult_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_qmult_2d_func_callback` | [in] the name of the user supplied function which evaluates F(X,Y). |
| `a` | `double` | [in] the lower and upper limits of X integration. (argument 1 of the source group `a, b`). |
| `b` | `double` | [in] the lower and upper limits of X integration. (argument 2 of the source group `a, b`). |
| `fup` | `lmx_stroud_qmult_2d_fup_callback` | [in] double FLO ( double x ), the names of the user supplied functions which evaluate the upper and lower limits of the Y integration. |
| `flo` | `lmx_stroud_qmult_2d_flo_callback` | Callback giving the lower y-integration limit for the current x. † |

**LMX result type:** `double`.

```c
double lmx_stroud_qmult_2d ( double func ( double x , double y ) , double a , double b , double fup ( double x ) , double flo ( double x ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_qmult_2d`](../math.lm2#L7585):**

```lm2
math.integrate\stroud_rule\lmx_stroud_qmult_2d(input_func input_a input_b input_fup input_flo)
```

**C implementation:** [stroud_rule.c:19761 (qmult_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19761)

Source: [lmx_stroud.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-199) · [LMX adapter: math.lm2:7572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7572) · [stroud_rule.c:19814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19814) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19811) · [stroud_rule.c:19816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19816)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b156f6c65a98dbd2"></a>
## `lmx_stroud_qmult_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_qmult_3d_func_callback` | [in] the name of the user supplied unction which evaluates F(X,Y,Z). |
| `a` | `double` | [in] the lower and upper limits of X integration. (argument 1 of the source group `a, b`). |
| `b` | `double` | [in] the lower and upper limits of X integration. (argument 2 of the source group `a, b`). |
| `fup1` | `lmx_stroud_qmult_3d_fup1_callback` | [in] double FLO1 ( double x ), the names of the user supplied functions which evaluate the upper and lower limits of the Y integration. |
| `flo1` | `lmx_stroud_qmult_3d_flo1_callback` | Callback giving the lower y-integration limit for the current x. † |
| `fup2` | `lmx_stroud_qmult_3d_fup2_callback` | Callback giving the upper z-integration limit for the current x and y. † |
| `flo2` | `lmx_stroud_qmult_3d_flo2_callback` | [in] the names of the user supplied functions which evaluate the upper and lower limits of the Z integration. |

**LMX result type:** `double`.

```c
double lmx_stroud_qmult_3d ( double func ( double x , double y , double z ) , double a , double b , double fup1 ( double x ) , double flo1 ( double x ) , double fup2 ( double x , double y ) , double flo2 ( double x , double y ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_qmult_3d`](../math.lm2#L7609):**

```lm2
math.integrate\stroud_rule\lmx_stroud_qmult_3d(input_func input_a input_b input_fup1 input_flo1 input_fup2 input_flo2)
```

**C implementation:** [stroud_rule.c:19866 (qmult_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19866)

Source: [lmx_stroud.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-201) · [LMX adapter: math.lm2:7590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7590) · [stroud_rule.c:19914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19914) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19921) · [stroud_rule.c:19911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19911) · [stroud_rule.c:19916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19916)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_06d730f60840ade4"></a>
## `lmx_stroud_r8_asin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `double` | [in] the argument. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8_asin ( double s )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8_asin`](../math.lm2#L4827):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_asin(input_s)
```

**C implementation:** [stroud_rule.c:19991 (r8_asin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19991)

Source: [lmx_stroud.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-204) · [LMX adapter: math.lm2:4822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4822) · [stroud_rule.c:20022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20022) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dafb17e3da67d36c"></a>
## `lmx_stroud_r8_choose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the values of N and K. (argument 1 of the source group `n, k`). |
| `k` | `int` | [in] the values of N and K. (argument 2 of the source group `n, k`). |

**LMX result type:** `double`.

```c
double lmx_stroud_r8_choose ( int n , int k )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8_choose`](../math.lm2#L5149):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_choose(input_n input_k)
```

**C implementation:** [stroud_rule.c:20040 (r8_choose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20040)

Source: [lmx_stroud.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-205) · [LMX adapter: math.lm2:5143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5143) · [stroud_rule.c:20079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20079) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_878fdb997abdcda7"></a>
## `lmx_stroud_r8_factorial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the argument of the factorial function. If N is less than 1, the function value is returned as 1. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8_factorial ( int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8_factorial`](../math.lm2#L5124):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_factorial(input_n)
```

**C implementation:** [stroud_rule.c:20117 (r8_factorial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20117)

Source: [lmx_stroud.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-206) · [LMX adapter: math.lm2:5103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:20143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20143) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_df817a91b497b93a"></a>
## `lmx_stroud_r8_hyper_2f1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] the arguments of the function. C must not be equal to a nonpositive integer. X < 1. (argument 1 of the source group `a, b, c, x`). |
| `b` | `double` | [in] the arguments of the function. C must not be equal to a nonpositive integer. X < 1. (argument 2 of the source group `a, b, c, x`). |
| `c` | `double` | [in] the arguments of the function. C must not be equal to a nonpositive integer. X < 1. (argument 3 of the source group `a, b, c, x`). |
| `x` | `double` | [in] the arguments of the function. C must not be equal to a nonpositive integer. X < 1. (argument 4 of the source group `a, b, c, x`). |

**LMX result type:** `double`.

```c
double lmx_stroud_r8_hyper_2f1 ( double a , double b , double c , double x )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8_hyper_2f1`](../math.lm2#L4610):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(input_a input_b input_c input_x)
```

**C implementation:** [stroud_rule.c:20165 (r8_hyper_2f1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20165)

Source: [lmx_stroud.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-207) · [LMX adapter: math.lm2:4598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4598) · [stroud_rule.c:20213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20213) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a8f58ed01db375c3"></a>
## `lmx_stroud_r8_mop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `int` | [in] the power of -1. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8_mop ( int i )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8_mop`](../math.lm2#L4944):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_mop(input_i)
```

**C implementation:** [stroud_rule.c:20622 (r8_mop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20622)

Source: [lmx_stroud.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-208) · [LMX adapter: math.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4939) · [stroud_rule.c:20648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20648) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_594e080715f4c13e"></a>
## `lmx_stroud_r8_psi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xx` | `double` | [in] the argument of the function. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8_psi ( double xx )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8_psi`](../math.lm2#L4836):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_psi(input_xx)
```

<a id="worked-capi_594e080715f4c13e"></a>
**LMX example · `lmx_stroud_r8_psi`**

Compute Euler’s constant using the digamma function. Its value at 1 is the negative of this constant.

```lm2
double: x := 1.0, gamma := 0.0 - math.integrate\stroud_rule\lmx_stroud_r8_psi(x)
```

The result is approximately 0.577216.

**C implementation:** [stroud_rule.c:20670 (r8_psi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20670)

Source: [lmx_stroud.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-209) · [LMX adapter: math.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4831) · [stroud_rule.c:20716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20716) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe1904e4d45e6e4a"></a>
## `lmx_stroud_r8_swap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@double` | [in] *Y: the values to swap. |
| `y` | `@double` | Mutable scalar participating in the pairwise swap or three-value cyclic permutation. † |

```c
void lmx_stroud_r8_swap ( double * x , double * y )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_r8_swap`](../math.lm2#L7990):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_swap(input_x input_y)
```

**C implementation:** [stroud_rule.c:20913 (r8_swap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20913)

Source: [lmx_stroud.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-210) · [LMX adapter: math.lm2:7985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7985) · [stroud_rule.c:20935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20935) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b372d6b809fb2caf"></a>
## `lmx_stroud_r8_swap3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@double` | [in] *Y, *Z, three values to be swapped. |
| `y` | `@double` | Mutable scalar participating in the pairwise swap or three-value cyclic permutation. † |
| `z` | `@double` | Mutable scalar participating in the pairwise swap or three-value cyclic permutation. † |

```c
void lmx_stroud_r8_swap3 ( double * x , double * y , double * z )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_r8_swap3`](../math.lm2#L8000):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_swap3(input_x input_y input_z)
```

**C implementation:** [stroud_rule.c:20952 (r8_swap3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20952)

Source: [lmx_stroud.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-211) · [LMX adapter: math.lm2:7994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7994) · [stroud_rule.c:20984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20984) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_113be0e0bd81cd96"></a>
## `lmx_stroud_r8_uniform_01`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `@int` | [in] a seed for the random number generator. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8_uniform_01`](../math.lm2#L8010):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8_uniform_01(input_seed)
```

**C implementation:** [stroud_rule.c:21002 (r8_uniform_01)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21002)

Source: [lmx_stroud.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-212) · [LMX adapter: math.lm2:8005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8005) · [stroud_rule.c:21047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21047) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_78311f7283ee1eaa"></a>
## `lmx_stroud_r8ge_det`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the matrix. N must be positive. |
| `a_lu` | `@[]double` | [in] the LU factors from R8GE_FA or R8GE_TRF. |
| `pivot` | `@[]int` | [in] as computed by R8GE_FA or R8GE_TRF. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8ge_det ( int n , double a_lu [ ] , int pivot [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8ge_det`](../math.lm2#L6602):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8ge_det(input_n input_a_lu input_pivot)
```

**C implementation:** [stroud_rule.c:21075 (r8ge_det)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21075)

Source: [lmx_stroud.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-213) · [LMX adapter: math.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6593) · [stroud_rule.c:21113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21113) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21110) · [stroud_rule.c:21115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21115)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3654498da42fab71"></a>
## `lmx_stroud_r8ge_fa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the matrix. N must be positive. |
| `a` | `@[]double` | [in] the matrix to be factored. |
| `pivot` | `@[]int` | [out] a vector of pivot indices. |

**LMX result type:** `int`.

```c
int lmx_stroud_r8ge_fa ( int n , double a [ ] , int pivot [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_r8ge_fa`](../math.lm2#L6615):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8ge_fa(input_n input_a input_pivot)
```

**C implementation:** [stroud_rule.c:21140 (r8ge_fa)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21140)

Source: [lmx_stroud.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-214) · [LMX adapter: math.lm2:6606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6606) · [stroud_rule.c:21183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21183) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21180) · [stroud_rule.c:21192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21192)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_291939d55f6b2d0d"></a>
## `lmx_stroud_r8vec_dot_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vectors. |
| `a1` | `@[]double` | [in] the two vectors to be considered. (argument 1 of the source group `a1, a2`). |
| `a2` | `@[]double` | [in] the two vectors to be considered. (argument 2 of the source group `a1, a2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8vec_dot_product`](../math.lm2#L6504):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8vec_dot_product(input_n input_a1 input_a2)
```

**C implementation:** [stroud_rule.c:21282 (r8vec_dot_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21282)

Source: [lmx_stroud.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-215) · [LMX adapter: math.lm2:6496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6496) · [stroud_rule.c:21310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21310) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21308)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a83af54682d689ff"></a>
## `lmx_stroud_r8vec_even_select`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of values. |
| `xlo` | `double` | [in] the low and high values. (argument 1 of the source group `xlo, xhi`). |
| `xhi` | `double` | [in] the low and high values. (argument 2 of the source group `xlo, xhi`). |
| `ival` | `int` | [in] the index of the desired point. IVAL is normally between 1 and N, but may be any integer value. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8vec_even_select ( int n , double xlo , double xhi , int ival )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8vec_even_select`](../math.lm2#L6740):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8vec_even_select(input_n input_xlo input_xhi input_ival)
```

**C implementation:** [stroud_rule.c:21329 (r8vec_even_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21329)

Source: [lmx_stroud.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-216) · [LMX adapter: math.lm2:6729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6729) · [stroud_rule.c:21359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21359) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21355) · [stroud_rule.c:21357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21357)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7385b5e6bc48357d"></a>
## `lmx_stroud_r8vec_mirror_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]double` | [in] a vector of real numbers. |

**LMX result type:** `int`.

```c
int lmx_stroud_r8vec_mirror_next ( int n , double a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_r8vec_mirror_next`](../math.lm2#L6464):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(input_n input_a)
```

**C implementation:** [stroud_rule.c:21387 (r8vec_mirror_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21387)

Source: [lmx_stroud.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-217) · [LMX adapter: math.lm2:6457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6457) · [stroud_rule.c:21465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21465) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_03e5a330d4dbcb28"></a>
## `lmx_stroud_r8vec_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `@[]double` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_stroud_r8vec_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_r8vec_print`](../math.lm2#L6628):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8vec_print(input_n input_a input_title)
```

**C implementation:** [stroud_rule.c:21517 (r8vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21517)

Source: [lmx_stroud.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-218) · [LMX adapter: math.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6620) · [stroud_rule.c:21545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21545) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21543) · [stroud_rule.c:21547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21547)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe3874572f45b73b"></a>
## `lmx_stroud_r8vec_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `@[]double` | [out] a vector of zeroes. |

```c
void lmx_stroud_r8vec_zero ( int n , double a [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_r8vec_zero`](../math.lm2#L6474):**

```lm2
math.integrate\stroud_rule\lmx_stroud_r8vec_zero(input_n input_a)
```

**C implementation:** [stroud_rule.c:21564 (r8vec_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21564)

Source: [lmx_stroud.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-219) · [LMX adapter: math.lm2:6468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6468) · [stroud_rule.c:21594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21594) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21590)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cc8e623267a53e7a"></a>
## `lmx_stroud_rectangle_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_rectangle_3d_func_callback` | [in] the name of the user supplied function. |
| `a` | `@[]double` | [in] the lower and upper limits for X, Y and Z. (argument 1 of the source group `a, b`). |
| `b` | `@[]double` | [in] the lower and upper limits for X, Y and Z. (argument 2 of the source group `a, b`). |

**LMX result type:** `double`.

```c
double lmx_stroud_rectangle_3d ( double func ( double x , double y , double z ) , double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_rectangle_3d`](../math.lm2#L7622):**

```lm2
math.integrate\stroud_rule\lmx_stroud_rectangle_3d(input_func input_a input_b)
```

**C implementation:** [stroud_rule.c:21607 (rectangle_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21607)

Source: [lmx_stroud.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-220) · [LMX adapter: math.lm2:7614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7614) · [stroud_rule.c:21653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21653) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21650)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7886309de41437ad"></a>
## `lmx_stroud_rectangle_sub_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_rectangle_sub_2d_func_callback` | [in] the name of the function to be integrated. |
| `xval` | `@[]double` | [in] the left and right X coordinates. |
| `yval` | `@[]double` | [in] the lower and upper Y coordinates. |
| `nsub` | `@[]int` | [in] the number of subintervals to use in the X and Y directions. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_rectangle_sub_2d ( double func ( double x , double y ) , double xval [ 2 ] , double yval [ 2 ] , int nsub [ 2 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_rectangle_sub_2d`](../math.lm2#L7643):**

```lm2
math.integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:21704 (rectangle_sub_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21704)

Source: [lmx_stroud.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-222) · [LMX adapter: math.lm2:7627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7627) · [stroud_rule.c:21734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21734) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21741) · [stroud_rule.c:21744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21744) · [stroud_rule.c:21748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21748) · [stroud_rule.c:21746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21746) · [stroud_rule.c:21737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21737) · [stroud_rule.c:21739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21739)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6b1e9ebcdcbfdfc7"></a>
## `lmx_stroud_rule_adjust`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] the endpoints of the definition interval. (argument 1 of the source group `a, b`). |
| `b` | `double` | [in] the endpoints of the definition interval. (argument 2 of the source group `a, b`). |
| `c` | `double` | [in] the endpoints of the integration interval. (argument 1 of the source group `c, d`). |
| `d` | `double` | [in] the endpoints of the integration interval. (argument 2 of the source group `c, d`). |
| `order` | `int` | [in] the number of abscissas and weights. |
| `x` | `@[]double` | [in] the abscissas and weights. (argument 1 of the source group `x, w`). |
| `w` | `@[]double` | [in] the abscissas and weights. (argument 2 of the source group `x, w`). |

```c
void lmx_stroud_rule_adjust ( double a , double b , double c , double d , int order , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_rule_adjust`](../math.lm2#L6116):**

```lm2
math.integrate\stroud_rule\lmx_stroud_rule_adjust(input_a input_b input_c input_d input_order input_x input_w)
```

**C implementation:** [stroud_rule.c:21835 (rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21835)

Source: [lmx_stroud.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-225) · [LMX adapter: math.lm2:6104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6104) · [stroud_rule.c:21868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21868) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21870) · [stroud_rule.c:21872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21872) · [stroud_rule.c:21874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21874)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2db24fdd5bc2ff0a"></a>
## `lmx_stroud_s_len_trim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | [in] a pointer to a string. |

**LMX result type:** `int`.

```c
int lmx_stroud_s_len_trim ( char * s )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_s_len_trim`](../math.lm2#L7980):**

```lm2
math.integrate\stroud_rule\lmx_stroud_s_len_trim(input_s)
```

**C implementation:** [stroud_rule.c:21899 (s_len_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21899)

Source: [lmx_stroud.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-227) · [LMX adapter: math.lm2:7975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7975) · [stroud_rule.c:21925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21925) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_638bc8fd28783e1b"></a>
## `lmx_stroud_simplex_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F(X). |
| `n` | `int` | [in] the dimension of the space. |
| `v` | `@[]double` | Coordinates of the n+1 simplex vertices in an n by (n+1) array, used and overwritten while computing the integral and volume. † |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_nd ( double func ( int n , double x [ ] ) , int n , double v [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_nd`](../math.lm2#L6274):**

```lm2
math.integrate\stroud_rule\lmx_stroud_simplex_nd(input_func input_n input_v)
```

**C implementation:** [stroud_rule.c:21953 (simplex_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21953)

Source: [lmx_stroud.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-228) · [LMX adapter: math.lm2:6264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6264) · [stroud_rule.c:21990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21990) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21993)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9bcf273291216dd1"></a>
## `lmx_stroud_simplex_unit_01_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_unit_01_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_unit_01_nd`](../math.lm2#L6205):**

```lm2
math.integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:22057 (simplex_unit_01_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22057)

Source: [lmx_stroud.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-229) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22102) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22105)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7c167de3555ea3ab"></a>
## `lmx_stroud_simplex_unit_03_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which is to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_unit_03_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_unit_03_nd`](../math.lm2#L6211):**

```lm2
math.integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:22138 (simplex_unit_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22138)

Source: [lmx_stroud.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-230) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22183) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22186)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_50f44660c03a5bbe"></a>
## `lmx_stroud_simplex_unit_05_2_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_unit_05_2_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_unit_05_2_nd`](../math.lm2#L6217):**

```lm2
math.integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:22534 (simplex_unit_05_2_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22534)

Source: [lmx_stroud.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-232) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22569) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22572)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_087efc5f0be7edfa"></a>
## `lmx_stroud_simplex_unit_05_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function is to be integrated. |
| `n` | `int` | [in] the dimension of the space. For this routine, it must be the case that 2 <= N <= 16. |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_unit_05_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_unit_05_nd`](../math.lm2#L6223):**

```lm2
math.integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:22240 (simplex_unit_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22240)

Source: [lmx_stroud.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-231) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:22283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22283) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22286)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1cade9a6934b73dd"></a>
## `lmx_stroud_simplex_unit_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_unit_volume_nd ( int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_unit_volume_nd`](../math.lm2#L5129):**

```lm2
math.integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(input_n)
```

**C implementation:** [stroud_rule.c:22677 (simplex_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22677)

Source: [lmx_stroud.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-233) · [LMX adapter: math.lm2:5103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:22705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22705) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d86937e6bd9efc46"></a>
## `lmx_stroud_simplex_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `v` | `@[]double` | [in] the coordinates of the vertices. |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_volume_nd ( int n , double v [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_volume_nd`](../math.lm2#L6491):**

```lm2
math.integrate\stroud_rule\lmx_stroud_simplex_volume_nd(input_n input_v)
```

**C implementation:** [stroud_rule.c:22721 (simplex_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22721)

Source: [lmx_stroud.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-234) · [LMX adapter: math.lm2:6478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6478) · [stroud_rule.c:22747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22747) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22749)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f741d67df8d64840"></a>
## `lmx_stroud_sin_power_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `double` | [in] the limits of integration. (argument 1 of the source group `a, b`). |
| `b` | `double` | [in] the limits of integration. (argument 2 of the source group `a, b`). |
| `n` | `int` | [in] the power of the sine function. |

**LMX result type:** `double`.

```c
double lmx_stroud_sin_power_int ( double a , double b , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sin_power_int`](../math.lm2#L6129):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sin_power_int(input_a input_b input_n)
```

**C implementation:** [stroud_rule.c:22800 (sin_power_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22800)

Source: [lmx_stroud.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-235) · [LMX adapter: math.lm2:6121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6121) · [stroud_rule.c:22833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22833) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22835)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f6d68dd0260c559b"></a>
## `lmx_stroud_sphere_05_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `@[]double` | [in] the center of the sphere. |
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_05_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_05_nd`](../math.lm2#L6308):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_05_nd(input_func input_n input_center input_r)
```

**C implementation:** [stroud_rule.c:22887 (sphere_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22887)

Source: [lmx_stroud.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-236) · [LMX adapter: math.lm2:6279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:22931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22931) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22926) · [stroud_rule.c:22929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22929) · [stroud_rule.c:22933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22933)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6258ae52432076ba"></a>
## `lmx_stroud_sphere_07_1_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `@[]double` | [in] the center of the sphere. |
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_07_1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_07_1_nd`](../math.lm2#L6316):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(input_func input_n input_center input_r)
```

**C implementation:** [stroud_rule.c:23007 (sphere_07_1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23007)

Source: [lmx_stroud.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-238) · [LMX adapter: math.lm2:6279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6279) · [stroud_rule.c:23051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23051) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23046) · [stroud_rule.c:23049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23049) · [stroud_rule.c:23053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23053)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_20f9091bcc02157d"></a>
## `lmx_stroud_sphere_area_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_area_3d ( double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_area_3d`](../math.lm2#L4634):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_area_3d(input_r)
```

**C implementation:** [stroud_rule.c:23167 (sphere_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23167)

Source: [lmx_stroud.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-240) · [LMX adapter: math.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:23193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23193) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_56ce6b37a0fcb9ac"></a>
## `lmx_stroud_sphere_area_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_area_nd ( int n , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_area_nd`](../math.lm2#L6452):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_area_nd(input_n input_r)
```

**C implementation:** [stroud_rule.c:23209 (sphere_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23209)

Source: [lmx_stroud.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-241) · [LMX adapter: math.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6439) · [stroud_rule.c:23246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23246) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23248)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dfd9ab89bdd8c37e"></a>
## `lmx_stroud_sphere_cap_area_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the sphere. |
| `h` | `double` | [in] the "height" of the spherical cap. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_cap_area_2d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_cap_area_2d`](../math.lm2#L4790):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(input_r input_h)
```

**C implementation:** [stroud_rule.c:23263 (sphere_cap_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23263)

Source: [lmx_stroud.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-242) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23297) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23295)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cdba077df56ae8f6"></a>
## `lmx_stroud_sphere_cap_area_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the sphere. |
| `h` | `double` | [in] the "height" of the spherical cap. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_cap_area_3d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_cap_area_3d`](../math.lm2#L4796):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(input_r input_h)
```

**C implementation:** [stroud_rule.c:23332 (sphere_cap_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23332)

Source: [lmx_stroud.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-243) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23366) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23364)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0bcae6515d3cd37d"></a>
## `lmx_stroud_sphere_cap_area_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the dimension of the space. |
| `r` | `double` | [in] the radius of the sphere. |
| `h` | `double` | [in] the "thickness" of the spherical cap, which is normally between 0 and 2 * R. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_cap_area_nd ( int dim_num , double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_cap_area_nd`](../math.lm2#L6641):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(input_dim_num input_r input_h)
```

**C implementation:** [stroud_rule.c:23393 (sphere_cap_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23393)

Source: [lmx_stroud.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-244) · [LMX adapter: math.lm2:6633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6633) · [stroud_rule.c:23430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23430) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23434) · [stroud_rule.c:23432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23432)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d64fe6462b34a6a8"></a>
## `lmx_stroud_sphere_cap_volume_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the sphere. |
| `h` | `double` | [in] the "height" of the spherical cap. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_cap_volume_2d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_cap_volume_2d`](../math.lm2#L4802):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(input_r input_h)
```

**C implementation:** [stroud_rule.c:23508 (sphere_cap_volume_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23508)

Source: [lmx_stroud.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-245) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23541) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e0310a682ecdf295"></a>
## `lmx_stroud_sphere_cap_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the sphere. |
| `h` | `double` | [in] the "height" of the spherical cap. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_cap_volume_3d ( double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_cap_volume_3d`](../math.lm2#L4808):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(input_r input_h)
```

**C implementation:** [stroud_rule.c:23573 (sphere_cap_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23573)

Source: [lmx_stroud.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-246) · [LMX adapter: math.lm2:4760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4760) · [stroud_rule.c:23607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23607) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23605)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_46e051d0c7410440"></a>
## `lmx_stroud_sphere_cap_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | Dimension of the ambient space containing the spherical cap. † |
| `r` | `double` | [in] the radius of the sphere. |
| `h` | `double` | [in] the "thickness" of the spherical cap, which is normally between 0 and 2 * R. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_cap_volume_nd ( int dim_num , double r , double h )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_cap_volume_nd`](../math.lm2#L6648):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(input_dim_num input_r input_h)
```

**C implementation:** [stroud_rule.c:23633 (sphere_cap_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23633)

Source: [lmx_stroud.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-247) · [LMX adapter: math.lm2:6633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6633) · [stroud_rule.c:23690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23690) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23688)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe859a2408942225"></a>
## `lmx_stroud_sphere_k`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_k ( int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_k`](../math.lm2#L5134):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_k(input_n)
```

**C implementation:** [stroud_rule.c:23744 (sphere_k)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23744)

Source: [lmx_stroud.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-248) · [LMX adapter: math.lm2:5103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:23773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23773) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_92a76218d04791e6"></a>
## `lmx_stroud_sphere_monomial_int_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `r` | `double` | [in] the radius of the sphere. |
| `e` | `@[]int` | [in] the exponents of X, Y and Z in the monomial. Each exponent must be nonnegative. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_monomial_int_nd ( int n , double r , int e [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_monomial_int_nd`](../math.lm2#L6822):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(input_n input_r input_e)
```

**C implementation:** [stroud_rule.c:23797 (sphere_monomial_int_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23797)

Source: [lmx_stroud.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-249) · [LMX adapter: math.lm2:6813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6813) · [stroud_rule.c:23845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23845) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23841) · [stroud_rule.c:23843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23843)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fcda054ab246c9c9"></a>
## `lmx_stroud_sphere_shell_03_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `@[]double` | [in] the center of the spheres. |
| `r1` | `double` | [in] the inner and outer radiuses that define the spherical shell. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the inner and outer radiuses that define the spherical shell. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_shell_03_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_shell_03_nd`](../math.lm2#L6335):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(input_func input_n input_center input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:23926 (sphere_shell_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23926)

Source: [lmx_stroud.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-250) · [LMX adapter: math.lm2:6321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6321) · [stroud_rule.c:23970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23970) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23965) · [stroud_rule.c:23968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23968) · [stroud_rule.c:23972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23972)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3ca30e418d302981"></a>
## `lmx_stroud_sphere_shell_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `r1` | `double` | [in] the radiuses of the inner and outer spheres. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the radiuses of the inner and outer spheres. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_shell_volume_nd ( int n , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_shell_volume_nd`](../math.lm2#L6698):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(input_n input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:24028 (sphere_shell_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24028)

Source: [lmx_stroud.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-252) · [LMX adapter: math.lm2:6681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6681) · [stroud_rule.c:24054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24054) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24056)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c50d53e96bf97df7"></a>
## `lmx_stroud_sphere_unit_03_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_03_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_03_nd`](../math.lm2#L6229):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:24073 (sphere_unit_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24073)

Source: [lmx_stroud.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-253) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24111) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24114)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c7c6da63ea9848c9"></a>
## `lmx_stroud_sphere_unit_04_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_04_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_04_nd`](../math.lm2#L6235):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:24155 (sphere_unit_04_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24155)

Source: [lmx_stroud.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-254) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24193) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24196)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1423c40ad1d67950"></a>
## `lmx_stroud_sphere_unit_05_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_05_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_05_nd`](../math.lm2#L6241):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:24270 (sphere_unit_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24270)

Source: [lmx_stroud.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-255) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24308) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a6ca06bb237fd880"></a>
## `lmx_stroud_sphere_unit_07_1_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_07_1_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_07_1_nd`](../math.lm2#L6247):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:24500 (sphere_unit_07_1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24500)

Source: [lmx_stroud.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-257) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24538) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24541)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_575bbaa38ca64ab5"></a>
## `lmx_stroud_sphere_unit_07_2_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_07_2_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_07_2_nd`](../math.lm2#L6253):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:24652 (sphere_unit_07_2_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24652)

Source: [lmx_stroud.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-258) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24692) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24695)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3dac4e9fdca2523f"></a>
## `lmx_stroud_sphere_unit_07_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_07_3d_func_callback` | [in] the name of the user supplied function to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_07_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_07_3d`](../math.lm2#L5819):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(input_func)
```

**C implementation:** [stroud_rule.c:24386 (sphere_unit_07_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24386)

Source: [lmx_stroud.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-256) · [LMX adapter: math.lm2:5813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5813) · [stroud_rule.c:24424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24424) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0c8ec1c4811ba231"></a>
## `lmx_stroud_sphere_unit_11_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_11_3d_func_callback` | [in] the name of the user supplied function to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_11_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_11_3d`](../math.lm2#L5842):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(input_func)
```

**C implementation:** [stroud_rule.c:24784 (sphere_unit_11_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24784)

Source: [lmx_stroud.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-259) · [LMX adapter: math.lm2:5836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5836) · [stroud_rule.c:24826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24826) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7f99ba9f88c2a9e6"></a>
## `lmx_stroud_sphere_unit_11_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. For this routine, it must be the case that 3 <= N <= 16. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_11_nd ( double func ( int n , double x [ ] ) , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_11_nd`](../math.lm2#L6259):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(input_func input_n)
```

**C implementation:** [stroud_rule.c:24934 (sphere_unit_11_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24934)

Source: [lmx_stroud.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-260) · [LMX adapter: math.lm2:6178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6178) · [stroud_rule.c:24990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24990) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24993)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_26d176bf0a272d2d"></a>
## `lmx_stroud_sphere_unit_14_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_14_3d_func_callback` | [in] the name of the user supplied function to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_14_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_14_3d`](../math.lm2#L5865):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(input_func)
```

**C implementation:** [stroud_rule.c:25321 (sphere_unit_14_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25321)

Source: [lmx_stroud.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-261) · [LMX adapter: math.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5859) · [stroud_rule.c:25363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25363) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cece0dc1fde58636"></a>
## `lmx_stroud_sphere_unit_15_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_15_3d_func_callback` | [in] the name of the user supplied function to be integrated. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_15_3d ( double func ( double x , double y , double z ) )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_15_3d`](../math.lm2#L5888):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(input_func)
```

**C implementation:** [stroud_rule.c:25445 (sphere_unit_15_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25445)

Source: [lmx_stroud.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-262) · [LMX adapter: math.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5882) · [stroud_rule.c:25483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25483) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d931db6581491aa1"></a>
## `lmx_stroud_sphere_unit_area_3d`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_area_3d ( void )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_area_3d`](../math.lm2#L7960):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
```

**C implementation:** [stroud_rule.c:25540 (sphere_unit_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25540)

Source: [lmx_stroud.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-263) · [LMX adapter: math.lm2:7940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_54f14aebc41f176f"></a>
## `lmx_stroud_sphere_unit_area_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_area_nd ( int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_area_nd`](../math.lm2#L5139):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(input_n)
```

**C implementation:** [stroud_rule.c:25578 (sphere_unit_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25578)

Source: [lmx_stroud.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-264) · [LMX adapter: math.lm2:5103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5103) · [stroud_rule.c:25615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25615) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8bb4df016378959e"></a>
## `lmx_stroud_sphere_unit_area_values`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_data` | `@int` | Table cursor: initialize to zero, then retain the updated value; zero returned after the last entry marks exhaustion. † |
| `n` | `@int` | [out] the spatial dimension. |
| `area` | `@double` | [out] the area of the unit sphere in that dimension. |

```c
void lmx_stroud_sphere_unit_area_values ( int * n_data , int * n , double * area )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_sphere_unit_area_values`](../math.lm2#L7924):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(input_n_data input_n input_area)
```

**C implementation:** [stroud_rule.c:25650 (sphere_unit_area_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25650)

Source: [lmx_stroud.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-265) · [LMX adapter: math.lm2:7916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7916) · [stroud_rule.c:25714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25714) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:25712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25712)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_5068d79d710a9bac"></a>
## `lmx_stroud_sphere_unit_monomial_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `p` | `@[]int` | [in] the exponents of X(1) through X(N) in the monomial. The exponents P(N) must be nonnegative. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_monomial_nd ( int n , int p [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_monomial_nd`](../math.lm2#L6953):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(input_n input_p)
```

**C implementation:** [stroud_rule.c:25788 (sphere_unit_monomial_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25788)

Source: [lmx_stroud.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-266) · [LMX adapter: math.lm2:6946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6946) · [stroud_rule.c:25821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25821) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:25823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25823)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_686734ce6906027f"></a>
## `lmx_stroud_sphere_unit_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the dimension of the space. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_volume_nd ( int dim_num )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_volume_nd`](../math.lm2#L4905):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(input_dim_num)
```

**C implementation:** [stroud_rule.c:25864 (sphere_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25864)

Source: [lmx_stroud.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-267) · [LMX adapter: math.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4900) · [stroud_rule.c:25909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25909) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_63d6ed83ea9d4736"></a>
## `lmx_stroud_sphere_unit_volume_values`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n_data` | `@int` | Table cursor: initialize to zero, then retain the updated value; zero returned after the last entry marks exhaustion. † |
| `n` | `@int` | [out] the spatial dimension. |
| `volume` | `@double` | [out] the volume of the unit sphere in that dimension. |

```c
void lmx_stroud_sphere_unit_volume_values ( int * n_data , int * n , double * volume )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_sphere_unit_volume_values`](../math.lm2#L7936):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(input_n_data input_n input_volume)
```

**C implementation:** [stroud_rule.c:25943 (sphere_unit_volume_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25943)

Source: [lmx_stroud.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-268) · [LMX adapter: math.lm2:7928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7928) · [stroud_rule.c:26009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26009) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26011)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_26031916c88d5fff"></a>
## `lmx_stroud_sphere_volume_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_volume_2d ( double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_volume_2d`](../math.lm2#L4639):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_volume_2d(input_r)
```

**C implementation:** [stroud_rule.c:26075 (sphere_volume_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26075)

Source: [lmx_stroud.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-269) · [LMX adapter: math.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:26103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26103) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_519591a25f865f06"></a>
## `lmx_stroud_sphere_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_volume_3d ( double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_volume_3d`](../math.lm2#L4644):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_volume_3d(input_r)
```

**C implementation:** [stroud_rule.c:26119 (sphere_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26119)

Source: [lmx_stroud.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-270) · [LMX adapter: math.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4614) · [stroud_rule.c:26147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26147) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6d9280d2623df6ef"></a>
## `lmx_stroud_sphere_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the dimension of the space. |
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_volume_nd ( int dim_num , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_volume_nd`](../math.lm2#L6377):**

```lm2
math.integrate\stroud_rule\lmx_stroud_sphere_volume_nd(input_dim_num input_r)
```

**C implementation:** [stroud_rule.c:26163 (sphere_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26163)

Source: [lmx_stroud.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-271) · [LMX adapter: math.lm2:6370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6370) · [stroud_rule.c:26204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26204) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26206)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_513cecbaf69d35f0"></a>
## `lmx_stroud_square_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_square_sum_func_callback` | [in] the name of the function to be integrated. |
| `center` | `@[]double` | [in] the center of the square. |
| `r` | `double` | [in] the radius of the square. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas of the rule. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas of the rule. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_square_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_square_sum`](../math.lm2#L7663):**

```lm2
math.integrate\stroud_rule\lmx_stroud_square_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:26221 (square_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26221)

Source: [lmx_stroud.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-272) · [LMX adapter: math.lm2:7648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7648) · [stroud_rule.c:26253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26253) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26250) · [stroud_rule.c:26257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26257) · [stroud_rule.c:26255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26255) · [stroud_rule.c:26262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26262) · [stroud_rule.c:26259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26259)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c36fd3100a8ccda2"></a>
## `lmx_stroud_square_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule number. 1, order 1, degree 1 rule. 2, order 4, degree 3, rule. 3, order 9, degree 5 rule. 4, order 12 degree 7 rule, Stroud number C2:7-1. 5, order 13 degree 7 rule, Stroud number C2:7-3. 6, order 64 degree 15 product rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [out] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [out] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_square_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_square_unit_set`](../math.lm2#L7212):**

```lm2
math.integrate\stroud_rule\lmx_stroud_square_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:26291 (square_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26291)

Source: [lmx_stroud.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-274) · [LMX adapter: math.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:26347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26347) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26339) · [stroud_rule.c:26353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26353) · [stroud_rule.c:26351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26351)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4cdb1c8af4b16393"></a>
## `lmx_stroud_square_unit_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule number. 1, a 1 point 1st degree rule. 2, a 4 point 3rd degree rule. 3, a 9 point 5th degree rule. 4, a 12 point 7-th degree rule, Stroud number C2:7-1. 5, a 13 point 7-th degree rule, Stroud number C2:7-3. 6, a 64 point 15-th degree product rule. |

**LMX result type:** `int`.

```c
int lmx_stroud_square_unit_size ( int rule )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_square_unit_size`](../math.lm2#L5194):**

```lm2
math.integrate\stroud_rule\lmx_stroud_square_unit_size(input_rule)
```

<a id="worked-capi_4cdb1c8af4b16393"></a>
**LMX example · `lmx_stroud_square_unit_size`**

Compare the result of `lmx_stroud_square_unit_size` with a threshold of 16, including the boundary.

```lm2
int:
    measured := math.integrate\stroud_rule\lmx_stroud_square_unit_size(rule)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [stroud_rule.c:26573 (square_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26573)

Source: [lmx_stroud.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-276) · [LMX adapter: math.lm2:5172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:26615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26615) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fd3bffe810130ae9"></a>
## `lmx_stroud_square_unit_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_square_unit_sum_func_callback` | [in] the name of the function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights. |

**LMX result type:** `double`.

```c
double lmx_stroud_square_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_square_unit_sum`](../math.lm2#L7679):**

```lm2
math.integrate\stroud_rule\lmx_stroud_square_unit_sum(input_func input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:26663 (square_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26663)

Source: [lmx_stroud.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-277) · [LMX adapter: math.lm2:7668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7668) · [stroud_rule.c:26692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26692) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26695) · [stroud_rule.c:26699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26699) · [stroud_rule.c:26697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26697)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_db077263fe2bcc74"></a>
## `lmx_stroud_subset_gray_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the total set from which subsets will be drawn. |
| `a` | `@[]int` | Binary membership vector of the current subset, updated to the next Gray-code subset by toggling one entry. † |
| `more` | `@int` | Iteration state: set false before the first call; the returned flag indicates whether more vectors or subsets remain. † |
| `ncard` | `@int` | [in] the cardinality of the current set returned. |
| `iadd` | `@int` | [out] the element which was added or removed to the previous subset to generate the current one. Exception: the empty set is returned on the first call, and IADD is set to -1. |

```c
void lmx_stroud_subset_gray_next ( int n , int a [ ] , int * more , int * ncard , int * iadd )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_subset_gray_next`](../math.lm2#L6998):**

```lm2
math.integrate\stroud_rule\lmx_stroud_subset_gray_next(input_n input_a input_more input_ncard input_iadd)
```

**C implementation:** [stroud_rule.c:26724 (subset_gray_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26724)

Source: [lmx_stroud.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-279) · [LMX adapter: math.lm2:6985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6985) · [stroud_rule.c:26791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26791) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26769) · [stroud_rule.c:26778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26778)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_34093cdb29fe3e68"></a>
## `lmx_stroud_tetra_07`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_07_func_callback` | [in] the name of the user supplied function to be integrated. |
| `x` | `@[]double` | [in] the coordinates of the vertices. (argument 1 of the source group `x, y, z`). |
| `y` | `@[]double` | [in] the coordinates of the vertices. (argument 2 of the source group `x, y, z`). |
| `z` | `@[]double` | [in] the coordinates of the vertices. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_07 ( double func ( double x , double y , double z ) , double x [ ] , double y [ ] , double z [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_07`](../math.lm2#L7694):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_07(input_func input_x input_y input_z)
```

**C implementation:** [stroud_rule.c:26844 (tetra_07)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26844)

Source: [lmx_stroud.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-280) · [LMX adapter: math.lm2:7684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7684) · [stroud_rule.c:26889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26889) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26892)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d7f8213cbca89d4b"></a>
## `lmx_stroud_tetra_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_sum_func_callback` | [in] the name of the user supplied function which is to be integrated. |
| `x` | `@[]double` | [in] the vertices. (argument 1 of the source group `x, y, z`). |
| `y` | `@[]double` | [in] the vertices. (argument 2 of the source group `x, y, z`). |
| `z` | `@[]double` | [in] the vertices. (argument 3 of the source group `x, y, z`). |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab, ztab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab, ztab`). |
| `ztab` | `@[]double` | [in] the abscissas. (argument 3 of the source group `xtab, ytab, ztab`). |
| `weight` | `@[]double` | [in] the weights. |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_sum ( double func ( double x , double y , double z ) , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_sum`](../math.lm2#L7716):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_sum(input_func input_x input_y input_z input_order input_xtab input_ytab input_ztab input_weight)
```

**C implementation:** [stroud_rule.c:26979 (tetra_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26979)

Source: [lmx_stroud.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-282) · [LMX adapter: math.lm2:7699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7699) · [stroud_rule.c:27007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27007) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27012) · [stroud_rule.c:27017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27017) · [stroud_rule.c:27010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27010) · [stroud_rule.c:27014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27014)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fff4421576ecd1d0"></a>
## `lmx_stroud_tetra_tproduct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_tproduct_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the basic quadrature rules. ORDER should be between 1 and 9. |
| `x` | `@[]double` | [in] the vertices of the tetrahedron. (argument 1 of the source group `x, y, z`). |
| `y` | `@[]double` | [in] the vertices of the tetrahedron. (argument 2 of the source group `x, y, z`). |
| `z` | `@[]double` | [in] the vertices of the tetrahedron. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_tproduct ( double func ( double x , double y , double z ) , int order , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_tproduct`](../math.lm2#L7733):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_tproduct(input_func input_order input_x input_y input_z)
```

**C implementation:** [stroud_rule.c:27059 (tetra_tproduct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27059)

Source: [lmx_stroud.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-285) · [LMX adapter: math.lm2:7721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7721) · [stroud_rule.c:27104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27104) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27107) · [stroud_rule.c:27110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27110)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_228cc93902b1a2d5"></a>
## `lmx_stroud_tetra_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the index of the rule. 1, order 1, precision 0, Newton Cotes formula #0, Zienkiewicz #1. 2, order 4, precision 1, Newton Cotes formula #1. 3, order 4, precision 2, Zienkiewicz #2. 4, order 10, precision 2, Newton Cotes formula #2 5, order 5, precision 3, Zienkiewicz #3. 6, order 8, precision 3, Newton Cotes formula #3. 7, order 35, precision 4, Newton Cotes formula #4. 8, order 11, precision 4, a Keast rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [out] ZTAB[ORDER], the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [out] ZTAB[ORDER], the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `ztab` | `@[]double` | Output z coordinates of the quadrature nodes in the unit tetrahedron. † |
| `weight` | `@[]double` | [out] the weights. |

```c
void lmx_stroud_tetra_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_tetra_unit_set`](../math.lm2#L7173):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_unit_set(input_rule input_order input_xtab input_ytab input_ztab input_weight)
```

**C implementation:** [stroud_rule.c:27232 (tetra_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27232)

Source: [lmx_stroud.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-288) · [LMX adapter: math.lm2:7160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7160) · [stroud_rule.c:27295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27295) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27285) · [stroud_rule.c:27302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27302) · [stroud_rule.c:27299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27299)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_17bdfe1fcdbaefee"></a>
## `lmx_stroud_tetra_unit_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the index of the rule. 1, order 1, precision 0, Newton Cotes formula #0, Zienkiewicz #1. 2, order 4, precision 1, Newton Cotes formula #1. 3, order 4, precision 2, Zienkiewicz #2. 4, order 10, precision 2, Newton Cotes formula #2 5, order 5, precision 3, Zienkiewicz #3. 6, order 8, precision 3, Newton Cotes formula #3. 7, order 35, precision 4, Newton Cotes formula #4. 8, order 11, precision 4, a Keast rule. |

**LMX result type:** `int`.

```c
int lmx_stroud_tetra_unit_size ( int rule )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_tetra_unit_size`](../math.lm2#L5202):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_unit_size(input_rule)
```

<a id="worked-capi_17bdfe1fcdbaefee"></a>
**LMX example · `lmx_stroud_tetra_unit_size`**

Compare the result of `lmx_stroud_tetra_unit_size` with a threshold of 16, including the boundary.

```lm2
int:
    measured := math.integrate\stroud_rule\lmx_stroud_tetra_unit_size(rule)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [stroud_rule.c:27752 (tetra_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27752)

Source: [lmx_stroud.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-287) · [LMX adapter: math.lm2:5172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:27804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27804) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d6594da25572b01a"></a>
## `lmx_stroud_tetra_unit_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_unit_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab, ztab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab, ztab`). |
| `ztab` | `@[]double` | [in] the abscissas. (argument 3 of the source group `xtab, ytab, ztab`). |
| `weight` | `@[]double` | [in] the weights. |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_unit_sum ( double func ( double x , double y , double z ) , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_unit_sum`](../math.lm2#L7751):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_unit_sum(input_func input_order input_xtab input_ytab input_ztab input_weight)
```

**C implementation:** [stroud_rule.c:27889 (tetra_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27889)

Source: [lmx_stroud.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-290) · [LMX adapter: math.lm2:7738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7738) · [stroud_rule.c:27922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27922) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27925) · [stroud_rule.c:27930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27930) · [stroud_rule.c:27927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27927)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9fcfb641ec13ff33"></a>
## `lmx_stroud_tetra_unit_volume`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_unit_volume ( void )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_unit_volume`](../math.lm2#L7965):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
```

**C implementation:** [stroud_rule.c:27956 (tetra_unit_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27956)

Source: [lmx_stroud.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-292) · [LMX adapter: math.lm2:7940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0a6bdeb3a26cdad1"></a>
## `lmx_stroud_tetra_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@[]double` | [in] the vertices. (argument 1 of the source group `x, y, z`). |
| `y` | `@[]double` | [in] the vertices. (argument 2 of the source group `x, y, z`). |
| `z` | `@[]double` | [in] the vertices. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_volume ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_volume`](../math.lm2#L4869):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tetra_volume(input_x input_y input_z)
```

**C implementation:** [stroud_rule.c:27998 (tetra_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27998)

Source: [lmx_stroud.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-293) · [LMX adapter: math.lm2:4852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4852) · [stroud_rule.c:28024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28024) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c913fc611506bfef"></a>
## `lmx_stroud_torus_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_torus_1_func_callback` | [in] the name of the user supplied function to be integrated. |
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |
| `n` | `int` | [in] defines the degree of the formula used to approximate the integral. |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_1 ( double func ( double x , double y , double z ) , double r1 , double r2 , int n )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_1`](../math.lm2#L7781):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_1(input_func input_r1 input_r2 input_n)
```

**C implementation:** [stroud_rule.c:28041 (torus_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28041)

Source: [lmx_stroud.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-294) · [LMX adapter: math.lm2:7770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7770) · [stroud_rule.c:28080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28080) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28085) · [stroud_rule.c:28083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28083)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0574f5136588a64a"></a>
## `lmx_stroud_torus_14s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_torus_14s_func_callback` | [in] the name of the user function which is to be integrated. |
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_14s ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_14s`](../math.lm2#L7765):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_14s(input_func input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28135 (torus_14s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28135)

Source: [lmx_stroud.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-296) · [LMX adapter: math.lm2:7756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7756) · [stroud_rule.c:28174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28174) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28177)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fca3c2110183fe58"></a>
## `lmx_stroud_torus_5s2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_torus_5s2_func_callback` | [in] the name of the user supplied function to be integrated. |
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_5s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_5s2`](../math.lm2#L7795):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_5s2(input_func input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28238 (torus_5s2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28238)

Source: [lmx_stroud.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-298) · [LMX adapter: math.lm2:7786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7786) · [stroud_rule.c:28277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28277) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28280)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe5bd0d78b5a7ca5"></a>
## `lmx_stroud_torus_6s2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_torus_6s2_func_callback` | [in] the name of the user defined function to be integrated. |
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_6s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_6s2`](../math.lm2#L7808):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_6s2(input_func input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28345 (torus_6s2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28345)

Source: [lmx_stroud.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-300) · [LMX adapter: math.lm2:7800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7800) · [stroud_rule.c:28384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28384) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28387)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_edbef63f63cdb301"></a>
## `lmx_stroud_torus_area_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_area_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_area_3d`](../math.lm2#L4672):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_area_3d(input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28467 (torus_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28467)

Source: [lmx_stroud.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-302) · [LMX adapter: math.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28493) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b5a1f00e7c2d3b84"></a>
## `lmx_stroud_torus_square_14c`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_torus_square_14c_func_callback` | [in] the name of the user supplied function to be integrated. |
| `r1` | `double` | [in] the radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_square_14c ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_square_14c`](../math.lm2#L7822):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_square_14c(input_func input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28509 (torus_square_14c)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28509)

Source: [lmx_stroud.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-303) · [LMX adapter: math.lm2:7813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7813) · [stroud_rule.c:28550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28550) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28553)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_898ca0376dff73c3"></a>
## `lmx_stroud_torus_square_5c2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_torus_square_5c2_func_callback` | [in] the name of the user supplied function to be integrated. |
| `r1` | `double` | [in] the primary radius of the torus. |
| `r2` | `double` | [in] one-half the length of a side of the square cross-section. |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_square_5c2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_square_5c2`](../math.lm2#L7836):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_square_5c2(input_func input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28617 (torus_square_5c2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28617)

Source: [lmx_stroud.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-305) · [LMX adapter: math.lm2:7827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7827) · [stroud_rule.c:28658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28658) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28661) · [stroud_rule.c:28663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28663)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_053e897b2ea2ce93"></a>
## `lmx_stroud_torus_square_area_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_square_area_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_square_area_3d`](../math.lm2#L4678):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_square_area_3d(input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28729 (torus_square_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28729)

Source: [lmx_stroud.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-307) · [LMX adapter: math.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28757) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_51aeec639df46f93"></a>
## `lmx_stroud_torus_square_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_square_volume_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_square_volume_3d`](../math.lm2#L4684):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28773 (torus_square_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28773)

Source: [lmx_stroud.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-308) · [LMX adapter: math.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28801) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7285e9a2c0927a6b"></a>
## `lmx_stroud_torus_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r1` | `double` | [in] the two radii that define the torus. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the two radii that define the torus. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_torus_volume_3d ( double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_torus_volume_3d`](../math.lm2#L4690):**

```lm2
math.integrate\stroud_rule\lmx_stroud_torus_volume_3d(input_r1 input_r2)
```

**C implementation:** [stroud_rule.c:28817 (torus_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28817)

Source: [lmx_stroud.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-309) · [LMX adapter: math.lm2:4648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4648) · [stroud_rule.c:28843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28843) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b6d422f34e77a568"></a>
## `lmx_stroud_triangle_rule_adjust`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xval` | `@[]double` | [in] the coordinates of the nodes. (argument 1 of the source group `xval, yval`). |
| `yval` | `@[]double` | [in] the coordinates of the nodes. (argument 2 of the source group `xval, yval`). |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas for the unit triangle. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas for the unit triangle. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights for the unit triangle. |
| `xtab2` | `@[]double` | [out] the adjusted abscissas. (argument 1 of the source group `xtab2, ytab2`). |
| `ytab2` | `@[]double` | [out] the adjusted abscissas. (argument 2 of the source group `xtab2, ytab2`). |
| `weight2` | `@[]double` | [out] the adjusted weights. |

```c
void lmx_stroud_triangle_rule_adjust ( double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] , double xtab2 [ ] , double ytab2 [ ] , double weight2 [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_triangle_rule_adjust`](../math.lm2#L6099):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(input_xval input_yval input_order input_xtab input_ytab input_weight input_xtab2 input_ytab2 input_weight2)
```

**C implementation:** [stroud_rule.c:28859 (triangle_rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28859)

Source: [lmx_stroud.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-310) · [LMX adapter: math.lm2:6085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6085) · [stroud_rule.c:28904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28904) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28909) · [stroud_rule.c:28916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28916) · [stroud_rule.c:28906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28906) · [stroud_rule.c:28913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28913) · [stroud_rule.c:28902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28902)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_34b7a4f599c158a3"></a>
## `lmx_stroud_triangle_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_sub_func_callback` | [in] the name of the user supplied function to be integrated. |
| `xval` | `@[]double` | [in] the coordinates of the triangle vertices. (argument 1 of the source group `xval, yval`). |
| `yval` | `@[]double` | [in] the coordinates of the triangle vertices. (argument 2 of the source group `xval, yval`). |
| `nsub` | `int` | [in] the number of subdivisions of each side of the input triangle to be made. NSUB = 1 means no subdivisions are made. NSUB = 3 means that each side of the triangle is subdivided into three portions, and that the original triangle is subdivided into NSUB * NSUB triangles. NSUB must be at least 1. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_sub ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ ] , int nsub , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_sub`](../math.lm2#L7860):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_sub(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:28941 (triangle_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28941)

Source: [lmx_stroud.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-313) · [LMX adapter: math.lm2:7841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7841) · [stroud_rule.c:28975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28975) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28980) · [stroud_rule.c:28986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28986) · [stroud_rule.c:28990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28990) · [stroud_rule.c:28988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28988) · [stroud_rule.c:28978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28978)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ec049ef3a0729dca"></a>
## `lmx_stroud_triangle_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `xval` | `@[]double` | [in] the coordinates of the nodes. (argument 1 of the source group `xval, yval`). |
| `yval` | `@[]double` | [in] the coordinates of the nodes. (argument 2 of the source group `xval, yval`). |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_sum ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_sum`](../math.lm2#L7895):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_sum(input_func input_xval input_yval input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:29089 (triangle_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29089)

Source: [lmx_stroud.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-316) · [LMX adapter: math.lm2:7881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7881) · [stroud_rule.c:29123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29123) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29128) · [stroud_rule.c:29132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29132) · [stroud_rule.c:29130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29130) · [stroud_rule.c:29126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29126)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8b1f78284e0ef887"></a>
## `lmx_stroud_triangle_sum_adjusted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_sum_adjusted_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_sum_adjusted ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_sum_adjusted`](../math.lm2#L7876):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(input_func input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:29168 (triangle_sum_adjusted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29168)

Source: [lmx_stroud.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-319) · [LMX adapter: math.lm2:7865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7865) · [stroud_rule.c:29207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29207) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29210) · [stroud_rule.c:29214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29214) · [stroud_rule.c:29212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_bfdfcb41539082bd"></a>
## `lmx_stroud_triangle_unit_product_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the order of the 1D rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [out] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [out] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [out] the weights of the rule. |

```c
void lmx_stroud_triangle_unit_product_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_triangle_unit_product_set`](../math.lm2#L7221):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(input_rule input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:29235 (triangle_unit_product_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29235)

Source: [lmx_stroud.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-321) · [LMX adapter: math.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:29285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29285) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29283) · [stroud_rule.c:29291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29291) · [stroud_rule.c:29289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29289)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_815d8b0d1fb82cd7"></a>
## `lmx_stroud_triangle_unit_product_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the order of the 1D rule. |

**LMX result type:** `int`.

```c
int lmx_stroud_triangle_unit_product_size ( int rule )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_triangle_unit_product_size`](../math.lm2#L5207):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(input_rule)
```

**C implementation:** [stroud_rule.c:29347 (triangle_unit_product_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29347)

Source: [lmx_stroud.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-323) · [LMX adapter: math.lm2:5172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:29387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29387) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1220b55eedb438ac"></a>
## `lmx_stroud_triangle_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the index of the rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [out] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [out] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [out] the weights of the rule. |

```c
void lmx_stroud_triangle_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_triangle_unit_set`](../math.lm2#L7230):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:29402 (triangle_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29402)

Source: [lmx_stroud.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-324) · [LMX adapter: math.lm2:7178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7178) · [stroud_rule.c:29537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29537) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29535) · [stroud_rule.c:29543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29543) · [stroud_rule.c:29541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29541)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_aa91749e92415a8e"></a>
## `lmx_stroud_triangle_unit_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the index of the rule. 1, ORDER = 1, precision 1, Zienkiewicz #1. 2, ORDER = 2, precision 1, (the "vertex rule"). 3, ORDER = 3, precision 2, Strang and Fix formula #1. 4, ORDER = 3, precision 2, Strang and Fix formula #2, Zienkiewicz #2. 5, ORDER = 4, precision 3, Strang and Fix formula #3, Zienkiewicz #3. 6, ORDER = 6, precision 3, Strang and Fix formula #4. 7, ORDER = 6, precision 3, Stroud formula T2:3-1. 8, ORDER = 6, precision 4, Strang and Fix formula #5. 9, ORDER = 7, precision 4, Strang and Fix formula #6. 10, ORDER = 7, precision 5, Strang and Fix formula #7, Stroud formula T2:5-1, Zienkiewicz #4, Schwarz Table 2.2. 11, ORDER = 9, precision 6, Strang and Fix formula #8. 12, ORDER = 12, precision 6, Strang and Fix formula #9. 13, ORDER = 13, precision 7, Strang and Fix formula #10. 14, ORDER = 7, precision ?. 15, ORDER = 16, precision 7, conical product Gauss, Stroud formula T2:7-1. 16, ORDER = 64, precision 15, triangular product Gauss rule. 17, ORDER = 19, precision 8, from CUBTRI, ACM TOMS #584. 18, ORDER = 19, precision 9, from TRIEX, Lyness and Jespersen. 19, ORDER = 28, precision 11, from TRIEX, Lyness and Jespersen. 20, ORDER = 37, precision 13, from ACM TOMS #706. |

**LMX result type:** `int`.

```c
int lmx_stroud_triangle_unit_size ( int rule )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_triangle_unit_size`](../math.lm2#L5223):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_unit_size(input_rule)
```

**C implementation:** [stroud_rule.c:30660 (triangle_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30660)

Source: [lmx_stroud.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-326) · [LMX adapter: math.lm2:5172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5172) · [stroud_rule.c:30731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30731) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_76ff4808627daff9"></a>
## `lmx_stroud_triangle_unit_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_unit_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `@[]double` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `@[]double` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `@[]double` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_unit_sum`](../math.lm2#L7911):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_unit_sum(input_func input_order input_xtab input_ytab input_weight)
```

**C implementation:** [stroud_rule.c:30850 (triangle_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30850)

Source: [lmx_stroud.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-327) · [LMX adapter: math.lm2:7900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7900) · [stroud_rule.c:30879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30879) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:30882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30882) · [stroud_rule.c:30886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30886) · [stroud_rule.c:30884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30884)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_df9cad8b7a94296e"></a>
## `lmx_stroud_triangle_unit_volume`

### Arguments

No arguments.

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_unit_volume ( void )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_unit_volume`](../math.lm2#L7970):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
```

**C implementation:** [stroud_rule.c:30911 (triangle_unit_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30911)

Source: [lmx_stroud.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-329) · [LMX adapter: math.lm2:7940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7940)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ba67fe1070d93816"></a>
## `lmx_stroud_triangle_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@[]double` | [in] the vertices of the triangle. (argument 1 of the source group `x, y`). |
| `y` | `@[]double` | [in] the vertices of the triangle. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_volume ( double x [ 3 ] , double y [ 3 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_volume`](../math.lm2#L4847):**

```lm2
math.integrate\stroud_rule\lmx_stroud_triangle_volume(input_x input_y)
```

**C implementation:** [stroud_rule.c:30957 (triangle_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30957)

Source: [lmx_stroud.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-330) · [LMX adapter: math.lm2:4841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-4841) · [stroud_rule.c:30979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30979) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_53c913ac511ebbec"></a>
## `lmx_stroud_tvec_even`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nt` | `int` | [in] the number of values to compute. |

**LMX result type:** `@double`.

```c
double * lmx_stroud_tvec_even ( int nt )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_tvec_even`](../math.lm2#L5158):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tvec_even(input_nt)
```

<a id="worked-capi_53c913ac511ebbec"></a>
**LMX example · `lmx_stroud_tvec_even`**

Save the address returned by `lmx_stroud_tvec_even` and check it before accessing the data.

```lm2
@double: address := math.integrate\stroud_rule\lmx_stroud_tvec_even(nt)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [stroud_rule.c:30997 (tvec_even)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30997)

Source: [lmx_stroud.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-331) · [LMX adapter: math.lm2:5153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5153) · [stroud_rule.c:31029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31029) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b961159c5b0d5022"></a>
## `lmx_stroud_tvec_even2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nt` | `int` | [in] the number of values to compute. |

**LMX result type:** `@double`.

```c
double * lmx_stroud_tvec_even2 ( int nt )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_tvec_even2`](../math.lm2#L5163):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tvec_even2(input_nt)
```

**C implementation:** [stroud_rule.c:31056 (tvec_even2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31056)

Source: [lmx_stroud.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-332) · [LMX adapter: math.lm2:5153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5153) · [stroud_rule.c:31089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31089) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c04d0a8f01ab0803"></a>
## `lmx_stroud_tvec_even3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nt` | `int` | [in] the number of values to compute. |

**LMX result type:** `@double`.

```c
double * lmx_stroud_tvec_even3 ( int nt )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_tvec_even3`](../math.lm2#L5168):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tvec_even3(input_nt)
```

**C implementation:** [stroud_rule.c:31116 (tvec_even3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31116)

Source: [lmx_stroud.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-333) · [LMX adapter: math.lm2:5153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-5153) · [stroud_rule.c:31148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31148) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_692f4b29891587f9"></a>
## `lmx_stroud_tvec_even_bracket`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nt` | `int` | [in] the number of values to compute. |
| `theta1` | `double` | [in] the limiting angles. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the limiting angles. (argument 2 of the source group `theta1, theta2`). |

**LMX result type:** `@double`.

```c
double * lmx_stroud_tvec_even_bracket ( int nt , double theta1 , double theta2 )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_tvec_even_bracket`](../math.lm2#L6710):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tvec_even_bracket(input_nt input_theta1 input_theta2)
```

**C implementation:** [stroud_rule.c:31182 (tvec_even_bracket)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31182)

Source: [lmx_stroud.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-334) · [LMX adapter: math.lm2:6702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6702) · [stroud_rule.c:31219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31219) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31221)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0422b1d89e5a14c9"></a>
## `lmx_stroud_tvec_even_bracket2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nt` | `int` | [in] the number of values to compute. |
| `theta1` | `double` | [in] the limiting angles. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the limiting angles. (argument 2 of the source group `theta1, theta2`). |

**LMX result type:** `@double`.

```c
double * lmx_stroud_tvec_even_bracket2 ( int nt , double theta1 , double theta2 )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_tvec_even_bracket2`](../math.lm2#L6717):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(input_nt input_theta1 input_theta2)
```

**C implementation:** [stroud_rule.c:31256 (tvec_even_bracket2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31256)

Source: [lmx_stroud.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-335) · [LMX adapter: math.lm2:6702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6702) · [stroud_rule.c:31292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31292) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31294)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fa87ef4031b567f2"></a>
## `lmx_stroud_tvec_even_bracket3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nt` | `int` | [in] the number of values to compute. |
| `theta1` | `double` | [in] the limiting angles. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the limiting angles. (argument 2 of the source group `theta1, theta2`). |

**LMX result type:** `@double`.

```c
double * lmx_stroud_tvec_even_bracket3 ( int nt , double theta1 , double theta2 )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_tvec_even_bracket3`](../math.lm2#L6724):**

```lm2
math.integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(input_nt input_theta1 input_theta2)
```

**C implementation:** [stroud_rule.c:31322 (tvec_even_bracket3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31322)

Source: [lmx_stroud.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-336) · [LMX adapter: math.lm2:6702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-6702) · [stroud_rule.c:31358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31358) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31360)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c132bc5496d5f0bb"></a>
## `lmx_stroud_vec_lex_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the size of the vectors to be used. |
| `base` | `int` | [in] the base to be used. BASE = 2 will give vectors of 0's and 1's, for instance. |
| `a` | `@[]int` | [out] the next vector. |
| `more` | `@int` | Iteration state: set false before the first call; the returned flag indicates whether more vectors or subsets remain. † |

```c
void lmx_stroud_vec_lex_next ( int dim_num , int base , int a [ ] , int * more )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_vec_lex_next`](../math.lm2#L7278):**

```lm2
math.integrate\stroud_rule\lmx_stroud_vec_lex_next(input_dim_num input_base input_a input_more)
```

**C implementation:** [stroud_rule.c:31383 (vec_lex_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31383)

Source: [lmx_stroud.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=en#line-337) · [LMX adapter: math.lm2:7268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-7268) · [stroud_rule.c:31438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31438) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31430) · [stroud_rule.c:31428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31428)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)
