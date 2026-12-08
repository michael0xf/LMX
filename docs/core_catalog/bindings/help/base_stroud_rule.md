# base:stroud_rule — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_dd7e63da60204428"></a>
## `lmx_stroud_ball_f1_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F at the N-vector X. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `double_array_parameter` | [in] the center of the ball. |
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_f1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_f1_nd`](../math.lm2#L6386):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_f1_nd(input_func input_n input_center input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11 (ball_f1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11)

Source: [lmx_stroud.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L8) · [stroud_rule.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L55) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L50) · [stroud_rule.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L53) · [stroud_rule.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98a0cbc63989ff6b"></a>
## `lmx_stroud_ball_f3_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F at the N-vector X. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `double_array_parameter` | [in] the center of the ball. |
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_f3_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_f3_nd`](../math.lm2#L6395):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_f3_nd(input_func input_n input_center input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:171 (ball_f3_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-171)

Source: [lmx_stroud.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L10) · [stroud_rule.c:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L215) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L210) · [stroud_rule.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L213) · [stroud_rule.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L217)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d3dd27267a1c095"></a>
## `lmx_stroud_ball_monomial_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `p` | `int_array_parameter` | [in] the exponents of X(1) through X(N) in the monomial. The exponents must be nonnegative. |
| `r` | `double` | [in] the radius of the ball. |

**LMX result type:** `double`.

```c
double lmx_stroud_ball_monomial_nd ( int n , int p [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_ball_monomial_nd`](../math.lm2#L7090):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_monomial_nd(input_n input_p input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:316 (ball_monomial_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-316)

Source: [lmx_stroud.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L12) · [stroud_rule.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L349) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L351) · [stroud_rule.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L354)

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

**Call shape [`lmx_stroud_ball_unit_07_3d`](../math.lm2#L5434):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:378 (ball_unit_07_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-378)

Source: [lmx_stroud.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L13) · [stroud_rule.c:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L416) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ball_unit_14_3d`](../math.lm2#L5455):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:498 (ball_unit_14_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-498)

Source: [lmx_stroud.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L14) · [stroud_rule.c:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L536) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ball_unit_15_3d`](../math.lm2#L5476):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:638 (ball_unit_15_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-638)

Source: [lmx_stroud.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L15) · [stroud_rule.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L676) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ball_unit_f1_nd`](../math.lm2#L6282):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:746 (ball_unit_f1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-746)

Source: [lmx_stroud.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L16) · [stroud_rule.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L784) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L787)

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

**Call shape [`lmx_stroud_ball_unit_f3_nd`](../math.lm2#L6289):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:896 (ball_unit_f3_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-896)

Source: [lmx_stroud.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L17) · [stroud_rule.c:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L934) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L937)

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
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

Source-grounded example from the component help. Expected result: 4.1887902047863905. Execution: NOT_RUN.

**Call shape [`lmx_stroud_ball_unit_volume_3d`](../math.lm2#L8137):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [stroud_rule.c:1026 (ball_unit_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1026)

Source: [lmx_stroud.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

**Call shape [`lmx_stroud_ball_unit_volume_nd`](../math.lm2#L5297):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1064 (ball_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1064)

Source: [lmx_stroud.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L19) · [stroud_rule.c:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1101) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ball_volume_3d`](../math.lm2#L4792):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_volume_3d(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1136 (ball_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1136)

Source: [lmx_stroud.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L20) · [stroud_rule.c:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1162) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ball_volume_nd`](../math.lm2#L6544):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_volume_nd(input_n input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1178 (ball_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1178)

Source: [lmx_stroud.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L21) · [stroud_rule.c:1215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1215) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1217)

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

**Call shape [`lmx_stroud_c1_geg_monomial_integral`](../math.lm2#L6247):**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(input_alpha input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1232 (c1_geg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1232)

Source: [lmx_stroud.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L22) · [stroud_rule.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1264) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1267)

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

**Call shape [`lmx_stroud_c1_jac_monomial_integral`](../math.lm2#L6235):**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(input_alpha input_beta input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1313 (c1_jac_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1313)

Source: [lmx_stroud.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L23) · [stroud_rule.c:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1339) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1341) · [stroud_rule.c:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1343)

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

**Call shape [`lmx_stroud_c1_leg_monomial_integral`](../math.lm2#L5101):**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1395 (c1_leg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1395)

Source: [lmx_stroud.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L24) · [stroud_rule.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1425) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2d12d70a31307ab8"></a>
## `lmx_stroud_circle_annulus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_annulus_func_callback` | [in] the name of the user supplied function of two variables which is to be integrated. |
| `center` | `double_array_2_parameter` | [in] the center of the circle. |
| `radius1` | `double` | [in] the radii of the circles. (argument 1 of the source group `radius1, radius2`). |
| `radius2` | `double` | [in] the radii of the circles. (argument 2 of the source group `radius1, radius2`). |
| `nr` | `int` | [in] the order of the rule. This quantity specifies the number of distinct radii to use. The number of angles used will be 4*NR, for a total of 4*NR*NR points. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_annulus ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , int nr )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_annulus`](../math.lm2#L7544):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus(input_func input_center input_radius1 input_radius2 input_nr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1455 (circle_annulus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1455)

Source: [lmx_stroud.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L25) · [stroud_rule.c:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1492) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1489) · [stroud_rule.c:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1496) · [stroud_rule.c:1494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1494)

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

**Call shape [`lmx_stroud_circle_annulus_area_2d`](../math.lm2#L4921):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(input_radius1 input_radius2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1575 (circle_annulus_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1575)

Source: [lmx_stroud.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L27) · [stroud_rule.c:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1601) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f97c252d46251905"></a>
## `lmx_stroud_circle_annulus_sector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_annulus_sector_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `double_array_2_parameter` | [in] the center of the circle. |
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

**Call shape [`lmx_stroud_circle_annulus_sector`](../math.lm2#L7569):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector(input_func input_center input_radius1 input_radius2 input_theta1 input_theta2 input_nr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1617 (circle_annulus_sector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1617)

Source: [lmx_stroud.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L28) · [stroud_rule.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1656) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1653) · [stroud_rule.c:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1663) · [stroud_rule.c:1658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1658) · [stroud_rule.c:1660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1660)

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

**Call shape [`lmx_stroud_circle_annulus_sector_area_2d`](../math.lm2#L4938):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(input_radius1 input_radius2 input_theta1 input_theta2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1750 (circle_annulus_sector_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1750)

Source: [lmx_stroud.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L31) · [stroud_rule.c:1778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1778) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1780)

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

**Call shape [`lmx_stroud_circle_area_2d`](../math.lm2#L4797):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_area_2d(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1798 (circle_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1798)

Source: [lmx_stroud.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L33) · [stroud_rule.c:1824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1824) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_circle_cap_area_2d`](../math.lm2#L4949):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1840 (circle_cap_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1840)

Source: [lmx_stroud.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L34) · [stroud_rule.c:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1871)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_22716804c9d869b6"></a>
## `lmx_stroud_circle_cum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_cum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `double_array_2_parameter` | [in] the coordinates of the center of the circle. |
| `radius` | `double` | [in] the radius of the circle. |
| `order` | `int` | [in] the number of points to use. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_cum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int order )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_cum`](../math.lm2#L7585):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_cum(input_func input_center input_radius input_order)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1907 (circle_cum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1907)

Source: [lmx_stroud.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L35) · [stroud_rule.c:1950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1950) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1947) · [stroud_rule.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1955) · [stroud_rule.c:1953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1953)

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
| `ra` | `double_array_parameter` | [out] the R abscissas and weights. (argument 1 of the source group `ra, rw`). |
| `rw` | `double_array_parameter` | [out] the R abscissas and weights. (argument 2 of the source group `ra, rw`). |
| `ta` | `double_array_parameter` | [out] the THETA abscissas and weights. (argument 1 of the source group `ta, tw`). |
| `tw` | `double_array_parameter` | [out] the THETA abscissas and weights. (argument 2 of the source group `ta, tw`). |
| `cw` | `@double` | Receives the quadrature weight of the circle center. † |

```c
void lmx_stroud_circle_rt_set ( int rule , int nr , int nt , int nc , double ra [ ] , double rw [ ] , double ta [ ] , double tw [ ] , double * cw )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_circle_rt_set`](../math.lm2#L7509):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_set(input_rule input_nr input_nt input_nc input_ra input_rw input_ta input_tw input_cw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:1990 (circle_rt_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-1990)

Source: [lmx_stroud.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L37) · [stroud_rule.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2066) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2062) · [stroud_rule.c:2064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2064) · [stroud_rule.c:2070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2070) · [stroud_rule.c:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2060) · [stroud_rule.c:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2072)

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

**Call shape [`lmx_stroud_circle_rt_size`](../math.lm2#L7524):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_size(input_rule input_nr input_nt input_nc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:2265 (circle_rt_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2265)

Source: [lmx_stroud.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L39) · [stroud_rule.c:2342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2342) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2338) · [stroud_rule.c:2340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2340) · [stroud_rule.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2334)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe4463ccaba2852f"></a>
## `lmx_stroud_circle_rt_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_rt_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `double_array_2_parameter` | [in] the center of the circle. |
| `radius` | `double` | [in] the radius of the circle. |
| `nr` | `int` | [in] the number of R abscissas. |
| `ra` | `double_array_parameter` | [in] the R abscissas and weights. (argument 1 of the source group `ra, rw`). |
| `rw` | `double_array_parameter` | [in] the R abscissas and weights. (argument 2 of the source group `ra, rw`). |
| `nt` | `int` | [in] the number of Theta abscissas. |
| `ta` | `double_array_parameter` | [in] the THETA abscissas and weights. (argument 1 of the source group `ta, tw`). |
| `tw` | `double_array_parameter` | [in] the THETA abscissas and weights. (argument 2 of the source group `ta, tw`). |
| `zw` | `double` | [in] the weight to use for the center. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_rt_sum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int nr , double ra [ ] , double rw [ ] , int nt , double ta [ ] , double tw [ ] , double zw )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_rt_sum`](../math.lm2#L7613):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_sum(input_func input_center input_radius input_nr input_ra input_rw input_nt input_ta input_tw input_zw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:2411 (circle_rt_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2411)

Source: [lmx_stroud.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L40) · [stroud_rule.c:2451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2451) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2448) · [stroud_rule.c:2455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2455) · [stroud_rule.c:2459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2459) · [stroud_rule.c:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2457) · [stroud_rule.c:2453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2453) · [stroud_rule.c:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2461) · [stroud_rule.c:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_23aced4951d3a3e5"></a>
## `lmx_stroud_circle_sector`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_sector_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `double_array_2_parameter` | [in] the center of the circle. |
| `radius` | `double` | [in] the radius of the circle. |
| `theta1` | `double` | [in] the angles defining the sector. The sector is measured from THETA1 to THETA2. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles defining the sector. The sector is measured from THETA1 to THETA2. (argument 2 of the source group `theta1, theta2`). |
| `nr` | `int` | [in] the number of radial values used in the approximation of the integral. NR must be at least 1. Higher values improve the accuracy of the integration, at the cost of more function evaluations. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius , double theta1 , double theta2 , int nr )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_sector`](../math.lm2#L7636):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_sector(input_func input_center input_radius input_theta1 input_theta2 input_nr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:2507 (circle_sector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2507)

Source: [lmx_stroud.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L43) · [stroud_rule.c:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2538) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2535) · [stroud_rule.c:2545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2545) · [stroud_rule.c:2540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2540) · [stroud_rule.c:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2542)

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

**Call shape [`lmx_stroud_circle_sector_area_2d`](../math.lm2#L4892):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(input_r input_theta1 input_theta2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:2632 (circle_sector_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2632)

Source: [lmx_stroud.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L45) · [stroud_rule.c:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2659) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2661)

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

**Call shape [`lmx_stroud_circle_triangle_area_2d`](../math.lm2#L4901):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(input_r input_theta1 input_theta2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:2677 (circle_triangle_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2677)

Source: [lmx_stroud.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L46) · [stroud_rule.c:2708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2708) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2710)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_609bf4e9a98107e9"></a>
## `lmx_stroud_circle_xy_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. 1, 1 point 1-st degree; 2, 4 point 3-rd degree, Stroud S2:3-1; 3, 4 point 3-rd degree, Lether #1; 4, 4 point 3-rd degree, Stroud S2:3-2; 5, 5 point 3-rd degree; 6, 7 point 5-th degree; 7, 9 point 5-th degree; 8, 9 point 5-th degree, Lether #2; 9, 12 point 7-th degree; 10, 16 point 7-th degree, Lether #3; 11, 21 point 9-th degree, Stroud S2:9-3; 12, 25 point 9-th degree, Lether #4 (after correcting error); 13, 64 point 15-th degree Gauss product rule. |
| `order` | `int` | [in] the order of the desired rule. |
| `xtab` | `double_array_parameter` | [out] the abscissas of the rule. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [out] the abscissas of the rule. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [out] the ORDER weights of the rule. |

