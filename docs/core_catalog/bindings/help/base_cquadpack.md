# base:cquadpack — method reference

Pinned source version: `1.1.1`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_7b935e9c40a7af12"></a>
## `c99_quad_dqagi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `c99_quad_1d_func` | Parameter of the source C declaration. |
| `bound` | `double` | Parameter of the source C declaration. |
| `inf` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |

```c
double c99_quad_dqagi ( c99_quad_1d_func func , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier )
```

inf=1: [bound,+infinity); inf=-1: (-infinity,bound]; inf=2: entire real line.

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\c99_quad_dqagi(func := input_func; bound := input_bound; inf := input_inf; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [c99_quad.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L22) · [c99_quad.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L23)


<a id="method-capi_38c8a21c4af2c115"></a>
## `c99_quad_dqags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `c99_quad_1d_func` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |

```c
double c99_quad_dqags ( c99_quad_1d_func func , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier )
```

Simple callbacks matching the proposed interface; use lmx_quadpack_* when a callback needs userdata. Invalid arguments return NAN and ier=6 when supplied.

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\c99_quad_dqags(func := input_func; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [c99_quad.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L17) · [c99_quad.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L20)


<a id="method-capi_54d41e5bca757aee"></a>
## `c99_quad_dqk21`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `c99_quad_1d_func` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |

```c
double c99_quad_dqk21 ( c99_quad_1d_func func , double a , double b , double * abserr , double * resabs , double * resasc )
```

CQUADPACK's native 21-point routine is named G_K21, not dqk21.

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\c99_quad_dqk21(func := input_func; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [c99_quad.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L25) · [c99_quad.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L26)


<a id="method-capi_bfe184924f58ef50"></a>
## `c99_quad_qmc_sobol`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `func` | `c99_quad_nd_func` | Parameter of the source C declaration. |
| `dim` | `int` | Parameter of the source C declaration. |
| `num_samples` | `int` | Parameter of the source C declaration. |
| `userdata` | `void *` | Parameter of the source C declaration. |

```c
double c99_quad_qmc_sobol ( c99_quad_nd_func func , int dim , int num_samples , void * userdata )
```

Deterministic Sobol quadrature on [0,1]^dim; no probabilistic error estimate. This convenient wrapper intentionally limits dim to 40; native Sobol supports up to 1111. Invalid arguments/nonfinite integrand results return NAN. The first sample is the all-zero point, so endpoint singularities need care.

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\c99_quad_qmc_sobol(func := input_func; dim := input_dim; num_samples := input_num_samples; userdata := input_userdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [c99_quad.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L29) · [c99_quad.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L34)


<a id="method-capi_503910d32201e417"></a>
## `lmx_quadpack_G_K15`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K15 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

Gauss-Kronrod for integration over finite range.

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L11) · [lmx_quadpack.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L12)


<a id="method-capi_4ad1d122c9cf0e29"></a>
## `lmx_quadpack_G_K15I`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `boun` | `double` | Parameter of the source C declaration. |
| `inf` | `int` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K15I ( lmx_quadpack_dq_function_type f , double boun , int inf , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

Gauss-Kronrod for integration over infinite range.

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15I(f := input_f; boun := input_boun; inf := input_inf; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L25) · [lmx_quadpack.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L26)


<a id="method-capi_e8c5411c6cf317f1"></a>
## `lmx_quadpack_G_K15W`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `w` | `double ( )` | Parameter of the source C declaration. |
| `p1` | `double` | Parameter of the source C declaration. |
| `p2` | `double` | Parameter of the source C declaration. |
| `p3` | `double` | Parameter of the source C declaration. |
| `p4` | `double` | Parameter of the source C declaration. |
| `kp` | `int` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K15W ( lmx_quadpack_dq_function_type f , double w ( ) , double p1 , double p2 , double p3 , double p4 , int kp , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

Gauss-Kronrod for integration of weighted function.

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K15W(f := input_f; w := input_w; p1 := input_p1; p2 := input_p2; p3 := input_p3; p4 := input_p4; kp := input_kp; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L29) · [lmx_quadpack.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L30)


<a id="method-capi_2e6d36976c9173b7"></a>
## `lmx_quadpack_G_K21`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K21 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K21(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eec263c026e1be57"></a>
## `lmx_quadpack_G_K31`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K31 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K31(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_64922beb7488b62e"></a>
## `lmx_quadpack_G_K41`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K41 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K41(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dba2592ecfa43e3e"></a>
## `lmx_quadpack_G_K51`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K51 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K51(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eb980b36bb702032"></a>
## `lmx_quadpack_G_K61`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_G_K61 ( lmx_quadpack_dq_function_type f , double a , double b , double * abserr , double * resabs , double * resasc , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_G_K61(f := input_f; a := input_a; b := input_b; abserr := input_abserr; resabs := input_resabs; resasc := input_resasc; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L22)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a382b3fa4037ba3e"></a>
## `lmx_quadpack_dqag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `irule` | `int` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqag ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqag(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; irule := input_irule; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_219e355f12062827"></a>
## `lmx_quadpack_dqage`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `irule` | `int` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `last` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqage ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , int irule , double * abserr , int * neval , int * ier , int * last , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqage(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; irule := input_irule; abserr := input_abserr; neval := input_neval; ier := input_ier; last := input_last; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9389898cca6fcde1"></a>
## `lmx_quadpack_dqagi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `bound` | `double` | Parameter of the source C declaration. |
| `inf` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqagi ( lmx_quadpack_dq_function_type f , double bound , int inf , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqagi(f := input_f; bound := input_bound; inf := input_inf; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72153020ea6b03ef"></a>
## `lmx_quadpack_dqagp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `npts2` | `int` | Parameter of the source C declaration. |
| `points` | `double *` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqagp ( lmx_quadpack_dq_function_type f , double a , double b , int npts2 , double * points , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqagp(f := input_f; a := input_a; b := input_b; npts2 := input_npts2; points := input_points; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_81215fa712490452"></a>
## `lmx_quadpack_dqags`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqags ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqags(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_440b608fb8f9d7e0"></a>
## `lmx_quadpack_dqawc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqawc ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawc(f := input_f; a := input_a; b := input_b; c := input_c; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f4ff5e7194ca835"></a>
## `lmx_quadpack_dqawce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqawce ( lmx_quadpack_dq_function_type f , double a , double b , double c , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawce(f := input_f; a := input_a; b := input_b; c := input_c; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1fbd99f93a607102"></a>
## `lmx_quadpack_dqawf`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `omega` | `double` | Parameter of the source C declaration. |
| `integr` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqawf ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawf(f := input_f; a := input_a; omega := input_omega; integr := input_integr; epsabs := input_epsabs; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aafa8fef1ef45378"></a>
## `lmx_quadpack_dqawfe`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `omega` | `double` | Parameter of the source C declaration. |
| `integr` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `limlst` | `int` | Parameter of the source C declaration. |
| `maxp1` | `int` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `rslst` | `double *` | Parameter of the source C declaration. |
| `erlist` | `double *` | Parameter of the source C declaration. |
| `ierlst` | `int *` | Parameter of the source C declaration. |
| `chebmo` | `double * *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqawfe ( lmx_quadpack_dq_function_type f , double a , double omega , int integr , double epsabs , int limlst , int maxp1 , double * abserr , int * neval , int * ier , double * rslst , double * erlist , int * ierlst , double * * chebmo , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawfe(f := input_f; a := input_a; omega := input_omega; integr := input_integr; epsabs := input_epsabs; limlst := input_limlst; maxp1 := input_maxp1; abserr := input_abserr; neval := input_neval; ier := input_ier; rslst := input_rslst; erlist := input_erlist; ierlst := input_ierlst; chebmo := input_chebmo; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L63)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e6e672d3c4396ba9"></a>
## `lmx_quadpack_dqawo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `omega` | `double` | Parameter of the source C declaration. |
| `integr` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqawo ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawo(f := input_f; a := input_a; b := input_b; omega := input_omega; integr := input_integr; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a4952e18580db977"></a>
## `lmx_quadpack_dqaws`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `alfa` | `double` | Parameter of the source C declaration. |
| `beta` | `double` | Parameter of the source C declaration. |
| `wgtfunc` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqaws ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqaws(f := input_f; a := input_a; b := input_b; alfa := input_alfa; beta := input_beta; wgtfunc := input_wgtfunc; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b02dabc0d587e44b"></a>
## `lmx_quadpack_dqawse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `alfa` | `double` | Parameter of the source C declaration. |
| `beta` | `double` | Parameter of the source C declaration. |
| `wgtfunc` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqawse ( lmx_quadpack_dq_function_type f , double a , double b , double alfa , double beta , int wgtfunc , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqawse(f := input_f; a := input_a; b := input_b; alfa := input_alfa; beta := input_beta; wgtfunc := input_wgtfunc; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd789348e974e9da"></a>
## `lmx_quadpack_dqc25c`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `krul` | `int *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqc25c ( lmx_quadpack_dq_function_type f , double a , double b , double c , double * abserr , int * krul , int * neval , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25c(f := input_f; a := input_a; b := input_b; c := input_c; abserr := input_abserr; krul := input_krul; neval := input_neval; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7aa5e37a0eea92f0"></a>
## `lmx_quadpack_dqc25o`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `omega` | `double` | Parameter of the source C declaration. |
| `integr` | `int` | Parameter of the source C declaration. |
| `nrmom` | `int` | Parameter of the source C declaration. |
| `maxp1` | `int` | Parameter of the source C declaration. |
| `ksave` | `int` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `resabs` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `momcom` | `int *` | Parameter of the source C declaration. |
| `chebmo` | `double * *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqc25o ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , int nrmom , int maxp1 , int ksave , double * abserr , int * neval , double * resabs , double * resasc , int * momcom , double * * chebmo , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25o(f := input_f; a := input_a; b := input_b; omega := input_omega; integr := input_integr; nrmom := input_nrmom; maxp1 := input_maxp1; ksave := input_ksave; abserr := input_abserr; neval := input_neval; resabs := input_resabs; resasc := input_resasc; momcom := input_momcom; chebmo := input_chebmo; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ac5d8c554e2f2dc9"></a>
## `lmx_quadpack_dqc25s`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `bl` | `double` | Parameter of the source C declaration. |
| `br` | `double` | Parameter of the source C declaration. |
| `alfa` | `double` | Parameter of the source C declaration. |
| `beta` | `double` | Parameter of the source C declaration. |
| `ri` | `double [ ]` | Parameter of the source C declaration. |
| `rj` | `double [ ]` | Parameter of the source C declaration. |
| `rg` | `double [ ]` | Parameter of the source C declaration. |
| `rh` | `double [ ]` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `resasc` | `double *` | Parameter of the source C declaration. |
| `wgtfunc` | `int` | Parameter of the source C declaration. |
| `nev` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqc25s ( lmx_quadpack_dq_function_type f , double a , double b , double bl , double br , double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , double * abserr , double * resasc , int wgtfunc , int * nev , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqc25s(f := input_f; a := input_a; b := input_b; bl := input_bl; br := input_br; alfa := input_alfa; beta := input_beta; ri := input_ri; rj := input_rj; rg := input_rg; rh := input_rh; abserr := input_abserr; resasc := input_resasc; wgtfunc := input_wgtfunc; nev := input_nev; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc67f6ee532b4a27"></a>
## `lmx_quadpack_dqcheb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double *` | Parameter of the source C declaration. |
| `fval` | `double *` | Parameter of the source C declaration. |
| `cheb12` | `double *` | Parameter of the source C declaration. |
| `cheb24` | `double *` | Parameter of the source C declaration. |

```c
void lmx_quadpack_dqcheb ( double * x , double * fval , double * cheb12 , double * cheb24 )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqcheb(x := input_x; fval := input_fval; cheb12 := input_cheb12; cheb24 := input_cheb24)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77bfb95c3e90f9c8"></a>
## `lmx_quadpack_dqext`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `int *` | Parameter of the source C declaration. |
| `epstab` | `double [ ]` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `res3la` | `double [ ]` | Parameter of the source C declaration. |
| `nres` | `int *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqext ( int * n , double epstab [ ] , double * abserr , double res3la [ ] , int * nres )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqext(n := input_n; epstab := input_epstab; abserr := input_abserr; res3la := input_res3la; nres := input_nres)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L33)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_09e8995e5e6c6360"></a>
## `lmx_quadpack_dqfour`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `omega` | `double` | Parameter of the source C declaration. |
| `integr` | `int` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `icall` | `int` | Parameter of the source C declaration. |
| `maxp1` | `int` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `momcom` | `int *` | Parameter of the source C declaration. |
| `chebmo` | `double * *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqfour ( lmx_quadpack_dq_function_type f , double a , double b , double omega , int integr , double epsabs , double epsrel , int icall , int maxp1 , double * abserr , int * neval , int * ier , int * momcom , double * * chebmo , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqfour(f := input_f; a := input_a; b := input_b; omega := input_omega; integr := input_integr; epsabs := input_epsabs; epsrel := input_epsrel; icall := input_icall; maxp1 := input_maxp1; abserr := input_abserr; neval := input_neval; ier := input_ier; momcom := input_momcom; chebmo := input_chebmo; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_02c064fd694cb0a5"></a>
## `lmx_quadpack_dqmomo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alfa` | `double` | Parameter of the source C declaration. |
| `beta` | `double` | Parameter of the source C declaration. |
| `ri` | `double [ ]` | Parameter of the source C declaration. |
| `rj` | `double [ ]` | Parameter of the source C declaration. |
| `rg` | `double [ ]` | Parameter of the source C declaration. |
| `rh` | `double [ ]` | Parameter of the source C declaration. |
| `wgtfunc` | `int` | Parameter of the source C declaration. |

```c
void lmx_quadpack_dqmomo ( double alfa , double beta , double ri [ ] , double rj [ ] , double rg [ ] , double rh [ ] , int wgtfunc )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqmomo(alfa := input_alfa; beta := input_beta; ri := input_ri; rj := input_rj; rg := input_rg; rh := input_rh; wgtfunc := input_wgtfunc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aae7fd6985114d60"></a>
## `lmx_quadpack_dqng`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `lmx_quadpack_dq_function_type` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `epsabs` | `double` | Parameter of the source C declaration. |
| `epsrel` | `double` | Parameter of the source C declaration. |
| `abserr` | `double *` | Parameter of the source C declaration. |
| `neval` | `int *` | Parameter of the source C declaration. |
| `ier` | `int *` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqng ( lmx_quadpack_dq_function_type f , double a , double b , double epsabs , double epsrel , double * abserr , int * neval , int * ier , void * user_data )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqng(f := input_f; a := input_a; b := input_b; epsabs := input_epsabs; epsrel := input_epsrel; abserr := input_abserr; neval := input_neval; ier := input_ier; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60c93f9fa0e1d57b"></a>
## `lmx_quadpack_dqsort`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `limit` | `int` | Parameter of the source C declaration. |
| `last` | `int` | Parameter of the source C declaration. |
| `maxerr` | `int *` | Parameter of the source C declaration. |
| `ermax` | `double *` | Parameter of the source C declaration. |
| `elist` | `double [ ]` | Parameter of the source C declaration. |
| `iord` | `int [ ]` | Parameter of the source C declaration. |
| `nrmax` | `int *` | Parameter of the source C declaration. |

```c
void lmx_quadpack_dqsort ( int limit , int last , int * maxerr , double * ermax , double elist [ ] , int iord [ ] , int * nrmax )
```

**Native result:** `void`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqsort(limit := input_limit; last := input_last; maxerr := input_maxerr; ermax := input_ermax; elist := input_elist; iord := input_iord; nrmax := input_nrmax)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L35)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ac1cfcc2ebda39f"></a>
## `lmx_quadpack_dqwgtc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `c` | `double` | Parameter of the source C declaration. |
| `p2` | `double` | Parameter of the source C declaration. |
| `p3` | `double` | Parameter of the source C declaration. |
| `p4` | `double` | Parameter of the source C declaration. |
| `kp` | `int` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqwgtc ( double x , double c , double p2 , double p3 , double p4 , int kp )
```

**Native result:** `double`.

**LMX example:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgtc(3.0; 1.0; 0.0; 0.0; 0.0; 0)
```

Source-grounded example from the component help. Expected result: 0.5. Execution: NOT_RUN.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgtc(x := input_x; c := input_c; p2 := input_p2; p3 := input_p3; p4 := input_p4; kp := input_kp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fd00fcd6e99cabca"></a>
## `lmx_quadpack_dqwgto`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `omega` | `double` | Parameter of the source C declaration. |
| `p2` | `double` | Parameter of the source C declaration. |
| `p3` | `double` | Parameter of the source C declaration. |
| `p4` | `double` | Parameter of the source C declaration. |
| `integr` | `int` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqwgto ( double x , double omega , double p2 , double p3 , double p4 , int integr )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgto(x := input_x; omega := input_omega; p2 := input_p2; p3 := input_p3; p4 := input_p4; integr := input_integr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33fa07ad58d3ad1a"></a>
## `lmx_quadpack_dqwgts`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `a` | `double` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |
| `alpha` | `double` | Parameter of the source C declaration. |
| `beta` | `double` | Parameter of the source C declaration. |
| `integr` | `int` | Parameter of the source C declaration. |

```c
double lmx_quadpack_dqwgts ( double x , double a , double b , double alpha , double beta , int integr )
```

**Native result:** `double`.

**Call shape:**

```lm2
math\integrate\cquadpack\lmx_quadpack_dqwgts(x := input_x; a := input_a; b := input_b; alpha := input_alpha; beta := input_beta; integr := input_integr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_quadpack.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
