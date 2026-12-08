# base:cquadpack — method reference

Pinned source version: `1.1.1`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_7b935e9c40a7af12"></a>
## `c99_quad_dqagi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `c99_quad_1d_func` | Integrand callback evaluated by the quadrature routine. † |
| `bound` | `double` | Finite endpoint of a semi-infinite integration interval; ignored for the whole real line. † |
| `inf` | `int` | Interval selector: 1 for bound to +infinity, -1 for -infinity to bound, 2 for the whole real line. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |

**LMX result type:** `double`.

```c
double c99_quad_dqagi ( c99_quad_1d_func func , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier )
```

inf=1: [bound,+infinity); inf=-1: (-infinity,bound]; inf=2: entire real line.

**Native result:** `double`.

**Call shape [`c99_quad_dqagi`](../math.lm2#L3084):**

```lm2
math\integrate\cquadpack\c99_quad_dqagi(input_func input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quadrature_api.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-35)

Source: [c99_quad.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L22) · [c99_quad.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L23)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_38c8a21c4af2c115"></a>
## `c99_quad_dqags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `c99_quad_1d_func` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |

**LMX result type:** `double`.

```c
double c99_quad_dqags ( c99_quad_1d_func func , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier )
```

Simple callbacks matching the proposed interface; use lmx_quadpack_* when a callback needs userdata. Invalid arguments return NAN and ier=6 when supplied.

**Native result:** `double`.

**Call shape [`c99_quad_dqags`](../math.lm2#L3038):**

```lm2
math\integrate\cquadpack\c99_quad_dqags(input_func input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quadrature_api.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-24)

Source: [c99_quad.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L17) · [c99_quad.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_54d41e5bca757aee"></a>
## `c99_quad_dqk21`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `c99_quad_1d_func` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |

**LMX result type:** `double`.

```c
double c99_quad_dqk21 ( c99_quad_1d_func func , double a , double b , double * abserr , double * resabs , double * resasc )
```

CQUADPACK's native 21-point routine is named G_K21, not dqk21.

**Native result:** `double`.

**Call shape [`c99_quad_dqk21`](../math.lm2#L3059):**

```lm2
math\integrate\cquadpack\c99_quad_dqk21(input_func input_a input_b input_abserr input_resabs input_resasc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quadrature_api.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-46)

Source: [c99_quad.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L25) · [c99_quad.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L26)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_bfe184924f58ef50"></a>
## `c99_quad_qmc_sobol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func` | `c99_quad_nd_func` | Integrand callback evaluated by the quadrature routine. † |
| `dim` | `int` | Number of coordinates in each multidimensional Sobol integration sample. † |
| `num_samples` | `int` | Number of Sobol samples used to estimate the integral. † |
| `userdata` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double c99_quad_qmc_sobol ( c99_quad_nd_func func , int dim , int num_samples , void * userdata )
```

Deterministic Sobol quadrature on [0,1]^dim; no probabilistic error estimate. This convenient wrapper intentionally limits dim to 40; native Sobol supports up to 1111. Invalid arguments/nonfinite integrand results return NAN. The first sample is the all-zero point, so endpoint singularities need care.

**Native result:** `double`.

**Call shape [`c99_quad_qmc_sobol`](../math.lm2#L3103):**

```lm2
math\integrate\cquadpack\c99_quad_qmc_sobol(input_func input_dim input_num_samples input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [quadrature_api.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=en#line-59)

Source: [c99_quad.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L29) · [c99_quad.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_503910d32201e417"></a>
## `lmx_quadpack_G_K15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K15 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

Gauss-Kronrod for integration over finite range.

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K15`](../math.lm2#L3677):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk15.c:3 (G_K15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15.c&lang=en#line-3)

Source: [lmx_quadpack.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L11) · [lmx_quadpack.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L12)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_4ad1d122c9cf0e29"></a>
## `lmx_quadpack_G_K15I`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `boun` | `double` | Finite endpoint of a semi-infinite integration interval; ignored for the whole real line. † |
| `inf` | `int` | Interval selector: 1 for bound to +infinity, -1 for -infinity to bound, 2 for the whole real line. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K15I ( lmx_quadpack_dq_function_type f , double boun , int inf , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

Gauss-Kronrod for integration over infinite range.

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K15I`](../math.lm2#L3785):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15I(input_f input_boun input_inf input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk15i.c:3 (G_K15I)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15i.c&lang=en#line-3)

Source: [lmx_quadpack.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L25) · [lmx_quadpack.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L26)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_e8c5411c6cf317f1"></a>
## `lmx_quadpack_G_K15W`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `w` | `lmx_quadpack_G_K15W_w_callback` | Weight evaluator called at quadrature points with p1 through p4 and kp; its value multiplies the integrand. † |
| `p1` | `double` | Numeric weight-function parameter forwarded unchanged to w. † |
| `p2` | `double` | Numeric weight-function parameter forwarded unchanged to w. † |
| `p3` | `double` | Numeric weight-function parameter forwarded unchanged to w. † |
| `p4` | `double` | Numeric weight-function parameter forwarded unchanged to w. † |
| `kp` | `int` | Integer weight-function selector forwarded to w. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K15W ( lmx_quadpack_dq_function_type f , double w ( ) , double p1 , double p2 , double p3 , double p4 , int kp , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

Gauss-Kronrod for integration of weighted function.

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K15W`](../math.lm2#L3820):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15W(input_f input_w input_p1 input_p2 input_p3 input_p4 input_kp input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk15w.c:3 (G_K15W)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15w.c&lang=en#line-3)

Source: [lmx_quadpack.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L29) · [lmx_quadpack.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_2e6d36976c9173b7"></a>
## `lmx_quadpack_G_K21`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K21 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K21`](../math.lm2#L3688):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K21(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk21.c:3 (G_K21)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk21.c&lang=en#line-3)

Source: [lmx_quadpack.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L14)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_eec263c026e1be57"></a>
## `lmx_quadpack_G_K31`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K31 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K31`](../math.lm2#L3699):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K31(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk31.c:3 (G_K31)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk31.c&lang=en#line-3)

Source: [lmx_quadpack.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L16)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_64922beb7488b62e"></a>
## `lmx_quadpack_G_K41`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K41 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K41`](../math.lm2#L3710):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K41(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk41.c:5 (G_K41)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk41.c&lang=en#line-5)

Source: [lmx_quadpack.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L18)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_dba2592ecfa43e3e"></a>
## `lmx_quadpack_G_K51`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K51 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K51`](../math.lm2#L3721):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K51(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk51.c:5 (G_K51)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk51.c&lang=en#line-5)

Source: [lmx_quadpack.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L20)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_eb980b36bb702032"></a>
## `lmx_quadpack_G_K61`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_G_K61 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_G_K61`](../math.lm2#L3732):**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K61(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqk61.c:5 (G_K61)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk61.c&lang=en#line-5)

Source: [lmx_quadpack.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L22)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_a382b3fa4037ba3e"></a>
## `lmx_quadpack_dqag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `irule` | `int` | Gauss–Kronrod rule selector from the available 15-, 21-, 31-, 41-, 51-, and 61-point rules. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqag ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqag`](../math.lm2#L3313):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqag(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqag.c:37 (dqag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqag.c&lang=en#line-37)

Source: [lmx_quadpack.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L45)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_219e355f12062827"></a>
## `lmx_quadpack_dqage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `irule` | `int` | Gauss–Kronrod rule selector from the available 15-, 21-, 31-, 41-, 51-, and 61-point rules. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `last` | `@int` | Number of subintervals produced by the adaptive integration. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqage ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , int * last , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqage`](../math.lm2#L3343):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqage(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_last input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqage.c:29 (dqage)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqage.c&lang=en#line-29)

Source: [lmx_quadpack.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_9389898cca6fcde1"></a>
## `lmx_quadpack_dqagi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `bound` | `double` | Finite endpoint of a semi-infinite integration interval; ignored for the whole real line. † |
| `inf` | `int` | Interval selector: 1 for bound to +infinity, -1 for -infinity to bound, 2 for the whole real line. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqagi ( lmx_quadpack_dq_function_type f , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqagi`](../math.lm2#L3758):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqagi(input_f input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqagi.c:38 (dqagi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagi.c&lang=en#line-38)

Source: [lmx_quadpack.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_72153020ea6b03ef"></a>
## `lmx_quadpack_dqagp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `npts2` | `int` | Number of supplied internal breakpoints plus two interval endpoints. † |
| `points` | `@double` | Locations of internal singularities or discontinuities at which to split the interval. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqagp ( lmx_quadpack_dq_function_type f , double a , double b , int npts2 , double * points , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqagp`](../math.lm2#L3654):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqagp(input_f input_a input_b input_npts2 input_points input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqagp.c:35 (dqagp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagp.c&lang=en#line-35)

Source: [lmx_quadpack.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_81215fa712490452"></a>
## `lmx_quadpack_dqags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqags ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqags`](../math.lm2#L3417):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqags(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqags.c:29 (dqags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqags.c&lang=en#line-29)

Source: [lmx_quadpack.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L39)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_440b608fb8f9d7e0"></a>
## `lmx_quadpack_dqawc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `c` | `double` | Location of the Cauchy principal-value pole in the weight 1/(x-c). † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqawc ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqawc`](../math.lm2#L3231):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawc(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqawc.c:25 (dqawc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawc.c&lang=en#line-25)

Source: [lmx_quadpack.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L82)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_0f4ff5e7194ca835"></a>
## `lmx_quadpack_dqawce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `c` | `double` | Location of the Cauchy principal-value pole in the weight 1/(x-c). † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqawce ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqawce`](../math.lm2#L3245):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawce(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqawce.c:25 (dqawce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawce.c&lang=en#line-25)

Source: [lmx_quadpack.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L84)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_1fbd99f93a607102"></a>
## `lmx_quadpack_dqawf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `omega` | `double` | Frequency parameter of the oscillatory integration weight. † |
| `integr` | `int` | Oscillatory weight selector: 1 for cosine, 2 for sine. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqawf ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqawf`](../math.lm2#L3624):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawf(input_f input_a input_omega input_integr input_epsabs input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqawf.c:26 (dqawf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawf.c&lang=en#line-26)

Source: [lmx_quadpack.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L66)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_aafa8fef1ef45378"></a>
## `lmx_quadpack_dqawfe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `omega` | `double` | Frequency parameter of the oscillatory integration weight. † |
| `integr` | `int` | Oscillatory weight selector: 1 for cosine, 2 for sine. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `limlst` | `int` | Maximum number of Fourier integration cycles stored and summed. † |
| `maxp1` | `int` | Maximum number of interval-length levels whose Chebyshev moments can be cached. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `rslst` | `@double` | Receives individual cycle integral estimates. † |
| `erlist` | `@double` | Receives absolute-error estimates for individual cycles. † |
| `ierlst` | `@int` | Receives diagnostic status codes for individual cycles. † |
| `chebmo` | `@@double` | Reusable Chebyshev moment table indexed by interval-length level and moment order. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqawfe ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , int limlst , int maxp1 , double * abserr , int * neval , int * ier , double * rslst , double * erlist , int * ierlst , double * * chebmo , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqawfe`](../math.lm2#L3598):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawfe(input_f input_a input_omega input_integr input_epsabs input_limlst input_maxp1 input_abserr input_neval input_ier input_rslst input_erlist input_ierlst input_chebmo input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqawfe.c:29 (dqawfe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawfe.c&lang=en#line-29)

Source: [lmx_quadpack.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L63)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_e6e672d3c4396ba9"></a>
## `lmx_quadpack_dqawo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `omega` | `double` | Frequency parameter of the oscillatory integration weight. † |
| `integr` | `int` | Oscillatory weight selector: 1 for cosine, 2 for sine. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqawo ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqawo`](../math.lm2#L3498):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawo(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqawo.c:6 (dqawo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawo.c&lang=en#line-6)

Source: [lmx_quadpack.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L68)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_a4952e18580db977"></a>
## `lmx_quadpack_dqaws`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `alfa` | `double` | Algebraic exponent at the left endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Algebraic exponent at the right endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `wgtfunc` | `int` | Endpoint-weight selector: 1 for algebraic only, 2 adds log(x-a), 3 adds log(b-x), 4 adds both. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqaws ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqaws`](../math.lm2#L3375):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqaws(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqaws.c:29 (dqaws)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqaws.c&lang=en#line-29)

Source: [lmx_quadpack.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_b02dabc0d587e44b"></a>
## `lmx_quadpack_dqawse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `alfa` | `double` | Algebraic exponent at the left endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Algebraic exponent at the right endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `wgtfunc` | `int` | Endpoint-weight selector: 1 for algebraic only, 2 adds log(x-a), 3 adds log(b-x), 4 adds both. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqawse ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqawse`](../math.lm2#L3391):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawse(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqawse.c:29 (dqawse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawse.c&lang=en#line-29)

Source: [lmx_quadpack.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_cd789348e974e9da"></a>
## `lmx_quadpack_dqc25c`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `c` | `double` | Location of the Cauchy principal-value pole in the weight 1/(x-c). † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `krul` | `@int` | Updated rule-use counter distinguishing ordinary Gauss–Kronrod evaluation from the singular Clenshaw–Curtis branch. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqc25c ( lmx_quadpack_dq_function_type f , double a , double b , double c , double * abserr , int * krul , int * neval , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqc25c`](../math.lm2#L3560):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25c(input_f input_a input_b input_c input_abserr input_krul input_neval input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqc25c.c:23 (dqc25c)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25c.c&lang=en#line-23)

Source: [lmx_quadpack.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L80)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_7aa5e37a0eea92f0"></a>
## `lmx_quadpack_dqc25o`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `omega` | `double` | Frequency parameter of the oscillatory integration weight. † |
| `integr` | `int` | Oscillatory weight selector: 1 for cosine, 2 for sine. † |
| `nrmom` | `int` | Subdivision level identifying the current interval length for moment reuse. † |
| `maxp1` | `int` | Maximum number of interval-length levels whose Chebyshev moments can be cached. † |
| `ksave` | `int` | Reuse indicator allowing moments already computed for an equal-length neighboring interval. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `resabs` | `@double` | Quadrature estimate of the integral of the absolute integrand. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `momcom` | `@int` | Current number of computed moment levels, updated as new levels are cached. † |
| `chebmo` | `@@double` | Reusable Chebyshev moment table indexed by interval-length level and moment order. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqc25o ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , int nrmom , int maxp1 , int ksave , double * abserr , int * neval , double * resabs , double * resasc , int * momcom , double * * chebmo , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqc25o`](../math.lm2#L3536):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25o(input_f input_a input_b input_omega input_integr input_nrmom input_maxp1 input_ksave input_abserr input_neval input_resabs input_resasc input_momcom input_chebmo input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqc25o.c:5 (dqc25o)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25o.c&lang=en#line-5)

Source: [lmx_quadpack.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_ac5d8c554e2f2dc9"></a>
## `lmx_quadpack_dqc25s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `bl` | `double` | Left endpoint of the subinterval currently being integrated. † |
| `br` | `double` | Right endpoint of the subinterval currently being integrated. † |
| `alfa` | `double` | Algebraic exponent at the left endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Algebraic exponent at the right endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `ri` | `double_array_parameter` | Precomputed left-endpoint algebraic Chebyshev moments used by endpoint quadrature. † |
| `rj` | `double_array_parameter` | Precomputed right-endpoint algebraic Chebyshev moments used by endpoint quadrature. † |
| `rg` | `double_array_parameter` | Precomputed left-endpoint logarithmic Chebyshev moments used by endpoint quadrature. † |
| `rh` | `double_array_parameter` | Precomputed right-endpoint logarithmic Chebyshev moments used by endpoint quadrature. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `resasc` | `@double` | Quadrature estimate of the absolute deviation from the interval mean. † |
| `wgtfunc` | `int` | Endpoint-weight selector: 1 for algebraic only, 2 adds log(x-a), 3 adds log(b-x), 4 adds both. † |
| `nev` | `@int` | Receives the number of integrand evaluations used for this subinterval. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqc25s ( lmx_quadpack_dq_function_type f , double a , double b , double bl , double br , double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , double * abserr , double * resasc , int wgtfunc , int * nev , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqc25s`](../math.lm2#L3285):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25s(input_f input_a input_b input_bl input_br input_alfa input_beta input_ri input_rj input_rg input_rh input_abserr input_resasc input_wgtfunc input_nev input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqc25s.c:3 (dqc25s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25s.c&lang=en#line-3)

Source: [lmx_quadpack.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L77)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_cc67f6ee532b4a27"></a>
## `lmx_quadpack_dqcheb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@double` | Eleven precomputed cosine nodes used in the degree-12/24 Chebyshev transform. † |
| `fval` | `@double` | Twenty-five sampled function values, with endpoint weighting, overwritten as transform workspace. † |
| `cheb12` | `@double` | Receives thirteen Chebyshev coefficients for the degree-12 approximation. † |
| `cheb24` | `@double` | Receives twenty-five Chebyshev coefficients for the degree-24 approximation. † |

```c
void lmx_quadpack_dqcheb ( double * x , double * fval , double * cheb12 , double * cheb24 )
```

**Native result:** `void`.

**Call shape [`lmx_quadpack_dqcheb`](../math.lm2#L3853):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqcheb(input_x input_fval input_cheb12 input_cheb24)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqcheb.c:3 (dqcheb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqcheb.c&lang=en#line-3)

Source: [lmx_quadpack.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L55)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_77bfb95c3e90f9c8"></a>
## `lmx_quadpack_dqext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@int` | Zero-based index of the newest active epsilon-table entry, updated when the table is shortened. † |
| `epstab` | `double_array_parameter` | Mutable epsilon-algorithm table of successive integral estimates and extrapolants. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `res3la` | `double_array_parameter` | History of the last three extrapolated results used for error estimation. † |
| `nres` | `@int` | Running count of extrapolation calls, incremented by this routine. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqext ( int * n , double epstab [ ] , double * abserr , double res3la [ ] , int * nres )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqext`](../math.lm2#L3838):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqext(input_n input_epstab input_abserr input_res3la input_nres)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqext.c:4 (dqext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=en#line-4)

Source: [lmx_quadpack.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L33) · [dqext.c:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cquadpack/src/dqext.c#L4)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_09e8995e5e6c6360"></a>
## `lmx_quadpack_dqfour`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `omega` | `double` | Frequency parameter of the oscillatory integration weight. † |
| `integr` | `int` | Oscillatory weight selector: 1 for cosine, 2 for sine. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `icall` | `int` | Call/reuse indicator: the first call initializes moment storage, later calls may reuse it. † |
| `maxp1` | `int` | Maximum number of interval-length levels whose Chebyshev moments can be cached. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `momcom` | `@int` | Current number of computed moment levels, updated as new levels are cached. † |
| `chebmo` | `@@double` | Reusable Chebyshev moment table indexed by interval-length level and moment order. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqfour ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , int icall , int maxp1 , double * abserr , int * neval , int * ier , int * momcom , double * * chebmo , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqfour`](../math.lm2#L3468):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqfour(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_icall input_maxp1 input_abserr input_neval input_ier input_momcom input_chebmo input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqfour.c:33 (dqfour)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqfour.c&lang=en#line-33)

Source: [lmx_quadpack.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L59)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_02c064fd694cb0a5"></a>
## `lmx_quadpack_dqmomo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alfa` | `double` | Algebraic exponent at the left endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Algebraic exponent at the right endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `ri` | `double_array_parameter` | Storage for left-endpoint algebraic Chebyshev moments generated for endpoint quadrature. † |
| `rj` | `double_array_parameter` | Storage for right-endpoint algebraic Chebyshev moments generated for endpoint quadrature. † |
| `rg` | `double_array_parameter` | Storage for left-endpoint logarithmic Chebyshev moments generated for endpoint quadrature. † |
| `rh` | `double_array_parameter` | Storage for right-endpoint logarithmic Chebyshev moments generated for endpoint quadrature. † |
| `wgtfunc` | `int` | Endpoint-weight selector: 1 for algebraic only, 2 adds log(x-a), 3 adds log(b-x), 4 adds both. † |

```c
void lmx_quadpack_dqmomo ( double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , int wgtfunc )
```

**Native result:** `void`.

**Call shape [`lmx_quadpack_dqmomo`](../math.lm2#L3124):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqmomo(input_alfa input_beta input_ri input_rj input_rg input_rh input_wgtfunc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqmomo.c:5 (dqmomo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqmomo.c&lang=en#line-5)

Source: [lmx_quadpack.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L75)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_aae7fd6985114d60"></a>
## `lmx_quadpack_dqng`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Integrand callback evaluated by the quadrature routine. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `epsabs` | `double` | Requested absolute-error tolerance of the integral estimate. † |
| `epsrel` | `double` | Requested relative-error tolerance of the integral estimate. † |
| `abserr` | `@double` | Estimated absolute error of the numerical integral. † |
| `neval` | `@int` | Number of integrand evaluations performed. † |
| `ier` | `@int` | Status code reporting convergence or an integration problem. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqng ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqng`](../math.lm2#L3430):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqng(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqng.c:5 (dqng)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqng.c&lang=en#line-5)

Source: [lmx_quadpack.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_60c93f9fa0e1d57b"></a>
## `lmx_quadpack_dqsort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `limit` | `int` | Maximum number of adaptive subinterval entries in the error-ordering arrays. † |
| `last` | `int` | Number of subintervals produced by the adaptive integration. † |
| `maxerr` | `@int` | Index in elist of the selected largest remaining error, updated after reordering. † |
| `ermax` | `@double` | Receives elist[maxerr], the error estimate selected for further subdivision. † |
| `elist` | `double_array_parameter` | Absolute-error estimates for the current subintervals. † |
| `iord` | `int_array_parameter` | Subinterval-index array maintained in descending error order. † |
| `nrmax` | `@int` | Position within the ordered error-index list used to choose maxerr. † |

```c
void lmx_quadpack_dqsort ( int limit , int last , int * maxerr , double * ermax , double elist [ ] , int iord [ ] , int * nrmax )
```

**Native result:** `void`.

**Call shape [`lmx_quadpack_dqsort`](../math.lm2#L3203):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqsort(input_limit input_last input_maxerr input_ermax input_elist input_iord input_nrmax)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqsort.c:5 (dqsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqsort.c&lang=en#line-5)

Source: [lmx_quadpack.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L35)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_1ac1cfcc2ebda39f"></a>
## `lmx_quadpack_dqwgtc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Integration coordinate at which the weight is evaluated. † |
| `c` | `double` | Location of the Cauchy principal-value pole in the weight 1/(x-c). † |
| `p2` | `double` | Unused compatibility slot in the common weight-callback signature. † |
| `p3` | `double` | Unused compatibility slot in the common weight-callback signature. † |
| `p4` | `double` | Unused compatibility slot in the common weight-callback signature. † |
| `kp` | `int` | Unused selector retained for the common weight-callback signature. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqwgtc ( double x , double c , double p2 , double p3 , double p4 , int kp )
```

**Native result:** `double`.

**LMX example:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgtc(3.0 1.0 0.0 0.0 0.0 0)
```

Source-grounded example from the component help. Expected result: 0.5. Execution: NOT_RUN.

**Call shape [`lmx_quadpack_dqwgtc`](../math.lm2#L3163):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgtc(input_x input_c input_p2 input_p3 input_p4 input_kp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqwgt.c:5 (dqwgtc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=en#line-5)

Source: [lmx_quadpack.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L49)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_fd00fcd6e99cabca"></a>
## `lmx_quadpack_dqwgto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Integration coordinate at which the weight is evaluated. † |
| `omega` | `double` | Frequency parameter of the oscillatory integration weight. † |
| `p2` | `double` | Unused compatibility slot in the common weight-callback signature. † |
| `p3` | `double` | Unused compatibility slot in the common weight-callback signature. † |
| `p4` | `double` | Unused compatibility slot in the common weight-callback signature. † |
| `integr` | `int` | Oscillatory weight selector: 1 for cosine, 2 for sine. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqwgto ( double x , double omega , double p2 , double p3 , double p4 , int integr )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqwgto`](../math.lm2#L3182):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgto(input_x input_omega input_p2 input_p3 input_p4 input_integr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqwgt.c:10 (dqwgto)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=en#line-10)

Source: [lmx_quadpack.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L51)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)


<a id="method-capi_33fa07ad58d3ad1a"></a>
## `lmx_quadpack_dqwgts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Integration coordinate at which the weight is evaluated. † |
| `a` | `double` | First endpoint of the integration interval. † |
| `b` | `double` | Second endpoint of the integration interval. † |
| `alpha` | `double` | Algebraic exponent at the left endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `beta` | `double` | Algebraic exponent at the right endpoint in the weight (x-a)^alpha*(b-x)^beta. † |
| `integr` | `int` | Endpoint-weight selector: 1 for algebraic only, 2 adds log(x-a), 3 adds log(b-x), 4 adds both. † |

**LMX result type:** `double`.

```c
double lmx_quadpack_dqwgts ( double x , double a , double b , double alpha , double beta , int integr )
```

**Native result:** `double`.

**Call shape [`lmx_quadpack_dqwgts`](../math.lm2#L3144):**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgts(input_x input_a input_b input_alpha input_beta input_integr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [dqwgt.c:21 (dqwgts)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=en#line-21)

Source: [lmx_quadpack.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L53)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: QUADPACK](https://en.wikipedia.org/wiki/QUADPACK) · [Wikipedia: Numerical integration](https://en.wikipedia.org/wiki/Numerical_integration) · [Repository: cquadpack](https://github.com/ESSS/cquadpack)