```c
void lmx_stroud_circle_xy_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_circle_xy_set`](../math.lm2#L7310):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_set(input_rule input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:2727 (circle_xy_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-2727)

Source: [lmx_stroud.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L47) · [stroud_rule.c:2788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2788) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2773) · [stroud_rule.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2795) · [stroud_rule.c:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2792)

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

**Call shape [`lmx_stroud_circle_xy_size`](../math.lm2#L5371):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_size(input_rule)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3341 (circle_xy_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3341)

Source: [lmx_stroud.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L49) · [stroud_rule.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1b6cf91ad3eba4fc"></a>
## `lmx_stroud_circle_xy_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_circle_xy_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `double_array_2_parameter` | [in] the coordinates of the center of the circle. |
| `r` | `double` | [in] the radius of the circle. |
| `order` | `int` | [in] the order of the rule. The rule is assumed to be defined on the unit circle. |
| `xtab` | `double_array_parameter` | [in] the XY coordinates of the abscissas of the quadrature rule for the unit circle. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the XY coordinates of the abscissas of the quadrature rule for the unit circle. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_circle_xy_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_circle_xy_sum`](../math.lm2#L7660):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3473 (circle_xy_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3473)

Source: [lmx_stroud.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L50) · [stroud_rule.c:3503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3503) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3500) · [stroud_rule.c:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3508) · [stroud_rule.c:3506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3506) · [stroud_rule.c:3514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3514) · [stroud_rule.c:3511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e69f21b031d76d1d"></a>
## `lmx_stroud_cn_geg_00_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_geg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_00_1`](../math.lm2#L6948):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1(input_n input_alpha input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3543 (cn_geg_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3543)

Source: [lmx_stroud.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L52) · [stroud_rule.c:3579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3579) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3577) · [stroud_rule.c:3582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3582) · [stroud_rule.c:3588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3588) · [stroud_rule.c:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3586)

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

**Call shape [`lmx_stroud_cn_geg_00_1_size`](../math.lm2#L6497):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3620 (cn_geg_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3620)

Source: [lmx_stroud.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L53) · [stroud_rule.c:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3656) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3654)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_792c48473feaf000"></a>
## `lmx_stroud_cn_geg_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_geg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_01_1`](../math.lm2#L6957):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1(input_n input_alpha input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3680 (cn_geg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3680)

Source: [lmx_stroud.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L54) · [stroud_rule.c:3716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3716) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3714) · [stroud_rule.c:3719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3719) · [stroud_rule.c:3725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3725) · [stroud_rule.c:3723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3723)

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

**Call shape [`lmx_stroud_cn_geg_01_1_size`](../math.lm2#L6503):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3767 (cn_geg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3767)

Source: [lmx_stroud.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L55) · [stroud_rule.c:3803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3803) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3801)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_71c7da98339021d0"></a>
## `lmx_stroud_cn_geg_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_geg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_02_xiu`](../math.lm2#L6966):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(input_n input_alpha input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3827 (cn_geg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3827)

Source: [lmx_stroud.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L56) · [stroud_rule.c:3872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3872) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3870) · [stroud_rule.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3875) · [stroud_rule.c:3881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3881) · [stroud_rule.c:3879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3879)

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

**Call shape [`lmx_stroud_cn_geg_02_xiu_size`](../math.lm2#L6509):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:3948 (cn_geg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-3948)

Source: [lmx_stroud.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L57) · [stroud_rule.c:3993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3993) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3991)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f96b3e082d5727d6"></a>
## `lmx_stroud_cn_geg_03_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the parameter. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_geg_03_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_geg_03_xiu`](../math.lm2#L6975):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(input_n input_alpha input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4017 (cn_geg_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4017)

Source: [lmx_stroud.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L58) · [stroud_rule.c:4062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4062) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4060) · [stroud_rule.c:4065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4065) · [stroud_rule.c:4071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4071) · [stroud_rule.c:4069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4069)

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

**Call shape [`lmx_stroud_cn_geg_03_xiu_size`](../math.lm2#L6515):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4127 (cn_geg_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4127)

Source: [lmx_stroud.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L59) · [stroud_rule.c:4172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4172) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4170)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ea9c2af2fcfcb492"></a>
## `lmx_stroud_cn_geg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of (1-X). -1.0 < ALPHA. |
| `expon` | `int_array_parameter` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_cn_geg_monomial_integral ( int n , double alpha , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cn_geg_monomial_integral`](../math.lm2#L6918):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(input_n input_alpha input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4196 (cn_geg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4196)

Source: [lmx_stroud.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L60) · [stroud_rule.c:4231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4231) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4234) · [stroud_rule.c:4229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4229)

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
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_jac_00_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_jac_00_1`](../math.lm2#L6882):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1(input_n input_alpha input_beta input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4264 (cn_jac_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4264)

Source: [lmx_stroud.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L61) · [stroud_rule.c:4301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4301) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4299) · [stroud_rule.c:4304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4304) · [stroud_rule.c:4310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4310) · [stroud_rule.c:4308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4308)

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

**Call shape [`lmx_stroud_cn_jac_00_1_size`](../math.lm2#L6764):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(input_n input_alpha input_beta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4350 (cn_jac_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4350)

Source: [lmx_stroud.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L63) · [stroud_rule.c:4386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4384)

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
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_jac_01_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_jac_01_1`](../math.lm2#L6893):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1(input_n input_alpha input_beta input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4418 (cn_jac_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4418)

Source: [lmx_stroud.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L64) · [stroud_rule.c:4455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4455) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4453) · [stroud_rule.c:4458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4458) · [stroud_rule.c:4464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4464) · [stroud_rule.c:4462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4462)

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

**Call shape [`lmx_stroud_cn_jac_01_1_size`](../math.lm2#L6772):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(input_n input_alpha input_beta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4514 (cn_jac_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4514)

Source: [lmx_stroud.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L66) · [stroud_rule.c:4550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4550) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4548)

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
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_jac_02_xiu ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_jac_02_xiu`](../math.lm2#L6904):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(input_n input_alpha input_beta input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4582 (cn_jac_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4582)

Source: [lmx_stroud.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L69) · [stroud_rule.c:4628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4628) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4626) · [stroud_rule.c:4631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4631) · [stroud_rule.c:4637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4637) · [stroud_rule.c:4635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4635)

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

**Call shape [`lmx_stroud_cn_jac_02_xiu_size`](../math.lm2#L6780):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(input_n input_alpha input_beta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4713 (cn_jac_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4713)

Source: [lmx_stroud.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L71) · [stroud_rule.c:4758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4758) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4756)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_49f70a3a7bfc106c"></a>
## `lmx_stroud_cn_jac_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of (1-X) in the weight factor. |
| `beta` | `double` | [in] the exponent of (1+X) in the weight factor. |
| `expon` | `int_array_parameter` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_cn_jac_monomial_integral ( int n , double alpha , double beta , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cn_jac_monomial_integral`](../math.lm2#L6862):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(input_n input_alpha input_beta input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4790 (cn_jac_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4790)

Source: [lmx_stroud.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L67) · [stroud_rule.c:4820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4820) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4822) · [stroud_rule.c:4824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4824) · [stroud_rule.c:4818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4818)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b776effc8a3c2eeb"></a>
## `lmx_stroud_cn_leg_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_leg_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_01_1`](../math.lm2#L7123):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4846 (cn_leg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4846)

Source: [lmx_stroud.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L72) · [stroud_rule.c:4878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4878) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4880) · [stroud_rule.c:4886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4886) · [stroud_rule.c:4884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4884)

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

**Call shape [`lmx_stroud_cn_leg_01_1_size`](../math.lm2#L5152):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4910 (cn_leg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4910)

Source: [lmx_stroud.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L73) · [stroud_rule.c:4942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4942) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cbe61848e0d74b3f"></a>
## `lmx_stroud_cn_leg_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_leg_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_02_xiu`](../math.lm2#L7131):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:4957 (cn_leg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-4957)

Source: [lmx_stroud.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L74) · [stroud_rule.c:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4998) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5000) · [stroud_rule.c:5006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5006) · [stroud_rule.c:5004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5004)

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

**Call shape [`lmx_stroud_cn_leg_02_xiu_size`](../math.lm2#L5157):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5066 (cn_leg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5066)

Source: [lmx_stroud.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L75) · [stroud_rule.c:5107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5107) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d2b38adde2fa606"></a>
## `lmx_stroud_cn_leg_03_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_leg_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_03_1`](../math.lm2#L7139):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5122 (cn_leg_03_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5122)

Source: [lmx_stroud.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L76) · [stroud_rule.c:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5167) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5169) · [stroud_rule.c:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5175) · [stroud_rule.c:5173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5173)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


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

**Call shape [`lmx_stroud_cn_leg_03_1_size`](../math.lm2#L5162):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5227 (cn_leg_03_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5227)

Source: [lmx_stroud.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L77) · [stroud_rule.c:5269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5269) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1cad0adb909f1205"></a>
## `lmx_stroud_cn_leg_03_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_leg_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_03_xiu`](../math.lm2#L7147):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5284 (cn_leg_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5284)

Source: [lmx_stroud.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L78) · [stroud_rule.c:5325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5325) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5327) · [stroud_rule.c:5333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5333) · [stroud_rule.c:5331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5331)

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

**Call shape [`lmx_stroud_cn_leg_03_xiu_size`](../math.lm2#L5167):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5383 (cn_leg_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5383)

Source: [lmx_stroud.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L79) · [stroud_rule.c:5424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5424) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b9557d07e5b3d1a1"></a>
## `lmx_stroud_cn_leg_05_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. N must be 4, 5, or 6. |
| `option` | `int` | [in] is only used in case N = 4 or 5. In that case, OPTION should be 1 or 2 to select the two available variants of the rule. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_leg_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_05_1`](../math.lm2#L7439):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1(input_n input_option input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5439 (cn_leg_05_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5439)

Source: [lmx_stroud.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L80) · [stroud_rule.c:5481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5481) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5488) · [stroud_rule.c:5484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5484) · [stroud_rule.c:5494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5494) · [stroud_rule.c:5492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5492)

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

**Call shape [`lmx_stroud_cn_leg_05_1_size`](../math.lm2#L5172):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5662 (cn_leg_05_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5662)

Source: [lmx_stroud.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L81) · [stroud_rule.c:5704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5704) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9ef9a454ae21c815"></a>
## `lmx_stroud_cn_leg_05_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. N must be at least 2. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_cn_leg_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cn_leg_05_2`](../math.lm2#L7155):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5719 (cn_leg_05_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5719)

Source: [lmx_stroud.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L82) · [stroud_rule.c:5761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5761) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5764) · [stroud_rule.c:5770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5770) · [stroud_rule.c:5768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5768)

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

**Call shape [`lmx_stroud_cn_leg_05_2_size`](../math.lm2#L5177):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5875 (cn_leg_05_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5875)

Source: [lmx_stroud.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L83) · [stroud_rule.c:5917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5917) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_47f8576b21f5750a"></a>
## `lmx_stroud_cn_leg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `expon` | `int_array_parameter` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_cn_leg_monomial_integral ( int n , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_cn_leg_monomial_integral`](../math.lm2#L7025):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(input_n input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5932 (cn_leg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5932)

Source: [lmx_stroud.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L84) · [stroud_rule.c:5964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5964) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5962)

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

**Call shape [`lmx_stroud_cone_unit_3d`](../math.lm2#L5557):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cone_unit_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:5986 (cone_unit_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-5986)

Source: [lmx_stroud.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L85) · [stroud_rule.c:6030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6030) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_cone_volume_3d`](../math.lm2#L4955):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cone_volume_3d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6143 (cone_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6143)

Source: [lmx_stroud.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L86) · [stroud_rule.c:6167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6167) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6165)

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

**Call shape [`lmx_stroud_cube_shell_nd`](../math.lm2#L6449):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_shell_nd(input_func input_n input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6183 (cube_shell_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6183)

Source: [lmx_stroud.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L87) · [stroud_rule.c:6222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6222) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6225) · [stroud_rule.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6227)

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

**Call shape [`lmx_stroud_cube_shell_volume_nd`](../math.lm2#L6795):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(input_n input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6297 (cube_shell_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6297)

Source: [lmx_stroud.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L89) · [stroud_rule.c:6323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6323) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6325)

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

**Call shape [`lmx_stroud_cube_unit_3d`](../math.lm2#L5578):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6344 (cube_unit_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6344)

Source: [lmx_stroud.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L90) · [stroud_rule.c:6386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_908f661e789c0d11"></a>
## `lmx_stroud_cube_unit_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `qa` | `double_array_parameter` | [out] two sets of estimates for the integral. The QB entries are obtained from the QA entries by Richardson extrapolation, and QB(K) is the best estimate for the integral. (argument 1 of the source group `qa, qb`). |
| `qb` | `double_array_parameter` | [out] two sets of estimates for the integral. The QB entries are obtained from the QA entries by Richardson extrapolation, and QB(K) is the best estimate for the integral. (argument 2 of the source group `qa, qb`). |
| `n` | `int` | [in] the dimension of the cube. |
| `k` | `int` | [in] the highest order of integration, and the order of Richardson extrapolation. K can be no greater than 10. |

```c
void lmx_stroud_cube_unit_nd ( double func ( int n , double x [ ] ) , double qa [ ] , double qb [ ] , int n , int k )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_cube_unit_nd`](../math.lm2#L6269):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_nd(input_func input_qa input_qb input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6423 (cube_unit_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6423)

Source: [lmx_stroud.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L91) · [stroud_rule.c:6468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6468) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6473) · [stroud_rule.c:6471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6471) · [stroud_rule.c:6478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6478)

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

**Call shape [`lmx_stroud_cube_unit_volume_nd`](../math.lm2#L5302):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6573 (cube_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6573)

Source: [lmx_stroud.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L93) · [stroud_rule.c:6599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6599) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ellipse_area_2d`](../math.lm2#L4828):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_area_2d(input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6615 (ellipse_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6615)

Source: [lmx_stroud.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L94) · [stroud_rule.c:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6641) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ellipse_circumference_2d`](../math.lm2#L4834):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6657 (ellipse_circumference_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6657)

Source: [lmx_stroud.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L95) · [stroud_rule.c:6707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6707) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ellipse_eccentricity_2d`](../math.lm2#L4840):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6754 (ellipse_eccentricity_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6754)

Source: [lmx_stroud.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L96) · [stroud_rule.c:6780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6780) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_ellipsoid_volume_3d`](../math.lm2#L4877):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(input_r1 input_r2 input_r3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6807 (ellipsoid_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6807)

Source: [lmx_stroud.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L97) · [stroud_rule.c:6840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6840) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_17888aa5a879320f"></a>
## `lmx_stroud_en_r2_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_01_1`](../math.lm2#L7163):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_01_1(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6856 (en_r2_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6856)

Source: [lmx_stroud.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L99) · [stroud_rule.c:6896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6896) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6898) · [stroud_rule.c:6904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6904) · [stroud_rule.c:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6902)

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

**Call shape [`lmx_stroud_en_r2_01_1_size`](../math.lm2#L5182):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6925 (en_r2_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6925)

Source: [lmx_stroud.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L98) · [stroud_rule.c:6959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6959) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c567f3e65d243d98"></a>
## `lmx_stroud_en_r2_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_02_xiu`](../math.lm2#L7171):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:6974 (en_r2_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-6974)

Source: [lmx_stroud.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L101) · [stroud_rule.c:7015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7015) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7017) · [stroud_rule.c:7023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7023) · [stroud_rule.c:7021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7021)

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

**Call shape [`lmx_stroud_en_r2_02_xiu_size`](../math.lm2#L5187):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7081 (en_r2_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7081)

Source: [lmx_stroud.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L100) · [stroud_rule.c:7114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7114) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98a32c2f5121d91a"></a>
## `lmx_stroud_en_r2_03_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_03_1`](../math.lm2#L7179):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_1(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7129 (en_r2_03_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7129)

Source: [lmx_stroud.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L103) · [stroud_rule.c:7169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7169) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7171) · [stroud_rule.c:7177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7177) · [stroud_rule.c:7175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7175)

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

**Call shape [`lmx_stroud_en_r2_03_1_size`](../math.lm2#L5192):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7212 (en_r2_03_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7212)

Source: [lmx_stroud.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L102) · [stroud_rule.c:7246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7246) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_52647cba0eabab94"></a>
## `lmx_stroud_en_r2_03_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_03_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_03_2`](../math.lm2#L7187):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_2(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7261 (en_r2_03_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7261)

Source: [lmx_stroud.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L105) · [stroud_rule.c:7301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7301) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7303) · [stroud_rule.c:7309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7309) · [stroud_rule.c:7307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7307)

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

**Call shape [`lmx_stroud_en_r2_03_2_size`](../math.lm2#L5197):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7367 (en_r2_03_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7367)

Source: [lmx_stroud.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L104) · [stroud_rule.c:7401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7401) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f6f5e2bc311479f6"></a>
## `lmx_stroud_en_r2_03_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_03_xiu`](../math.lm2#L7195):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7416 (en_r2_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7416)

Source: [lmx_stroud.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L106) · [stroud_rule.c:7457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7457) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7459) · [stroud_rule.c:7465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7465) · [stroud_rule.c:7463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7463)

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

**Call shape [`lmx_stroud_en_r2_03_xiu_size`](../math.lm2#L5202):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7507 (en_r2_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7507)

Source: [lmx_stroud.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L107) · [stroud_rule.c:7548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7548) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8ccec4fb63a43774"></a>
## `lmx_stroud_en_r2_05_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 2 <= N <= 7. |
| `option` | `int` | [in] selects option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_1`](../math.lm2#L7448):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_1(input_n input_option input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7563 (en_r2_05_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7563)

Source: [lmx_stroud.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L109) · [stroud_rule.c:7614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7614) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7619) · [stroud_rule.c:7617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7617) · [stroud_rule.c:7625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7625) · [stroud_rule.c:7623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7623)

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

**Call shape [`lmx_stroud_en_r2_05_1_size`](../math.lm2#L5207):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7842 (en_r2_05_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7842)

Source: [lmx_stroud.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L108) · [stroud_rule.c:7876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7876) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_148bc8672ed345c8"></a>
## `lmx_stroud_en_r2_05_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_2`](../math.lm2#L7203):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_2(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:7891 (en_r2_05_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-7891)

Source: [lmx_stroud.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L111) · [stroud_rule.c:7931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7931) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7933) · [stroud_rule.c:7939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7939) · [stroud_rule.c:7937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7937)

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

**Call shape [`lmx_stroud_en_r2_05_2_size`](../math.lm2#L5212):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8012 (en_r2_05_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8012)

Source: [lmx_stroud.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L110) · [stroud_rule.c:8046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8046) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_24535b1adbda406e"></a>
## `lmx_stroud_en_r2_05_3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_3 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_3`](../math.lm2#L7211):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_3(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8061 (en_r2_05_3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8061)

Source: [lmx_stroud.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L113) · [stroud_rule.c:8103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8103) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8106) · [stroud_rule.c:8112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8112) · [stroud_rule.c:8110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8110)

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

**Call shape [`lmx_stroud_en_r2_05_3_size`](../math.lm2#L5217):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8194 (en_r2_05_3_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8194)

Source: [lmx_stroud.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L112) · [stroud_rule.c:8228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8228) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8afeefe2beb54ab2"></a>
## `lmx_stroud_en_r2_05_4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_4 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_4`](../math.lm2#L7219):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_4(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8243 (en_r2_05_4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8243)

Source: [lmx_stroud.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L115) · [stroud_rule.c:8283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8283) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8285) · [stroud_rule.c:8291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8291) · [stroud_rule.c:8289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8289)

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

**Call shape [`lmx_stroud_en_r2_05_4_size`](../math.lm2#L5222):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8364 (en_r2_05_4_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8364)

Source: [lmx_stroud.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L114) · [stroud_rule.c:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8398) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6d92c734d6d36a58"></a>
## `lmx_stroud_en_r2_05_5`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_5 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_5`](../math.lm2#L7227):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_5(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8413 (en_r2_05_5)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8413)

Source: [lmx_stroud.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L117) · [stroud_rule.c:8456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8456) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8458) · [stroud_rule.c:8464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8464) · [stroud_rule.c:8462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8462)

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

**Call shape [`lmx_stroud_en_r2_05_5_size`](../math.lm2#L5227):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8561 (en_r2_05_5_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8561)

Source: [lmx_stroud.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L116) · [stroud_rule.c:8595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8595) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4771dc46dacec44a"></a>
## `lmx_stroud_en_r2_05_6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 5 <= N. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_05_6 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_05_6`](../math.lm2#L7235):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_6(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8610 (en_r2_05_6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8610)

Source: [lmx_stroud.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L119) · [stroud_rule.c:8652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8652) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8655) · [stroud_rule.c:8661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8661) · [stroud_rule.c:8659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8659)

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

**Call shape [`lmx_stroud_en_r2_05_6_size`](../math.lm2#L5232):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8778 (en_r2_05_6_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8778)

Source: [lmx_stroud.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L118) · [stroud_rule.c:8812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8812) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_906238075cd2e91c"></a>
## `lmx_stroud_en_r2_07_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. N = 3, 4, 6 or 7. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_07_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_07_1`](../math.lm2#L7457):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_1(input_n input_option input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:8827 (en_r2_07_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-8827)

Source: [lmx_stroud.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L121) · [stroud_rule.c:8873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8878) · [stroud_rule.c:8876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8876) · [stroud_rule.c:8884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8884) · [stroud_rule.c:8882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8882)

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

**Call shape [`lmx_stroud_en_r2_07_1_size`](../math.lm2#L5237):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:9044 (en_r2_07_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9044)

Source: [lmx_stroud.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L120) · [stroud_rule.c:9078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9078) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cc261d05297fb562"></a>
## `lmx_stroud_en_r2_07_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_07_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_07_2`](../math.lm2#L7243):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_2(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:9093 (en_r2_07_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9093)

Source: [lmx_stroud.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L123) · [stroud_rule.c:9144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9144) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9147) · [stroud_rule.c:9153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9153) · [stroud_rule.c:9151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9151)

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

**Call shape [`lmx_stroud_en_r2_07_2_size`](../math.lm2#L5242):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:9320 (en_r2_07_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9320)

Source: [lmx_stroud.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L122) · [stroud_rule.c:9354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9354) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c3ed75496d716a88"></a>
## `lmx_stroud_en_r2_07_3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N <= 6. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_07_3 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_07_3`](../math.lm2#L7466):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_3(input_n input_option input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:9369 (en_r2_07_3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9369)

Source: [lmx_stroud.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L125) · [stroud_rule.c:9430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9430) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9435) · [stroud_rule.c:9433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9433) · [stroud_rule.c:9441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9441) · [stroud_rule.c:9439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9439)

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

**Call shape [`lmx_stroud_en_r2_07_3_size`](../math.lm2#L5247):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:9700 (en_r2_07_3_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9700)

Source: [lmx_stroud.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L124) · [stroud_rule.c:9734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9734) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_81b97906a7509ec2"></a>
## `lmx_stroud_en_r2_09_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N <= 6. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_09_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_09_1`](../math.lm2#L7475):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_09_1(input_n input_option input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:9749 (en_r2_09_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-9749)

Source: [lmx_stroud.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L127) · [stroud_rule.c:9802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9802) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9807) · [stroud_rule.c:9805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9805) · [stroud_rule.c:9813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9813) · [stroud_rule.c:9811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9811)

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

**Call shape [`lmx_stroud_en_r2_09_1_size`](../math.lm2#L5252):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:10290 (en_r2_09_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10290)

Source: [lmx_stroud.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L126) · [stroud_rule.c:10324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10324) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c6701baf8424a524"></a>
## `lmx_stroud_en_r2_11_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. 3 <= N <= 5. |
| `option` | `int` | [in] chooses rule option 1 or 2. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_en_r2_11_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_en_r2_11_1`](../math.lm2#L7484):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_11_1(input_n input_option input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:10343 (en_r2_11_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-10343)

Source: [lmx_stroud.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L129) · [stroud_rule.c:10397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10397) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:10402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10402) · [stroud_rule.c:10400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10400) · [stroud_rule.c:10408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10408) · [stroud_rule.c:10406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10406)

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

**Call shape [`lmx_stroud_en_r2_11_1_size`](../math.lm2#L5257):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11547 (en_r2_11_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11547)

Source: [lmx_stroud.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L128) · [stroud_rule.c:11582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11582) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a23250b88bb97457"></a>
## `lmx_stroud_en_r2_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `int_array_parameter` | [in] the polynomial exponents. 0 <= ALPHA[*]. |

**LMX result type:** `double`.

```c
double lmx_stroud_en_r2_monomial_integral ( int n , int alpha [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_en_r2_monomial_integral`](../math.lm2#L7014):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11602 (en_r2_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11602)

Source: [lmx_stroud.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L130) · [stroud_rule.c:11647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11647) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11645)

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

**Call shape [`lmx_stroud_ep1_glg_monomial_integral`](../math.lm2#L6486):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(input_expon input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11689 (ep1_glg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11689)

Source: [lmx_stroud.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L131) · [stroud_rule.c:11722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11722) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11719)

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

**Call shape [`lmx_stroud_ep1_lag_monomial_integral`](../math.lm2#L5106):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11741 (ep1_lag_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11741)

Source: [lmx_stroud.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L132) · [stroud_rule.c:11771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11771) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d687654142b67731"></a>
## `lmx_stroud_epn_glg_00_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_epn_glg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_glg_00_1`](../math.lm2#L6984):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1(input_n input_alpha input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11787 (epn_glg_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11787)

Source: [lmx_stroud.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L133) · [stroud_rule.c:11822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11822) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11820) · [stroud_rule.c:11825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11825) · [stroud_rule.c:11831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11831) · [stroud_rule.c:11829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11829)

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

**Call shape [`lmx_stroud_epn_glg_00_1_size`](../math.lm2#L6521):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11868 (epn_glg_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11868)

Source: [lmx_stroud.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L134) · [stroud_rule.c:11903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11903) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11901)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c2c387d25b1e8a37"></a>
## `lmx_stroud_epn_glg_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_epn_glg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_glg_01_1`](../math.lm2#L6993):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1(input_n input_alpha input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:11927 (epn_glg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-11927)

Source: [lmx_stroud.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L135) · [stroud_rule.c:11962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11962) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11960) · [stroud_rule.c:11965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11965) · [stroud_rule.c:11971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11971) · [stroud_rule.c:11969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11969)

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

**Call shape [`lmx_stroud_epn_glg_01_1_size`](../math.lm2#L6527):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12013 (epn_glg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12013)

Source: [lmx_stroud.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L136) · [stroud_rule.c:12048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12048) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12046)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9ac5c1040a023ff1"></a>
## `lmx_stroud_epn_glg_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_epn_glg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_glg_02_xiu`](../math.lm2#L7002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(input_n input_alpha input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12072 (epn_glg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12072)

Source: [lmx_stroud.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L137) · [stroud_rule.c:12116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12116) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12114) · [stroud_rule.c:12119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12119) · [stroud_rule.c:12125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12125) · [stroud_rule.c:12123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12123)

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

**Call shape [`lmx_stroud_epn_glg_02_xiu_size`](../math.lm2#L6533):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(input_n input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12193 (epn_glg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12193)

Source: [lmx_stroud.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L138) · [stroud_rule.c:12237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12237) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12235)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4833be718d34293e"></a>
## `lmx_stroud_epn_glg_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `expon` | `int_array_parameter` | [in] the exponents. |
| `alpha` | `double` | [in] the exponent of X in the weight function. -1.0 < ALPHA. |

**LMX result type:** `double`.

```c
double lmx_stroud_epn_glg_monomial_integral ( int n , int expon [ ] , double alpha )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_epn_glg_monomial_integral`](../math.lm2#L7077):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(input_n input_expon input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12261 (epn_glg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12261)

Source: [lmx_stroud.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L139) · [stroud_rule.c:12297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12297) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12295) · [stroud_rule.c:12293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12293)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_50fda1e14f50a70f"></a>
## `lmx_stroud_epn_lag_00_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_epn_lag_00_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_lag_00_1`](../math.lm2#L7251):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12320 (epn_lag_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12320)

Source: [lmx_stroud.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L140) · [stroud_rule.c:12353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12353) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12355) · [stroud_rule.c:12361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12361) · [stroud_rule.c:12359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12359)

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

**Call shape [`lmx_stroud_epn_lag_00_1_size`](../math.lm2#L5262):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12390 (epn_lag_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12390)

Source: [lmx_stroud.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L141) · [stroud_rule.c:12423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12423) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c09ff87ac4bdb54f"></a>
## `lmx_stroud_epn_lag_01_1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_epn_lag_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_lag_01_1`](../math.lm2#L7259):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12438 (epn_lag_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12438)

Source: [lmx_stroud.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L142) · [stroud_rule.c:12471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12471) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12473) · [stroud_rule.c:12479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12479) · [stroud_rule.c:12477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12477)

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

**Call shape [`lmx_stroud_epn_lag_01_1_size`](../math.lm2#L5267):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12513 (epn_lag_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12513)

Source: [lmx_stroud.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L143) · [stroud_rule.c:12546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12546) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6fe157419b928b12"></a>
## `lmx_stroud_epn_lag_02_xiu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `o` | `int` | [in] the order. |
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_epn_lag_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_epn_lag_02_xiu`](../math.lm2#L7267):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(input_n input_o input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12561 (epn_lag_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12561)

Source: [lmx_stroud.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L144) · [stroud_rule.c:12603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12603) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12605) · [stroud_rule.c:12611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12611) · [stroud_rule.c:12609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12609)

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

**Call shape [`lmx_stroud_epn_lag_02_xiu_size`](../math.lm2#L5272):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12670 (epn_lag_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12670)

Source: [lmx_stroud.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L145) · [stroud_rule.c:12712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12712) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dd81d3b068254bfe"></a>
## `lmx_stroud_epn_lag_monomial_integral`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the spatial dimension. |
| `expon` | `int_array_parameter` | [in] the exponents. |

**LMX result type:** `double`.

```c
double lmx_stroud_epn_lag_monomial_integral ( int n , int expon [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_epn_lag_monomial_integral`](../math.lm2#L7031):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(input_n input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12727 (epn_lag_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12727)

Source: [lmx_stroud.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L146) · [stroud_rule.c:12761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12761) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12759)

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
| `x` | `double_array_parameter` | [out] the abscissas. |
| `w` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_gw_02_xiu ( int n , int o , double gamma0 , double delta0 , double c1 , double volume_1d , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_gw_02_xiu`](../math.lm2#L7388):**

```lm2
math\integrate\stroud_rule\lmx_stroud_gw_02_xiu(input_n input_o input_gamma0 input_delta0 input_c1 input_volume_1d input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12783 (gw_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12783)

Source: [lmx_stroud.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L147) · [stroud_rule.c:12942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12942) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12940) · [stroud_rule.c:12938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12938) · [stroud_rule.c:12934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12934) · [stroud_rule.c:12936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12936) · [stroud_rule.c:12944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12944) · [stroud_rule.c:12950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12950) · [stroud_rule.c:12948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12948)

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

**Call shape [`lmx_stroud_gw_02_xiu_size`](../math.lm2#L5277):**

```lm2
math\integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:12999 (gw_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-12999)

Source: [lmx_stroud.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L149) · [stroud_rule.c:13032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13032) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_hexagon_area_2d`](../math.lm2#L4802):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_area_2d(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13047 (hexagon_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13047)

Source: [lmx_stroud.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L150) · [stroud_rule.c:13075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13075) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1a913caf6954ba3d"></a>
## `lmx_stroud_hexagon_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_hexagon_sum_func_callback` | [in] the name of the user supplied function of two variables which is to be integrated. |
| `center` | `double_array_2_parameter` | [in] the center of the hexagon. |
| `r` | `double` | [in] the radius of the hexagon. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_hexagon_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_hexagon_sum`](../math.lm2#L7683):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13090 (hexagon_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13090)

Source: [lmx_stroud.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L151) · [stroud_rule.c:13136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13136) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13133) · [stroud_rule.c:13140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13140) · [stroud_rule.c:13138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13138) · [stroud_rule.c:13144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13144) · [stroud_rule.c:13142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13142)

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

**Call shape [`lmx_stroud_hexagon_unit_area_2d`](../math.lm2#L8142):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [stroud_rule.c:13173 (hexagon_unit_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13173)

Source: [lmx_stroud.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L153)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_91a9f7639092519d"></a>
## `lmx_stroud_hexagon_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule desired. 1, 1 point, degree 1; 2, 4 points, degree 3; 3, 7 points, degree 3; 4, 7 points, degree 5; |
| `order` | `int` | [in] the order of the desired rule. |
| `xtab` | `double_array_parameter` | [out] the abscissas of the rule. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [out] the abscissas of the rule. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [out] the weights of the rule. |

```c
void lmx_stroud_hexagon_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_hexagon_unit_set`](../math.lm2#L7320):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13220 (hexagon_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13220)

Source: [lmx_stroud.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L154) · [stroud_rule.c:13277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13277) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13271) · [stroud_rule.c:13283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13283) · [stroud_rule.c:13281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13281)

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

**Call shape [`lmx_stroud_hexagon_unit_size`](../math.lm2#L5377):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_size(input_rule)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13407 (hexagon_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13407)

Source: [lmx_stroud.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L156) · [stroud_rule.c:13457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13457) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_i4_factorial`](../math.lm2#L5282):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_factorial(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13505 (i4_factorial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13505)

Source: [lmx_stroud.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L157) · [stroud_rule.c:13531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13531) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_i4_factorial2`](../math.lm2#L5288):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_factorial2(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13563 (i4_factorial2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13563)

Source: [lmx_stroud.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L158) · [stroud_rule.c:13590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13590) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_i4_max`](../math.lm2#L5117):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_max(input_i1 input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13619 (i4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13619)

Source: [lmx_stroud.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L159) · [stroud_rule.c:13641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13641) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_i4_min`](../math.lm2#L5123):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_min(input_i1 input_i2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13662 (i4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13662)

Source: [lmx_stroud.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L160) · [stroud_rule.c:13684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13684) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_i4_power`](../math.lm2#L5143):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_power(input_i input_j)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13705 (i4_power)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13705)

Source: [lmx_stroud.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L161) · [stroud_rule.c:13727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13727) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_70de51bb5a33c4ea"></a>
## `lmx_stroud_i4vec_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `int_array_parameter` | [in] the vector to be summed. |

**LMX result type:** `int`.

```c
int lmx_stroud_i4vec_sum ( int n , int a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_i4vec_sum`](../math.lm2#L7042):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4vec_sum(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13785 (i4vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13785)

Source: [lmx_stroud.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L162) · [stroud_rule.c:13823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13823) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13821)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dbf365fb3b64ed62"></a>
## `lmx_stroud_i4vec_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `int_array_parameter` | [out] a vector of zeroes. |

```c
void lmx_stroud_i4vec_zero ( int n , int a [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_i4vec_zero`](../math.lm2#L7052):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4vec_zero(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13843 (i4vec_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13843)

Source: [lmx_stroud.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L163) · [stroud_rule.c:13873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13869)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98eb53ce6a889d55"></a>
## `lmx_stroud_ksub_next2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the size of the set from which subsets are drawn. N must be positive. |
| `k` | `int` | [in] the size of the desired subset. K must be between 0 and N. |
| `a` | `int_array_parameter` | Sorted k-element subset of indices from 1 through n, replaced in place by the next subset. † |
| `in` | `@int` | [out] the element of the output subset which was not in the input set. Each new subset differs from the last one by adding one element and deleting another. |
| `iout` | `@int` | [out] the element of the input subset which is not in the output subset. |

```c
void lmx_stroud_ksub_next2 ( int n , int k , int a [ ] , int * in , int * iout )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_ksub_next2`](../math.lm2#L7421):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ksub_next2(input_n input_k input_a input_in input_iout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:13886 (ksub_next2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-13886)

Source: [lmx_stroud.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L164) · [stroud_rule.c:13938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13938) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13942) · [stroud_rule.c:13927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13927) · [stroud_rule.c:13924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13924)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_437361ec9b788f1a"></a>
## `lmx_stroud_legendre_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `order` | `int` | [in] the order of the rule. N must be between 1 and 33, 63, 64, 65, 127 or 255. |
| `xtab` | `double_array_parameter` | [out] the abscissas of the rule. |
| `weight` | `double_array_parameter` | [out] the weights of the rule. The weights are positive, symmetric and should sum to 2. |

```c
void lmx_stroud_legendre_set ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_legendre_set`](../math.lm2#L6675):**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set(input_order input_xtab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:14031 (legendre_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-14031)

Source: [lmx_stroud.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L165) · [stroud_rule.c:14101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L14101) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:14108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L14108) · [stroud_rule.c:14106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L14106)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3b68b120f764242d"></a>
## `lmx_stroud_legendre_set_x1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `order` | `int` | [in] the order of the rule. ORDER must be between 1 and 9. |
| `xtab` | `double_array_parameter` | [out] the abscissas of the rule. |
| `weight` | `double_array_parameter` | [out] the weights of the rule. |

```c
void lmx_stroud_legendre_set_x1 ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_legendre_set_x1`](../math.lm2#L6682):**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set_x1(input_order input_xtab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:16416 (legendre_set_x1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16416)

Source: [lmx_stroud.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L166) · [stroud_rule.c:16459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16459) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16466) · [stroud_rule.c:16464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16464)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6e9bb3a75ea5d683"></a>
## `lmx_stroud_legendre_set_x2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `order` | `int` | [in] the order of the rule. ORDER must be between 1 and 9. |
| `xtab` | `double_array_parameter` | [out] the abscissas of the rule. |
| `weight` | `double_array_parameter` | [out] the weights of the rule. |

