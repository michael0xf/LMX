# numeric_extra:cminpack — method reference

Pinned source version: `1.3.15 / 49a7ea4e6edf`. License: MINPACK permissive (University of Chicago acknowledgment required).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_7774c65c31c0e1dd"></a>
## `chkder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `const_double_ptr` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `xp` | `@double` | — |
| `fvecp` | `@double` | — |
| `mode` | `int` | Selects the preparation or checking phase of derivative verification. † |
| `err` | `@double` | — |

```c
void chkder ( int m , int n , const double * x , double * fvec , double * fjac , int ldfjac , double * xp , double * fvecp , int mode , double * err )
```

**Native result:** `void`.

**Call shape [`chkder`](../math.lm2#L2618):**

```lm2
math\fit\cminpack\chkder(input_m input_n input_x input_fvec input_fjac input_ldfjac input_xp input_fvecp input_mode input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:311](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: chkder](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L311)


<a id="method-capi_124d7695c502971c"></a>
## `covar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `const_int_ptr` | Column-pivot permutation used by the matrix factorization. † |
| `tol` | `double` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void covar ( int n , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `void`.

**Call shape [`covar`](../math.lm2#L2826):**

```lm2
math\fit\cminpack\covar(input_n input_r input_ldr input_ipvt input_tol input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:343](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: covar](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L343)


<a id="method-capi_87fc9bbdeb00a280"></a>
## `covar1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `fsumsq` | `double` | — |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `const_int_ptr` | Column-pivot permutation used by the matrix factorization. † |
| `tol` | `double` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int covar1 ( int m , int n , double fsumsq , double * r , int ldr , const int * ipvt , double tol , double * wa )
```

**Native result:** `int`.

**Call shape [`covar1`](../math.lm2#L2642):**

```lm2
math\fit\cminpack\covar1(input_m input_n input_fsumsq input_r input_ldr input_ipvt input_tol input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:354](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: covar1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L354)


<a id="method-capi_cdfb1223f9c4875b"></a>
## `dogleg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | — |
| `r` | `const_double_ptr` | — |
| `lr` | `int` | — |
| `diag` | `const_double_ptr` | Scaling factors for the optimization variables. † |
| `qtb` | `const_double_ptr` | — |
| `delta` | `double` | — |
| `x` | `@double` | — |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |

```c
void dogleg ( int n , const double * r , int lr , const double * diag , const double * qtb , double delta , double * x , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape [`dogleg`](../math.lm2#L2591):**

```lm2
math\fit\cminpack\dogleg(input_n input_r input_lr input_diag input_qtb input_delta input_x input_wa1 input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:359](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: dogleg](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L359)


<a id="method-capi_aa549ecdc1e6355d"></a>
## `dpmpar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `int` | — |

**LMX result type:** `double`.

```c
double dpmpar ( int i )
```

**Native result:** `double`.

**Call shape [`dpmpar`](../math.lm2#L2074):**

```lm2
math\fit\cminpack\dpmpar(input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:316](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: dpmpar](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L316)


<a id="method-capi_a3b86c2a6774e584"></a>
## `enorm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of components in the vector whose norm is computed. † |
| `x` | `const_double_ptr` | — |

**LMX result type:** `double`.

```c
double enorm ( int n , const double * x )
```

**Native result:** `double`.

**Call shape [`enorm`](../math.lm2#L2566):**

```lm2
math\fit\cminpack\enorm(input_n input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:319](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: enorm](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L319)


<a id="method-capi_0938c6c6897a4a61"></a>
## `fdjac1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `const_double_ptr` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `ml` | `int` | — |
| `mu` | `int` | — |
| `epsfcn` | `double` | Relative function-error estimate used to choose a finite-difference step. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int fdjac1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , const double * fvec , double * fjac , int ldfjac , int ml , int mu , double epsfcn , double * wa1 , double * wa2 )
```

**Native result:** `int`.

**Call shape [`fdjac1`](../math.lm2#L2218):**

```lm2
math\fit\cminpack\fdjac1(input_fcn_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_ml input_mu input_epsfcn input_wa1 input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:334](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: fdjac1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L334)


<a id="method-capi_6597ddabd45c6292"></a>
## `fdjac2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `const_double_ptr` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `epsfcn` | `double` | Relative function-error estimate used to choose a finite-difference step. † |
| `wa` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int fdjac2 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , const double * fvec , double * fjac , int ldfjac , double epsfcn , double * wa )
```

**Native result:** `int`.

**Call shape [`fdjac2`](../math.lm2#L2102):**

```lm2
math\fit\cminpack\fdjac2(input_fcn_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_epsfcn input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:325](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: fdjac2](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L325)


<a id="method-capi_ac25b6f8d8f3096c"></a>
## `hybrd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `xtol` | `double` | Tolerance for relative change in the solution estimate. † |
| `maxfev` | `int` | Maximum permitted number of function evaluations. † |
| `ml` | `int` | — |
| `mu` | `int` | — |
| `epsfcn` | `double` | Relative function-error estimate used to choose a finite-difference step. † |
| `diag` | `@double` | Scaling factors for the optimization variables. † |
| `mode` | `int` | Selector for internal or caller-supplied variable scaling. † |
| `factor` | `double` | Factor controlling the initial optimization step bound. † |
| `nprint` | `int` | Iteration interval for callbacks that report intermediate iterates. † |
| `nfev` | `@int` | Number of function evaluations performed. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `r` | `@double` | — |
| `lr` | `int` | — |
| `qtf` | `@double` | Transformed residual vector obtained by applying the orthogonal factor. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |
| `wa3` | `@double` | Work array used by the numerical routine. † |
| `wa4` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int hybrd ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double xtol , int maxfev , int ml , int mu , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`hybrd`](../math.lm2#L2274):**

```lm2
math\fit\cminpack\hybrd(input_fcn_nn input_p input_n input_x input_fvec input_xtol input_maxfev input_ml input_mu input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:223](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrd](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L223)


<a id="method-capi_2ba09feffb6cabc4"></a>
## `hybrd1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_nn` | `cminpack_func_nn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `tol` | `double` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | — |

**LMX result type:** `int`.

```c
int hybrd1 ( cminpack_func_nn fcn_nn , void * p , int n , double * x , double * fvec , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`hybrd1`](../math.lm2#L2298):**

```lm2
math\fit\cminpack\hybrd1(input_fcn_nn input_p input_n input_x input_fvec input_tol input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:215](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrd1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L215)


<a id="method-capi_8171e2837f370054"></a>
## `hybrj`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `xtol` | `double` | Tolerance for relative change in the solution estimate. † |
| `maxfev` | `int` | Maximum permitted number of function evaluations. † |
| `diag` | `@double` | Scaling factors for the optimization variables. † |
| `mode` | `int` | Selector for internal or caller-supplied variable scaling. † |
| `factor` | `double` | Factor controlling the initial optimization step bound. † |
| `nprint` | `int` | Iteration interval for callbacks that report intermediate iterates. † |
| `nfev` | `@int` | Number of function evaluations performed. † |
| `njev` | `@int` | Number of Jacobian evaluations performed. † |
| `r` | `@double` | — |
| `lr` | `int` | — |
| `qtf` | `@double` | Transformed residual vector obtained by applying the orthogonal factor. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |
| `wa3` | `@double` | Work array used by the numerical routine. † |
| `wa4` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int hybrj ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double xtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , double * r , int lr , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`hybrj`](../math.lm2#L2466):**

```lm2
math\fit\cminpack\hybrj(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_xtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_r input_lr input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:241](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrj](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L241)


<a id="method-capi_7369ca7ac0515fd8"></a>
## `hybrj1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_nn` | `cminpack_funcder_nn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `tol` | `double` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | — |

**LMX result type:** `int`.

```c
int hybrj1 ( cminpack_funcder_nn fcnder_nn , void * p , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`hybrj1`](../math.lm2#L2414):**

```lm2
math\fit\cminpack\hybrj1(input_fcnder_nn input_p input_n input_x input_fvec input_fjac input_ldfjac input_tol input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:233](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: hybrj1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L233)


<a id="method-capi_145d7be088dce97c"></a>
## `lmder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `ftol` | `double` | Tolerance for relative reduction in the residual sum of squares. † |
| `xtol` | `double` | Tolerance for relative change in the solution estimate. † |
| `gtol` | `double` | Tolerance for orthogonality between residuals and Jacobian columns. † |
| `maxfev` | `int` | Maximum permitted number of function evaluations. † |
| `diag` | `@double` | Scaling factors for the optimization variables. † |
| `mode` | `int` | Selector for internal or caller-supplied variable scaling. † |
| `factor` | `double` | Factor controlling the initial optimization step bound. † |
| `nprint` | `int` | Iteration interval for callbacks that report intermediate iterates. † |
| `nfev` | `@int` | Number of function evaluations performed. † |
| `njev` | `@int` | Number of Jacobian evaluations performed. † |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `qtf` | `@double` | Transformed residual vector obtained by applying the orthogonal factor. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |
| `wa3` | `@double` | Work array used by the numerical routine. † |
| `wa4` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int lmder ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`lmder`](../math.lm2#L2386):**

```lm2
math\fit\cminpack\lmder(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:282](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmder](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L282)


<a id="method-capi_426e4f1dc54bb345"></a>
## `lmder1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnder_mn` | `cminpack_funcder_mn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `tol` | `double` | — |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | — |

**LMX result type:** `int`.

```c
int lmder1 ( cminpack_funcder_mn fcnder_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmder1`](../math.lm2#L2330):**

```lm2
math\fit\cminpack\lmder1(input_fcnder_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:273](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmder1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L273)


<a id="method-capi_ebba22cf594ca118"></a>
## `lmdif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `ftol` | `double` | Tolerance for relative reduction in the residual sum of squares. † |
| `xtol` | `double` | Tolerance for relative change in the solution estimate. † |
| `gtol` | `double` | Tolerance for orthogonality between residuals and Jacobian columns. † |
| `maxfev` | `int` | Maximum permitted number of function evaluations. † |
| `epsfcn` | `double` | Relative function-error estimate used to choose a finite-difference step. † |
| `diag` | `@double` | Scaling factors for the optimization variables. † |
| `mode` | `int` | Selector for internal or caller-supplied variable scaling. † |
| `factor` | `double` | Factor controlling the initial optimization step bound. † |
| `nprint` | `int` | Iteration interval for callbacks that report intermediate iterates. † |
| `nfev` | `@int` | Number of function evaluations performed. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `qtf` | `@double` | Transformed residual vector obtained by applying the orthogonal factor. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |
| `wa3` | `@double` | Work array used by the numerical routine. † |
| `wa4` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int lmdif ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double ftol , double xtol , double gtol , int maxfev , double epsfcn , double * diag , int mode , double factor , int nprint , int * nfev , double * fjac , int ldfjac , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`lmdif`](../math.lm2#L2158):**

```lm2
math\fit\cminpack\lmdif(input_fcn_mn input_p input_m input_n input_x input_fvec input_ftol input_xtol input_gtol input_maxfev input_epsfcn input_diag input_mode input_factor input_nprint input_nfev input_fjac input_ldfjac input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:261](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmdif](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L261)


<a id="method-capi_cedcb3f6954005a6"></a>
## `lmdif1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcn_mn` | `cminpack_func_mn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `tol` | `double` | — |
| `iwa` | `@int` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | — |

**LMX result type:** `int`.

```c
int lmdif1 ( cminpack_func_mn fcn_mn , void * p , int m , int n , double * x , double * fvec , double tol , int * iwa , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmdif1`](../math.lm2#L2186):**

```lm2
math\fit\cminpack\lmdif1(input_fcn_mn input_p input_m input_n input_x input_fvec input_tol input_iwa input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:252](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmdif1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L252)


<a id="method-capi_18d5e629fc8b1c52"></a>
## `lmpar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of columns in the matrix. † |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `const_int_ptr` | Column-pivot permutation used by the matrix factorization. † |
| `diag` | `const_double_ptr` | Scaling factors for the optimization variables. † |
| `qtb` | `const_double_ptr` | — |
| `delta` | `double` | — |
| `par` | `@double` | — |
| `x` | `@double` | — |
| `sdiag` | `@double` | — |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |

```c
void lmpar ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double delta , double * par , double * x , double * sdiag , double * wa1 , double * wa2 )
```

**Native result:** `void`.

**Call shape [`lmpar`](../math.lm2#L2782):**

```lm2
math\fit\cminpack\lmpar(input_n input_r input_ldr input_ipvt input_diag input_qtb input_delta input_par input_x input_sdiag input_wa1 input_wa2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:380](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmpar](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L380)


<a id="method-capi_b23100bb9a977a8d"></a>
## `lmstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `ftol` | `double` | Tolerance for relative reduction in the residual sum of squares. † |
| `xtol` | `double` | Tolerance for relative change in the solution estimate. † |
| `gtol` | `double` | Tolerance for orthogonality between residuals and Jacobian columns. † |
| `maxfev` | `int` | Maximum permitted number of function evaluations. † |
| `diag` | `@double` | Scaling factors for the optimization variables. † |
| `mode` | `int` | Selector for internal or caller-supplied variable scaling. † |
| `factor` | `double` | Factor controlling the initial optimization step bound. † |
| `nprint` | `int` | Iteration interval for callbacks that report intermediate iterates. † |
| `nfev` | `@int` | Number of function evaluations performed. † |
| `njev` | `@int` | Number of Jacobian evaluations performed. † |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `qtf` | `@double` | Transformed residual vector obtained by applying the orthogonal factor. † |
| `wa1` | `@double` | Work array used by the numerical routine. † |
| `wa2` | `@double` | Work array used by the numerical routine. † |
| `wa3` | `@double` | Work array used by the numerical routine. † |
| `wa4` | `@double` | Work array used by the numerical routine. † |

**LMX result type:** `int`.

```c
int lmstr ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double ftol , double xtol , double gtol , int maxfev , double * diag , int mode , double factor , int nprint , int * nfev , int * njev , int * ipvt , double * qtf , double * wa1 , double * wa2 , double * wa3 , double * wa4 )
```

**Native result:** `int`.

**Call shape [`lmstr`](../math.lm2#L2554):**

```lm2
math\fit\cminpack\lmstr(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_ftol input_xtol input_gtol input_maxfev input_diag input_mode input_factor input_nprint input_nfev input_njev input_ipvt input_qtf input_wa1 input_wa2 input_wa3 input_wa4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:302](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmstr](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L302)


<a id="method-capi_0bc0c6425b59a728"></a>
## `lmstr1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fcnderstr_mn` | `cminpack_funcderstr_mn` | Callback evaluating the nonlinear functions and, where applicable, their Jacobian. † |
| `p` | `@` | Application context passed to the function/Jacobian callback. † |
| `m` | `int` | Number of residual functions. † |
| `n` | `int` | Number of optimization variables. † |
| `x` | `@double` | Current or candidate vector of variables for the nonlinear problem. † |
| `fvec` | `@double` | Vector of function or residual values at the current point. † |
| `fjac` | `@double` | Jacobian matrix of the function or residual vector. † |
| `ldfjac` | `int` | Leading dimension of the Jacobian matrix storage. † |
| `tol` | `double` | — |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `wa` | `@double` | Work array used by the numerical routine. † |
| `lwa` | `int` | — |

**LMX result type:** `int`.

```c
int lmstr1 ( cminpack_funcderstr_mn fcnderstr_mn , void * p , int m , int n , double * x , double * fvec , double * fjac , int ldfjac , double tol , int * ipvt , double * wa , int lwa )
```

**Native result:** `int`.

**Call shape [`lmstr1`](../math.lm2#L2498):**

```lm2
math\fit\cminpack\lmstr1(input_fcnderstr_mn input_p input_m input_n input_x input_fvec input_fjac input_ldfjac input_tol input_ipvt input_wa input_lwa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:294](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: lmstr1](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L294)


<a id="method-capi_c2c36b97ffc4f9f5"></a>
## `qform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `q` | `@double` | — |
| `ldq` | `int` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void qform ( int m , int n , double * q , int ldq , double * wa )
```

**Native result:** `void`.

**Call shape [`qform`](../math.lm2#L2728):**

```lm2
math\fit\cminpack\qform(input_m input_n input_q input_ldq input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:371](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: qform](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L371)


<a id="method-capi_a50d792843e5bdbb"></a>
## `qrfac`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `a` | `@double` | — |
| `lda` | `int` | — |
| `pivot` | `int` | — |
| `ipvt` | `@int` | Column-pivot permutation used by the matrix factorization. † |
| `lipvt` | `int` | — |
| `rdiag` | `@double` | — |
| `acnorm` | `@double` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void qrfac ( int m , int n , double * a , int lda , int pivot , int * ipvt , int lipvt , double * rdiag , double * acnorm , double * wa )
```

**Native result:** `void`.

**Call shape [`qrfac`](../math.lm2#L2711):**

```lm2
math\fit\cminpack\qrfac(input_m input_n input_a input_lda input_pivot input_ipvt input_lipvt input_rdiag input_acnorm input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:363](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: qrfac](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L363)


<a id="method-capi_1c4b0c1a60bf29d9"></a>
## `qrsolv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of columns in the matrix. † |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `ipvt` | `const_int_ptr` | Column-pivot permutation used by the matrix factorization. † |
| `diag` | `const_double_ptr` | Scaling factors for the optimization variables. † |
| `qtb` | `const_double_ptr` | — |
| `x` | `@double` | — |
| `sdiag` | `@double` | — |
| `wa` | `@double` | Work array used by the numerical routine. † |

```c
void qrsolv ( int n , double * r , int ldr , const int * ipvt , const double * diag , const double * qtb , double * x , double * sdiag , double * wa )
```

**Native result:** `void`.

**Call shape [`qrsolv`](../math.lm2#L2807):**

```lm2
math\fit\cminpack\qrsolv(input_n input_r input_ldr input_ipvt input_diag input_qtb input_x input_sdiag input_wa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:367](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: qrsolv](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L367)


<a id="method-capi_51818d7d8ba22d95"></a>
## `r1mpyq`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `a` | `@double` | — |
| `lda` | `int` | — |
| `v` | `const_double_ptr` | — |
| `w` | `const_double_ptr` | — |

```c
void r1mpyq ( int m , int n , double * a , int lda , const double * v , const double * w )
```

**Native result:** `void`.

**Call shape [`r1mpyq`](../math.lm2#L2661):**

```lm2
math\fit\cminpack\r1mpyq(input_m input_n input_a input_lda input_v input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:377](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: r1mpyq](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L377)


<a id="method-capi_714df8fa0032c0f6"></a>
## `r1updt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of rows in the matrix. † |
| `n` | `int` | Number of columns in the matrix. † |
| `s` | `@double` | — |
| `ls` | `int` | — |
| `u` | `const_double_ptr` | — |
| `v` | `@double` | — |
| `w` | `@double` | — |
| `sing` | `@int` | — |

```c
void r1updt ( int m , int n , double * s , int ls , const double * u , double * v , double * w , int * sing )
```

**Native result:** `void`.

**Call shape [`r1updt`](../math.lm2#L2684):**

```lm2
math\fit\cminpack\r1updt(input_m input_n input_s input_ls input_u input_v input_w input_sing)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:374](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: r1updt](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L374)


<a id="method-capi_0ae54311ed6ae7be"></a>
## `rwupdt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Number of columns in the matrix. † |
| `r` | `@double` | — |
| `ldr` | `int` | — |
| `w` | `const_double_ptr` | — |
| `b` | `@double` | — |
| `alpha` | `@double` | — |
| `cos` | `@double` | — |
| `sin` | `@double` | — |

```c
void rwupdt ( int n , double * r , int ldr , const double * w , double * b , double * alpha , double * cos , double * sin )
```

**Native result:** `void`.

**Call shape [`rwupdt`](../math.lm2#L2751):**

```lm2
math\fit\cminpack\rwupdt(input_n input_r input_ldr input_w input_b input_alpha input_cos input_sin)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [cminpack.h:385](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Levenberg–Marquardt algorithm](https://en.wikipedia.org/wiki/Levenberg%E2%80%93Marquardt_algorithm) · [Repository: cminpack: rwupdt](https://github.com/devernay/cminpack/blob/49a7ea4e6edf5c7cd4850a163d8530c3f7d8638c/include/cminpack.h#L385)