```c
void lmx_stroud_legendre_set_x2 ( int order , double xtab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_legendre_set_x2`](../math.lm2#L6689):**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set_x2(input_order input_xtab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:16606 (legendre_set_x2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16606)

Source: [lmx_stroud.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L167) · [stroud_rule.c:16649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16649) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16656) · [stroud_rule.c:16654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16654)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_688a31987eff7ef5"></a>
## `lmx_stroud_lens_half_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_lens_half_2d_func_callback` | [in] the name of the user supplied function to be integrated. |
| `center` | `double_array_2_parameter` | [in] the center of the circle. |
| `r` | `double` | [in] the radius of the circle. |
| `theta1` | `double` | [in] the angles of the rays that begin and end the arc. (argument 1 of the source group `theta1, theta2`). |
| `theta2` | `double` | [in] the angles of the rays that begin and end the arc. (argument 2 of the source group `theta1, theta2`). |
| `order` | `int` | [in] the order of the Gauss-Legendre rule to be used. Legal values include 1 through 20, 32 or 64. |

**LMX result type:** `double`.

```c
double lmx_stroud_lens_half_2d ( double func ( double x , double y ) , double center [ 2 ] , double r , double theta1 , double theta2 , int order )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_lens_half_2d`](../math.lm2#L7706):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_2d(input_func input_center input_r input_theta1 input_theta2 input_order)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:16796 (lens_half_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16796)

Source: [lmx_stroud.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L168) · [stroud_rule.c:16848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16848) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16845) · [stroud_rule.c:16855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16855) · [stroud_rule.c:16850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16850) · [stroud_rule.c:16852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16852)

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

**Call shape [`lmx_stroud_lens_half_area_2d`](../math.lm2#L4910):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_area_2d(input_r input_theta1 input_theta2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:16977 (lens_half_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-16977)

Source: [lmx_stroud.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L170) · [stroud_rule.c:17004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17004) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17006)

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

**Call shape [`lmx_stroud_lens_half_h_area_2d`](../math.lm2#L4961):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17026 (lens_half_h_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17026)

Source: [lmx_stroud.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L171) · [stroud_rule.c:17059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17059) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17057)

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

**Call shape [`lmx_stroud_lens_half_w_area_2d`](../math.lm2#L5002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(input_r input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17093 (lens_half_w_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17093)

Source: [lmx_stroud.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L172) · [stroud_rule.c:17124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17124) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17126)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9a3a7e6df36aa051"></a>
## `lmx_stroud_monomial_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the spatial dimension. |
| `point_num` | `int` | [in] the number of points at which the monomial is to be evaluated. |
| `x` | `double_array_parameter` | [in] the point coordinates. |
| `expon` | `int_array_parameter` | [in] the exponents. |

**LMX result type:** `@double`.

```c
double * lmx_stroud_monomial_value ( int dim_num , int point_num , double x [ ] , int expon [ ] )
```

**Native result:** `double *`.

**Call shape [`lmx_stroud_monomial_value`](../math.lm2#L7365):**

```lm2
math\integrate\stroud_rule\lmx_stroud_monomial_value(input_dim_num input_point_num input_x input_expon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17162 (monomial_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17162)

Source: [lmx_stroud.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L173) · [stroud_rule.c:17194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17194) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17201) · [stroud_rule.c:17196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17196) · [stroud_rule.c:17199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17199)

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

**Call shape [`lmx_stroud_octahedron_unit_nd`](../math.lm2#L6295):**

```lm2
math\integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17234 (octahedron_unit_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17234)

Source: [lmx_stroud.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L174) · [stroud_rule.c:17272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17272) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17275)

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

**Call shape [`lmx_stroud_octahedron_unit_volume_nd`](../math.lm2#L5307):**

```lm2
math\integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17324 (octahedron_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17324)

Source: [lmx_stroud.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L175) · [stroud_rule.c:17350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17350) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3dffc84cf54a6eda"></a>
## `lmx_stroud_parallelipiped_volume_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double_array_4_parameter` | [in] the coordinates of one corner of the parallelipiped, and its 3 immediate neighbors. (argument 1 of the source group `x, y, z`). |
| `y` | `double_array_4_parameter` | [in] the coordinates of one corner of the parallelipiped, and its 3 immediate neighbors. (argument 2 of the source group `x, y, z`). |
| `z` | `double_array_4_parameter` | [in] the coordinates of one corner of the parallelipiped, and its 3 immediate neighbors. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_parallelipiped_volume_3d ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_parallelipiped_volume_3d`](../math.lm2#L5049):**

```lm2
math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17371 (parallelipiped_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17371)

Source: [lmx_stroud.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L176) · [stroud_rule.c:17393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17393) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e1fc1a8b15d4f862"></a>
## `lmx_stroud_parallelipiped_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `v` | `double_array_parameter` | [in] the N+1 columns of V contains the coordinates of the "corners" of the parallelipiped. |

**LMX result type:** `double`.

```c
double lmx_stroud_parallelipiped_volume_nd ( int n , double v [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_parallelipiped_volume_nd`](../math.lm2#L6583):**

```lm2
math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(input_n input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17416 (parallelipiped_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17416)

Source: [lmx_stroud.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L177) · [stroud_rule.c:17438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17438) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17440)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_231bbb7d10dc87a6"></a>
## `lmx_stroud_polygon_1_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_1_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_1_2d`](../math.lm2#L6618):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_1_2d(input_n input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17491 (polygon_1_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17491)

Source: [lmx_stroud.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L178) · [stroud_rule.c:17535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17535) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17538)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_41634e90b2cc5f99"></a>
## `lmx_stroud_polygon_x_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_x_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_x_2d`](../math.lm2#L6627):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_x_2d(input_n input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17577 (polygon_x_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17577)

Source: [lmx_stroud.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L179) · [stroud_rule.c:17617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17617) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17620)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a86e0cfa2f39a577"></a>
## `lmx_stroud_polygon_xx_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_xx_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_xx_2d`](../math.lm2#L6636):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_xx_2d(input_n input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17663 (polygon_xx_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17663)

Source: [lmx_stroud.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L180) · [stroud_rule.c:17704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17704) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17707)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1b8c9cb3a4110e5c"></a>
## `lmx_stroud_polygon_xy_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_xy_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_xy_2d`](../math.lm2#L6645):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_xy_2d(input_n input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17753 (polygon_xy_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17753)

Source: [lmx_stroud.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L181) · [stroud_rule.c:17795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17795) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17798)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_28164b187a8b5a70"></a>
## `lmx_stroud_polygon_y_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_y_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_y_2d`](../math.lm2#L6654):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_y_2d(input_n input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17845 (polygon_y_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17845)

Source: [lmx_stroud.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L182) · [stroud_rule.c:17885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17885) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17888)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_560f1d80c8ae6ecc"></a>
## `lmx_stroud_polygon_yy_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of vertices of the polygon. N should be at least 3 for a nonzero result. |
| `x` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 1 of the source group `x, y`). |
| `y` | `double_array_parameter` | [in] the coordinates of the vertices of the polygon. These vertices should be given in counter-clockwise order. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_polygon_yy_2d ( int n , double x [ ] , double y [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_polygon_yy_2d`](../math.lm2#L6663):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_yy_2d(input_n input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:17933 (polygon_yy_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-17933)

Source: [lmx_stroud.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L183) · [stroud_rule.c:17974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17974) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17977)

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

**Call shape [`lmx_stroud_pyramid_unit_monomial_3d`](../math.lm2#L5083):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(input_alpha input_beta input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19426 (pyramid_unit_monomial_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19426)

Source: [lmx_stroud.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L194) · [stroud_rule.c:19467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19467) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o01_3d`](../math.lm2#L5619):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18026 (pyramid_unit_o01_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18026)

Source: [lmx_stroud.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L184) · [stroud_rule.c:18071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18071) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o05_3d`](../math.lm2#L5640):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18110 (pyramid_unit_o05_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18110)

Source: [lmx_stroud.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L185) · [stroud_rule.c:18154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18154) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o06_3d`](../math.lm2#L5661):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18213 (pyramid_unit_o06_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18213)

Source: [lmx_stroud.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L186) · [stroud_rule.c:18257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18257) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o08_3d`](../math.lm2#L5682):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18320 (pyramid_unit_o08_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18320)

Source: [lmx_stroud.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L187) · [stroud_rule.c:18364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18364) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o08b_3d`](../math.lm2#L5703):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18435 (pyramid_unit_o08b_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18435)

Source: [lmx_stroud.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L188) · [stroud_rule.c:18479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18479) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o09_3d`](../math.lm2#L5724):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18550 (pyramid_unit_o09_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18550)

Source: [lmx_stroud.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L189) · [stroud_rule.c:18594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18594) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o13_3d`](../math.lm2#L5745):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18669 (pyramid_unit_o13_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18669)

Source: [lmx_stroud.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L190) · [stroud_rule.c:18713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18713) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o18_3d`](../math.lm2#L5766):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18804 (pyramid_unit_o18_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18804)

Source: [lmx_stroud.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L191) · [stroud_rule.c:18848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18848) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o27_3d`](../math.lm2#L5787):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:18959 (pyramid_unit_o27_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-18959)

Source: [lmx_stroud.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L192) · [stroud_rule.c:19003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19003) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_o48_3d`](../math.lm2#L5808):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19150 (pyramid_unit_o48_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19150)

Source: [lmx_stroud.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L193) · [stroud_rule.c:19195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19195) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_pyramid_unit_volume_3d`](../math.lm2#L8147):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [stroud_rule.c:19500 (pyramid_unit_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19500)

Source: [lmx_stroud.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

**Call shape [`lmx_stroud_pyramid_volume_3d`](../math.lm2#L4967):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19543 (pyramid_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19543)

Source: [lmx_stroud.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L196) · [stroud_rule.c:19579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19579) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19576)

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

**Call shape [`lmx_stroud_qmdpt`](../math.lm2#L6463):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmdpt(input_func input_n input_nsub)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19594 (qmdpt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19594)

Source: [lmx_stroud.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L197) · [stroud_rule.c:19628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19628) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19631) · [stroud_rule.c:19633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19633)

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

**Call shape [`lmx_stroud_qmult_1d`](../math.lm2#L7720):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_1d(input_func input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19681 (qmult_1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19681)

Source: [lmx_stroud.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L198) · [stroud_rule.c:19722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19722) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19719)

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

**Call shape [`lmx_stroud_qmult_2d`](../math.lm2#L7739):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_2d(input_func input_a input_b input_fup input_flo)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19761 (qmult_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19761)

Source: [lmx_stroud.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L199) · [stroud_rule.c:19814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19814) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19811) · [stroud_rule.c:19816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19816)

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

**Call shape [`lmx_stroud_qmult_3d`](../math.lm2#L7764):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_3d(input_func input_a input_b input_fup1 input_flo1 input_fup2 input_flo2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19866 (qmult_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19866)

Source: [lmx_stroud.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L201) · [stroud_rule.c:19914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19914) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19921) · [stroud_rule.c:19911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19911) · [stroud_rule.c:19916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19916)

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

**Call shape [`lmx_stroud_r8_asin`](../math.lm2#L5011):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_asin(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:19991 (r8_asin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-19991)

Source: [lmx_stroud.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L204) · [stroud_rule.c:20022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20022) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_choose`](../math.lm2#L5339):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_choose(input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:20040 (r8_choose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20040)

Source: [lmx_stroud.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L205) · [stroud_rule.c:20079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20079) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_factorial`](../math.lm2#L5313):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_factorial(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:20117 (r8_factorial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20117)

Source: [lmx_stroud.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L206) · [stroud_rule.c:20143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20143) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_hyper_2f1`](../math.lm2#L4783):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(input_a input_b input_c input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:20165 (r8_hyper_2f1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20165)

Source: [lmx_stroud.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L207) · [stroud_rule.c:20213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20213) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_mop`](../math.lm2#L5132):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_mop(input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:20622 (r8_mop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20622)

Source: [lmx_stroud.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L208) · [stroud_rule.c:20648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20648) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_psi`](../math.lm2#L5020):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_psi(input_xx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:20670 (r8_psi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20670)

Source: [lmx_stroud.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L209) · [stroud_rule.c:20716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20716) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_swap`](../math.lm2#L8183):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_swap(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:20913 (r8_swap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20913)

Source: [lmx_stroud.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L210) · [stroud_rule.c:20935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20935) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_swap3`](../math.lm2#L8195):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_swap3(input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:20952 (r8_swap3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-20952)

Source: [lmx_stroud.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L211) · [stroud_rule.c:20984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20984) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_r8_uniform_01`](../math.lm2#L8205):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_uniform_01(input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21002 (r8_uniform_01)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21002)

Source: [lmx_stroud.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L212) · [stroud_rule.c:21047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21047) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_78311f7283ee1eaa"></a>
## `lmx_stroud_r8ge_det`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the matrix. N must be positive. |
| `a_lu` | `double_array_parameter` | [in] the LU factors from R8GE_FA or R8GE_TRF. |
| `pivot` | `int_array_parameter` | [in] as computed by R8GE_FA or R8GE_TRF. |

**LMX result type:** `double`.

```c
double lmx_stroud_r8ge_det ( int n , double a_lu [ ] , int pivot [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8ge_det`](../math.lm2#L6703):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8ge_det(input_n input_a_lu input_pivot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21075 (r8ge_det)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21075)

Source: [lmx_stroud.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L213) · [stroud_rule.c:21113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21113) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21110) · [stroud_rule.c:21115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21115)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3654498da42fab71"></a>
## `lmx_stroud_r8ge_fa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the matrix. N must be positive. |
| `a` | `double_array_parameter` | [in] the matrix to be factored. |
| `pivot` | `int_array_parameter` | [out] a vector of pivot indices. |

**LMX result type:** `int`.

```c
int lmx_stroud_r8ge_fa ( int n , double a [ ] , int pivot [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_r8ge_fa`](../math.lm2#L6716):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8ge_fa(input_n input_a input_pivot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21140 (r8ge_fa)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21140)

Source: [lmx_stroud.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L214) · [stroud_rule.c:21183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21183) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21180) · [stroud_rule.c:21192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21192)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_291939d55f6b2d0d"></a>
## `lmx_stroud_r8vec_dot_product`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vectors. |
| `a1` | `double_array_parameter` | [in] the two vectors to be considered. (argument 1 of the source group `a1, a2`). |
| `a2` | `double_array_parameter` | [in] the two vectors to be considered. (argument 2 of the source group `a1, a2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_r8vec_dot_product`](../math.lm2#L6603):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_dot_product(input_n input_a1 input_a2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21282 (r8vec_dot_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21282)

Source: [lmx_stroud.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L215) · [stroud_rule.c:21310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21310) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21308)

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

**Call shape [`lmx_stroud_r8vec_even_select`](../math.lm2#L6846):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_even_select(input_n input_xlo input_xhi input_ival)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21329 (r8vec_even_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21329)

Source: [lmx_stroud.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L216) · [stroud_rule.c:21359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21359) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21355) · [stroud_rule.c:21357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21357)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7385b5e6bc48357d"></a>
## `lmx_stroud_r8vec_mirror_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `double_array_parameter` | [in] a vector of real numbers. |

**LMX result type:** `int`.

```c
int lmx_stroud_r8vec_mirror_next ( int n , double a [ ] )
```

**Native result:** `int`.

**Call shape [`lmx_stroud_r8vec_mirror_next`](../math.lm2#L6562):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21387 (r8vec_mirror_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21387)

Source: [lmx_stroud.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L217) · [stroud_rule.c:21465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21465) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21463)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_03e5a330d4dbcb28"></a>
## `lmx_stroud_r8vec_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of components of the vector. |
| `a` | `double_array_parameter` | [in] the vector to be printed. |
| `title` | `@char` | [in] a title. |

```c
void lmx_stroud_r8vec_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_r8vec_print`](../math.lm2#L6729):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_print(input_n input_a input_title)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21517 (r8vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21517)

Source: [lmx_stroud.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L218) · [stroud_rule.c:21545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21545) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21543) · [stroud_rule.c:21547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21547)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe3874572f45b73b"></a>
## `lmx_stroud_r8vec_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the number of entries in the vector. |
| `a` | `double_array_parameter` | [out] a vector of zeroes. |

```c
void lmx_stroud_r8vec_zero ( int n , double a [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_r8vec_zero`](../math.lm2#L6572):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_zero(input_n input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21564 (r8vec_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21564)

Source: [lmx_stroud.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L219) · [stroud_rule.c:21594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21594) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21590)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cc8e623267a53e7a"></a>
## `lmx_stroud_rectangle_3d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_rectangle_3d_func_callback` | [in] the name of the user supplied function. |
| `a` | `double_array_3_parameter` | [in] the lower and upper limits for X, Y and Z. (argument 1 of the source group `a, b`). |
| `b` | `double_array_3_parameter` | [in] the lower and upper limits for X, Y and Z. (argument 2 of the source group `a, b`). |

**LMX result type:** `double`.

```c
double lmx_stroud_rectangle_3d ( double func ( double x , double y , double z ) , double a [ 3 ] , double b [ 3 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_rectangle_3d`](../math.lm2#L7778):**

```lm2
math\integrate\stroud_rule\lmx_stroud_rectangle_3d(input_func input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21607 (rectangle_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21607)

Source: [lmx_stroud.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L220) · [stroud_rule.c:21653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21653) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21650)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7886309de41437ad"></a>
## `lmx_stroud_rectangle_sub_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_rectangle_sub_2d_func_callback` | [in] the name of the function to be integrated. |
| `xval` | `double_array_2_parameter` | [in] the left and right X coordinates. |
| `yval` | `double_array_2_parameter` | [in] the lower and upper Y coordinates. |
| `nsub` | `int_array_2_parameter` | [in] the number of subintervals to use in the X and Y directions. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_rectangle_sub_2d ( double func ( double x , double y ) , double xval [ 2 ] , double yval [ 2 ] , int nsub [ 2 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_rectangle_sub_2d`](../math.lm2#L7802):**

```lm2
math\integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21704 (rectangle_sub_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21704)

Source: [lmx_stroud.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L222) · [stroud_rule.c:21734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21734) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21741) · [stroud_rule.c:21744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21744) · [stroud_rule.c:21748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21748) · [stroud_rule.c:21746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21746) · [stroud_rule.c:21737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21737) · [stroud_rule.c:21739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21739)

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
| `x` | `double_array_parameter` | [in] the abscissas and weights. (argument 1 of the source group `x, w`). |
| `w` | `double_array_parameter` | [in] the abscissas and weights. (argument 2 of the source group `x, w`). |

```c
void lmx_stroud_rule_adjust ( double a , double b , double c , double d , int order , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_rule_adjust`](../math.lm2#L6208):**

```lm2
math\integrate\stroud_rule\lmx_stroud_rule_adjust(input_a input_b input_c input_d input_order input_x input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21835 (rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21835)

Source: [lmx_stroud.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L225) · [stroud_rule.c:21868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21868) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21870) · [stroud_rule.c:21872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21872) · [stroud_rule.c:21874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21874)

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

**Call shape [`lmx_stroud_s_len_trim`](../math.lm2#L8172):**

```lm2
math\integrate\stroud_rule\lmx_stroud_s_len_trim(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21899 (s_len_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21899)

Source: [lmx_stroud.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L227) · [stroud_rule.c:21925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21925) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_638bc8fd28783e1b"></a>
## `lmx_stroud_simplex_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function which evaluates F(X). |
| `n` | `int` | [in] the dimension of the space. |
| `v` | `double_array_parameter` | Coordinates of the n+1 simplex vertices in an n by (n+1) array, used and overwritten while computing the integral and volume. † |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_nd ( double func ( int n , double x [ ] ) , int n , double v [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_nd`](../math.lm2#L6369):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_nd(input_func input_n input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:21953 (simplex_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-21953)

Source: [lmx_stroud.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L228) · [stroud_rule.c:21990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21990) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21993)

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

**Call shape [`lmx_stroud_simplex_unit_01_nd`](../math.lm2#L6301):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22057 (simplex_unit_01_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22057)

Source: [lmx_stroud.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L229) · [stroud_rule.c:22102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22102) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22105)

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

**Call shape [`lmx_stroud_simplex_unit_03_nd`](../math.lm2#L6307):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22138 (simplex_unit_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22138)

Source: [lmx_stroud.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L230) · [stroud_rule.c:22183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22183) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22186)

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

**Call shape [`lmx_stroud_simplex_unit_05_2_nd`](../math.lm2#L6313):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22534 (simplex_unit_05_2_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22534)

Source: [lmx_stroud.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L232) · [stroud_rule.c:22569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22569) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22572)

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

**Call shape [`lmx_stroud_simplex_unit_05_nd`](../math.lm2#L6319):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22240 (simplex_unit_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22240)

Source: [lmx_stroud.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L231) · [stroud_rule.c:22283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22283) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22286)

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

**Call shape [`lmx_stroud_simplex_unit_volume_nd`](../math.lm2#L5318):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22677 (simplex_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22677)

Source: [lmx_stroud.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L233) · [stroud_rule.c:22705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22705) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d86937e6bd9efc46"></a>
## `lmx_stroud_simplex_volume_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `v` | `double_array_parameter` | [in] the coordinates of the vertices. |

**LMX result type:** `double`.

```c
double lmx_stroud_simplex_volume_nd ( int n , double v [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_simplex_volume_nd`](../math.lm2#L6589):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_volume_nd(input_n input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22721 (simplex_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22721)

Source: [lmx_stroud.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L234) · [stroud_rule.c:22747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22747) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22749)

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

**Call shape [`lmx_stroud_sin_power_int`](../math.lm2#L6222):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sin_power_int(input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22800 (sin_power_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22800)

Source: [lmx_stroud.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L235) · [stroud_rule.c:22833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22833) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22835)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f6d68dd0260c559b"></a>
## `lmx_stroud_sphere_05_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `double_array_parameter` | [in] the center of the sphere. |
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_05_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_05_nd`](../math.lm2#L6403):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_05_nd(input_func input_n input_center input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:22887 (sphere_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-22887)

Source: [lmx_stroud.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L236) · [stroud_rule.c:22931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22931) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22926) · [stroud_rule.c:22929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22929) · [stroud_rule.c:22933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22933)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6258ae52432076ba"></a>
## `lmx_stroud_sphere_07_1_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `double_array_parameter` | [in] the center of the sphere. |
| `r` | `double` | [in] the radius of the sphere. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_07_1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_07_1_nd`](../math.lm2#L6411):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(input_func input_n input_center input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23007 (sphere_07_1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23007)

Source: [lmx_stroud.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L238) · [stroud_rule.c:23051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23051) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23046) · [stroud_rule.c:23049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23049) · [stroud_rule.c:23053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23053)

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

**Call shape [`lmx_stroud_sphere_area_3d`](../math.lm2#L4807):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_area_3d(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23167 (sphere_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23167)

Source: [lmx_stroud.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L240) · [stroud_rule.c:23193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23193) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_area_nd`](../math.lm2#L6550):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_area_nd(input_n input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23209 (sphere_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23209)

Source: [lmx_stroud.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L241) · [stroud_rule.c:23246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23246) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23248)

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

**Call shape [`lmx_stroud_sphere_cap_area_2d`](../math.lm2#L4973):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23263 (sphere_cap_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23263)

Source: [lmx_stroud.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L242) · [stroud_rule.c:23297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23297) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23295)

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

**Call shape [`lmx_stroud_sphere_cap_area_3d`](../math.lm2#L4979):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23332 (sphere_cap_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23332)

Source: [lmx_stroud.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L243) · [stroud_rule.c:23366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23366) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23364)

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

**Call shape [`lmx_stroud_sphere_cap_area_nd`](../math.lm2#L6743):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(input_dim_num input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23393 (sphere_cap_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23393)

Source: [lmx_stroud.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L244) · [stroud_rule.c:23430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23430) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23434) · [stroud_rule.c:23432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23432)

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

**Call shape [`lmx_stroud_sphere_cap_volume_2d`](../math.lm2#L4985):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23508 (sphere_cap_volume_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23508)

Source: [lmx_stroud.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L245) · [stroud_rule.c:23541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23541) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23539)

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

**Call shape [`lmx_stroud_sphere_cap_volume_3d`](../math.lm2#L4991):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23573 (sphere_cap_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23573)

Source: [lmx_stroud.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L246) · [stroud_rule.c:23607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23607) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23605)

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

**Call shape [`lmx_stroud_sphere_cap_volume_nd`](../math.lm2#L6750):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(input_dim_num input_r input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23633 (sphere_cap_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23633)

Source: [lmx_stroud.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L247) · [stroud_rule.c:23690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23690) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23688)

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

**Call shape [`lmx_stroud_sphere_k`](../math.lm2#L5323):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_k(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23744 (sphere_k)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23744)

Source: [lmx_stroud.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L248) · [stroud_rule.c:23773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23773) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_92a76218d04791e6"></a>
## `lmx_stroud_sphere_monomial_int_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `r` | `double` | [in] the radius of the sphere. |
| `e` | `int_array_parameter` | [in] the exponents of X, Y and Z in the monomial. Each exponent must be nonnegative. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_monomial_int_nd ( int n , double r , int e [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_monomial_int_nd`](../math.lm2#L6931):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(input_n input_r input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23797 (sphere_monomial_int_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23797)

Source: [lmx_stroud.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L249) · [stroud_rule.c:23845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23845) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23841) · [stroud_rule.c:23843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23843)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fcda054ab246c9c9"></a>
## `lmx_stroud_sphere_shell_03_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] the name of the user supplied function to be integrated. |
| `n` | `int` | [in] the dimension of the space. |
| `center` | `double_array_parameter` | [in] the center of the spheres. |
| `r1` | `double` | [in] the inner and outer radiuses that define the spherical shell. (argument 1 of the source group `r1, r2`). |
| `r2` | `double` | [in] the inner and outer radiuses that define the spherical shell. (argument 2 of the source group `r1, r2`). |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_shell_03_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r1 , double r2 )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_shell_03_nd`](../math.lm2#L6431):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(input_func input_n input_center input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:23926 (sphere_shell_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-23926)

Source: [lmx_stroud.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L250) · [stroud_rule.c:23970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23970) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23965) · [stroud_rule.c:23968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23968) · [stroud_rule.c:23972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23972)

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

**Call shape [`lmx_stroud_sphere_shell_volume_nd`](../math.lm2#L6802):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(input_n input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24028 (sphere_shell_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24028)

Source: [lmx_stroud.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L252) · [stroud_rule.c:24054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24054) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24056)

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

**Call shape [`lmx_stroud_sphere_unit_03_nd`](../math.lm2#L6325):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24073 (sphere_unit_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24073)

Source: [lmx_stroud.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L253) · [stroud_rule.c:24111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24111) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24114)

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

**Call shape [`lmx_stroud_sphere_unit_04_nd`](../math.lm2#L6331):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24155 (sphere_unit_04_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24155)

Source: [lmx_stroud.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L254) · [stroud_rule.c:24193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24193) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24196)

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

**Call shape [`lmx_stroud_sphere_unit_05_nd`](../math.lm2#L6337):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24270 (sphere_unit_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24270)

Source: [lmx_stroud.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L255) · [stroud_rule.c:24308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24308) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24311)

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

**Call shape [`lmx_stroud_sphere_unit_07_1_nd`](../math.lm2#L6343):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24500 (sphere_unit_07_1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24500)

Source: [lmx_stroud.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L257) · [stroud_rule.c:24538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24538) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24541)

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

**Call shape [`lmx_stroud_sphere_unit_07_2_nd`](../math.lm2#L6349):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24652 (sphere_unit_07_2_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24652)

Source: [lmx_stroud.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L258) · [stroud_rule.c:24692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24692) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24695)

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

**Call shape [`lmx_stroud_sphere_unit_07_3d`](../math.lm2#L5939):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24386 (sphere_unit_07_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24386)

Source: [lmx_stroud.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L256) · [stroud_rule.c:24424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24424) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_unit_11_3d`](../math.lm2#L5960):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24784 (sphere_unit_11_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24784)

Source: [lmx_stroud.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L259) · [stroud_rule.c:24826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24826) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_unit_11_nd`](../math.lm2#L6355):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(input_func input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:24934 (sphere_unit_11_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-24934)

Source: [lmx_stroud.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L260) · [stroud_rule.c:24990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24990) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24993)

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

**Call shape [`lmx_stroud_sphere_unit_14_3d`](../math.lm2#L5981):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:25321 (sphere_unit_14_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25321)

Source: [lmx_stroud.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L261) · [stroud_rule.c:25363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25363) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_unit_15_3d`](../math.lm2#L6002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:25445 (sphere_unit_15_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25445)

Source: [lmx_stroud.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L262) · [stroud_rule.c:25483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25483) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_unit_area_3d`](../math.lm2#L8152):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [stroud_rule.c:25540 (sphere_unit_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25540)

Source: [lmx_stroud.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L263)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

**Call shape [`lmx_stroud_sphere_unit_area_nd`](../math.lm2#L5328):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:25578 (sphere_unit_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25578)

Source: [lmx_stroud.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L264) · [stroud_rule.c:25615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25615) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_unit_area_values`](../math.lm2#L8116):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(input_n_data input_n input_area)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:25650 (sphere_unit_area_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25650)

Source: [lmx_stroud.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L265) · [stroud_rule.c:25714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25714) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:25712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25712)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_5068d79d710a9bac"></a>
## `lmx_stroud_sphere_unit_monomial_nd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the dimension of the space. |
| `p` | `int_array_parameter` | [in] the exponents of X(1) through X(N) in the monomial. The exponents P(N) must be nonnegative. |

**LMX result type:** `double`.

```c
double lmx_stroud_sphere_unit_monomial_nd ( int n , int p [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_sphere_unit_monomial_nd`](../math.lm2#L7063):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(input_n input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:25788 (sphere_unit_monomial_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25788)

Source: [lmx_stroud.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L266) · [stroud_rule.c:25821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25821) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:25823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25823)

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

**Call shape [`lmx_stroud_sphere_unit_volume_nd`](../math.lm2#L5092):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(input_dim_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:25864 (sphere_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25864)

Source: [lmx_stroud.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L267) · [stroud_rule.c:25909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25909) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_unit_volume_values`](../math.lm2#L8128):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(input_n_data input_n input_volume)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:25943 (sphere_unit_volume_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-25943)

Source: [lmx_stroud.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L268) · [stroud_rule.c:26009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26009) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26011)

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

**Call shape [`lmx_stroud_sphere_volume_2d`](../math.lm2#L4812):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_2d(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26075 (sphere_volume_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26075)

Source: [lmx_stroud.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L269) · [stroud_rule.c:26103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26103) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_volume_3d`](../math.lm2#L4817):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_3d(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26119 (sphere_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26119)

Source: [lmx_stroud.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L270) · [stroud_rule.c:26147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26147) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_sphere_volume_nd`](../math.lm2#L6475):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_nd(input_dim_num input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26163 (sphere_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26163)

Source: [lmx_stroud.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L271) · [stroud_rule.c:26204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26204) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26206)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_513cecbaf69d35f0"></a>
## `lmx_stroud_square_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_square_sum_func_callback` | [in] the name of the function to be integrated. |
| `center` | `double_array_2_parameter` | [in] the center of the square. |
| `r` | `double` | [in] the radius of the square. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas of the rule. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas of the rule. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_square_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_square_sum`](../math.lm2#L7824):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26221 (square_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26221)

Source: [lmx_stroud.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L272) · [stroud_rule.c:26253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26253) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26250) · [stroud_rule.c:26257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26257) · [stroud_rule.c:26255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26255) · [stroud_rule.c:26262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26262) · [stroud_rule.c:26259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26259)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c36fd3100a8ccda2"></a>
## `lmx_stroud_square_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the rule number. 1, order 1, degree 1 rule. 2, order 4, degree 3, rule. 3, order 9, degree 5 rule. 4, order 12 degree 7 rule, Stroud number C2:7-1. 5, order 13 degree 7 rule, Stroud number C2:7-3. 6, order 64 degree 15 product rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [out] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [out] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_square_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_square_unit_set`](../math.lm2#L7331):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26291 (square_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26291)

Source: [lmx_stroud.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L274) · [stroud_rule.c:26347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26347) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26339) · [stroud_rule.c:26353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26353) · [stroud_rule.c:26351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26351)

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

**Call shape [`lmx_stroud_square_unit_size`](../math.lm2#L5384):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_size(input_rule)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26573 (square_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26573)

Source: [lmx_stroud.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L276) · [stroud_rule.c:26615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26615) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fd3bffe810130ae9"></a>
## `lmx_stroud_square_unit_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_square_unit_sum_func_callback` | [in] the name of the function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights. |

**LMX result type:** `double`.

```c
double lmx_stroud_square_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_square_unit_sum`](../math.lm2#L7842):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_sum(input_func input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26663 (square_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26663)

Source: [lmx_stroud.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L277) · [stroud_rule.c:26692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26692) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26695) · [stroud_rule.c:26699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26699) · [stroud_rule.c:26697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26697)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_db077263fe2bcc74"></a>
## `lmx_stroud_subset_gray_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the order of the total set from which subsets will be drawn. |
| `a` | `int_array_parameter` | Binary membership vector of the current subset, updated to the next Gray-code subset by toggling one entry. † |
| `more` | `@int` | Iteration state: set false before the first call; the returned flag indicates whether more vectors or subsets remain. † |
| `ncard` | `@int` | [in] the cardinality of the current set returned. |
| `iadd` | `@int` | [out] the element which was added or removed to the previous subset to generate the current one. Exception: the empty set is returned on the first call, and IADD is set to -1. |

```c
void lmx_stroud_subset_gray_next ( int n , int a [ ] , int * more , int * ncard , int * iadd )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_subset_gray_next`](../math.lm2#L7108):**

```lm2
math\integrate\stroud_rule\lmx_stroud_subset_gray_next(input_n input_a input_more input_ncard input_iadd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26724 (subset_gray_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26724)

Source: [lmx_stroud.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L279) · [stroud_rule.c:26791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26791) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26769) · [stroud_rule.c:26778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26778)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_34093cdb29fe3e68"></a>
## `lmx_stroud_tetra_07`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_07_func_callback` | [in] the name of the user supplied function to be integrated. |
| `x` | `double_array_parameter` | [in] the coordinates of the vertices. (argument 1 of the source group `x, y, z`). |
| `y` | `double_array_parameter` | [in] the coordinates of the vertices. (argument 2 of the source group `x, y, z`). |
| `z` | `double_array_parameter` | [in] the coordinates of the vertices. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_07 ( double func ( double x , double y , double z ) , double x [ ] , double y [ ] , double z [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_07`](../math.lm2#L7859):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_07(input_func input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26844 (tetra_07)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26844)

Source: [lmx_stroud.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L280) · [stroud_rule.c:26889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26889) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26892)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d7f8213cbca89d4b"></a>
## `lmx_stroud_tetra_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_sum_func_callback` | [in] the name of the user supplied function which is to be integrated. |
| `x` | `double_array_4_parameter` | [in] the vertices. (argument 1 of the source group `x, y, z`). |
| `y` | `double_array_4_parameter` | [in] the vertices. (argument 2 of the source group `x, y, z`). |
| `z` | `double_array_4_parameter` | [in] the vertices. (argument 3 of the source group `x, y, z`). |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab, ztab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab, ztab`). |
| `ztab` | `double_array_parameter` | [in] the abscissas. (argument 3 of the source group `xtab, ytab, ztab`). |
| `weight` | `double_array_parameter` | [in] the weights. |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_sum ( double func ( double x , double y , double z ) , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_sum`](../math.lm2#L7886):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_sum(input_func input_x input_y input_z input_order input_xtab input_ytab input_ztab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:26979 (tetra_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-26979)

Source: [lmx_stroud.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L282) · [stroud_rule.c:27007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27007) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27012) · [stroud_rule.c:27017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27017) · [stroud_rule.c:27010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27010) · [stroud_rule.c:27014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27014)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fff4421576ecd1d0"></a>
## `lmx_stroud_tetra_tproduct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_tproduct_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the basic quadrature rules. ORDER should be between 1 and 9. |
| `x` | `double_array_4_parameter` | [in] the vertices of the tetrahedron. (argument 1 of the source group `x, y, z`). |
| `y` | `double_array_4_parameter` | [in] the vertices of the tetrahedron. (argument 2 of the source group `x, y, z`). |
| `z` | `double_array_4_parameter` | [in] the vertices of the tetrahedron. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_tproduct ( double func ( double x , double y , double z ) , int order , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_tproduct`](../math.lm2#L7905):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_tproduct(input_func input_order input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:27059 (tetra_tproduct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27059)

Source: [lmx_stroud.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L285) · [stroud_rule.c:27104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27104) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27107) · [stroud_rule.c:27110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27110)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_228cc93902b1a2d5"></a>
## `lmx_stroud_tetra_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the index of the rule. 1, order 1, precision 0, Newton Cotes formula #0, Zienkiewicz #1. 2, order 4, precision 1, Newton Cotes formula #1. 3, order 4, precision 2, Zienkiewicz #2. 4, order 10, precision 2, Newton Cotes formula #2 5, order 5, precision 3, Zienkiewicz #3. 6, order 8, precision 3, Newton Cotes formula #3. 7, order 35, precision 4, Newton Cotes formula #4. 8, order 11, precision 4, a Keast rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [out] ZTAB[ORDER], the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [out] ZTAB[ORDER], the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `ztab` | `double_array_parameter` | Output z coordinates of the quadrature nodes in the unit tetrahedron. † |
| `weight` | `double_array_parameter` | [out] the weights. |

```c
void lmx_stroud_tetra_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_tetra_unit_set`](../math.lm2#L7289):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_set(input_rule input_order input_xtab input_ytab input_ztab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:27232 (tetra_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27232)

Source: [lmx_stroud.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L288) · [stroud_rule.c:27295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27295) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27285) · [stroud_rule.c:27302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27302) · [stroud_rule.c:27299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27299)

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

**Call shape [`lmx_stroud_tetra_unit_size`](../math.lm2#L5392):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_size(input_rule)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:27752 (tetra_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27752)

Source: [lmx_stroud.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L287) · [stroud_rule.c:27804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27804) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d6594da25572b01a"></a>
## `lmx_stroud_tetra_unit_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_tetra_unit_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab, ztab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab, ztab`). |
| `ztab` | `double_array_parameter` | [in] the abscissas. (argument 3 of the source group `xtab, ytab, ztab`). |
| `weight` | `double_array_parameter` | [in] the weights. |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_unit_sum ( double func ( double x , double y , double z ) , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_unit_sum`](../math.lm2#L7926):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_sum(input_func input_order input_xtab input_ytab input_ztab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:27889 (tetra_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27889)

Source: [lmx_stroud.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L290) · [stroud_rule.c:27922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27922) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27925) · [stroud_rule.c:27930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27930) · [stroud_rule.c:27927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27927)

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

**Call shape [`lmx_stroud_tetra_unit_volume`](../math.lm2#L8157):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [stroud_rule.c:27956 (tetra_unit_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27956)

Source: [lmx_stroud.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L292)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0a6bdeb3a26cdad1"></a>
## `lmx_stroud_tetra_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double_array_4_parameter` | [in] the vertices. (argument 1 of the source group `x, y, z`). |
| `y` | `double_array_4_parameter` | [in] the vertices. (argument 2 of the source group `x, y, z`). |
| `z` | `double_array_4_parameter` | [in] the vertices. (argument 3 of the source group `x, y, z`). |

**LMX result type:** `double`.

```c
double lmx_stroud_tetra_volume ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_tetra_volume`](../math.lm2#L5056):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_volume(input_x input_y input_z)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:27998 (tetra_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-27998)

Source: [lmx_stroud.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L293) · [stroud_rule.c:28024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28024) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_torus_1`](../math.lm2#L7958):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_1(input_func input_r1 input_r2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28041 (torus_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28041)

Source: [lmx_stroud.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L294) · [stroud_rule.c:28080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28080) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28085) · [stroud_rule.c:28083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28083)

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

**Call shape [`lmx_stroud_torus_14s`](../math.lm2#L7941):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_14s(input_func input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28135 (torus_14s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28135)

Source: [lmx_stroud.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L296) · [stroud_rule.c:28174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28174) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28177)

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

**Call shape [`lmx_stroud_torus_5s2`](../math.lm2#L7973):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_5s2(input_func input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28238 (torus_5s2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28238)

Source: [lmx_stroud.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L298) · [stroud_rule.c:28277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28277) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28280)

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

**Call shape [`lmx_stroud_torus_6s2`](../math.lm2#L7987):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_6s2(input_func input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28345 (torus_6s2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28345)

Source: [lmx_stroud.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L300) · [stroud_rule.c:28384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28384) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28387)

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

**Call shape [`lmx_stroud_torus_area_3d`](../math.lm2#L4846):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_area_3d(input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28467 (torus_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28467)

Source: [lmx_stroud.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L302) · [stroud_rule.c:28493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28493) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_torus_square_14c`](../math.lm2#L8002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_14c(input_func input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28509 (torus_square_14c)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28509)

Source: [lmx_stroud.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L303) · [stroud_rule.c:28550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28550) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28553)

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

**Call shape [`lmx_stroud_torus_square_5c2`](../math.lm2#L8017):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_5c2(input_func input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28617 (torus_square_5c2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28617)

Source: [lmx_stroud.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L305) · [stroud_rule.c:28658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28658) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28661) · [stroud_rule.c:28663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28663)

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

**Call shape [`lmx_stroud_torus_square_area_3d`](../math.lm2#L4852):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_area_3d(input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28729 (torus_square_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28729)

Source: [lmx_stroud.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L307) · [stroud_rule.c:28757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28757) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_torus_square_volume_3d`](../math.lm2#L4858):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28773 (torus_square_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28773)

Source: [lmx_stroud.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L308) · [stroud_rule.c:28801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28801) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_torus_volume_3d`](../math.lm2#L4864):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_volume_3d(input_r1 input_r2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28817 (torus_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28817)

Source: [lmx_stroud.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L309) · [stroud_rule.c:28843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28843) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b6d422f34e77a568"></a>
## `lmx_stroud_triangle_rule_adjust`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `xval` | `double_array_3_parameter` | [in] the coordinates of the nodes. (argument 1 of the source group `xval, yval`). |
| `yval` | `double_array_3_parameter` | [in] the coordinates of the nodes. (argument 2 of the source group `xval, yval`). |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas for the unit triangle. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas for the unit triangle. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights for the unit triangle. |
| `xtab2` | `double_array_parameter` | [out] the adjusted abscissas. (argument 1 of the source group `xtab2, ytab2`). |
| `ytab2` | `double_array_parameter` | [out] the adjusted abscissas. (argument 2 of the source group `xtab2, ytab2`). |
| `weight2` | `double_array_parameter` | [out] the adjusted weights. |

```c
void lmx_stroud_triangle_rule_adjust ( double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] , double xtab2 [ ] , double ytab2 [ ] , double weight2 [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_triangle_rule_adjust`](../math.lm2#L6187):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(input_xval input_yval input_order input_xtab input_ytab input_weight input_xtab2 input_ytab2 input_weight2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28859 (triangle_rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28859)

Source: [lmx_stroud.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L310) · [stroud_rule.c:28904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28904) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28909) · [stroud_rule.c:28916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28916) · [stroud_rule.c:28906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28906) · [stroud_rule.c:28913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28913) · [stroud_rule.c:28902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28902)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_34b7a4f599c158a3"></a>
## `lmx_stroud_triangle_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_sub_func_callback` | [in] the name of the user supplied function to be integrated. |
| `xval` | `double_array_3_parameter` | [in] the coordinates of the triangle vertices. (argument 1 of the source group `xval, yval`). |
| `yval` | `double_array_parameter` | [in] the coordinates of the triangle vertices. (argument 2 of the source group `xval, yval`). |
| `nsub` | `int` | [in] the number of subdivisions of each side of the input triangle to be made. NSUB = 1 means no subdivisions are made. NSUB = 3 means that each side of the triangle is subdivided into three portions, and that the original triangle is subdivided into NSUB * NSUB triangles. NSUB must be at least 1. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_sub ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ ] , int nsub , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_sub`](../math.lm2#L8045):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sub(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:28941 (triangle_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-28941)

Source: [lmx_stroud.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L313) · [stroud_rule.c:28975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28975) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28980) · [stroud_rule.c:28986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28986) · [stroud_rule.c:28990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28990) · [stroud_rule.c:28988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28988) · [stroud_rule.c:28978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28978)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ec049ef3a0729dca"></a>
## `lmx_stroud_triangle_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `xval` | `double_array_3_parameter` | [in] the coordinates of the nodes. (argument 1 of the source group `xval, yval`). |
| `yval` | `double_array_3_parameter` | [in] the coordinates of the nodes. (argument 2 of the source group `xval, yval`). |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_sum ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_sum`](../math.lm2#L8085):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sum(input_func input_xval input_yval input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:29089 (triangle_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29089)

Source: [lmx_stroud.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L316) · [stroud_rule.c:29123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29123) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29128) · [stroud_rule.c:29132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29132) · [stroud_rule.c:29130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29130) · [stroud_rule.c:29126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29126)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8b1f78284e0ef887"></a>
## `lmx_stroud_triangle_sum_adjusted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_sum_adjusted_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_sum_adjusted ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_sum_adjusted`](../math.lm2#L8063):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(input_func input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:29168 (triangle_sum_adjusted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29168)

Source: [lmx_stroud.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L319) · [stroud_rule.c:29207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29207) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29210) · [stroud_rule.c:29214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29214) · [stroud_rule.c:29212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_bfdfcb41539082bd"></a>
## `lmx_stroud_triangle_unit_product_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the order of the 1D rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [out] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [out] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [out] the weights of the rule. |

```c
void lmx_stroud_triangle_unit_product_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_triangle_unit_product_set`](../math.lm2#L7340):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(input_rule input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:29235 (triangle_unit_product_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29235)

Source: [lmx_stroud.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L321) · [stroud_rule.c:29285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29285) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29283) · [stroud_rule.c:29291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29291) · [stroud_rule.c:29289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29289)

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

**Call shape [`lmx_stroud_triangle_unit_product_size`](../math.lm2#L5397):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(input_rule)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:29347 (triangle_unit_product_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29347)

Source: [lmx_stroud.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L323) · [stroud_rule.c:29387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29387) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1220b55eedb438ac"></a>
## `lmx_stroud_triangle_unit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rule` | `int` | [in] the index of the rule. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [out] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [out] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [out] the weights of the rule. |

```c
void lmx_stroud_triangle_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_triangle_unit_set`](../math.lm2#L7349):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:29402 (triangle_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-29402)

Source: [lmx_stroud.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L324) · [stroud_rule.c:29537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29537) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29535) · [stroud_rule.c:29543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29543) · [stroud_rule.c:29541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29541)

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

**Call shape [`lmx_stroud_triangle_unit_size`](../math.lm2#L5413):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_size(input_rule)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:30660 (triangle_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30660)

Source: [lmx_stroud.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L326) · [stroud_rule.c:30731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30731) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_76ff4808627daff9"></a>
## `lmx_stroud_triangle_unit_sum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `lmx_stroud_triangle_unit_sum_func_callback` | [in] the name of the user supplied function to be integrated. |
| `order` | `int` | [in] the order of the rule. |
| `xtab` | `double_array_parameter` | [in] the abscissas. (argument 1 of the source group `xtab, ytab`). |
| `ytab` | `double_array_parameter` | [in] the abscissas. (argument 2 of the source group `xtab, ytab`). |
| `weight` | `double_array_parameter` | [in] the weights of the rule. |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_unit_sum`](../math.lm2#L8103):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_sum(input_func input_order input_xtab input_ytab input_weight)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:30850 (triangle_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30850)

Source: [lmx_stroud.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L327) · [stroud_rule.c:30879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30879) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:30882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30882) · [stroud_rule.c:30886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30886) · [stroud_rule.c:30884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30884)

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

**Call shape [`lmx_stroud_triangle_unit_volume`](../math.lm2#L8162):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [stroud_rule.c:30911 (triangle_unit_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30911)

Source: [lmx_stroud.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ba67fe1070d93816"></a>
## `lmx_stroud_triangle_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double_array_3_parameter` | [in] the vertices of the triangle. (argument 1 of the source group `x, y`). |
| `y` | `double_array_3_parameter` | [in] the vertices of the triangle. (argument 2 of the source group `x, y`). |

**LMX result type:** `double`.

```c
double lmx_stroud_triangle_volume ( double x [ 3 ] , double y [ 3 ] )
```

**Native result:** `double`.

**Call shape [`lmx_stroud_triangle_volume`](../math.lm2#L5032):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_volume(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:30957 (triangle_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30957)

Source: [lmx_stroud.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L330) · [stroud_rule.c:30979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30979) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_tvec_even`](../math.lm2#L5348):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even(input_nt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:30997 (tvec_even)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-30997)

Source: [lmx_stroud.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L331) · [stroud_rule.c:31029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31029) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_tvec_even2`](../math.lm2#L5353):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even2(input_nt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:31056 (tvec_even2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31056)

Source: [lmx_stroud.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L332) · [stroud_rule.c:31089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31089) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_tvec_even3`](../math.lm2#L5358):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even3(input_nt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:31116 (tvec_even3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31116)

Source: [lmx_stroud.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L333) · [stroud_rule.c:31148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31148) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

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

**Call shape [`lmx_stroud_tvec_even_bracket`](../math.lm2#L6815):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket(input_nt input_theta1 input_theta2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:31182 (tvec_even_bracket)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31182)

Source: [lmx_stroud.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L334) · [stroud_rule.c:31219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31219) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31221)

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

**Call shape [`lmx_stroud_tvec_even_bracket2`](../math.lm2#L6822):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(input_nt input_theta1 input_theta2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:31256 (tvec_even_bracket2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31256)

Source: [lmx_stroud.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L335) · [stroud_rule.c:31292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31292) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31294)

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

**Call shape [`lmx_stroud_tvec_even_bracket3`](../math.lm2#L6829):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(input_nt input_theta1 input_theta2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:31322 (tvec_even_bracket3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31322)

Source: [lmx_stroud.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L336) · [stroud_rule.c:31358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31358) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31360)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c132bc5496d5f0bb"></a>
## `lmx_stroud_vec_lex_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the size of the vectors to be used. |
| `base` | `int` | [in] the base to be used. BASE = 2 will give vectors of 0's and 1's, for instance. |
| `a` | `int_array_parameter` | [out] the next vector. |
| `more` | `@int` | Iteration state: set false before the first call; the returned flag indicates whether more vectors or subsets remain. † |

```c
void lmx_stroud_vec_lex_next ( int dim_num , int base , int a [ ] , int * more )
```

**Native result:** `void`.

**Call shape [`lmx_stroud_vec_lex_next`](../math.lm2#L7403):**

```lm2
math\integrate\stroud_rule\lmx_stroud_vec_lex_next(input_dim_num input_base input_a input_more)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [stroud_rule.c:31383 (vec_lex_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=en#line-31383)

Source: [lmx_stroud.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L337) · [stroud_rule.c:31438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31438) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31430) · [stroud_rule.c:31428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31428)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Author's source: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)
